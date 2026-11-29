// Sync scopes, media.lock.json files and local/remote state.
//
// A scope is one project folder, production/SCP-XXXX (plus production/_shared
// once it exists). Each scope owns production/<scope>/media.lock.json — git-tracked,
// OUTSIDE data/ (data/ is written by Python only) — mapping repo-relative path →
// {size, md5, drive_id, uploaded_at}. Another machine pulls exactly what the lock lists.
import { Injectable } from '@nestjs/common';
import type { FileState, ScopeFile, ScopeStatus } from '@studio/shared';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { AssetsService } from '../assets/assets.service';
import { ext, isMedia } from '../assets/media';
import { RepoService } from '../repo/repo.service';
import { md5OfFile } from './drive.service';
import { SyncConfig, readJsonFile, writePrivate } from './sync.config';

export const LOCK_NAME = 'media.lock.json';
/** Synced besides images/video/audio: archives and layered sources. */
const EXTRA_EXT = new Set(['.zip', '.psd', '.aep', '.prproj', '.pdf']);
const SKIP = /(^|\/)(data|node_modules|\.git)(\/|$)|(^|\/)\.|\.part$|\.tmp$/;

export interface LockEntry {
  size: number;
  md5: string;
  drive_id: string;
  uploaded_at: string;
}
export interface LockDoc {
  schema_version: 1;
  note?: string;
  files: Record<string, LockEntry>;
}

@Injectable()
export class SyncStateService {
  private tracked = { at: 0, set: new Set<string>() };
  private lockCache = new Map<string, { mtime: number; lock: LockDoc }>();
  private hashes: Record<string, { size: number; mtimeMs: number; md5: string }> | null = null;
  private saveTimer: NodeJS.Timeout | null = null;
  readonly hashing = { running: false, done: 0, total: 0, current: null as string | null };

  constructor(
    private readonly repo: RepoService,
    private readonly cfg: SyncConfig,
    private readonly assets: AssetsService,
  ) {}

  // ------------------------------------------------------------ scopes

  listScopes(): string[] {
    const scopes = this.repo
      .list('production')
      .filter((d) => d.isDirectory() && (/^SCP-[A-Za-z0-9-]+$/.test(d.name) || d.name === '_shared'))
      .map((d) => `production/${d.name}`);
    return scopes.sort();
  }

  /** Projects chosen for syncing (studio/media-sync.json → sync_scopes). null = never chosen = all. */
  selectedScopes(): string[] | null {
    const list = this.cfg.readRepoConfig().sync_scopes;
    if (!Array.isArray(list)) return null;
    const known = new Set(this.listScopes());
    return list.filter((s) => known.has(s));
  }

  setSelectedScopes(scopes: string[]): string[] {
    const known = new Set(this.listScopes());
    const clean = [...new Set(scopes)].filter((s) => known.has(s)).sort();
    this.cfg.writeRepoConfig({ sync_scopes: clean });
    return clean;
  }

  scopeOf(rel: string): string | null {
    const m = /^production\/([^/]+)\/./.exec(rel);
    if (!m) return null;
    const scope = `production/${m[1]}`;
    return this.listScopes().includes(scope) ? scope : null;
  }

  resolveScope(name: string): string | null {
    const clean = String(name || '').replace(/\/+$/, '');
    const scopes = this.listScopes();
    return scopes.find((s) => s === clean) || scopes.find((s) => s === `production/${clean}`) || null;
  }

  // ------------------------------------------------------------ git-tracked

  private gitTracked(): Set<string> {
    if (Date.now() - this.tracked.at < 20_000) return this.tracked.set;
    try {
      const out = execFileSync('git', ['ls-files', '-z', 'production'], { cwd: this.repo.root, maxBuffer: 64 * 1024 * 1024 });
      this.tracked = { at: Date.now(), set: new Set(out.toString('utf8').split('\0').filter(Boolean)) };
    } catch {
      this.tracked = { at: Date.now(), set: new Set() };
    }
    return this.tracked.set;
  }

  /** Media files git does not carry: these are what Drive must hold. */
  localCandidates(scope: string): string[] {
    const files = this.gitTracked();
    return this.repo
      .walkFiles(scope, (p) => SKIP.test(p.slice(scope.length)))
      .filter((p) => isMedia(p) || EXTRA_EXT.has(ext(p)))
      .filter((p) => !files.has(p));
  }

  // ------------------------------------------------------------ lock files

  lockFile(scope: string) {
    return path.join(this.repo.root, scope, LOCK_NAME);
  }

  readLock(scope: string): LockDoc {
    const file = this.lockFile(scope);
    let mtime = 0;
    try {
      mtime = fs.statSync(file).mtimeMs;
    } catch {
      // No lock yet.
    }
    const hit = this.lockCache.get(scope);
    if (hit && hit.mtime === mtime) return hit.lock;
    const data = readJsonFile<LockDoc>(file);
    const lock: LockDoc = { schema_version: 1, files: data?.files && typeof data.files === 'object' ? data.files : {} };
    this.lockCache.set(scope, { mtime, lock });
    return lock;
  }

  /** Re-read, apply `mutate(files)`, write sorted for clean git diffs. */
  updateLock(scope: string, mutate: (files: Record<string, LockEntry>) => void) {
    this.lockCache.delete(scope);
    const lock = this.readLock(scope);
    const files = { ...lock.files };
    mutate(files);
    const sorted = Object.fromEntries(Object.keys(files).sort().map((k) => [k, files[k]]));
    const out: LockDoc = {
      schema_version: 1,
      note: 'Bản đồ media ↔ Google Drive. Ghi bởi SCP Studio (trang Đồng bộ). Không sửa tay. Commit file này để máy khác pull được.',
      files: sorted,
    };
    const file = this.lockFile(scope);
    fs.writeFileSync(`${file}.tmp`, JSON.stringify(out, null, 2) + '\n', 'utf8');
    fs.renameSync(`${file}.tmp`, file);
    this.lockCache.delete(scope);
  }

  lockEntry(rel: string): LockEntry | null {
    const scope = this.scopeOf(rel);
    return scope ? this.readLock(scope).files[rel] || null : null;
  }

  // ------------------------------------------------------------ md5 cache

  private loadHashes() {
    return (this.hashes ??= readJsonFile(this.cfg.hashCacheFile) || {});
  }

  flushHashes() {
    if (this.saveTimer) clearTimeout(this.saveTimer);
    if (this.hashes) writePrivate(this.cfg.hashCacheFile, this.hashes);
  }

  private saveHashesSoon() {
    if (this.saveTimer) clearTimeout(this.saveTimer);
    this.saveTimer = setTimeout(() => this.flushHashes(), 500);
  }

  private stat(rel: string) {
    try {
      const st = fs.statSync(path.join(this.repo.root, rel));
      return st.isFile() ? st : null;
    } catch {
      return null;
    }
  }

  /** md5 if the cached value still matches the file's size and mtime. */
  cachedMd5(rel: string, st = this.stat(rel)): string | null {
    const h = this.loadHashes()[rel];
    return st && h && h.size === st.size && h.mtimeMs === st.mtimeMs ? h.md5 : null;
  }

  rememberMd5(rel: string, md5: string) {
    const st = this.stat(rel);
    if (!st) return;
    this.loadHashes()[rel] = { size: st.size, mtimeMs: st.mtimeMs, md5 };
    this.saveHashesSoon();
  }

  forgetMd5(rel: string) {
    delete this.loadHashes()[rel];
    this.saveHashesSoon();
  }

  async ensureMd5(rel: string): Promise<string | null> {
    const st = this.stat(rel);
    if (!st) return null;
    const known = this.cachedMd5(rel, st);
    if (known) return known;
    const md5 = await md5OfFile(path.join(this.repo.root, rel));
    this.rememberMd5(rel, md5);
    return md5;
  }

  // ------------------------------------------------------------ status

  /**
   * synced    local file matches the lock and is on Drive
   * local     not uploaded yet
   * modified  local content differs from the uploaded version
   * remote    only on Drive (pull it, or stream it)
   * unchecked in lock and same size, md5 not computed yet
   * lost      referenced by the project data, but neither on this machine nor on Drive
   */
  fileState(rel: string, entry = this.lockEntry(rel), st = this.stat(rel)): FileState {
    if (!st) return entry?.drive_id ? 'remote' : 'lost';
    if (!entry?.drive_id) return 'local';
    if (entry.size !== st.size) return 'modified';
    const md5 = this.cachedMd5(rel, st);
    if (!md5) return 'unchecked';
    return md5 === entry.md5 ? 'synced' : 'modified';
  }

  /** Media paths the project's data references (assets, attempts, takes, auditions, timeline). */
  referenced(scope: string): string[] {
    const id = scope.split('/')[1];
    if (!/^SCP-/.test(id)) return [];
    try {
      const lib = this.assets.library(id);
      const refs = [
        ...lib.registered.map((a) => a.file),
        ...lib.images.flatMap((r) => r.attempts.map((t) => t.file)),
        ...lib.voice.flatMap((p) => p.lines.flatMap((l) => l.takes.map((t) => t.file))),
        ...lib.auditions.flatMap((a) => a.results.map((r) => r.file)),
        ...lib.outputs.map((o) => o.file),
      ];
      return [...new Set(refs.filter((f) => f && isMedia(f.path) && f.path.startsWith(`${scope}/`)).map((f) => f!.path))];
    } catch {
      return [];
    }
  }

  scopeStatus(scope: string, withFiles = true): ScopeStatus {
    const lock = this.readLock(scope);
    const tracked = this.gitTracked();
    const paths = new Set([...this.localCandidates(scope), ...Object.keys(lock.files), ...this.referenced(scope).filter((p) => !tracked.has(p))]);
    const files: ScopeFile[] = [...paths].sort().map((p) => {
      const st = this.stat(p);
      const entry = lock.files[p];
      return {
        path: p,
        state: this.fileState(p, entry, st),
        size: st?.size ?? entry?.size ?? 0,
        local: Boolean(st),
        drive_id: entry?.drive_id ?? null,
        uploaded_at: entry?.uploaded_at ?? null,
      };
    });
    const summary: ScopeStatus['summary'] = {};
    for (const f of files) {
      const s = (summary[f.state] ??= { count: 0, bytes: 0 });
      s.count++;
      s.bytes += f.size;
    }
    return { scope, label: scope.replace(/^production\//, ''), summary, files: withFiles ? files : [], lock_file: `${scope}/${LOCK_NAME}` };
  }

  /** Hash every unhashed candidate so statuses become exact. Safe to call repeatedly. */
  async hashAll(scopes = this.listScopes()) {
    if (this.hashing.running) return;
    const todo = scopes.flatMap((s) => this.localCandidates(s)).filter((p) => !this.cachedMd5(p));
    Object.assign(this.hashing, { running: true, done: 0, total: todo.length, current: null });
    try {
      for (const p of todo) {
        this.hashing.current = p;
        try {
          await this.ensureMd5(p);
        } catch {
          // Vanished or unreadable; the next scan shows it.
        }
        this.hashing.done++;
      }
    } finally {
      Object.assign(this.hashing, { running: false, current: null });
      this.flushHashes();
    }
  }
}
