import type { FileState, ScopeStatus, SyncJob, SyncKind, SyncState } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useEffect, useRef, useState } from 'react';
import { formatBytes } from '../components/Media';
import { Badge, Card, ErrorBox, PathLink, Spinner } from '../components/ui';
import { keys, syncApi, useSyncJobs, useSyncScope, useSyncState, useSyncStatus } from '../lib/api';

const STATE_LABEL: Record<FileState, string> = {
  synced: 'Đã đồng bộ',
  local: 'Chỉ trên máy',
  modified: 'Đã sửa',
  remote: 'Chỉ trên Drive',
  unchecked: 'Chưa kiểm',
  lost: 'Mất',
  excluded: 'Loại trừ',
  export: 'Nghi là export',
};
const STATE_TONE: Record<FileState, string> = {
  synced: 'done',
  local: 'todo',
  modified: 'review',
  remote: 'in_progress',
  unchecked: 'info',
  lost: 'blocker',
  excluded: 'draft',
  export: 'review',
};
const JOB_LABEL: Record<SyncJob['status'], string> = {
  queued: 'Đang chờ',
  running: 'Đang chạy',
  done: 'Xong',
  partial: 'Xong, có lỗi',
  failed: 'Thất bại',
  cancelled: 'Đã dừng',
  interrupted: 'Bị gián đoạn',
  resumed: 'Đã chạy tiếp',
};
const JOB_TONE: Record<SyncJob['status'], string> = {
  queued: 'info',
  running: 'in_progress',
  done: 'done',
  partial: 'review',
  failed: 'blocker',
  cancelled: 'draft',
  interrupted: 'review',
  resumed: 'superseded',
};
const VERB: Record<SyncKind, string> = { push: 'Upload', pull: 'Tải về', free: 'Giải phóng' };
const btn = 'rounded border border-ink-700 px-2.5 py-1 text-xs hover:bg-ink-800 disabled:cursor-not-allowed disabled:opacity-40';

const dur = (s: number | null) => {
  if (s == null || !Number.isFinite(s)) return '?';
  const m = Math.floor(s / 60);
  return m ? `${m}m${String(Math.floor(s % 60)).padStart(2, '0')}s` : `${Math.floor(s)}s`;
};

function useAction() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (fn: () => Promise<unknown>) => fn(),
    onSettled: () => qc.invalidateQueries({ queryKey: ['sync'] }),
  });
}

// ------------------------------------------------------------ account

function Account({ s }: { s: SyncState }) {
  const act = useAction();
  const a = s.auth;
  const login = () =>
    act.mutate(async () => {
      const { url } = await syncApi.login();
      window.open(url, '_blank', 'noopener');
    });
  return (
    <Card title="Tài khoản Google Drive">
      {!a.configured ? (
        <div className="space-y-2 text-sm">
          <ErrorBox error={a.problem ?? 'Chưa cấu hình OAuth client'} />
          <p className="text-xs text-ink-500">Đặt GOOGLE_OAUTH_CLIENT_FILE trong studio/.env (xem studio/env.example). File client phải nằm ngoài repo; mỗi máy cần một bản sao.</p>
        </div>
      ) : (
        <div className="flex flex-wrap items-start justify-between gap-4">
          <div className="space-y-1 text-sm">
            {a.loggedIn && s.account ? (
              <>
                <div>
                  <span className="font-semibold">{s.account.name}</span> <span className="text-ink-500">&lt;{s.account.email}&gt;</span>
                </div>
                {s.account.usage != null && (
                  <div className="text-xs text-ink-500">
                    Drive đã dùng {formatBytes(s.account.usage)} / {s.account.limit ? formatBytes(s.account.limit) : 'không giới hạn'}
                  </div>
                )}
              </>
            ) : a.loggedIn ? (
              <div className="text-ink-300">Đã đăng nhập{s.accountError ? `, nhưng không đọc được tài khoản: ${s.accountError}` : '…'}</div>
            ) : a.expired ? (
              <div className="text-amber-300">Phiên đăng nhập đã hết hạn{a.mode === 'testing' ? ' (app OAuth ở chế độ Testing: Google chỉ giữ 7 ngày)' : ''}. Đăng nhập lại.</div>
            ) : (
              <div className="text-ink-300">Chưa đăng nhập.</div>
            )}
            {a.expiresAt && <div className="text-xs text-ink-500">Phiên hết hạn khoảng {new Date(a.expiresAt).toLocaleString('vi-VN')} (Testing: 7 ngày).</div>}
            {a.login.pending && <div className="text-xs text-sky-300">Đang chờ bạn cấp quyền trong tab Google vừa mở…</div>}
            {a.login.error && <div className="text-xs text-red-300">{a.login.error}</div>}
            <div className="pt-1 text-[11px] text-ink-500">
              Quyền <span className="font-mono">drive.file</span>: app chỉ thấy file do chính nó tạo. Thư mục gốc:{' '}
              <span className="text-ink-300">{s.drive_root.name ?? 'tạo khi upload lần đầu'}</span>
            </div>
          </div>
          <div className="flex gap-2">
            {a.login.pending ? (
              <button className={btn} onClick={() => act.mutate(syncApi.cancelLogin)}>
                Huỷ đăng nhập
              </button>
            ) : (
              <button className={`${btn} border-sky-500/50 text-sky-200`} disabled={act.isPending} onClick={login}>
                {a.loggedIn ? 'Đổi tài khoản' : 'Đăng nhập Google'}
              </button>
            )}
            {a.loggedIn && (
              <button className={btn} disabled={act.isPending || s.busy} onClick={() => confirm('Đăng xuất và thu hồi quyền Drive trên máy này?') && act.mutate(syncApi.logout)}>
                Đăng xuất
              </button>
            )}
          </div>
        </div>
      )}
      {act.error && <div className="mt-2"><ErrorBox error={act.error} /></div>}
    </Card>
  );
}

// ------------------------------------------------------------ scopes

function Summary({ s }: { s: ScopeStatus }) {
  const order: FileState[] = ['lost', 'modified', 'local', 'unchecked', 'remote', 'synced', 'export', 'excluded'];
  const present = order.filter((k) => s.summary[k]);
  if (!present.length) return <span className="text-xs text-ink-500">Không có file media nào ngoài git.</span>;
  return (
    <div className="flex flex-wrap gap-1.5">
      {present.map((k) => (
        <Badge key={k} tone={STATE_TONE[k]}>
          {STATE_LABEL[k]} {s.summary[k]!.count} · {formatBytes(s.summary[k]!.bytes)}
        </Badge>
      ))}
    </div>
  );
}

function ScopeFiles({ scope, busy }: { scope: string; busy: boolean }) {
  const { data, isLoading, error } = useSyncScope(scope, busy);
  const act = useAction();
  const [filter, setFilter] = useState<FileState | ''>('');
  if (isLoading) return <Spinner />;
  if (error || !data) return <ErrorBox error={error} />;
  const rows = data.files.filter((f) => !filter || f.state === filter);
  return (
    <div className="mt-3 border-t border-ink-800 pt-3">
      <div className="mb-2 flex items-center gap-2">
        <select className="rounded border border-ink-700 bg-ink-850 px-2 py-1 text-xs" value={filter} onChange={(e) => setFilter(e.target.value as FileState | '')}>
          <option value="">Mọi trạng thái ({data.files.length})</option>
          {(Object.keys(STATE_LABEL) as FileState[]).map((k) => (
            <option key={k} value={k}>
              {STATE_LABEL[k]} ({data.summary[k]?.count ?? 0})
            </option>
          ))}
        </select>
        <PathLink path={data.lock_file} label="media.lock.json" />
      </div>
      <div className="max-h-[28rem] overflow-y-auto">
        <table className="w-full text-xs">
          <tbody className="divide-y divide-ink-800">
            {rows.map((f) => (
              <tr key={f.path}>
                <td className="w-28 py-1.5 pr-2">
                  <Badge tone={STATE_TONE[f.state]}>{STATE_LABEL[f.state]}</Badge>
                </td>
                <td className="py-1.5 pr-2 font-mono text-[11px] text-ink-300">
                  {f.path.replace(`${scope}/`, '')}
                  {f.state === 'export' && (
                    <span className="ml-2 font-sans text-[10px] text-amber-300/80">
                      {f.export_label ? `khớp độ dài ${f.export_label}` : 'video chưa đăng ký'} · không upload được
                    </span>
                  )}
                  {f.excluded_by && (
                    <span className="ml-2 font-sans text-[10px] text-ink-500">
                      mẫu <span className="font-mono">{f.excluded_by}</span>
                      {f.drive_id ? ' · bản cũ vẫn còn trên Drive, Studio không xoá' : ''}
                    </span>
                  )}
                </td>
                <td className="w-20 py-1.5 pr-2 text-right text-ink-500">{formatBytes(f.size)}</td>
                <td className="w-24 py-1.5 text-right">
                  {['local', 'modified', 'unchecked'].includes(f.state) && (
                    <button className={btn} disabled={act.isPending} onClick={() => act.mutate(() => syncApi.start('push', { paths: [f.path] }))}>
                      ↑ Upload
                    </button>
                  )}
                  {f.state === 'remote' && (
                    <button className={btn} disabled={act.isPending} onClick={() => act.mutate(() => syncApi.start('pull', { paths: [f.path] }))}>
                      ↓ Tải về
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {act.error && <div className="mt-2"><ErrorBox error={act.error} /></div>}
    </div>
  );
}

function Scopes({ s, busy }: { s: SyncState; busy: boolean }) {
  const { data, isLoading, error } = useSyncStatus(busy || s.hashing.running);
  const act = useAction();
  const [open, setOpen] = useState<string | null>(null);
  const selected = s.selected ?? s.scopes;
  const toggle = (scope: string) =>
    act.mutate(() => syncApi.select(selected.includes(scope) ? selected.filter((x) => x !== scope) : [...selected, scope]));
  const start = (kind: SyncKind, scopes: string[]) => act.mutate(() => syncApi.start(kind, { scopes }));
  const count = (st: ScopeStatus, ...k: FileState[]) => k.reduce((n, x) => n + (st.summary[x]?.count ?? 0), 0);
  const canSync = s.auth.loggedIn;
  const chosen = (data ?? []).filter((d) => selected.includes(d.scope));

  return (
    <Card
      title="Project"
      actions={
        <>
          <button className={btn} disabled={!canSync || act.isPending || !chosen.some((d) => count(d, 'local', 'modified', 'unchecked'))} onClick={() => start('push', chosen.map((d) => d.scope))}>
            ↑ Upload các project đã chọn
          </button>
          <button className={btn} disabled={!canSync || act.isPending || !chosen.some((d) => count(d, 'remote'))} onClick={() => start('pull', chosen.map((d) => d.scope))}>
            ↓ Tải về các project đã chọn
          </button>
        </>
      }
    >
      {s.hashing.running && (
        <div className="mb-3 text-xs text-ink-500">
          Đang tính md5 {s.hashing.done}/{s.hashing.total}… <span className="font-mono">{s.hashing.current?.split('/').pop()}</span>
        </div>
      )}
      {isLoading && <Spinner />}
      {error && <ErrorBox error={error} />}
      <ul className="divide-y divide-ink-800">
        {data?.map((st) => {
          const lost = count(st, 'lost');
          const exports = count(st, 'export');
          return (
            <li key={st.scope} className="py-3">
              <div className="flex flex-wrap items-center justify-between gap-3">
                <label className="flex items-center gap-2">
                  <input type="checkbox" checked={selected.includes(st.scope)} onChange={() => toggle(st.scope)} disabled={act.isPending} />
                  <span className="font-mono text-sm font-semibold">{st.label}</span>
                </label>
                <div className="flex flex-wrap gap-1.5">
                  <button className={btn} disabled={!canSync || act.isPending || !count(st, 'local', 'modified', 'unchecked')} onClick={() => start('push', [st.scope])}>
                    ↑ Upload {count(st, 'local', 'modified', 'unchecked') || ''}
                  </button>
                  <button className={btn} disabled={!canSync || act.isPending || !count(st, 'remote')} onClick={() => start('pull', [st.scope])}>
                    ↓ Tải về {count(st, 'remote') || ''}
                  </button>
                  <button
                    className={btn}
                    disabled={!canSync || act.isPending || !count(st, 'synced')}
                    onClick={() =>
                      confirm(
                        `Xoá ${count(st, 'synced')} file khỏi máy này (${formatBytes(st.summary.synced?.bytes)})? Bản trên Drive và media.lock.json giữ nguyên; file vẫn nghe/xem được qua Drive. CapCut sẽ báo thiếu media cho tới khi bạn tải về lại.`,
                      ) && start('free', [st.scope])
                    }
                  >
                    ✕ Giải phóng {count(st, 'synced') || ''}
                  </button>
                  <button className={btn} onClick={() => setOpen(open === st.scope ? null : st.scope)}>
                    {open === st.scope ? 'Ẩn file' : 'Xem file'}
                  </button>
                </div>
              </div>
              <div className="mt-2">
                <Summary s={st} />
              </div>
              {exports > 0 && (
                <div className="mt-2 flex flex-wrap items-center gap-2 text-xs text-amber-300">
                  <span>
                    {exports} file trông như video export (cả video hoặc một đoạn hoàn chỉnh), chưa nằm trong <span className="font-mono">exports/</span>. Không upload
                    được cho tới khi chuyển vào.
                  </span>
                  <button
                    className={`${btn} border-amber-500/50 text-amber-200`}
                    disabled={act.isPending || busy}
                    onClick={() => act.mutate(() => syncApi.sweepExports(st.scope))}
                    title="Chuyển (không xoá) vào exports/<VIDEO>[-ĐOẠN].production.<ext>; ghi lại trong exports/EXPORTS.json"
                  >
                    Đưa vào exports/
                  </button>
                  <span className="text-[11px] text-ink-500">Muốn đưa một file lên Drive: sau đó đổi tên bỏ ".production." hoặc chuyển ra ngoài exports/.</span>
                </div>
              )}
              {lost > 0 && (
                <div className="mt-2 text-xs text-red-300">
                  {lost} file được data nhắc tới nhưng không có trên máy này, cũng không có trên Drive. Tìm lại file gốc, hoặc nếu file nằm trên máy khác thì upload từ máy đó.
                </div>
              )}
              {open === st.scope && <ScopeFiles scope={st.scope} busy={busy} />}
            </li>
          );
        })}
      </ul>
      {act.error && <div className="mt-2"><ErrorBox error={act.error} /></div>}
    </Card>
  );
}

// ------------------------------------------------------------ exclude

function Exclude({ s, busy }: { s: SyncState; busy: boolean }) {
  const act = useAction();
  const saved = s.exclude.join('\n');
  const [text, setText] = useState(saved);
  useEffect(() => setText(saved), [saved]);
  const dirty = text.trim() !== saved.trim();
  const save = () => act.mutate(() => syncApi.exclude(text.split(/\r?\n/)));
  return (
    <Card
      title="Không đồng bộ (loại trừ)"
      actions={
        <button className={btn} disabled={!dirty || act.isPending || busy} onClick={save} title={busy ? 'Đang có job chạy' : undefined}>
          Lưu
        </button>
      }
    >
      <p className="mb-2 text-xs text-ink-500">
        File khớp một mẫu sẽ <span className="text-ink-300">không bao giờ được upload hoặc tải về</span>. Dùng cho video đã export, bản render, bản xem trước, tức
        những thứ không cần để dựng lại trên máy khác. Mỗi dòng một mẫu, tính theo đường dẫn trong repo:
      </p>
      <ul className="mb-2 space-y-0.5 text-[11px] text-ink-500">
        <li>
          <span className="font-mono text-ink-300">*.production.*</span>: tên file, ở mọi thư mục
        </li>
        <li>
          <span className="font-mono text-ink-300">production/*/exports/</span>: cả thư mục đó và mọi thứ bên trong
        </li>
        <li>
          <span className="font-mono text-ink-300">production/SCP-6820/capcut/**/*.mp4</span>: theo đường dẫn đầy đủ.{' '}
          <span className="font-mono">*</span> trong một thư mục, <span className="font-mono">**</span> qua nhiều thư mục, <span className="font-mono">#</span> là ghi chú
        </li>
      </ul>
      <textarea
        className="h-28 w-full rounded border border-ink-700 bg-ink-850 p-2 font-mono text-xs"
        value={text}
        onChange={(e) => setText(e.target.value)}
        spellCheck={false}
        placeholder="*.production.*"
      />
      <p className="mt-1 text-[11px] text-ink-500">
        Lưu vào <span className="font-mono">{s.repo_config_file}</span>, nhớ commit để máy khác dùng cùng danh sách. File đã upload trước khi thêm mẫu vẫn nằm trên
        Drive (Studio không xoá), xoá tay trên Drive nếu cần.
      </p>
      {act.error && <div className="mt-2"><ErrorBox error={act.error} /></div>}
    </Card>
  );
}

// ------------------------------------------------------------ jobs

function Jobs({ jobs }: { jobs: SyncJob[] }) {
  const act = useAction();
  if (!jobs.length) return null;
  return (
    <Card title="Lịch sử đồng bộ">
      <ul className="divide-y divide-ink-800">
        {jobs.map((j) => {
          const pct = j.bytesTotal ? Math.round((j.bytesDone / j.bytesTotal) * 100) : 0;
          return (
            <li key={j.id} className="py-2.5">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-2 text-sm">
                  <Badge tone={JOB_TONE[j.status]}>{JOB_LABEL[j.status]}</Badge>
                  <span className="font-semibold">{VERB[j.kind]}</span>
                  <span className="text-ink-300">{[...j.scopes, ...j.paths].map((x) => x.replace(/^production\//, '')).join(', ')}</span>
                  <span className="text-xs text-ink-500">
                    {j.index}/{j.total} file · {formatBytes(j.bytesDone)} / {formatBytes(j.bytesTotal)}
                  </span>
                </div>
                <div className="flex gap-1.5">
                  {(j.status === 'running' || j.status === 'queued') && (
                    <button className={btn} disabled={act.isPending} onClick={() => act.mutate(() => syncApi.cancel(j.id))}>
                      Dừng
                    </button>
                  )}
                  {['interrupted', 'cancelled', 'failed', 'partial'].includes(j.status) && !j.authExpired && (
                    <button className={btn} disabled={act.isPending} onClick={() => act.mutate(() => syncApi.resume(j.id))}>
                      Tiếp tục
                    </button>
                  )}
                </div>
              </div>
              {j.status === 'running' && (
                <div className="mt-2 space-y-1">
                  <div className="h-1.5 overflow-hidden rounded-full bg-ink-800">
                    <div className="h-full bg-sky-400 transition-all" style={{ width: `${pct}%` }} />
                  </div>
                  <div className="flex justify-between text-[11px] text-ink-500">
                    <span className="truncate font-mono">
                      {j.phase === 'md5' ? 'đang tính md5: ' : ''}
                      {j.current}
                    </span>
                    <span className="shrink-0">
                      {pct}% · {(j.speed / 1024 ** 2).toFixed(2)} MB/s · còn ~{dur(j.eta)}
                    </span>
                  </div>
                </div>
              )}
              {j.note && <div className="mt-1 text-[11px] text-ink-500">{j.note}</div>}
              {j.authExpired && <div className="mt-1 text-[11px] text-amber-300">Phiên Google hết hạn giữa chừng. Đăng nhập lại rồi bấm Upload/Tải về; phần đã xong được giữ.</div>}
              {j.errors.length > 0 && (
                <details className="mt-1">
                  <summary className="cursor-pointer text-[11px] text-red-300">{j.errors.length} lỗi</summary>
                  <ul className="mt-1 space-y-0.5 text-[11px] text-red-200">
                    {j.errors.map((e, i) => (
                      <li key={i}>
                        <span className="font-mono">{e.path ?? '—'}</span>: {e.message}
                      </li>
                    ))}
                  </ul>
                </details>
              )}
            </li>
          );
        })}
      </ul>
      {act.error && <div className="mt-2"><ErrorBox error={act.error} /></div>}
    </Card>
  );
}

// ------------------------------------------------------------ page

export function SyncPage() {
  const qc = useQueryClient();
  const jobsQ = useSyncJobs(true);
  const running = Boolean(jobsQ.data?.jobs.some((j) => j.status === 'running' || j.status === 'queued'));
  const loginPending = Boolean(qc.getQueryData<SyncState>(keys.syncState)?.auth.login.pending);
  const stateQ = useSyncState(running || loginPending);
  const s = stateQ.data;
  const busy = running || Boolean(s?.busy);
  // When a job finishes, refresh file states (and asset views) once.
  const wasRunning = useRef(false);
  useEffect(() => {
    if (wasRunning.current && !running) {
      void qc.invalidateQueries({ queryKey: ['sync'] });
      void qc.invalidateQueries({ queryKey: ['assets'] });
    }
    wasRunning.current = running;
  }, [running, qc]);

  if (stateQ.isLoading) return <Spinner />;
  if (stateQ.error || !s) return <div className="p-6"><ErrorBox error={stateQ.error} /></div>;

  return (
    <div className="mx-auto max-w-6xl space-y-5 p-6">
      <div>
        <h1 className="text-xl font-semibold">Đồng bộ media với Google Drive</h1>
        <p className="mt-1 text-sm text-ink-500">
          Git giữ data và tài liệu; Drive giữ media (ảnh, video, audio). Mỗi project có <span className="font-mono">media.lock.json</span> ghi file nào
          đang ở Drive, kèm md5. Sang máy khác: <span className="text-ink-300">git pull → mở trang này → Tải về</span>, mọi file được kiểm md5.
        </p>
        <p className="mt-1 text-xs text-amber-300/80">
          Sau khi upload, nhớ commit <span className="font-mono">production/*/media.lock.json</span> và <span className="font-mono">studio/media-sync.json</span>. Để CapCut
          không mất link, đặt repo cùng đường dẫn trên mọi máy.
        </p>
      </div>
      <Account s={s} />
      <Exclude s={s} busy={busy} />
      <Scopes s={s} busy={busy} />
      <Jobs jobs={jobsQ.data?.jobs ?? []} />
      <p className="text-[11px] text-ink-500">
        Token và cache của máy này: <span className="font-mono">{s.auth.configDir}</span> (ngoài repo).
      </p>
    </div>
  );
}
