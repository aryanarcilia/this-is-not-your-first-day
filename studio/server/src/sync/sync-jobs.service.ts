// Job queue for push/pull/free (ported from review-studio/server/sync/jobs.js).
// Jobs persist per repo clone; one running when the server stopped shows as
// "interrupted" and can be resumed: finished files are skipped, a half-uploaded
// file continues from its upload session, a half-downloaded one from its .part file.
import { Injectable, Logger, OnModuleDestroy } from '@nestjs/common';
import type { ScopeFile, SyncJob, SyncKind } from '@studio/shared';
import crypto from 'node:crypto';
import { STATES_FOR, SyncOpsService } from './sync-ops.service';
import { SyncStateService } from './sync-state.service';
import { AuthExpired, SyncCancelled, SyncConfig, SyncError, readJsonFile, writePrivate } from './sync.config';

type Job = SyncJob & { rows?: ScopeFile[]; stopping?: boolean };

const VERB: Record<SyncKind, string> = { push: 'Upload', pull: 'Tải về', free: 'Giải phóng' };
const KEEP = 30;
const mb = (n: number) => `${(n / 1024 ** 2).toFixed(1)} MB`;
const label = (j: { scopes?: string[]; paths?: string[] }) => [...(j.scopes || []), ...(j.paths || [])].map((x) => x.replace(/^production\//, '')).join(', ');

@Injectable()
export class SyncJobsService implements OnModuleDestroy {
  private readonly log = new Logger('Sync');
  private jobs: Job[];
  private controllers = new Map<string, AbortController>();
  private running = false;
  private saveTimer: NodeJS.Timeout | null = null;

  constructor(
    private readonly cfg: SyncConfig,
    private readonly ops: SyncOpsService,
    private readonly state: SyncStateService,
  ) {
    this.jobs = (readJsonFile<{ jobs: Job[] }>(cfg.jobsFile)?.jobs || []).map((j) =>
      j.status === 'running' || j.status === 'queued' ? { ...j, status: 'interrupted', current: null, phase: null, note: 'Server dừng khi job đang chạy.' } : j,
    );
    if (this.jobs.some((j) => j.status === 'interrupted')) this.save(true);
  }

  private publicJob(job: Job): SyncJob {
    const { rows: _rows, stopping: _s, ...rest } = job;
    return rest;
  }

  private save(now = false) {
    const write = () => writePrivate(this.cfg.jobsFile, { jobs: this.jobs.slice(-KEEP).map((j) => this.publicJob(j)) });
    if (this.saveTimer) clearTimeout(this.saveTimer);
    if (now) write();
    else this.saveTimer = setTimeout(write, 2000);
  }

  list(): SyncJob[] {
    return this.jobs.slice(-20).reverse().map((j) => this.publicJob(j));
  }

  busy() {
    return this.running;
  }

  enqueue({ kind, scopes = [], paths = [], resumeOf = null }: { kind: SyncKind; scopes?: string[]; paths?: string[]; resumeOf?: string | null }): SyncJob {
    if (!STATES_FOR[kind]) throw new SyncError('Loại thao tác không hợp lệ.');
    if (kind === 'free' && !scopes.length && !paths.length) throw new SyncError('Giải phóng cần chọn rõ project hoặc file.');
    const same = this.jobs.find((j) => (j.status === 'queued' || j.status === 'running') && j.kind === kind && label(j) === label({ scopes, paths }));
    if (same) throw new SyncError('Thao tác này đang chạy hoặc đang chờ.');
    const rows = this.ops.selectFiles({ scopes, paths }, STATES_FOR[kind]);
    if (!rows.length) throw new SyncError('Không có file nào cần xử lý.');
    const job: Job = {
      id: crypto.randomBytes(4).toString('hex'),
      kind,
      scopes,
      paths,
      resumeOf,
      status: 'queued',
      phase: null,
      total: rows.length,
      index: 0,
      bytesTotal: rows.reduce((n, r) => n + r.size, 0),
      bytesDone: 0,
      current: null,
      currentDone: 0,
      currentTotal: 0,
      speed: 0,
      eta: null,
      ok: 0,
      failed: 0,
      errors: [],
      created: Date.now(),
      rows,
    };
    this.jobs.push(job);
    this.save(true);
    this.log.log(`Xếp hàng ${VERB[kind]} ${label(job)}: ${rows.length} file, ${mb(job.bytesTotal)}${resumeOf ? ` (tiếp tục job ${resumeOf})` : ''}`);
    void this.pump();
    return this.publicJob(job);
  }

  cancel(id: string): SyncJob {
    const job = this.jobs.find((j) => j.id === id);
    if (!job) throw new SyncError('Không tìm thấy job.');
    if (job.status === 'queued') {
      Object.assign(job, { status: 'cancelled', finished: Date.now(), note: 'Đã huỷ trước khi chạy.' });
      this.save(true);
    } else if (job.status === 'running') {
      job.stopping = true;
      this.controllers.get(id)?.abort();
    } else {
      throw new SyncError('Job không còn chạy.');
    }
    return this.publicJob(job);
  }

  resume(id: string): SyncJob {
    const job = this.jobs.find((j) => j.id === id);
    if (!job) throw new SyncError('Không tìm thấy job.');
    if (!['interrupted', 'cancelled', 'failed', 'partial'].includes(job.status)) throw new SyncError('Job này không cần chạy tiếp.');
    const next = this.enqueue({ kind: job.kind, scopes: job.scopes, paths: job.paths, resumeOf: job.id });
    Object.assign(job, { status: 'resumed', resumedBy: next.id, note: null });
    this.save(true);
    return next;
  }

  /** Server shutdown: abort and mark unfinished jobs interrupted so they can be resumed. */
  onModuleDestroy() {
    for (const c of this.controllers.values()) c.abort();
    for (const j of this.jobs) {
      if (j.status === 'running' || j.status === 'queued') Object.assign(j, { status: 'interrupted', current: null, phase: null, note: 'Server dừng khi job đang chạy.' });
    }
    this.save(true);
    this.state.flushHashes();
  }

  /** Wait for the queue to drain (tests). */
  async idle() {
    while (this.running || this.jobs.some((j) => j.status === 'queued')) await new Promise((r) => setTimeout(r, 10));
  }

  private async pump() {
    if (this.running) return;
    const job = this.jobs.find((j) => j.status === 'queued');
    if (!job) return;
    this.running = true;
    const ctrl = new AbortController();
    this.controllers.set(job.id, ctrl);
    Object.assign(job, { status: 'running', started: Date.now() });
    this.save(true);
    this.log.log(`▶ ${VERB[job.kind]} ${label(job)}: ${job.total} file, ${mb(job.bytesTotal)}`);

    let finishedBytes = 0;
    let sample = { t: Date.now(), b: 0 };
    const sizeOf = (p: string) => job.rows?.find((r) => r.path === p)?.size ?? 0;
    const updateSpeed = () => {
      const now = Date.now();
      const dt = (now - sample.t) / 1000;
      if (dt < 2) return;
      const inst = Math.max(0, (job.bytesDone - sample.b) / dt);
      job.speed = job.speed ? job.speed * 0.7 + inst * 0.3 : inst;
      sample = { t: now, b: job.bytesDone };
      job.eta = job.speed > 0 ? (job.bytesTotal - job.bytesDone) / job.speed : null;
    };
    const run = { push: this.ops.push, pull: this.ops.pull, free: this.ops.free }[job.kind].bind(this.ops);

    try {
      const res = await run(
        job.rows ?? [],
        (e) => {
          if (e.type === 'start') {
            job.index++;
            Object.assign(job, { current: e.path, currentDone: 0, currentTotal: e.size, phase: job.kind });
            this.save(true);
          } else if (e.type === 'phase') {
            job.phase = e.phase;
          } else if (e.type === 'resume') {
            job.currentDone = e.done;
            job.bytesDone = finishedBytes + e.done;
            sample = { t: Date.now(), b: job.bytesDone };
          } else if (e.type === 'progress') {
            job.phase = job.kind;
            job.currentDone = e.done;
            job.bytesDone = finishedBytes + e.done;
            updateSpeed();
            this.save();
          } else {
            finishedBytes += sizeOf(e.path);
            job.bytesDone = finishedBytes;
            if (e.type === 'error') {
              job.errors.push({ path: e.path, message: e.message });
              this.log.warn(`✗ ${e.path}: ${e.message}`);
            }
            this.save(true);
          }
        },
        { signal: ctrl.signal },
      );
      Object.assign(job, { ok: res.ok, failed: res.failed, status: res.failed ? 'partial' : 'done' });
    } catch (err: any) {
      if (err instanceof SyncCancelled) {
        job.status = job.stopping ? 'cancelled' : 'interrupted';
        job.note = 'Đã dừng. Bấm Tiếp tục để chạy nốt; phần đã upload/tải được giữ lại.';
      } else {
        job.status = 'failed';
        job.authExpired = err instanceof AuthExpired;
        job.errors.push({ path: null, message: err.message });
      }
      this.log.warn(`■ ${VERB[job.kind]} ${label(job)}: ${err.message}`);
    } finally {
      Object.assign(job, { current: null, phase: null, finished: Date.now(), eta: null, stopping: false });
      if (job.status === 'done' || job.status === 'partial') {
        this.log.log(`■ ${VERB[job.kind]} ${label(job)}: ${job.ok} ok, ${job.failed} lỗi`);
        if (job.kind === 'push' && job.ok) this.log.log('Nhớ commit production/*/media.lock.json (và studio/media-sync.json) vào git.');
      }
      delete job.rows;
      this.controllers.delete(job.id);
      this.state.flushHashes();
      this.save(true);
      this.running = false;
      void this.pump();
    }
  }
}
