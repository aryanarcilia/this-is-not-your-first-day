import { Body, Controller, Get, HttpException, HttpStatus, Post, Query } from '@nestjs/common';
import type { SyncKind, SyncState } from '@studio/shared';
import { AuthService } from './auth.service';
import { DriveService } from './drive.service';
import { SyncJobsService } from './sync-jobs.service';
import { SyncStateService } from './sync-state.service';
import { AuthExpired, SyncConfig, SyncError } from './sync.config';

/** Map sync errors to readable HTTP errors (Vietnamese message kept as is). */
function fail(err: unknown): never {
  if (err instanceof HttpException) throw err;
  if (err instanceof AuthExpired) throw new HttpException({ statusCode: 401, message: err.message, auth_expired: true }, HttpStatus.UNAUTHORIZED);
  if (err instanceof SyncError) throw new HttpException({ statusCode: 400, message: err.message }, HttpStatus.BAD_REQUEST);
  throw err;
}

async function wrap<T>(fn: () => T | Promise<T>): Promise<T> {
  try {
    return await fn();
  } catch (err) {
    fail(err);
  }
}

@Controller('api/sync')
export class SyncController {
  private account: { at: number; value: SyncState['account']; error: string | null } | null = null;

  constructor(
    private readonly cfg: SyncConfig,
    private readonly auth: AuthService,
    private readonly drive: DriveService,
    private readonly state: SyncStateService,
    private readonly jobs: SyncJobsService,
  ) {}

  @Get('state')
  async getState(): Promise<SyncState> {
    const auth = this.auth.status();
    if (!auth.loggedIn) this.account = null;
    else if (!this.account || Date.now() - this.account.at > 60_000) {
      try {
        const a = await this.drive.about();
        this.account = {
          at: Date.now(),
          error: null,
          value: {
            name: a.user?.displayName ?? null,
            email: a.user?.emailAddress ?? null,
            usage: a.storageQuota?.usage ? Number(a.storageQuota.usage) : null,
            limit: a.storageQuota?.limit ? Number(a.storageQuota.limit) : null,
          },
        };
      } catch (err: any) {
        this.account = { at: Date.now(), value: null, error: err.message };
      }
    }
    const repoCfg = this.cfg.readRepoConfig();
    return {
      auth: this.auth.status(),
      account: this.account?.value ?? null,
      accountError: this.account?.error ?? null,
      drive_root: { id: repoCfg.drive_root_id ?? null, name: repoCfg.drive_root_name ?? null },
      repo_config_file: 'studio/media-sync.json',
      scopes: this.state.listScopes(),
      selected: this.state.selectedScopes(),
      exclude: this.state.excludePatterns(),
      hashing: { ...this.state.hashing },
      busy: this.jobs.busy(),
    };
  }

  @Post('login')
  login() {
    return wrap(async () => {
      const { url, done } = await this.auth.startLogin();
      done.then(() => (this.account = null)).catch(() => undefined);
      return { url };
    });
  }

  @Post('login/cancel')
  cancelLogin() {
    return { cancelled: this.auth.cancelLogin() };
  }

  @Post('logout')
  logout() {
    return wrap(async () => {
      if (this.jobs.busy()) throw new SyncError('Đang có job chạy. Dừng job trước khi đăng xuất.');
      await this.auth.logout();
      this.account = null;
      return { ok: true };
    });
  }

  /** Summary of every scope (no file lists). Kicks off background md5 hashing. */
  @Get('status')
  status() {
    void this.state.hashAll();
    return this.state.listScopes().map((s) => this.state.scopeStatus(s, false));
  }

  @Get('scope')
  scope(@Query('scope') scope: string) {
    return wrap(() => {
      const s = this.state.resolveScope(scope);
      if (!s) throw new SyncError(`Không có phạm vi ${scope}`);
      return this.state.scopeStatus(s);
    });
  }

  @Post('selection')
  selection(@Body() body: { scopes: string[] }) {
    return wrap(() => ({ selected: this.state.setSelectedScopes(Array.isArray(body?.scopes) ? body.scopes : []) }));
  }

  /** Replace the exclude patterns (one per line or an array). Refused while a job runs. */
  @Post('exclude')
  exclude(@Body() body: { patterns: string[] | string }) {
    return wrap(() => {
      if (this.jobs.busy()) throw new SyncError('Đang có job chạy. Đợi xong hoặc dừng job rồi mới đổi danh sách loại trừ.');
      return { exclude: this.state.setExcludePatterns(body?.patterns) };
    });
  }

  /** Move suspected finished exports of one project into exports/ (*.production.*). */
  @Post('exports/sweep')
  sweepExports(@Body() body: { scope: string }) {
    return wrap(async () => {
      if (this.jobs.busy()) throw new SyncError('Đang có job chạy. Đợi xong rồi mới chuyển file.');
      const s = this.state.resolveScope(body?.scope);
      if (!s) throw new SyncError(`Không có phạm vi ${body?.scope}`);
      return this.state.sweepExports(s);
    });
  }

  @Get('jobs')
  listJobs() {
    return { jobs: this.jobs.list(), hashing: { ...this.state.hashing } };
  }

  @Post('jobs')
  start(@Body() body: { kind: SyncKind; scopes?: string[]; paths?: string[] }) {
    return wrap(() => {
      if (!this.auth.status().loggedIn) throw new SyncError('Chưa đăng nhập Google Drive.');
      const scopes = (body?.scopes ?? []).map((s) => {
        const r = this.state.resolveScope(s);
        if (!r) throw new SyncError(`Không có phạm vi ${s}`);
        return r;
      });
      return this.jobs.enqueue({ kind: body?.kind, scopes, paths: body?.paths ?? [] });
    });
  }

  @Post('jobs/cancel')
  cancel(@Query('id') id: string) {
    return wrap(() => this.jobs.cancel(id));
  }

  @Post('jobs/resume')
  resume(@Query('id') id: string) {
    return wrap(() => this.jobs.resume(id));
  }
}
