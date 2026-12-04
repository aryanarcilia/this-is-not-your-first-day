// Sync scopes, media.lock.json files and local/remote state.
//
// A scope is one project folder, production/SCP-XXXX (plus production/_shared
// once it exists). Each scope owns production/<scope>/media.lock.json — git-tracked,
// OUTSIDE data/ (data/ is written by Python only) — mapping repo-relative path →
// {size, md5, drive_id, uploaded_at}. Another machine pulls exactly what the lock lists.
import { Injectable } from '@nestjs/common';
import type { FileState, ScopeFile, ScopeStatus } from '@studio/shared';
import { execFile, execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { AssetsService } from '../assets/assets.service';
import { ext, isMedia } from '../assets/media';
import { RepoService } from '../repo/repo.service';
import { md5OfFile } from './drive.service';
import { cleanPatterns, compileExclude, excludedBy, type ExcludeRule } from './exclude';
import { SyncConfig, readJsonFile, writePrivate } from './sync.config';

export const LOCK_NAME = 'media.lock.json';
const VIDEO_EXT = new Set(['.mp4', '.mov', '.m4v', '.webm']);
const EXPORTS_TOOL = 'tools/exports/exports_tool.py';

export interface ExportSuspect {
  path: string;
  label: string | null;
  duration_s: number | null;
}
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
  private excludeCache = { key: '', rules: [] as ExcludeRule[] };
  private exportCache = new Map<string, { key: string; map: Map<string, ExportSuspect> }>();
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

  // ------------------------------------------------------------ exclude

  /** Patterns from studio/media-sync.json → "exclude" (committed: same on every machine). */
  excludePatterns(): string[] {
    return cleanPatterns(this.cfg.readRepoConfig().exclude);
  }

  setExcludePatterns(patterns: unknown): string[] {
    const clean = cleanPatterns(patterns);
    this.cfg.writeRepoConfig({ exclude: clean });
    return clean;
  }

  private rules(): ExcludeRule[] {
    const list = this.excludePatterns();
    const key = list.join('\n');
    if (key !== this.excludeCache.key) this.excludeCache = { key, rules: compileExclude(list) };
    return this.excludeCache.rules;
  }

  /** Pattern that keeps `rel` off Drive (never uploaded, never pulled), or null. */
  excludedBy(rel: string): string | null {
    return excludedBy(this.rules(), rel);
  }

  // ------------------------------------------------------------ finished exports

  private python() {
    return process.env.STUDIO_PYTHON || 'python3';
  }

  /**
   * Unregistered videos that look like a finished export (whole video or a complete
   * segment): tools/exports/exports_tool.py scan decides (one rule set for CLI and UI).
   * They are blocked from upload until moved into exports/ or released by the user.
   * If the tool cannot run, every unregistered, unexcluded video is treated as one
   * (fail closed: a finished video must not reach Drive by accident).
   */
  exportSuspects(scope: string): Map<string, ExportSuspect> {
    const id = scope.split('/')[1];
    const videos = this.localCandidates(scope).filter((p) => VIDEO_EXT.has(ext(p)) && !this.excludedBy(p) && !p.startsWith(`${scope}/exports/`));
    if (!videos.length || !/^SCP-/.test(id)) return new Map();
    const sig = (rel: string) => {
      const st = this.stat(rel);
      return st ? `${st.size}:${st.mtimeMs}` : '-';
    };
    const key = [...videos.map((p) => `${p}=${sig(p)}`), sig('studio/media-sync.json'), sig(`${scope}/data/assets.json`), sig(`${scope}/exports/spans.json`)].join('|');
    const hit = this.exportCache.get(scope);
    if (hit && hit.key === key) return hit.map;
    let list: ExportSuspect[];
    try {
      const out = execFileSync(this.python(), [path.join(this.repo.root, EXPORTS_TOOL), 'scan', '--episode', id, '--json'], {
        cwd: this.repo.root,
        timeout: 120_000,
        env: { ...process.env, STUDIO_REPO_ROOT: this.repo.root, PYTHONIOENCODING: 'utf-8' },
        stdio: ['ignore', 'pipe', 'pipe'],
      });
      list = JSON.parse(out.toString('utf8').trim().split('\n').pop() || '{}').suspects ?? [];
    } catch {
      const registered = new Set(this.registeredPaths(id));
      list = videos.filter((p) => !registered.has(p)).map((p) => ({ path: p, label: null, duration_s: null }));
    }
    const map = new Map(list.map((s) => [s.path, s]));
    // the scan may record a release in media-sync.json: key on the state after it
    this.exportCache.set(scope, { key: [...videos.map((p) => `${p}=${sig(p)}`), sig('studio/media-sync.json'), sig(`${scope}/data/assets.json`), sig(`${scope}/exports/spans.json`)].join('|'), map });
    return map;
  }

  private registeredPaths(id: string): string[] {
    try {
      return this.assets.library(id).registered.map((a) => a.file?.path).filter(Boolean) as string[];
    } catch {
      return [];
    }
  }

  /** Move suspected exports into <scope>/exports/ as *.production.* (exports_tool sweep --apply). */
  sweepExports(scope: string): Promise<{ moves: { path: string; to: string; label: string | null }[]; released: { path: string }[] }> {
    const id = scope.split('/')[1];
    return new Promise((resolve, reject) => {
      execFile(
        this.python(),
        [path.join(this.repo.root, EXPORTS_TOOL), 'sweep', '--episode', id, '--apply', '--json'],
        { cwd: this.repo.root, timeout: 600_000, env: { ...process.env, STUDIO_REPO_ROOT: this.repo.root, PYTHONIOENCODING: 'utf-8' } },
        (err, stdout, stderr) => {
          this.exportCache.delete(scope);
          this.tracked.at = 0;
          if (err) return reject(new Error(`exports_tool sweep lỗi: ${(stderr || err.message).slice(0, 500)}`));
          try {
            resolve(JSON.parse(stdout.trim().split('\n').pop() || '{}'));
          } catch {
            reject(new Error('exports_tool không trả JSON'));
          }
        },
      );
    });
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
   * excluded  matches an exclude pattern: never uploaded or pulled (a copy already on
   *           Drive stays there until removed by hand)
   * export    unregistered video that looks like a finished export: upload blocked
   *           until it is moved into exports/ (sweep) or released by the user
   */
  fileState(rel: string, entry = this.lockEntry(rel), st = this.stat(rel)): FileState {
    if (this.excludedBy(rel)) return 'excluded';
    const scope = this.scopeOf(rel);
    if (st && scope && this.exportSuspects(scope).has(rel)) return 'export';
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
    const suspects = this.exportSuspects(scope);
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
        excluded_by: this.excludedBy(p),
        export_label: suspects.get(p)?.label ?? null,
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
    const todo = scopes.flatMap((s) => this.localCandidates(s)).filter((p) => !this.excludedBy(p) && !this.cachedMd5(p));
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
