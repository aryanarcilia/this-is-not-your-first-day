import type { AssetLibrary, CastingRoleView, CastingUpdate } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { useSearchParams } from 'react-router';
import { ApiError, api, keys } from '../lib/api';
import { CASTING_LABEL, GENDER_LABEL, PLAN_LABEL, roleName } from '../lib/labels';
import { MediaPreview } from './Media';
import { Badge, ConfirmButton, ErrorBox, button, field, primaryButton } from './ui';

const NARRATOR = 'NARRATOR';
const VERDICTS = [['preferred', 'Ưu tiên'], ['acceptable', 'Dùng được'], ['rejected', 'Loại']] as const;
type Mutation = Omit<CastingUpdate, 'revision' | 'script_revisions' | 'role'>;

const castTone = (status: string) => (status === 'approved' ? 'done' : status === 'proposed' ? 'review' : 'draft');

function Section({ title, hint, children }: { title: string; hint?: string; children: React.ReactNode }) {
  return (
    <section className="border-t border-ink-800 px-5 py-4">
      <h3 className="mb-3 text-sm font-semibold" title={hint}>{title}</h3>
      {children}
    </section>
  );
}

/** Free-text editing keeps the revisions it was opened with, so a background change is never silently overwritten. */
function ProposalEditor({ lib, role, busy, save }: {
  lib: AssetLibrary; role: CastingRoleView; busy: boolean;
  save: (body: Mutation, opened: Pick<CastingUpdate, 'revision' | 'script_revisions'>) => Promise<unknown>;
}) {
  const initial = () => ({
    revision: lib.revisions.cast, scripts: lib.revisions.scripts,
    voice: role.voice ?? '', profile: role.profile_vi, rationale: role.rationale_vi,
    candidates: role.candidates.map((c) => `${c.voice} | ${c.rationale_vi}`).join('\n'),
  });
  const [draft, setDraft] = useState(initial);
  const [dirty, setDirty] = useState(false);
  const changed = draft.revision !== lib.revisions.cast || JSON.stringify(draft.scripts) !== JSON.stringify(lib.revisions.scripts);
  useEffect(() => {
    if (!dirty) setDraft(initial());
  }, [lib.revisions.cast, JSON.stringify(lib.revisions.scripts), dirty]);
  const edit = (patch: Partial<typeof draft>) => { setDraft({ ...draft, ...patch }); setDirty(true); };
  const area = `${field} mt-1 block w-full`;
  return (
    <details className="border-t border-ink-800 px-5 py-3">
      <summary className="cursor-pointer text-sm text-ink-300">Sửa hồ sơ, lý do và danh sách ứng viên{dirty ? ' · chưa lưu' : ''}</summary>
      <div className="mt-3 space-y-3 text-xs text-ink-500">
        <label className="block">Hồ sơ nhân vật
          <textarea aria-label={`Hồ sơ ${role.role}`} className={area} rows={3} value={draft.profile} onChange={(e) => edit({ profile: e.target.value })} />
        </label>
        <label className="block">Lý do đề xuất
          <textarea aria-label={`Lý do ${role.role}`} className={area} rows={3} value={draft.rationale} onChange={(e) => edit({ rationale: e.target.value })} />
        </label>
        <label className="block">Ứng viên, mỗi dòng “voice | lý do” (xoá dòng không xoá ứng viên đã lưu)
          <textarea aria-label={`Ứng viên ${role.role}`} className={`${area} font-mono`} rows={4} value={draft.candidates} onChange={(e) => edit({ candidates: e.target.value })} />
        </label>
        <div className="flex flex-wrap items-center gap-2">
          <select aria-label={`Giọng dự kiến ${role.role}`} className={field} value={draft.voice} onChange={(e) => edit({ voice: e.target.value })}>
            <option value="">Chọn giọng đề xuất</option>
            {lib.voice_catalog.map((v) => <option key={v.id} value={v.id}>{v.id} · {GENDER_LABEL[v.gender] ?? v.gender} · {v.description_vi}</option>)}
          </select>
          <button className={button} disabled={busy || changed || !draft.voice} onClick={() => {
            save({
              action: 'propose', voice: draft.voice, profile_vi: draft.profile, rationale_vi: draft.rationale,
              candidates: draft.candidates.split('\n').filter((s) => s.trim()).map((s) => {
                const [voice, ...why] = s.split('|'); return { voice: voice.trim(), rationale_vi: why.join('|').trim() };
              }),
            }, { revision: draft.revision, script_revisions: draft.scripts }).then(() => setDirty(false), () => {});
          }}>Lưu thay đổi</button>
          {role.status === 'approved' && <span className="text-amber-300">Lưu sẽ đưa vai này về “chờ chốt”.</span>}
        </div>
        {changed && <div className="text-amber-300">Dữ liệu vừa thay đổi.
          <button className={`${button} ml-2`} onClick={() => { setDraft(initial()); setDirty(false); }}>Tải bản mới (bỏ nội dung đang sửa)</button>
        </div>}
      </div>
    </details>
  );
}

function RoleDetail({ project, lib, role }: { project: string; lib: AssetLibrary; role: CastingRoleView }) {
  const qc = useQueryClient();
  const write = useMutation({
    mutationFn: ({ body, opened }: { body: Mutation; opened?: Pick<CastingUpdate, 'revision' | 'script_revisions'> }) =>
      api.setCasting(project, {
        ...body, role: role.role,
        ...(opened ?? { revision: lib.revisions.cast, script_revisions: lib.revisions.scripts }),
      }),
    onSuccess: (next) => {
      qc.setQueryData(keys.assets(project), next);
      qc.invalidateQueries({ queryKey: keys.project(project) });
      qc.invalidateQueries({ queryKey: keys.projects });
    },
    onError: (err) => {
      if (err instanceof ApiError && err.conflict) qc.invalidateQueries({ queryKey: keys.assets(project) });
    },
  });
  const send = (body: Mutation) => write.mutate({ body });
  const busy = write.isPending;
  const pool = lib.voice_catalog.map((v) => v.id);
  const info = (voice: string) => {
    const v = lib.voice_catalog.find((c) => c.id === voice);
    return v ? `${GENDER_LABEL[v.gender] ?? v.gender} · ${v.description_vi}` : '';
  };
  const usedBy = (voice: string) => lib.casting.filter((r) => r.role !== role.role && r.voice === voice).map((r) => roleName(r.role)).join(', ');
  const optionLabel = (voice: string) => `${voice} · ${info(voice)}${usedBy(voice) ? ` (đang dùng: ${usedBy(voice)})` : ''}`;
  const auditions = lib.auditions.filter((a) => a.role === role.role);
  const samples = auditions.flatMap((a) => a.results.map((r) => ({ ...r, audition: a })));
  const voices = [...new Set([...role.candidates.map((c) => c.voice), ...samples.map((s) => s.voice)])].filter((v) => pool.includes(v));
  // Finished batches already show up as samples below.
  const plans = lib.audition_plans.filter((p) => p.role === role.role && p.status !== 'completed');

  const [lineId, setLineId] = useState(role.lines[0]?.id ?? '');
  const [skipped, setSkipped] = useState<string[]>([]);
  const [played, setPlayed] = useState<string[]>([]);
  const [notes, setNotes] = useState<Record<string, string>>({});
  const [copied, setCopied] = useState('');
  const line = role.lines.find((l) => l.id === lineId) ?? role.lines[0];
  const batch = role.candidates.map((c) => c.voice).filter((v) => pool.includes(v) && !skipped.includes(v));
  const unused = pool.filter((v) => !voices.includes(v));
  // Voices already requested for this sentence and still waiting for audio: don't queue them twice.
  const queued = plans.filter((p) => p.status === 'approved' && p.line_id === line?.id).flatMap((p) => p.voices);
  const alreadyQueued = batch.length > 0 && batch.every((v) => queued.includes(v));
  const chosenSamples = samples.filter((s) => s.voice === role.voice);
  const chosenRejected = chosenSamples.length > 0 && chosenSamples.every((s) => s.verdict === 'rejected');
  const chosenHeard = chosenSamples.some((s) => s.verdict || played.includes(`${s.audition.id}/${s.voice}`));

  /** One click = create the sample batch and allow it. Audio is still produced by the assistant/CLI. */
  const requestSamples = async () => {
    try {
      const next = await write.mutateAsync({ body: { action: 'plan', line_id: line!.id, voices: batch } });
      const known = new Set(lib.audition_plans.map((p) => p.id));
      const plan = next.audition_plans.find((p) => p.role === role.role && !known.has(p.id));
      if (plan) await write.mutateAsync({
        body: { action: 'approve-plan', plan_id: plan.id },
        opened: { revision: next.revisions.cast, script_revisions: next.revisions.scripts },
      });
    } catch { /* shown through write.error; an unapproved batch keeps its "Cho phép tạo" button */ }
  };

  const sampleRow = (s: (typeof samples)[number]) => {
    const key = `${s.audition.id}/${s.voice}`;
    const heard = played.includes(key);
    const note = notes[key] ?? s.notes ?? '';
    return (
      <div key={key} className="mt-2 rounded-md bg-ink-900 p-3">
        <p className="mb-2 line-clamp-2 text-xs text-ink-500" title={s.audition.text}>“{s.audition.text}”</p>
        <div className="flex flex-wrap items-center gap-2">
          <MediaPreview project={project} file={s.file} onPlay={() => setPlayed((p) => [...p, key])} />
          {VERDICTS.map(([v, label]) => (
            <button key={v} aria-pressed={s.verdict === v} disabled={busy || !heard}
              title={heard ? undefined : 'Bấm nghe mẫu trước khi đánh giá'}
              className={`${button} ${s.verdict === v ? 'border-emerald-500 bg-emerald-500/15 text-emerald-300 disabled:opacity-100' : ''}`}
              onClick={() => send({ action: 'audition-verdict', audition_id: s.audition.id, voice: s.voice, verdict: v, listened: true, note })}>
              {label}
            </button>
          ))}
        </div>
        <input aria-label={`Ghi chú mẫu ${key}`} placeholder="Ghi chú (lưu cùng đánh giá)" className={`${field} mt-2 w-full`}
          value={note} onChange={(e) => setNotes({ ...notes, [key]: e.target.value })} />
      </div>
    );
  };

  return (
    <article className="min-w-0 overflow-hidden rounded-lg border border-ink-800 bg-ink-850">
      <header className="flex flex-wrap items-center justify-between gap-3 px-5 py-4">
        <div>
          <div className="flex items-center gap-2">
            <h2 className="text-lg font-semibold">{roleName(role.role)}</h2>
            <Badge tone={castTone(role.status)}>{CASTING_LABEL[role.status]}</Badge>
          </div>
          <p className="mt-0.5 text-xs text-ink-500">{role.lines.length} đoạn thoại · cảnh {role.scenes.join(', ')}</p>
        </div>
        <div className="flex items-center gap-3">
          <div className="text-right">
            <div className="text-[11px] text-ink-500">Giọng {role.status === 'approved' ? 'đã chốt' : 'đề xuất'}</div>
            <div className="text-lg font-semibold">{role.voice ?? '—'}</div>
          </div>
        </div>
      </header>

      {(busy || write.error) && <div className="px-5 pb-3">
        {busy && <span className="text-xs text-ink-500">Đang lưu…</span>}
        {write.error && !busy && <ErrorBox error={write.error} />}
      </div>}

      {role.role === NARRATOR && <p className="border-t border-ink-800 px-5 py-3 text-xs text-ink-500">Mặc định là orbit; có thể thử và đổi giọng dẫn như các vai khác.</p>}

      {(line || plans.length > 0) && (
        <Section title="① Tạo mẫu nghe thử">
          {line && <>
            <select aria-label={`Câu audition ${role.role}`} className={`${field} w-full`} value={line.id} onChange={(e) => setLineId(e.target.value)}>
              {role.lines.map((l) => <option key={l.id} value={l.id}>{l.id} · {l.text.length > 70 ? `${l.text.slice(0, 70)}…` : l.text}</option>)}
            </select>
            <blockquote className="mt-2 border-l-2 border-ink-700 pl-3">
              <p className="text-sm">{line.text}</p>
              {line.text_vi && <p className="mt-1 text-xs text-ink-500">{line.text_vi}</p>}
            </blockquote>
            <div className="mt-3 flex flex-wrap items-center gap-2">
              {role.candidates.filter((c) => pool.includes(c.voice)).map((c) => {
                const on = !skipped.includes(c.voice);
                return <button key={c.voice} aria-pressed={on} className={`${button} ${on ? 'border-sky-500/60 bg-sky-500/15 text-sky-200' : 'text-ink-500'}`}
                  onClick={() => setSkipped(on ? [...skipped, c.voice] : skipped.filter((v) => v !== c.voice))}>
                  {on ? '✓ ' : ''}{c.voice}
                </button>;
              })}
              <button className={`${primaryButton} ml-auto`} disabled={busy || !batch.length || alreadyQueued} onClick={requestSamples}>
                {alreadyQueued ? 'Đã yêu cầu, chờ tạo audio' : `Tạo ${batch.length} mẫu nghe thử`}
              </button>
            </div>
          </>}
          <div className="mt-3 space-y-2">
            {plans.map((p) => {
              const command = `python3 tools/voice/voice_tool.py audition --episode ${project} --plan ${p.id}`;
              return (
                <div key={p.id} className="rounded-md border border-ink-800 p-3">
                  <div className="flex flex-wrap items-center gap-2">
                    <Badge tone={p.status === 'failed' ? 'blocked' : p.status === 'approved' ? 'done' : 'review'}>{PLAN_LABEL[p.status]}</Badge>
                    <span className="text-sm">{p.voices.join(', ')}</span>
                    <span className="text-[11px] text-ink-500" title={`${p.id} · ${p.text}`}>câu {p.line_id}</span>
                    <span className="ml-auto flex gap-2">
                      {p.status === 'proposed' && <ConfirmButton key={lib.revisions.cast} className={primaryButton} disabled={busy}
                        confirm={`Bấm lần nữa: cho phép ${p.voices.length} mẫu`} onConfirm={() => send({ action: 'approve-plan', plan_id: p.id })}>
                        Cho phép tạo
                      </ConfirmButton>}
                      {p.status === 'approved' && <button className={button} title={command}
                        onClick={() => navigator.clipboard.writeText(command).then(() => setCopied(p.id))}>
                        {copied === p.id ? 'Đã copy' : 'Copy lệnh'}
                      </button>}
                    </span>
                  </div>
                  {p.status === 'approved' && <p className="mt-2 text-xs text-ink-500">Chưa có audio: nhắn trợ lý “chạy batch”, hoặc copy lệnh để tự chạy.</p>}
                  {p.status === 'rendering' && <p className="mt-2 text-xs text-amber-300">Đang chạy hoặc bị ngắt giữa chừng; mẫu đã tạo được giữ lại.</p>}
                </div>
              );
            })}
          </div>
        </Section>
      )}

        <Section title="② Nghe và chọn giọng" hint="Giới tính và mô tả lấy từ tài liệu Aryice, chưa phải kết quả nghe">
          {!voices.length && <p className="text-xs text-ink-500">Chưa có ứng viên. Thêm giọng bên dưới.</p>}
          <div className="space-y-2">
            {voices.map((v) => {
              const candidate = role.candidates.find((c) => c.voice === v);
              const chosen = role.voice === v;
              const own = samples.filter((s) => s.voice === v);
              return (
                <div key={v} className={`rounded-md border p-3 ${chosen ? 'border-sky-500/60 bg-sky-500/5' : 'border-ink-800'}`}>
                  <div className="flex items-start justify-between gap-3">
                    <div className="min-w-0">
                      <div><span className="font-semibold">{v}</span> <span className="ml-1 text-[11px] text-ink-500">{info(v)}</span></div>
                      {candidate?.rationale_vi && <p className="mt-0.5 text-xs text-ink-300">{candidate.rationale_vi}</p>}
                      {!own.length && <p className="mt-1 text-[11px] text-ink-500">Chưa có mẫu nghe</p>}
                    </div>
                    {chosen ? <span className="shrink-0 text-xs text-sky-300">✓ Đang dùng{usedBy(v) ? ` (chung với ${usedBy(v)})` : ''}</span> : usedBy(v) ? (
                      <span className="flex shrink-0 flex-col items-end gap-1">
                        <ConfirmButton key={`${role.status}-${lib.revisions.cast}`} className={button} disabled={busy}
                          confirm={`Bấm lần nữa: dùng chung với ${usedBy(v)}`}
                          onConfirm={() => send({ action: 'propose', voice: v, candidates: role.candidates, allow_shared: true })}>
                          Dùng giọng này
                        </ConfirmButton>
                        <span className="text-[11px] text-amber-300">Đang là giọng của {usedBy(v)}</span>
                      </span>
                    ) : (
                      <ConfirmButton key={`${role.status}-${lib.revisions.cast}`} className={`${button} shrink-0`} disabled={busy}
                        confirm={role.status === 'approved' ? 'Bỏ giọng đã chốt?' : undefined}
                        onConfirm={() => send({ action: 'propose', voice: v, candidates: role.candidates })}>
                        Dùng giọng này
                      </ConfirmButton>
                    )}
                  </div>
                  {own.map((s) => sampleRow(s))}
                </div>
              );
            })}
          </div>
          {unused.length > 0 && (
            <select aria-label={`Thêm ứng viên ${role.role}`} className={`${field} mt-3`} value="" disabled={busy}
              onChange={(e) => {
                const v = e.target.value;
                // Adding keeps the current proposal; an approved role would drop back to proposed.
                if (role.status === 'approved' && !window.confirm('Thêm ứng viên sẽ đưa vai này về “chờ chốt”. Tiếp tục?')) return;
                const current = role.voice ?? v;
                send({ action: 'propose', voice: current, candidates: [...role.candidates, { voice: v, rationale_vi: '' }] });
              }}>
              <option value="">+ Thêm giọng ứng viên…</option>
              {unused.map((v) => <option key={v} value={v} disabled={!role.voice && !!usedBy(v)}>{optionLabel(v)}</option>)}
            </select>
          )}
        </Section>

        <Section title="③ Chốt giọng cho vai">
          {!role.voice ? <p className="text-xs text-ink-500">Chọn một giọng ở bước ② trước.</p>
            : role.status === 'approved' ? (
              <p className="text-sm text-emerald-300">✓ Đã chốt <strong>{role.voice}</strong>. Muốn đổi, bấm “Dùng giọng này” ở giọng khác.</p>
            ) : (
              <div className="flex flex-wrap items-center justify-between gap-3">
                <p className={`text-xs ${chosenHeard && !chosenRejected ? 'text-ink-300' : 'text-amber-300'}`}>
                  {chosenRejected ? `⚠ Bạn đã đánh giá “Loại” cho giọng ${role.voice}.`
                    : chosenHeard ? `Giọng ${role.voice} sẽ được dùng khi render lời của vai này.`
                    : `⚠ Bạn chưa nghe thử giọng ${role.voice}.`}
                </p>
                <ConfirmButton key={`${role.voice}-${lib.revisions.cast}`} className={primaryButton} disabled={busy || role.status !== 'proposed'}
                  confirm={`Bấm lần nữa để chốt ${role.voice}`} onConfirm={() => send({ action: 'approve', voice: role.voice! })}>
                  Chốt giọng {role.voice}
                </ConfirmButton>
              </div>
            )}
        </Section>

      <ProposalEditor lib={lib} role={role} busy={busy}
        save={(body, opened) => write.mutateAsync({ body, opened })} />
    </article>
  );
}

export function CastingReview({ project, lib }: { project: string; lib: AssetLibrary }) {
  const [params, setParams] = useSearchParams();
  // Characters first; the narrator already has a default voice.
  const roles = [...lib.casting].sort((a, b) => Number(a.role === NARRATOR) - Number(b.role === NARRATOR) || b.lines.length - a.lines.length);
  const selected = roles.find((r) => r.role === params.get('role')) ?? roles[0];
  if (!selected) return <p className="text-sm text-ink-500">Chưa có script spine để lấy danh sách vai.</p>;
  const done = roles.filter((r) => r.status === 'approved').length;
  return (
    <div className="grid items-start gap-4 md:grid-cols-[15rem_minmax(0,1fr)]">
      <nav aria-label="Vai trong script" className="space-y-1 md:sticky md:top-4">
        <p className="px-1 pb-1 text-xs text-ink-500">Đã chốt {done}/{roles.length} vai</p>
        {roles.map((r) => (
          <button key={r.role} aria-current={r === selected} onClick={() => setParams({ tab: 'auditions', role: r.role }, { replace: true })}
            className={`block w-full rounded-md border px-3 py-2 text-left ${r === selected ? 'border-sky-500/60 bg-ink-800' : 'border-transparent hover:bg-ink-850'}`}>
            <span className="flex items-center justify-between gap-2">
              <span className="truncate text-sm font-medium">{roleName(r.role)}</span>
              <span aria-label={CASTING_LABEL[r.status]} title={CASTING_LABEL[r.status]}
                className={`text-[10px] ${r.status === 'approved' ? 'text-emerald-300' : r.status === 'proposed' ? 'text-amber-300' : 'text-ink-500'}`}>
                {r.status === 'approved' ? '✓' : r.status === 'proposed' ? '●' : '○'}
              </span>
            </span>
            <span className="text-xs text-ink-500">{r.voice ?? 'chưa gán'} · {r.lines.length} đoạn</span>
          </button>
        ))}
      </nav>
      {/* All roles stay mounted so unsaved input survives switching between them. */}
      {roles.map((r) => <div key={r.role} className="min-w-0" hidden={r !== selected}><RoleDetail project={project} lib={lib} role={r} /></div>)}
    </div>
  );
}
