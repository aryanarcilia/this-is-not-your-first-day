// push / pull / free (ported from review-studio/server/sync/ops.js).
// Every operation verifies md5 against Drive before trusting a copy.
import { Inject, Injectable } from '@nestjs/common';
import type { ScopeFile } from '@studio/shared';
import fs from 'node:fs';
import path from 'node:path';
import { mimeOf } from '../assets/media';
import { RepoService } from '../repo/repo.service';
import type { DriveApi } from './drive.service';
import { SyncStateService } from './sync-state.service';
import { AuthExpired, SyncCancelled, SyncError } from './sync.config';

export const DRIVE_API = Symbol('DRIVE_API');

export type SyncEvent =
  | { type: 'start'; path: string; size: number; action: string }
  | { type: 'phase'; path: string; phase: string }
  | { type: 'progress'; path: string; done: number; total: number }
  | { type: 'resume'; path: string; done: number; total: number }
  | { type: 'done'; path: string }
  | { type: 'skip'; path: string; reason: string }
  | { type: 'error'; path: string; message: string };

export type Emit = (e: SyncEvent) => void;

/** Keep this much free space after a pull (the media disks are nearly full). */
const FREE_MARGIN = 2 * 1024 ** 3;
const noop: Emit = () => {};
const stopped = () => new SyncCancelled('Đã dừng theo yêu cầu. Chạy lại để tiếp tục từ chỗ dừng.');
/** Errors that stop the whole run instead of failing one file. */
const fatal = (err: unknown) => err instanceof AuthExpired || err instanceof SyncCancelled;

export const STATES_FOR = {
  push: ['local', 'modified', 'unchecked'],
  pull: ['remote'],
  free: ['synced'],
} as const;

@Injectable()
export class SyncOpsService {
  constructor(
    @Inject(DRIVE_API) private readonly drive: DriveApi,
    private readonly state: SyncStateService,
    private readonly repo: RepoService,
  ) {}

  /** Expand scopes / paths into file rows in the wanted states. */
  selectFiles({ scopes = [], paths = [] }: { scopes?: string[]; paths?: string[] }, states: readonly string[]): ScopeFile[] {
    const rows: ScopeFile[] = [];
    for (const scope of scopes) {
      if (!this.state.listScopes().includes(scope)) throw new SyncError(`Không có phạm vi ${scope}`);
      rows.push(...this.state.scopeStatus(scope).files);
    }
    for (const p of paths) {
      const scope = this.state.scopeOf(p);
      if (!scope) throw new SyncError(`Không thuộc phạm vi đồng bộ: ${p}`);
      const row = this.state.scopeStatus(scope).files.find((f) => f.path === p);
      if (!row) throw new SyncError(`Không phải file media được đồng bộ: ${p}`);
      rows.push(row);
    }
    const seen = new Set<string>();
    return rows.filter((r) => states.includes(r.state) && !seen.has(r.path) && seen.add(r.path));
  }

  private abs(rel: string) {
    return path.join(this.repo.root, rel);
  }

  private size(rel: string): number | null {
    try {
      return fs.statSync(this.abs(rel)).size;
    } catch {
      return null;
    }
  }

  private record(rel: string, meta: { id: string; size?: string | number }, md5: string) {
    this.state.updateLock(this.state.scopeOf(rel)!, (files) => {
      files[rel] = { size: Number(meta.size ?? this.size(rel) ?? 0), md5, drive_id: meta.id, uploaded_at: new Date().toISOString() };
    });
  }

  async push(rows: ScopeFile[], emit: Emit = noop, { signal }: { signal?: AbortSignal } = {}) {
    if (!rows.length) return { ok: 0, failed: 0 };
    const rootId = await this.drive.ensureRoot();
    let ok = 0;
    let failed = 0;
    for (const row of rows) {
      if (signal?.aborted) throw stopped();
      emit({ type: 'start', path: row.path, size: row.size, action: 'push' });
      const scope = this.state.scopeOf(row.path);
      if (scope && this.state.exportSuspects(scope).has(row.path)) {
        // finished export (whole video / complete segment): never to Drive until moved or released
        emit({ type: 'skip', path: row.path, reason: 'nghi là video export, chuyển vào exports/ hoặc đổi tên trước' });
        continue;
      }
      const ex = this.state.excludedBy(row.path);
      if (ex) {
        // pattern added after the job was queued (resume): never send/fetch it
        emit({ type: 'skip', path: row.path, reason: `loại trừ bởi mẫu ${ex}` });
        continue;
      }
      try {
        if (!this.state.cachedMd5(row.path)) emit({ type: 'phase', path: row.path, phase: 'md5' });
        const md5 = await this.state.ensureMd5(row.path);
        if (!md5) throw new SyncError('File không còn ở local.');
        const entry = this.state.lockEntry(row.path);
        if (entry?.drive_id && entry.md5 === md5) {
          emit({ type: 'skip', path: row.path, reason: 'đã có trên Drive' });
          ok++;
          continue;
        }
        let fileId: string | null = entry?.drive_id || (await this.drive.findByRepoPath(row.path))?.id || null;
        if (fileId) {
          const meta = await this.drive.getMeta(fileId).catch(() => null);
          if (!meta || meta.trashed) fileId = null;
          // Uploaded before an interruption but never recorded: just record it.
          else if (meta.md5Checksum === md5 && Number(meta.size) === this.size(row.path)) {
            this.record(row.path, meta, md5);
            emit({ type: 'skip', path: row.path, reason: 'đã có sẵn trên Drive, chỉ ghi lại vào lock' });
            ok++;
            continue;
          }
        }
        const parentId = fileId ? null : await this.drive.ensureFolder(rootId, path.posix.dirname(row.path));
        const res = await this.drive.upload(this.abs(row.path), row.path, {
          parentId,
          fileId,
          mime: mimeOf(row.path),
          md5,
          signal,
          onProgress: (done, total) => emit({ type: 'progress', path: row.path, done, total }),
          onResume: (done, total) => emit({ type: 'resume', path: row.path, done, total }),
        });
        if (res.md5Checksum && res.md5Checksum !== md5) throw new SyncError(`MD5 trên Drive (${res.md5Checksum}) khác local (${md5}).`);
        this.record(row.path, res, md5);
        emit({ type: 'done', path: row.path });
        ok++;
      } catch (err: any) {
        if (fatal(err)) throw err;
        emit({ type: 'error', path: row.path, message: err.message });
        failed++;
      }
    }
    return { ok, failed };
  }

  freeSpace(dir: string): number {
    try {
      const s = fs.statfsSync(dir);
      return s.bavail * s.bsize;
    } catch {
      return Infinity;
    }
  }

  async pull(rows: ScopeFile[], emit: Emit = noop, { signal }: { signal?: AbortSignal } = {}) {
    if (!rows.length) return { ok: 0, failed: 0 };
    const need = rows.reduce((n, r) => n + r.size, 0);
    const avail = this.freeSpace(this.repo.root);
    if (need + FREE_MARGIN > avail) {
      throw new SyncError(`Không đủ dung lượng: cần ${(need / 1024 ** 3).toFixed(2)} GB (+2 GB dự phòng), ổ còn ${(avail / 1024 ** 3).toFixed(2)} GB.`);
    }
    let ok = 0;
    let failed = 0;
    for (const row of rows) {
      if (signal?.aborted) throw stopped();
      emit({ type: 'start', path: row.path, size: row.size, action: 'pull' });
      const ex = this.state.excludedBy(row.path);
      if (ex) {
        // pattern added after the job was queued (resume): never send/fetch it
        emit({ type: 'skip', path: row.path, reason: `loại trừ bởi mẫu ${ex}` });
        continue;
      }
      try {
        const entry = this.state.lockEntry(row.path);
        if (!entry?.drive_id) throw new SyncError('Không có trong media.lock.json.');
        const md5 = await this.drive.download(entry.drive_id, this.abs(row.path), {
          md5: entry.md5,
          size: entry.size,
          signal,
          onProgress: (done, total) => emit({ type: 'progress', path: row.path, done, total }),
        });
        this.state.rememberMd5(row.path, md5);
        emit({ type: 'done', path: row.path });
        ok++;
      } catch (err: any) {
        if (fatal(err)) throw err;
        emit({ type: 'error', path: row.path, message: err.message });
        failed++;
      }
    }
    return { ok, failed };
  }

  /** Delete local copies only after Drive confirms the same md5 and size. */
  async free(rows: ScopeFile[], emit: Emit = noop, { signal }: { signal?: AbortSignal } = {}) {
    let ok = 0;
    let failed = 0;
    for (const row of rows) {
      if (signal?.aborted) throw stopped();
      emit({ type: 'start', path: row.path, size: row.size, action: 'free' });
      try {
        const entry = this.state.lockEntry(row.path);
        const md5 = await this.state.ensureMd5(row.path);
        if (!entry?.drive_id || md5 !== entry.md5) throw new SyncError('Bản local khác bản trên Drive, bỏ qua.');
        const meta = await this.drive.getMeta(entry.drive_id);
        if (meta.trashed) throw new SyncError('File trên Drive đang ở thùng rác, bỏ qua.');
        if (meta.md5Checksum !== md5 || Number(meta.size) !== this.size(row.path)) throw new SyncError('MD5/kích thước trên Drive không khớp, bỏ qua.');
        fs.rmSync(this.abs(row.path));
        this.state.forgetMd5(row.path);
        emit({ type: 'done', path: row.path });
        ok++;
      } catch (err: any) {
        if (fatal(err)) throw err;
        emit({ type: 'error', path: row.path, message: err.message });
        failed++;
      }
    }
    return { ok, failed };
  }
}
