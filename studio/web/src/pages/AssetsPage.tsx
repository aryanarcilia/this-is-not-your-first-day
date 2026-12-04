import { CastingReview } from '../components/CastingReview';
import { AssetBulkClear, assetRightsIssues } from '../components/AssetBulkClear';
import type { AssetItem, AssetLibrary, AssetUpdate, FileRef } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useMemo, useState, type ReactNode } from 'react';
import { Link, useParams, useSearchParams } from 'react-router';
import { MediaPreview, formatBytes } from '../components/Media';
import { VoiceBulkApprove, voiceIndividualReason } from '../components/VoiceBulkApprove';
import { VoiceReview } from '../components/VoiceReview';
import { Badge, Card, ErrorBox, PathLink, Spinner } from '../components/ui';
import { ApiError, api, keys, useAssets } from '../lib/api';
import { ASSET_STATUS_LABEL, ASSET_TONE, ASSET_TYPE_LABEL, LICENSE_LABEL, VOICE_STATE_LABEL, roleName } from '../lib/labels';

const S = ({ s, label }: { s: string; label?: string }) => <Badge tone={ASSET_TONE[s] ?? 'info'}>{label ?? s}</Badge>;

const select = 'rounded border border-ink-700 bg-ink-850 px-2 py-1 text-xs';
const input = 'rounded border border-ink-700 bg-ink-900 px-2 py-1 text-xs';

function Empty({ children }: { children: ReactNode }) {
  return <p className="py-6 text-center text-sm text-ink-500">{children}</p>;
}

function FileCell({ file }: { file: FileRef | null }) {
  return (
    <div className="flex min-w-0 flex-col gap-1">
      {file ? <PathLink path={file.path} label={file.path.split('/').pop()} /> : <span className="text-xs text-ink-700">—</span>}
      {file?.exists && <span className="text-[10px] text-ink-500">{formatBytes(file.bytes)}</span>}
      {file && !file.exists && file.on_drive && <span className="text-[10px] text-sky-300">chỉ có trên Drive (pull ở trang Đồng bộ)</span>}
      {file && !file.exists && !file.on_drive && <span className="text-[10px] text-red-300">không có trên máy này, cũng không có trên Drive</span>}
    </div>
  );
}

// ------------------------------------------------------------ registered assets

function AssetRow({ project, lib, a, rightsIssues }: { project: string; lib: AssetLibrary; a: AssetItem; rightsIssues: string[] }) {
  const qc = useQueryClient();
  const write = useMutation({
    mutationFn: (body: Omit<AssetUpdate, 'revision'>) => api.setAsset(project, a.id, { ...body, revision: lib.revisions.assets }),
    onSuccess: (next) => qc.setQueryData(keys.assets(project), next),
    onError: (err) => err instanceof ApiError && err.conflict && qc.invalidateQueries({ queryKey: keys.assets(project) }),
  });
  const scenes = [...new Set(a.uses.map((u) => u.scene_id).filter(Boolean))];
  return (
    <tr className={`align-top ${rightsIssues.length ? 'bg-amber-500/10' : ''}`}>
      <td className="py-2 pr-3">
        <MediaPreview project={project} file={a.file} />
      </td>
      <td className="py-2 pr-3">
        <div className="font-mono text-xs font-semibold">{a.id}</div>
        <div className="mt-0.5 text-[11px] text-ink-500">
          {ASSET_TYPE_LABEL[a.type]} · {a.origin}
          {a.parent_id && <> · từ {a.parent_id}</>}
        </div>
        {scenes.length > 0 && <div className="mt-0.5 text-[11px] text-ink-500">Dùng ở: {scenes.join(', ')}</div>}
      </td>
      <td className="py-2 pr-3">
        <select className={select} value={a.status} disabled={write.isPending} onChange={(e) => write.mutate({ status: e.target.value as AssetUpdate['status'] })}>
          {lib.vocab.asset_statuses.map((s) => (
            <option key={s} value={s}>
              {ASSET_STATUS_LABEL[s] ?? s}
            </option>
          ))}
        </select>
      </td>
      <td className="py-2 pr-3">
        <select
          className={select}
          value={a.license.class}
          disabled={write.isPending}
          onChange={(e) => write.mutate({ license_class: e.target.value as AssetUpdate['license_class'] })}
        >
          {lib.vocab.license_classes.map((s) => (
            <option key={s} value={s}>
              {LICENSE_LABEL[s] ?? s}
            </option>
          ))}
        </select>
        <div className="mt-1 max-w-48 text-[11px] text-ink-500">{a.license.name || 'chưa ghi license'}</div>
        {rightsIssues.length > 0 && (
          <div className="mt-1 max-w-48 text-xs text-amber-300">
            <div className="font-semibold">Cần kiểm tra quyền</div>
            {rightsIssues.join(' · ')}
          </div>
        )}
        {a.license.evidence && <PathLink path={a.license.evidence} label="bằng chứng" />}
      </td>
      <td className="py-2 pr-3 text-[11px] text-ink-300">
        {a.source.page_url ? (
          <a href={a.source.page_url} target="_blank" rel="noreferrer" className="text-sky-300 hover:underline">
            {a.source.site || 'nguồn'}
          </a>
        ) : (
          a.source.site || '—'
        )}
        {a.source.creator && <div className="text-ink-500">{a.source.creator}</div>}
      </td>
      <td className="py-2 pr-3">
        <FileCell file={a.file} />
        {write.error && <div className="mt-1 text-[11px] text-red-300">{(write.error as Error).message}</div>}
      </td>
      <td className="max-w-56 py-2 text-[11px] text-ink-500">{a.notes}</td>
    </tr>
  );
}

function Registered({ project, lib }: { project: string; lib: AssetLibrary }) {
  const [type, setType] = useState('');
  const [status, setStatus] = useState('');
  const [q, setQ] = useState('');
  const [onlyRightsIssues, setOnlyRightsIssues] = useState(false);
  const filtered = lib.registered.filter(
    (a) =>
      (!type || a.type === type) &&
      (!status || a.status === status) &&
      (!q || `${a.id} ${a.notes} ${a.license.name ?? ''} ${a.source.site ?? ''}`.toLowerCase().includes(q.toLowerCase())),
  );
  const rightsIssues = new Map(filtered.map((a) => [a.id, assetRightsIssues(a)]));
  const flagged = filtered.filter((a) => rightsIssues.get(a.id)!.length > 0);
  const rows = onlyRightsIssues ? flagged : [...flagged, ...filtered.filter((a) => !rightsIssues.get(a.id)!.length)];
  return (
    <>
      <div className="mb-3 flex flex-wrap gap-2">
        <input className={input} placeholder="Tìm ID, ghi chú, nguồn…" value={q} onChange={(e) => setQ(e.target.value)} />
        <select className={select} value={type} onChange={(e) => setType(e.target.value)}>
          <option value="">Mọi loại</option>
          {Object.entries(ASSET_TYPE_LABEL).map(([k, v]) => (
            <option key={k} value={k}>
              {v}
            </option>
          ))}
        </select>
        <select className={select} value={status} onChange={(e) => setStatus(e.target.value)}>
          <option value="">Mọi trạng thái</option>
          {lib.vocab.asset_statuses.map((s) => (
            <option key={s} value={s}>
              {ASSET_STATUS_LABEL[s] ?? s}
            </option>
          ))}
        </select>
      </div>
      {(flagged.length > 0 || onlyRightsIssues) && (
        <div className="mb-3 flex flex-wrap items-center justify-between gap-2 rounded-md border border-amber-500/50 bg-amber-500/10 px-3 py-2 text-sm text-amber-200">
          <span><strong>{flagged.length} asset cần kiểm tra quyền riêng</strong> trong bộ lọc hiện tại.</span>
          <button type="button" aria-pressed={onlyRightsIssues} onClick={() => setOnlyRightsIssues((on) => !on)}
            className="rounded border border-amber-500/60 px-2 py-1 text-xs font-semibold">
            {onlyRightsIssues ? 'Bỏ lọc kiểm tra quyền' : 'Chỉ xem asset cần kiểm tra'}
          </button>
        </div>
      )}
      {!onlyRightsIssues && <AssetBulkClear key={JSON.stringify([project, type, status, q])} project={project} revision={lib.revisions.assets} rows={rows} />}
      {rows.length ? (
        <div className="overflow-x-auto">
          <table className="w-full min-w-[900px]">
            <thead className="text-left text-[11px] uppercase tracking-wide text-ink-500">
              <tr>
                <th className="pb-2 font-medium">Xem</th>
                <th className="pb-2 font-medium">Asset</th>
                <th className="pb-2 font-medium">Trạng thái</th>
                <th className="pb-2 font-medium">Quyền sử dụng</th>
                <th className="pb-2 font-medium">Nguồn</th>
                <th className="pb-2 font-medium">File</th>
                <th className="pb-2 font-medium">Ghi chú</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-ink-800">
              {rows.map((a) => (
                <AssetRow key={a.id} project={project} lib={lib} a={a} rightsIssues={rightsIssues.get(a.id)!} />
              ))}
            </tbody>
          </table>
        </div>
      ) : (
        <Empty>
          {lib.registered.length
            ? 'Không có asset nào khớp bộ lọc.'
            : 'Chưa có asset nào trong data/assets.json. Tool sfx/image tự đăng ký file của chúng; file bạn tự tải về thì đăng ký bằng studio.py asset.'}
        </Empty>
      )}
    </>
  );
}

// ------------------------------------------------------------ other tabs

function Images({ project, lib }: { project: string; lib: AssetLibrary }) {
  if (!lib.images.length) return <Empty>Chưa có yêu cầu ảnh AI (data/images.json).</Empty>;
  return (
    <div className="space-y-3">
      {lib.images.map((r) => (
        <div key={r.id} className="rounded-md border border-ink-800 bg-ink-850 p-3">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-mono text-xs font-semibold">{r.id}</span>
            <S s={r.status} />
            {r.scene_id && <span className="text-[11px] text-ink-500">cảnh {r.scene_id}</span>}
            <span className="text-[11px] text-ink-500">{r.aspect_ratio}</span>
            {r.asset_id && <span className="text-[11px] text-emerald-300">→ {r.asset_id}</span>}
          </div>
          {r.purpose_vi && <p className="mt-1 text-sm text-ink-300">{r.purpose_vi}</p>}
          <details className="mt-1">
            <summary className="cursor-pointer text-[11px] text-ink-500">Prompt</summary>
            <pre className="mt-1 whitespace-pre-wrap rounded bg-ink-900 p-2 font-mono text-[11px] text-ink-300">{r.prompt}</pre>
          </details>
          {r.attempts.length > 0 && (
            <div className="mt-2 flex flex-wrap gap-3">
              {r.attempts.map((t) => (
                <div key={t.n} className="space-y-1">
                  <MediaPreview project={project} file={t.file} size="lg" />
                  <div className="flex items-center gap-1.5 text-[11px] text-ink-500">
                    a{String(t.n).padStart(2, '0')} <S s={t.status} />
                    {t.width && (
                      <span>
                        {t.width}×{t.height}
                      </span>
                    )}
                  </div>
                  {t.error && <div className="max-w-56 text-[11px] text-red-300">{t.error}</div>}
                </div>
              ))}
            </div>
          )}
        </div>
      ))}
    </div>
  );
}

function Sounds({ lib }: { lib: AssetLibrary }) {
  if (!lib.sounds.length) return <Empty>Chưa có cue âm thanh (data/sounds.json).</Empty>;
  return (
    <div className="space-y-3">
      {lib.sounds.map((c) => (
        <div key={c.id} className="rounded-md border border-ink-800 bg-ink-850 p-3">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-mono text-xs font-semibold">{c.id}</span>
            <S s={c.status} />
            <span className="text-[11px] text-ink-500">{c.kind}</span>
            {c.scene_id && <span className="text-[11px] text-ink-500">cảnh {c.scene_id}</span>}
            {c.asset_ids.map((a) => (
              <span key={a} className="font-mono text-[11px] text-emerald-300">
                → {a}
              </span>
            ))}
          </div>
          <p className="mt-1 text-sm text-ink-300">{c.brief_vi}</p>
          <div className="mt-0.5 text-[11px] text-ink-500">
            Tìm: “{c.queries.vi}” / “{c.queries.en}”
          </div>
          {c.candidates.length > 0 && (
            <table className="mt-2 w-full text-xs">
              <tbody className="divide-y divide-ink-800">
                {c.candidates.map((k) => (
                  <tr key={k.id} className="align-middle">
                    <td className="py-1.5 pr-2 font-mono text-[11px] text-ink-500">{k.id}</td>
                    <td className="py-1.5 pr-2">
                      <a href={k.page_url} target="_blank" rel="noreferrer" className="text-sky-300 hover:underline">
                        {k.title}
                      </a>
                      <div className="text-[11px] text-ink-500">
                        {k.source} · {k.creator} {k.duration_s ? `· ${k.duration_s.toFixed(1)} s` : ''}
                      </div>
                    </td>
                    <td className="py-1.5 pr-2">{k.preview_url && <audio controls preload="none" src={k.preview_url} className="h-8 w-56" />}</td>
                    <td className="py-1.5 pr-2">
                      <S s={k.license_class} label={LICENSE_LABEL[k.license_class] ?? k.license_class} />
                      <div className="text-[10px] text-ink-500">{k.license}</div>
                    </td>
                    <td className="py-1.5">
                      <S s={k.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      ))}
    </div>
  );
}

function Voice({ project, lib }: { project: string; lib: AssetLibrary }) {
  const [part, setPart] = useState(lib.voice[0]?.part ?? '');
  const [state, setState] = useState('');
  const [role, setRole] = useState('');
  const [openId, setOpenId] = useState('');
  const [onlyIndividual, setOnlyIndividual] = useState(false);
  const vp = lib.voice.find((p) => p.part === part);
  const roles = useMemo(() => [...new Set(vp?.lines.map((l) => l.role) ?? [])].sort(), [vp]);
  if (!vp) return <Empty>Chưa có script part nào (chạy studio.py sync-script).</Empty>;
  const individual = new Map(vp.lines.map((l) => [l.id, voiceIndividualReason(l)]));
  const filtered = vp.lines.filter((l) => (!state || l.state === state) && (!role || l.role === role));
  const held = filtered.filter((l) => individual.get(l.id));
  const lines = onlyIndividual ? held : filtered;
  const states = [['', 'Tất cả', vp.lines.length] as const,
    ...Object.entries(VOICE_STATE_LABEL).map(([k, v]) => [k, v, vp.states[k as keyof typeof vp.states] ?? 0] as const).filter(([k, , n]) => n || k === state)];
  return (
    <>
      <div className="mb-3 flex flex-wrap items-center gap-2">
        {lib.voice.length > 1 && (
          <select aria-label="Part" className={select} value={part} onChange={(e) => setPart(e.target.value)}>
            {lib.voice.map((p) => <option key={p.part}>{p.part}</option>)}
          </select>
        )}
        {states.map(([k, label, n]) => (
          <button key={k} aria-pressed={state === k} onClick={() => setState(k)}
            className={`rounded-full border px-3 py-1 text-xs ${state === k ? 'border-sky-500/60 bg-sky-500/15 text-sky-200' : 'border-ink-700 text-ink-300 hover:bg-ink-850'}`}>
            {label} <span className="tabular-nums text-ink-500">{n}</span>
          </button>
        ))}
        <select aria-label="Vai" className={`${select} ml-auto`} value={role} onChange={(e) => setRole(e.target.value)}>
          <option value="">Mọi vai</option>
          {roles.map((r) => <option key={r} value={r}>{roleName(r)}</option>)}
        </select>
      </div>
      {(held.length > 0 || onlyIndividual) && (
        <div className="mb-3 rounded-md border border-amber-500/50 bg-amber-500/10 px-3 py-2 text-sm text-amber-200">
          <div className="flex flex-wrap items-center justify-between gap-2">
            <strong>{held.length} câu cần nghe riêng</strong>
            <button type="button" aria-pressed={onlyIndividual} onClick={() => setOnlyIndividual((on) => !on)}
              className="rounded border border-amber-500/60 px-2 py-1 text-xs font-semibold">
              {onlyIndividual ? 'Bỏ lọc nghe riêng' : 'Chỉ xem câu cần nghe riêng'}
            </button>
          </div>
          <div className="mt-1 flex flex-wrap gap-x-3 gap-y-1">
            {held.map((l) => <button key={l.id} type="button" title={individual.get(l.id) ?? undefined}
              className="font-mono text-xs underline underline-offset-2" onClick={() => {
                setOpenId(l.id);
                requestAnimationFrame(() => document.getElementById(`voice-row-${l.id}`)?.scrollIntoView({ block: 'start' }));
              }}>{l.id}</button>)}
          </div>
        </div>
      )}
      {!onlyIndividual && <VoiceBulkApprove key={JSON.stringify([part, state, role])} project={project} part={vp} lines={lines} />}
      <div className="divide-y divide-ink-800 overflow-hidden rounded-lg border border-ink-800 bg-ink-900">
        {/* Filtered-out lines stay mounted (hidden) so unsaved notes are kept. */}
        {vp.lines.map((l) => (
          <div key={`${part}/${l.id}`} id={`voice-row-${l.id}`} className="scroll-mt-4" hidden={!lines.includes(l)}>
            <VoiceReview project={project} part={vp} line={l} open={openId === l.id} individualReason={individual.get(l.id) ?? undefined}
              onToggle={() => setOpenId(openId === l.id ? '' : l.id)} />
          </div>
        ))}
        {!lines.length && <div className="p-4"><Empty>Không có đoạn nào khớp bộ lọc.</Empty></div>}
      </div>
    </>
  );
}


function Outputs({ project, lib }: { project: string; lib: AssetLibrary }) {
  if (!lib.outputs.length) return <Empty>Chưa build timeline nào (tools/timeline/timeline_tool.py build).</Empty>;
  return (
    <ul className="divide-y divide-ink-800">
      {lib.outputs.map((o) => (
        <li key={o.file.path} className="flex flex-wrap items-center gap-4 py-2">
          <span className="w-12 font-mono text-xs">{o.part}</span>
          <span className="w-44 text-sm">{o.label_vi}</span>
          {o.note && <Badge tone="review">{o.note}</Badge>}
          <div className="flex-1">{o.file.media === 'audio' ? <MediaPreview project={project} file={o.file} /> : null}</div>
          <FileCell file={o.file} />
        </li>
      ))}
    </ul>
  );
}

function Documents({ lib }: { lib: AssetLibrary }) {
  if (!lib.documents.length) return <Empty>Không có tài liệu.</Empty>;
  return (
    <ul className="divide-y divide-ink-800">
      {lib.documents.map((d) => (
        <li key={d.path} className="flex items-center justify-between gap-3 py-1.5">
          <PathLink path={d.path} />
          <span className="text-[11px] text-ink-500">{formatBytes(d.bytes)}</span>
        </li>
      ))}
    </ul>
  );
}

function Untracked({ project, lib }: { project: string; lib: AssetLibrary }) {
  if (!lib.untracked.length) return <Empty>Mọi file media trong project đều đã được data ghi nhận.</Empty>;
  return (
    <>
      <p className="mb-3 text-xs text-ink-500">
        Các file media này nằm trong production/{project}/ nhưng chưa có trong data nào. Chúng vẫn được sync lên Drive (trang Đồng bộ), nhưng
        không gắn được với cảnh/quyền sử dụng. Đăng ký bằng: <code className="font-mono text-ink-300">python3 tools/studio/studio.py asset --episode {project} --id &lt;ID&gt; --path &lt;file&gt;</code>
      </p>
      <ul className="divide-y divide-ink-800">
        {lib.untracked.map((f) => (
          <li key={f.path} className="flex flex-wrap items-center gap-4 py-2">
            <MediaPreview project={project} file={f} />
            <PathLink path={f.path} />
            <span className="text-[11px] text-ink-500">{formatBytes(f.bytes)}</span>
          </li>
        ))}
      </ul>
    </>
  );
}

// ------------------------------------------------------------ page

export function AssetsPage() {
  const { id = '' } = useParams();
  const [params, setParams] = useSearchParams();
  const { data: lib, error, isLoading } = useAssets(id);
  if (isLoading) return <Spinner />;
  if (error || !lib) return <div className="p-6"><ErrorBox error={error ?? 'Không tải được asset'} /></div>;

  const voiceLines = lib.voice.reduce((n, p) => n + p.lines.length, 0);
  const tabs = [
    { key: 'registered', label: 'Đã đăng ký', n: lib.registered.length, body: <Registered project={id} lib={lib} /> },
    { key: 'images', label: 'Ảnh AI', n: lib.images.length, body: <Images project={id} lib={lib} /> },
    { key: 'sounds', label: 'Cue âm thanh', n: lib.sounds.length, body: <Sounds lib={lib} /> },
    { key: 'auditions', label: 'Audition', n: lib.casting.length, body: <CastingReview project={id} lib={lib} /> },
    { key: 'voice', label: 'Voice', n: voiceLines, body: <Voice project={id} lib={lib} /> },
    { key: 'outputs', label: 'Timeline & phụ đề', n: lib.outputs.length, body: <Outputs project={id} lib={lib} /> },
    { key: 'documents', label: 'Script & tài liệu', n: lib.documents.length, body: <Documents lib={lib} /> },
    { key: 'untracked', label: 'Chưa đăng ký', n: lib.untracked.length, body: <Untracked project={id} lib={lib} /> },
  ];
  const active = tabs.find((t) => t.key === params.get('tab')) ?? tabs[0];

  return (
    <div className="mx-auto max-w-7xl space-y-5 p-6">
      <header className="flex flex-wrap items-end justify-between gap-4">
        <div>
          <div className="text-xs text-ink-500">
            <Link to={`/projects/${id}`} className="hover:text-ink-100">
              {id}
            </Link>{' '}
            / Assets
          </div>
          <h1 className="mt-1 text-xl font-semibold">Assets của {id}</h1>
        </div>
        <dl className="flex flex-wrap gap-x-4 gap-y-1 text-xs">
          {[
            ['File trên máy', String(lib.totals.files)],
            ['Dung lượng', formatBytes(lib.totals.bytes)],
            ['Thiếu file', String(lib.totals.missing)],
            ['Chưa đăng ký', String(lib.totals.untracked)],
          ].map(([k, v]) => (
            <div key={k} className="flex gap-1">
              <dt className="text-ink-500">{k}</dt>
              <dd className={`font-semibold tabular-nums ${(k === 'Thiếu file' || k === 'Chưa đăng ký') && v !== '0' ? 'text-amber-300' : ''}`}>{v}</dd>
            </div>
          ))}
        </dl>
      </header>

      <nav className="flex flex-wrap gap-1 border-b border-ink-800">
        {tabs.map((t) => (
          <button
            key={t.key}
            onClick={() => setParams({ tab: t.key }, { replace: true })}
            className={`-mb-px border-b-2 px-3 py-2 text-sm ${t.key === active.key ? 'border-signal text-ink-100' : 'border-transparent text-ink-500 hover:text-ink-300'}`}
          >
            {t.label} <span className="ml-1 text-[11px] tabular-nums text-ink-500">{t.n}</span>
          </button>
        ))}
      </nav>

      {active.key === 'voice' || active.key === 'auditions' ? active.body : <Card>{active.body}</Card>}
    </div>
  );
}
