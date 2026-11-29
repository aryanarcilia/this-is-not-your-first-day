// Google OAuth for an installed (Desktop) app: loopback redirect + PKCE.
// Ported from review-studio/server/sync/auth.js.
import { Injectable, OnModuleDestroy } from '@nestjs/common';
import { CodeChallengeMethod, OAuth2Client } from 'google-auth-library';
import crypto from 'node:crypto';
import fs from 'node:fs';
import http from 'node:http';
import type { AddressInfo } from 'node:net';
import { AuthExpired, SCOPE, SyncConfig, SyncError, TESTING_LOGIN_TTL, readJsonFile, writePrivate } from './sync.config';

export class LoginCancelled extends SyncError {}

const RELOGIN_HINT = 'Mở Studio → Đồng bộ → Đăng nhập Google lại.';

interface Token {
  refresh_token?: string;
  access_token?: string;
  expiry_date?: number;
  scope?: string;
  obtained_at?: number;
  invalid?: boolean;
  invalid_at?: number;
  invalid_reason?: string;
}

export interface AuthStatus {
  configured: boolean;
  loggedIn: boolean;
  expired: boolean;
  expiredAt: number | null;
  mode: 'testing' | 'production';
  obtainedAt: number | null;
  expiresAt: number | null;
  problem: string | null;
  clientFile: string | null;
  clientAtRisk: boolean;
  configDir: string;
  login: { pending: boolean; error: string | null };
}

const page = (title: string, body: string) =>
  `<!doctype html><meta charset="utf-8"><title>${title}</title>` +
  `<body style="font-family:system-ui;background:#0c0d0f;color:#e6e8ec;display:grid;place-items:center;height:100vh;margin:0">` +
  `<div style="text-align:center"><h2>${title}</h2><p style="color:#a9b0bb">${body}</p></div>`;

const isInvalidGrant = (err: any) =>
  err?.response?.data?.error === 'invalid_grant' || /invalid_grant|expired or revoked/i.test(String(err?.message || ''));

@Injectable()
export class AuthService implements OnModuleDestroy {
  /** A pending login keeps a loopback HTTP server open; close it on shutdown. */
  onModuleDestroy() {
    this.cancelLogin();
  }

  private cached: OAuth2Client | null = null;
  private pending: { cancel: () => void } | null = null;
  private lastLoginError: string | null = null;

  constructor(private readonly cfg: SyncConfig) {}

  private token(): Token | null {
    return readJsonFile<Token>(this.cfg.tokenFile);
  }

  status(): AuthStatus {
    const token = this.token();
    const configured = Boolean(this.cfg.readClient());
    const mode = this.cfg.appMode();
    const obtainedAt = token?.obtained_at ?? null;
    return {
      configured,
      loggedIn: configured && Boolean(token?.refresh_token) && !token?.invalid,
      expired: Boolean(token?.refresh_token && token?.invalid),
      expiredAt: token?.invalid_at ?? null,
      mode,
      obtainedAt,
      expiresAt: mode === 'testing' && obtainedAt && !token?.invalid ? obtainedAt + TESTING_LOGIN_TTL : null,
      problem: configured ? null : this.cfg.clientProblem(),
      clientFile: this.cfg.clientFile(),
      clientAtRisk: this.cfg.clientFileAtRisk(),
      configDir: this.cfg.configDir,
      login: { pending: Boolean(this.pending), error: this.lastLoginError },
    };
  }

  markExpired(reason: string) {
    const token = this.token();
    if (token) writePrivate(this.cfg.tokenFile, { ...token, invalid: true, invalid_at: Date.now(), invalid_reason: reason });
    this.cached = null;
  }

  private expiredError(token: Token | null) {
    const why =
      this.cfg.appMode() === 'testing'
        ? 'Phiên đăng nhập Google Drive đã hết hạn (app OAuth đang ở chế độ Testing: Google chỉ giữ đăng nhập 7 ngày).'
        : 'Phiên đăng nhập Google Drive không còn hiệu lực (có thể quyền đã bị thu hồi).';
    return new AuthExpired(`${why} ${RELOGIN_HINT}${token?.invalid_reason ? ` [${token.invalid_reason}]` : ''}`);
  }

  private client(): OAuth2Client {
    if (this.cached) return this.cached;
    const c = this.cfg.readClient();
    if (!c) throw new SyncError(this.cfg.clientProblem() ?? 'Thiếu OAuth client');
    const token = this.token();
    if (!token?.refresh_token) throw new SyncError('Chưa đăng nhập Google Drive. Mở trang Đồng bộ và bấm Đăng nhập Google.');
    if (token.invalid) throw this.expiredError(token);
    const client = new OAuth2Client({ clientId: c.clientId, clientSecret: c.clientSecret });
    client.setCredentials(token);
    // Persist refreshed access tokens; Google keeps the refresh token unchanged.
    client.on('tokens', (t) => writePrivate(this.cfg.tokenFile, { ...this.token(), ...t }));
    this.cached = client;
    return client;
  }

  async accessToken({ force = false } = {}): Promise<string> {
    const client = this.client();
    if (force) client.credentials = { ...client.credentials, access_token: undefined, expiry_date: 1 };
    let token: string | null | undefined;
    try {
      ({ token } = await client.getAccessToken());
    } catch (err: any) {
      if (isInvalidGrant(err)) {
        this.markExpired(err?.response?.data?.error_description || 'invalid_grant');
        throw this.expiredError(this.token());
      }
      throw err;
    }
    if (!token) throw new SyncError('Không lấy được access token từ Google.');
    return token;
  }

  cancelLogin(): boolean {
    if (!this.pending) return false;
    this.pending.cancel();
    this.pending = null;
    return true;
  }

  /** Start consent; returns the URL to open. Completion is reported through status().login. */
  async startLogin({ timeoutMs = 5 * 60_000 } = {}): Promise<{ url: string; done: Promise<void> }> {
    const c = this.cfg.readClient();
    if (!c) throw new SyncError(this.cfg.clientProblem() ?? 'Thiếu OAuth client');
    if (this.cfg.clientFileAtRisk()) throw new SyncError('File OAuth client đang nằm trong repo và chưa bị git ignore. Chuyển nó ra ngoài repo trước.');
    this.cancelLogin();
    this.lastLoginError = null;
    const server = http.createServer();
    await new Promise<void>((resolve) => server.listen(0, '127.0.0.1', resolve));
    const redirectUri = `http://127.0.0.1:${(server.address() as AddressInfo).port}/oauth2callback`;
    const client = new OAuth2Client({ clientId: c.clientId, clientSecret: c.clientSecret, redirectUri });
    const { codeVerifier, codeChallenge } = await client.generateCodeVerifierAsync();
    const state = crypto.randomBytes(16).toString('hex');
    const url = client.generateAuthUrl({
      access_type: 'offline',
      prompt: 'select_account consent', // always show the account chooser
      scope: [SCOPE],
      state,
      code_challenge_method: CodeChallengeMethod.S256,
      code_challenge: codeChallenge,
    });

    const done = new Promise<void>((resolve, reject) => {
      const fail = (err: Error) => {
        this.lastLoginError = err instanceof LoginCancelled ? null : err.message;
        reject(err);
      };
      const timer = setTimeout(() => {
        server.close();
        this.pending = null;
        fail(new SyncError('Hết thời gian chờ đăng nhập (5 phút). Bấm Đăng nhập Google để thử lại.'));
      }, timeoutMs);
      this.pending = {
        cancel: () => {
          clearTimeout(timer);
          server.close();
          fail(new LoginCancelled('Đã huỷ đăng nhập.'));
        },
      };
      server.on('request', async (req, res) => {
        const u = new URL(req.url || '/', redirectUri);
        if (u.pathname !== '/oauth2callback') return void res.writeHead(404).end();
        const finish = (code: number, title: string, body: string, err: Error | null) => {
          res.writeHead(code, { 'Content-Type': 'text/html; charset=utf-8' }).end(page(title, body));
          clearTimeout(timer);
          server.close();
          this.pending = null;
          if (err) fail(err);
          else resolve();
        };
        if (u.searchParams.get('state') !== state) return finish(400, 'Sai tham số state', 'Hãy thử đăng nhập lại.', new SyncError('OAuth state không khớp.'));
        const e = u.searchParams.get('error');
        if (e) return finish(400, 'Đăng nhập bị huỷ', e, new SyncError(`Google trả về lỗi: ${e}`));
        try {
          const { tokens } = await client.getToken({ code: u.searchParams.get('code')!, codeVerifier, redirect_uri: redirectUri });
          if (!tokens.refresh_token) throw new SyncError('Google không trả refresh token. Gỡ quyền app tại myaccount.google.com/permissions rồi đăng nhập lại.');
          if (tokens.scope && !tokens.scope.split(' ').includes(SCOPE)) throw new SyncError('Chưa cấp quyền drive.file.');
          writePrivate(this.cfg.tokenFile, { ...tokens, obtained_at: Date.now() });
          this.cached = null;
          finish(200, 'Đã kết nối Google Drive', 'Có thể đóng tab này và quay lại SCP Studio.', null);
        } catch (err: any) {
          finish(500, 'Kết nối thất bại', String(err?.message || err), err);
        }
      });
    });
    done.catch(() => undefined);
    return { url, done };
  }

  async logout() {
    const token = this.token();
    if (token?.refresh_token && this.cfg.readClient()) {
      try {
        await this.client().revokeToken(token.refresh_token);
      } catch {
        // Best effort; the local token is removed regardless.
      }
    }
    fs.rmSync(this.cfg.tokenFile, { force: true });
    this.cached = null;
  }
}
