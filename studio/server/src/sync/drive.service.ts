// Minimal Google Drive v3 REST client: folders, resumable upload, resumable
// download and range-proxy streaming. Ported from review-studio/server/sync/drive.js.
import { Injectable } from '@nestjs/common';
import type { Request, Response } from 'express';
import crypto from 'node:crypto';
import fs from 'node:fs';
import fsp from 'node:fs/promises';
import http from 'node:http';
import https from 'node:https';
import path from 'node:path';
import { Readable, Transform } from 'node:stream';
import { pipeline } from 'node:stream/promises';
import { AuthService } from './auth.service';
import { REPO_TAG, ROOT_FOLDER_NAME, SyncCancelled, SyncConfig, SyncError, readJsonFile, writePrivate } from './sync.config';

const API = process.env.STUDIO_DRIVE_API || 'https://www.googleapis.com/drive/v3';
const UPLOAD = process.env.STUDIO_DRIVE_UPLOAD || 'https://www.googleapis.com/upload/drive/v3';
const FOLDER = 'application/vnd.google-apps.folder';
const CHUNK = 16 * 1024 * 1024; // multiple of 256 KiB, as Drive requires
const SESSION_TTL = 6 * 24 * 3600 * 1000; // Drive keeps a resumable session ~1 week
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
const q = (s: string) => s.replace(/\\/g, '\\\\').replace(/'/g, "\\'");
export const pathKey = (rel: string) => crypto.createHash('sha1').update(rel).digest('hex');
const cancelled = () => new SyncCancelled('Đã dừng theo yêu cầu. Chạy lại để tiếp tục từ chỗ dừng.');

export interface DriveMeta {
  id: string;
  name?: string;
  md5Checksum?: string;
  size?: string;
  trashed?: boolean;
}

export interface ProgressHooks {
  onProgress?: (done: number, total: number) => void;
  onResume?: (done: number, total: number) => void;
  signal?: AbortSignal;
}

/** What push/pull/free need from Drive (a fake implements it in tests). */
export interface DriveApi {
  ensureRoot(): Promise<string>;
  ensureFolder(rootId: string, relDir: string): Promise<string>;
  findByRepoPath(rel: string): Promise<DriveMeta | null>;
  getMeta(id: string): Promise<DriveMeta>;
  upload(abs: string, rel: string, o: { parentId: string | null; fileId: string | null; mime: string; md5: string } & ProgressHooks): Promise<DriveMeta>;
  download(fileId: string, abs: string, o: { md5: string; size: number } & ProgressHooks): Promise<string>;
}

async function errorText(res: globalThis.Response) {
  try {
    const j: any = await res.json();
    return j.error?.message || JSON.stringify(j);
  } catch {
    return res.statusText;
  }
}

export async function md5OfFile(abs: string): Promise<string> {
  const hash = crypto.createHash('md5');
  await pipeline(fs.createReadStream(abs, { highWaterMark: 4 * 1024 * 1024 }), hash);
  return hash.digest('hex');
}

class SessionGone extends SyncError {}

@Injectable()
export class DriveService implements DriveApi {
  private folderCache: Record<string, string> | null = null;

  constructor(
    private readonly auth: AuthService,
    private readonly cfg: SyncConfig,
  ) {}

  /** Authorised request with token refresh and backoff on 429/5xx/rate-limit 403. */
  async call(url: string, o: { method?: string; headers?: Record<string, string>; body?: any; raw?: boolean; signal?: AbortSignal; retries?: number } = {}): Promise<any> {
    const { method = 'GET', headers = {}, body, raw = false, signal, retries = 5 } = o;
    let force = false;
    for (let attempt = 0; ; attempt++) {
      const token = await this.auth.accessToken({ force });
      force = false;
      let res: globalThis.Response;
      try {
        res = await fetch(url, { method, headers: { Authorization: `Bearer ${token}`, ...headers }, body, signal });
      } catch (err) {
        if (signal?.aborted || attempt >= retries) throw err;
        await sleep(1000 * 2 ** attempt);
        continue;
      }
      if (res.status === 401 && attempt === 0) {
        force = true;
        continue;
      }
      let retryable = res.status === 429 || res.status >= 500;
      if (res.status === 403) retryable = /rateLimitExceeded|userRateLimitExceeded/.test(await res.clone().text());
      if (retryable && attempt < retries) {
        await sleep(1000 * 2 ** attempt + Math.random() * 500);
        continue;
      }
      if (raw) return res;
      if (!res.ok) throw new SyncError(`Drive ${res.status}: ${await errorText(res)}`);
      return res.status === 204 ? null : res.json();
    }
  }

  about(): Promise<{ user?: { displayName?: string; emailAddress?: string }; storageQuota?: { usage?: string; limit?: string } }> {
    return this.call(`${API}/about?fields=user(displayName,emailAddress),storageQuota`);
  }

  getMeta(id: string): Promise<DriveMeta> {
    return this.call(`${API}/files/${encodeURIComponent(id)}?fields=id,name,md5Checksum,size,trashed,parents`);
  }

  private async search(query: string, fields = 'files(id,name,md5Checksum,size)'): Promise<DriveMeta[]> {
    const url = `${API}/files?q=${encodeURIComponent(query)}&fields=${encodeURIComponent(fields)}&pageSize=10&spaces=drive`;
    return (await this.call(url)).files || [];
  }

  private async createFolder(name: string, parent: string | null, appProperties?: Record<string, string>): Promise<string> {
    const res = await this.call(`${API}/files?fields=id`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json; charset=UTF-8' },
      body: JSON.stringify({ name, mimeType: FOLDER, parents: parent ? [parent] : undefined, appProperties }),
    });
    return res.id;
  }

  /** The shared root folder; its id is committed in studio/media-sync.json. */
  async ensureRoot(): Promise<string> {
    const cfg = this.cfg.readRepoConfig();
    if (cfg.drive_root_id) {
      let meta: DriveMeta;
      try {
        meta = await this.getMeta(cfg.drive_root_id);
      } catch (err: any) {
        throw new SyncError(`Không truy cập được thư mục gốc trên Drive (${cfg.drive_root_id}) ghi trong studio/media-sync.json: ${err.message}`);
      }
      if (meta.trashed) throw new SyncError('Thư mục gốc trên Drive đang nằm trong thùng rác. Khôi phục nó trước khi đồng bộ.');
      return cfg.drive_root_id;
    }
    const found = await this.search(`appProperties has { key='media_sync_root' and value='${REPO_TAG}' } and trashed=false`);
    const id = found[0]?.id || (await this.createFolder(ROOT_FOLDER_NAME, null, { media_sync_root: REPO_TAG }));
    this.cfg.writeRepoConfig({
      drive_root_id: id,
      drive_root_name: ROOT_FOLDER_NAME,
      note: 'Thư mục gốc trên Google Drive cho media của repo. Quản lý bởi SCP Studio (trang Đồng bộ). Commit file này.',
    });
    return id;
  }

  private folders() {
    return (this.folderCache ??= readJsonFile(this.cfg.folderCacheFile) || {});
  }

  /** Mirror a repo-relative directory under the root folder, creating as needed. */
  async ensureFolder(rootId: string, relDir: string): Promise<string> {
    const cache = this.folders();
    let parent = rootId;
    let acc = '';
    for (const seg of relDir.split('/').filter(Boolean)) {
      acc = acc ? `${acc}/${seg}` : seg;
      const key = `${rootId}:${acc}`;
      if (!cache[key]) {
        const hit = await this.search(`name='${q(seg)}' and '${parent}' in parents and mimeType='${FOLDER}' and trashed=false`, 'files(id)');
        cache[key] = hit[0]?.id || (await this.createFolder(seg, parent));
        writePrivate(this.cfg.folderCacheFile, cache);
      }
      parent = cache[key];
    }
    return parent;
  }

  forgetFolders() {
    this.folderCache = {};
    writePrivate(this.cfg.folderCacheFile, {});
  }

  /** A file this app uploaded earlier for the same repo path (survives a lost lock entry). */
  async findByRepoPath(rel: string): Promise<DriveMeta | null> {
    const hit = await this.search(
      `appProperties has { key='rp' and value='${pathKey(rel)}' } and appProperties has { key='repo' and value='${REPO_TAG}' } and trashed=false`,
    );
    return hit[0] || null;
  }

  // ------------------------------------------------------------ resumable upload

  private sessions(): Record<string, { session: string; size: number; md5: string; created: number }> {
    return readJsonFile(this.cfg.sessionsFile) || {};
  }
  private saveSession(rel: string, value: { session: string; size: number; md5: string; created: number } | null) {
    const all = this.sessions();
    if (value) all[rel] = value;
    else delete all[rel];
    writePrivate(this.cfg.sessionsFile, all);
  }

  private async queryOffset(session: string, size: number): Promise<{ done?: DriveMeta; offset?: number }> {
    const token = await this.auth.accessToken();
    const res = await fetch(session, { method: 'PUT', headers: { Authorization: `Bearer ${token}`, 'Content-Range': `bytes */${size}` }, body: Buffer.alloc(0) });
    if (res.ok) return { done: (await res.json()) as DriveMeta };
    if (res.status === 308) {
      const r = res.headers.get('range');
      return { offset: r ? Number(r.split('-')[1]) + 1 : 0 };
    }
    throw new SessionGone(`Phiên upload hết hạn (${res.status}).`);
  }

  /** PUT one chunk with node:http(s) so progress is reported per 256 KiB written. */
  private async putChunk(session: string, buf: Buffer, offset: number, size: number, onBytes: (n: number) => void, signal?: AbortSignal) {
    const token = await this.auth.accessToken();
    return new Promise<{ status: number; range?: string; body: string }>((resolve, reject) => {
      const url = new URL(session);
      // http: is only used by a local test double of Drive.
      const req = (url.protocol === 'http:' ? http : https).request(url, {
        method: 'PUT',
        headers: { Authorization: `Bearer ${token}`, 'Content-Length': buf.length, 'Content-Range': `bytes ${offset}-${offset + buf.length - 1}/${size}` },
        signal,
      });
      req.on('response', (res) => {
        let body = '';
        res.setEncoding('utf8');
        res.on('data', (c) => (body += c));
        res.on('end', () => resolve({ status: res.statusCode ?? 0, range: res.headers.range, body }));
        res.on('error', reject);
      });
      req.on('error', reject);
      let sent = 0;
      const PIECE = 256 * 1024;
      const pump = () => {
        while (sent < buf.length) {
          const piece = buf.subarray(sent, sent + PIECE);
          sent += piece.length;
          const more = req.write(piece);
          onBytes(sent);
          if (!more) return void req.once('drain', pump);
        }
        req.end();
      };
      pump();
    });
  }

  /**
   * Resumable upload: creates a file under parentId, or replaces the content of
   * fileId (Drive keeps the old revision). Resumes a saved session for the same path/size/md5.
   */
  async upload(abs: string, rel: string, o: { parentId: string | null; fileId: string | null; mime: string; md5: string } & ProgressHooks): Promise<DriveMeta> {
    const { parentId, fileId, mime, md5, onProgress = () => {}, onResume = () => {}, signal } = o;
    const size = (await fsp.stat(abs)).size;
    let session: string | null = null;
    let offset = 0;

    const saved = this.sessions()[rel];
    if (saved && saved.size === size && saved.md5 === md5 && Date.now() - saved.created < SESSION_TTL) {
      try {
        const r = await this.queryOffset(saved.session, size);
        if (r.done) {
          this.saveSession(rel, null);
          return r.done;
        }
        session = saved.session;
        offset = r.offset ?? 0;
        onResume(offset, size);
      } catch {
        this.saveSession(rel, null);
      }
    } else if (saved) {
      this.saveSession(rel, null);
    }

    if (!session) {
      const meta: Record<string, unknown> = { appProperties: { rp: pathKey(rel), repo: REPO_TAG }, description: rel };
      if (!fileId) Object.assign(meta, { name: path.basename(abs), parents: [parentId] });
      const fields = 'fields=id,md5Checksum,size';
      const initUrl = fileId ? `${UPLOAD}/files/${encodeURIComponent(fileId)}?uploadType=resumable&${fields}` : `${UPLOAD}/files?uploadType=resumable&${fields}`;
      const init: globalThis.Response = await this.call(initUrl, {
        method: fileId ? 'PATCH' : 'POST',
        headers: { 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Type': mime || 'application/octet-stream', 'X-Upload-Content-Length': String(size) },
        body: JSON.stringify(meta),
        raw: true,
      });
      if (!init.ok) throw new SyncError(`Không mở được phiên upload: ${init.status} ${await errorText(init)}`);
      session = init.headers.get('location');
      if (!session) throw new SyncError('Drive không trả về địa chỉ phiên upload.');
      this.saveSession(rel, { session, size, md5, created: Date.now() });
      if (size === 0) {
        const r = await this.queryOffset(session, 0);
        if (r.done) {
          this.saveSession(rel, null);
          return r.done;
        }
      }
    }

    const fh = await fsp.open(abs, 'r');
    try {
      let failures = 0;
      while (offset < size) {
        if (signal?.aborted) throw cancelled();
        const len = Math.min(CHUNK, size - offset);
        const buf = Buffer.alloc(len);
        await fh.read(buf, 0, len, offset);
        let res: { status: number; range?: string; body: string };
        try {
          const base = offset;
          res = await this.putChunk(session, buf, offset, size, (n) => onProgress(base + n, size), signal);
        } catch (err) {
          if (signal?.aborted) throw cancelled();
          if (++failures > 6) throw err;
          await sleep(1000 * 2 ** failures);
          const r = await this.queryOffset(session, size);
          if (r.done) break;
          offset = r.offset ?? 0;
          onProgress(offset, size);
          continue;
        }
        if (res.status === 308) {
          offset = res.range ? Number(res.range.split('-')[1]) + 1 : 0;
          failures = 0;
          onProgress(offset, size);
          continue;
        }
        if (res.status === 200 || res.status === 201) {
          this.saveSession(rel, null);
          onProgress(size, size);
          return JSON.parse(res.body);
        }
        if (res.status === 404 || res.status === 410) {
          this.saveSession(rel, null);
          throw new SyncError('Phiên upload trên Drive đã hết hạn; chạy lại để upload lại file này từ đầu.');
        }
        if ((res.status === 429 || res.status >= 500) && ++failures <= 6) {
          await sleep(1000 * 2 ** failures);
          const r = await this.queryOffset(session, size);
          if (r.done) break;
          offset = r.offset ?? 0;
          continue;
        }
        throw new SyncError(`Upload lỗi ${res.status}: ${res.body.slice(0, 300)}`);
      }
      const r = await this.queryOffset(session, size);
      if (r.done) {
        this.saveSession(rel, null);
        return r.done;
      }
      throw new SyncError('Upload chưa hoàn tất dù đã gửi đủ dữ liệu.');
    } finally {
      await fh.close();
    }
  }

  /** Download to `<abs>.part` (resuming if present), verify md5, then rename into place. */
  async download(fileId: string, abs: string, o: { md5: string; size: number } & ProgressHooks): Promise<string> {
    const { md5, size, onProgress = () => {}, signal } = o;
    const part = `${abs}.part`;
    fs.mkdirSync(path.dirname(abs), { recursive: true });
    let start = fs.existsSync(part) ? fs.statSync(part).size : 0;
    if (start > size) {
      fs.rmSync(part);
      start = 0;
    }
    if (start < size) {
      const res: globalThis.Response = await this.call(`${API}/files/${encodeURIComponent(fileId)}?alt=media`, {
        headers: start ? { Range: `bytes=${start}-` } : {},
        raw: true,
        signal,
      });
      if (!res.ok) throw new SyncError(`Tải xuống lỗi ${res.status}: ${await errorText(res)}`);
      if (start && res.status !== 206) start = 0;
      let done = start;
      const counter = new Transform({
        transform(chunk, _enc, cb) {
          done += chunk.length;
          onProgress(done, size);
          cb(null, chunk);
        },
      });
      try {
        await pipeline(Readable.fromWeb(res.body as any), counter, fs.createWriteStream(part, { flags: start ? 'a' : 'w' }), { signal });
      } catch (err) {
        // The .part file is kept so the next pull continues from here.
        if (signal?.aborted) throw cancelled();
        throw err;
      }
    }
    const got = await md5OfFile(part);
    if (md5 && got !== md5) {
      fs.rmSync(part, { force: true });
      throw new SyncError(`MD5 không khớp sau khi tải ${path.basename(abs)} (bản trên Drive có thể đã bị thay đổi).`);
    }
    fs.renameSync(part, abs);
    return got;
  }

  /** Stream a Drive file to the browser, forwarding Range so audio/video can seek. */
  async proxy(fileId: string, req: Request, res: Response, contentType: string) {
    const ctrl = new AbortController();
    res.on('close', () => ctrl.abort());
    const headers: Record<string, string> = req.headers.range ? { Range: String(req.headers.range) } : {};
    const r: globalThis.Response = await this.call(`${API}/files/${encodeURIComponent(fileId)}?alt=media`, { headers, raw: true, signal: ctrl.signal });
    if (!r.ok && r.status !== 206) {
      res.status(r.status === 416 ? 416 : 502).json({ statusCode: 502, message: `Drive ${r.status}` });
      return;
    }
    res.status(r.status);
    res.set('Content-Type', contentType || r.headers.get('content-type') || 'application/octet-stream');
    res.set('Accept-Ranges', 'bytes');
    res.set('Cache-Control', 'no-cache');
    res.set('X-Media-Source', 'google-drive');
    for (const h of ['content-length', 'content-range']) {
      const v = r.headers.get(h);
      if (v) res.set(h, v);
    }
    try {
      await pipeline(Readable.fromWeb(r.body as any), res);
    } catch {
      // Client seeked or closed the tab.
    }
  }
}
