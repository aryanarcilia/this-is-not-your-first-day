// Configuration for Drive sync (ported from review-studio/server/sync/config.js).
//
//   studio/.env (git-ignored)      GOOGLE_OAUTH_CLIENT_FILE, GOOGLE_OAUTH_APP_MODE, STUDIO_CONFIG_DIR
//   studio/media-sync.json (git)   Drive root folder id + which projects are synced; shared by machines
//   ~/.config/no-first-day-studio  token (shared), and per-repo-clone state: md5 cache, folder ids,
//                                  upload sessions, jobs. Never inside the repo.
import { Injectable } from '@nestjs/common';
import { execFileSync } from 'node:child_process';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { RepoService } from '../repo/repo.service';

export class SyncError extends Error {}
/** Stopped on purpose; progress is kept for resuming. */
export class SyncCancelled extends SyncError {}
/** Google rejected the saved login (7-day expiry in Testing mode, or revoked). */
export class AuthExpired extends SyncError {}

// drive.file: non-sensitive; the app only sees files this OAuth client created.
export const SCOPE = 'https://www.googleapis.com/auth/drive.file';
export const TESTING_LOGIN_TTL = 7 * 24 * 3600 * 1000;
/** Marks this repo's files on Drive, so a shared OAuth client never mixes projects. */
export const REPO_TAG = 'no-this-is-not-your-first-day';
export const ROOT_FOLDER_NAME = 'NO, THIS IS NOT YOUR FIRST DAY (media)';

export function readJsonFile<T = any>(file: string): T | null {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8')) as T;
  } catch {
    return null;
  }
}

/** Write a JSON file readable only by the current user (atomic). */
export function writePrivate(file: string, data: unknown) {
  fs.mkdirSync(path.dirname(file), { recursive: true, mode: 0o700 });
  const tmp = `${file}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, JSON.stringify(data, null, 2), { mode: 0o600 });
  fs.renameSync(tmp, file);
}

@Injectable()
export class SyncConfig {
  readonly studioDir: string;
  readonly envFile: string;
  readonly repoConfigFile: string;
  private fromFile = new Set<string>();

  constructor(private readonly repo: RepoService) {
    this.studioDir = path.join(repo.root, 'studio');
    this.envFile = path.join(this.studioDir, '.env');
    this.repoConfigFile = process.env.STUDIO_MEDIA_SYNC_CONFIG || path.join(this.studioDir, 'media-sync.json');
    this.loadEnv();
  }

  /** (Re)load studio/.env; real environment variables always win. */
  loadEnv() {
    let text: string;
    try {
      text = fs.readFileSync(this.envFile, 'utf8');
    } catch {
      return;
    }
    for (const line of text.split(/\r?\n/)) {
      const m = /^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$/.exec(line);
      if (!m || line.trim().startsWith('#')) continue;
      let value = m[2];
      if (/^(['"]).*\1$/.test(value)) value = value.slice(1, -1);
      else value = value.replace(/\s+#.*$/, '');
      if (process.env[m[1]] === undefined || this.fromFile.has(m[1])) {
        process.env[m[1]] = value;
        this.fromFile.add(m[1]);
      }
    }
  }

  private resolve(value: string | undefined): string | null {
    if (!value) return null;
    const v = value.startsWith('~') ? path.join(os.homedir(), value.slice(1)) : value;
    return path.resolve(this.studioDir, v);
  }

  get configDir(): string {
    return this.resolve(process.env.STUDIO_CONFIG_DIR) || path.join(os.homedir(), '.config', 'no-first-day-studio');
  }
  get tokenFile() {
    return path.join(this.configDir, 'google-token.json');
  }
  /** State tied to this clone of the repo (paths are repo-relative, so keep clones apart). */
  get stateDir() {
    const key = crypto.createHash('sha1').update(this.repo.root).digest('hex').slice(0, 10);
    return path.join(this.configDir, 'repos', key);
  }
  get hashCacheFile() {
    return path.join(this.stateDir, 'hash-cache.json');
  }
  get folderCacheFile() {
    return path.join(this.stateDir, 'drive-folders.json');
  }
  get sessionsFile() {
    return path.join(this.stateDir, 'upload-sessions.json');
  }
  get jobsFile() {
    return path.join(this.stateDir, 'sync-jobs.json');
  }

  appMode(): 'testing' | 'production' {
    this.loadEnv();
    return (process.env.GOOGLE_OAUTH_APP_MODE || 'testing').toLowerCase() === 'production' ? 'production' : 'testing';
  }

  clientFile(): string | null {
    this.loadEnv();
    return this.resolve(process.env.GOOGLE_OAUTH_CLIENT_FILE);
  }

  readClient(): { clientId: string; clientSecret: string } | null {
    const file = this.clientFile();
    if (!file) return null;
    const json = readJsonFile<any>(file);
    const c = json?.installed || json?.web;
    if (!c?.client_id || !c?.client_secret) return null;
    return { clientId: c.client_id, clientSecret: c.client_secret };
  }

  clientProblem(): string | null {
    const file = this.clientFile();
    if (!file) return `Chưa đặt GOOGLE_OAUTH_CLIENT_FILE trong ${this.envFile} (xem studio/env.example).`;
    if (!fs.existsSync(file)) return `Không tìm thấy file OAuth client: ${file}. Máy này cần một bản sao của file đó (để ngoài repo).`;
    if (!this.readClient()) return `File ${file} không phải OAuth client JSON hợp lệ (cần loại Desktop app).`;
    return null;
  }

  /** True when the client JSON sits inside the repo and git would commit it. */
  clientFileAtRisk(): boolean {
    const file = this.clientFile();
    if (!file) return false;
    const r = path.relative(this.repo.root, file);
    if (r.startsWith('..') || path.isAbsolute(r)) return false;
    try {
      execFileSync('git', ['check-ignore', '-q', r], { cwd: this.repo.root, stdio: 'ignore' });
      return false;
    } catch {
      return true;
    }
  }

  readRepoConfig(): { drive_root_id?: string; drive_root_name?: string; sync_scopes?: string[]; exclude?: string[]; note?: string } {
    return readJsonFile(this.repoConfigFile) || {};
  }

  /** Merge into studio/media-sync.json (committed so every machine uses the same Drive folder). */
  writeRepoConfig(patch: Record<string, unknown>) {
    const data: Record<string, unknown> = { ...this.readRepoConfig(), ...patch };
    for (const k of Object.keys(data)) if (data[k] === undefined) delete data[k];
    const tmp = `${this.repoConfigFile}.${process.pid}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(data, null, 2) + '\n', 'utf8');
    fs.renameSync(tmp, this.repoConfigFile);
  }
}
