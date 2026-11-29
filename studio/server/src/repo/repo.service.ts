import { BadRequestException, Injectable, NotFoundException } from '@nestjs/common';
import fs from 'node:fs';
import path from 'node:path';

/** Locate the repo root: STUDIO_REPO_ROOT, else walk up from cwd until AGENTS.md + tools/studio/studio.py. */
export function findRepoRoot(start = process.cwd()): string {
  if (process.env.STUDIO_REPO_ROOT) return path.resolve(process.env.STUDIO_REPO_ROOT);
  let dir = path.resolve(start);
  for (;;) {
    if (fs.existsSync(path.join(dir, 'AGENTS.md')) && fs.existsSync(path.join(dir, 'tools/studio/studio.py'))) return dir;
    const up = path.dirname(dir);
    if (up === dir) throw new Error('Không tìm thấy gốc repo (cần AGENTS.md và tools/studio/studio.py). Đặt STUDIO_REPO_ROOT.');
    dir = up;
  }
}

export const PROJECT_RE = /^SCP-[A-Za-z0-9-]+$/;

/**
 * Read-only access to repo files. Every path is repo-relative POSIX and is
 * checked so a request can never leave the repo. Parsed JSON is cached by
 * mtime+size, so reads stay cheap and are never stale.
 */
@Injectable()
export class RepoService {
  readonly root = findRepoRoot();
  private cache = new Map<string, { mtimeMs: number; size: number; data: unknown }>();

  abs(rel: string): string {
    if (typeof rel !== 'string' || !rel || rel.includes('\0')) throw new BadRequestException('Đường dẫn không hợp lệ');
    const abs = path.resolve(this.root, rel);
    const back = path.relative(this.root, abs);
    if (back.startsWith('..') || path.isAbsolute(back)) throw new BadRequestException('Đường dẫn nằm ngoài repo');
    const parts = back.split(path.sep);
    if (parts.includes('.git') || parts.includes('node_modules')) throw new BadRequestException('Không đọc thư mục này');
    return abs;
  }

  rel(abs: string): string {
    return path.relative(this.root, abs).split(path.sep).join('/');
  }

  exists(rel: string): boolean {
    return fs.existsSync(this.abs(rel));
  }

  isDir(rel: string): boolean {
    try {
      return fs.statSync(this.abs(rel)).isDirectory();
    } catch {
      return false;
    }
  }

  stat(rel: string): fs.Stats | null {
    try {
      return fs.statSync(this.abs(rel));
    } catch {
      return null;
    }
  }

  /** Parsed JSON or null when the file does not exist. */
  readJson<T = unknown>(rel: string): T | null {
    const st = this.stat(rel);
    if (!st?.isFile()) return null;
    const hit = this.cache.get(rel);
    if (hit && hit.mtimeMs === st.mtimeMs && hit.size === st.size) return hit.data as T;
    const data = JSON.parse(fs.readFileSync(this.abs(rel), 'utf8'));
    this.cache.set(rel, { mtimeMs: st.mtimeMs, size: st.size, data });
    return data as T;
  }

  readText(rel: string): { content: string; stat: fs.Stats } {
    const st = this.stat(rel);
    if (!st?.isFile()) throw new NotFoundException(`Không có file ${rel}`);
    return { content: fs.readFileSync(this.abs(rel), 'utf8'), stat: st };
  }

  /** Names directly inside a repo-relative directory (empty when missing). */
  list(rel: string): fs.Dirent[] {
    try {
      return fs.readdirSync(this.abs(rel), { withFileTypes: true }).filter((d) => !d.name.startsWith('.'));
    } catch {
      return [];
    }
  }

  /** Repo-relative paths of every file under `rel` (skips dotfiles, .part downloads, data/). */
  walkFiles(rel: string, skip: (relPath: string) => boolean = () => false, depth = 8): string[] {
    if (depth < 0) return [];
    return this.list(rel).flatMap((d) => {
      const child = `${rel}/${d.name}`;
      if (skip(child)) return [];
      if (d.isDirectory()) return this.walkFiles(child, skip, depth - 1);
      return d.isFile() && !d.name.endsWith('.part') ? [child] : [];
    });
  }

  /** Project IDs: folders named SCP-* in research/, production/ or scripts-en/. */
  projectIds(): string[] {
    const ids = new Set<string>();
    for (const base of ['production', 'research', 'scripts-en']) {
      for (const d of this.list(base)) if (d.isDirectory() && PROJECT_RE.test(d.name)) ids.add(d.name);
    }
    return [...ids].sort();
  }
}
