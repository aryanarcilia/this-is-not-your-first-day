import { Injectable, Logger, OnModuleDestroy, OnModuleInit } from '@nestjs/common';
import fs from 'node:fs';
import path from 'node:path';
import { Subject } from 'rxjs';
import { RepoService } from '../repo/repo.service';

export interface ChangeEvent {
  paths: string[];
  projects: string[];
  at: string;
}

const WATCHED = ['production', 'research', 'scripts-en', '.agents', 'knowledge', 'progress', 'templates', 'tools'];
const IGNORE = /(^|\/)(node_modules|\.git|__pycache__|dist)(\/|$)|\.tmp-|\.part$|~$/;

/**
 * Watches the repo (fs.watch recursive, native on macOS) and broadcasts
 * debounced change events so the UI refetches when the AI or a CLI edits files.
 */
@Injectable()
export class EventsService implements OnModuleInit, OnModuleDestroy {
  readonly changes = new Subject<ChangeEvent>();
  private watchers: fs.FSWatcher[] = [];
  private pending = new Set<string>();
  private timer: NodeJS.Timeout | null = null;
  private readonly log = new Logger('Events');

  constructor(private readonly repo: RepoService) {}

  onModuleInit() {
    for (const dir of WATCHED) {
      const abs = path.join(this.repo.root, dir);
      if (!fs.existsSync(abs)) continue;
      try {
        this.watchers.push(fs.watch(abs, { recursive: true }, (_e, file) => file && this.queue(`${dir}/${String(file).split(path.sep).join('/')}`)));
      } catch (err) {
        this.log.warn(`Không theo dõi được ${dir}: ${(err as Error).message}`);
      }
    }
    try {
      this.watchers.push(fs.watch(this.repo.root, (_e, file) => file === 'AGENTS.md' && this.queue('AGENTS.md')));
    } catch {
      // Root watch is a convenience only.
    }
  }

  onModuleDestroy() {
    this.watchers.forEach((w) => w.close());
    if (this.timer) clearTimeout(this.timer);
  }

  private queue(rel: string) {
    if (IGNORE.test(rel)) return;
    this.pending.add(rel);
    if (this.timer) clearTimeout(this.timer);
    this.timer = setTimeout(() => this.flush(), 300);
  }

  private flush() {
    const paths = [...this.pending].sort();
    this.pending.clear();
    this.timer = null;
    const projects = [...new Set(paths.map((p) => /\/(SCP-[A-Za-z0-9-]+)(\/|$)/.exec(p)?.[1]).filter((x): x is string => Boolean(x)))];
    this.changes.next({ paths: paths.slice(0, 200), projects, at: new Date().toISOString() });
  }
}
