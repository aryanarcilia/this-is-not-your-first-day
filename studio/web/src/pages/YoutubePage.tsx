import type { YoutubeAction, YoutubeCheckStatus, YoutubeHandoffFiles, YoutubeLocalization, YoutubeReport, YoutubeThumbCandidate } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link, useParams } from 'react-router';
import { Badge, Card, ConfirmButton, ErrorBox, PathLink, Spinner, button, field, primaryButton } from '../components/ui';
import { ApiError, api, keys, mediaUrl, useYoutube } from '../lib/api';
import { timeAgo } from '../lib/labels';

/** An action without the fields the page fills in (distributes over the union). */
type ActionBody = YoutubeAction extends infer A ? (A extends YoutubeAction ? Omit<A, 'video' | 'revision'> : never) : never;

const CHECK_TONE: Record<YoutubeCheckStatus, string> = { pass: 'done', warn: 'review', needs_creator: 'todo', fail: 'blocker' };
const CHECK_LABEL: Record<YoutubeCheckStatus, string> = { pass: 'Đạt', warn: 'Lưu ý', needs_creator: 'Chờ bạn', fail: 'Lỗi' };
const GATE_LABEL: Record<string, string> = {
  not_run: 'Chưa chạy gate',
  blocked: 'Bị chặn',
  needs_creator: 'Chờ quyết định',
  ready_for_publish_approval: 'Đạt gate, chờ duyệt đăng',
};
const GATE_TONE: Record<string, string> = { not_run: 'info', blocked: 'blocker', needs_creator: 'review', ready_for_publish_approval: 'done' };
const KIND_LABEL: Record<string, string> = {
  'by-sa': 'CC BY-SA', by: 'CC BY', generated: 'Ảnh AI', 'site-credit': 'Không license rõ', free: 'Tự do / không bắt buộc ghi công',
};
const SCHEDULE_LABEL: Record<string, string> = {
  proposed: 'Đề xuất', confirmed: 'Đã chốt', scheduled: 'Đã đặt lịch trên YouTube', published: 'Đã public', cancelled: 'Đã huỷ',
};

function useAct(id: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: YoutubeAction) => api.youtube(id, body),
    onSuccess: (data) => qc.setQueryData(keys.youtube(id), data),
    onError: (err) => {
      if (err instanceof ApiError && err.conflict) qc.invalidateQueries({ queryKey: keys.youtube(id) });
    },
  });
}

function CopyField({ label, value, rows = 2, note }: { label: string; value: string; rows?: number; note?: string }) {
  const [done, setDone] = useState(false);
  return (
    <div className="space-y-1">
      <div className="flex items-center justify-between gap-2">
        <span className="text-xs font-semibold text-ink-300">{label}</span>
        <span className="flex items-center gap-2 text-[11px] text-ink-500">
          {note}
          <button className={button} onClick={() => navigator.clipboard.writeText(value).then(() => (setDone(true), setTimeout(() => setDone(false), 1500)))}>
            {done ? 'Đã chép' : 'Sao chép'}
          </button>
        </span>
      </div>
      <textarea readOnly rows={rows} value={value} className={`${field} w-full font-mono leading-relaxed`} />
    </div>
  );
}

const CAND_KIND: Record<YoutubeThumbCandidate['kind'], string> = { mock: 'Ảnh mẫu', layer: 'Lớp ảnh AI', composed: 'Thumbnail đã ghép' };

function PairCard({ id, pair, title, candidates, busy, onSelect }: {
  id: string;
  pair: YoutubeReport['videos'][string]['record']['package']['pairs'][number];
  title?: string;
  candidates: YoutubeThumbCandidate[];
  busy: boolean;
  onSelect: () => void;
}) {
  return (
    <div className={`space-y-2 rounded border p-3 ${pair.status === 'selected' ? 'border-emerald-600' : 'border-ink-700'}`}>
      <div className="flex items-center justify-between">
        <span className="font-mono text-xs">{pair.id} · {pair.title_id}</span>
        {pair.status === 'selected' && <Badge tone="done">Đã chọn</Badge>}
        {pair.status === 'rejected' && <Badge tone="muted">Đã loại</Badge>}
      </div>
      <div className="text-base font-semibold">{title}</div>
      <div className="whitespace-pre-line font-mono text-xs text-red-300">{pair.overlay}</div>
      <p className="text-xs text-ink-300">{pair.concept_vi}</p>
      <p className="text-[11px] text-ink-500">Lời hứa: {pair.honesty_vi}</p>
      {candidates.length > 0 && (
        <div className="space-y-3 border-t border-ink-700 pt-2">
          {candidates.map((c) => (
            <div key={c.kind + c.label} className="space-y-1">
              <div className="flex flex-wrap items-center gap-2 text-xs">
                <Badge tone="info">{CAND_KIND[c.kind]}</Badge>
                <span className="font-mono">{c.label}</span>
                <span className="text-ink-500">· {c.status}</span>
              </div>
              {c.path ? (
                <div className="flex flex-wrap items-end gap-3">
                  <a href={mediaUrl(id, c.path)} target="_blank" rel="noreferrer">
                    <img src={mediaUrl(id, c.path)} alt={c.label} className="w-[560px] max-w-full rounded border border-ink-700" />
                  </a>
                  <div className="space-y-1">
                    <img src={mediaUrl(id, c.small_path ?? c.path)} alt={`${c.label} 320`} className="h-[90px] w-[160px] rounded border border-ink-700" />
                    <img src={mediaUrl(id, c.small_path ?? c.path)} alt={`${c.label} 320 full`} className="h-[180px] w-[320px] rounded border border-ink-700" />
                    <div className="text-[11px] text-ink-500">Cỡ 320×180 và 160×90 (như trên điện thoại)</div>
                  </div>
                </div>
              ) : (
                <div className="text-xs text-ink-500">Chưa có ảnh{c.kind === 'layer' && c.status === 'draft' ? ' — prompt chờ bạn duyệt trong chat (chưa gọi gateway)' : ''}</div>
              )}
              <p className="text-[11px] text-ink-400">{c.note_vi}</p>
              {c.prompt && (
                <details>
                  <summary className="cursor-pointer text-[11px] text-ink-300">Prompt</summary>
                  <p className="mt-1 whitespace-pre-wrap font-mono text-[11px] text-ink-400">{c.prompt}</p>
                </details>
              )}
              {c.path && <PathLink path={c.path} />}
            </div>
          ))}
        </div>
      )}
      {pair.status === 'candidate' && (
        <ConfirmButton confirm="Bấm lần nữa để chọn" className={primaryButton} disabled={busy} onConfirm={onSelect}>
          Chọn cặp này
        </ConfirmButton>
      )}
    </div>
  );
}

const gb = (n: number) => (n >= 1024 ** 3 ? `${(n / 1024 ** 3).toFixed(2)} GB` : n >= 1024 ** 2 ? `${(n / 1024 ** 2).toFixed(1)} MB` : `${Math.max(1, Math.round(n / 1024))} KB`);

function LocalizationsCard({ vid, locs }: { vid: string; locs: YoutubeLocalization[] | undefined }) {
  if (!locs || !locs.length) return null;
  const tone = { pass: 'done', warn: 'review', fail: 'blocker' } as const;
  const label = { pass: 'Đạt', warn: 'Lưu ý', fail: 'Lỗi' } as const;
  return (
    <Card title={`Ngôn ngữ khác ${vid}: tiêu đề, mô tả, phụ đề (${locs.length})`}>
      <p className="mb-3 text-xs text-ink-400">
        Người upload dán ở YouTube Studio → Phụ đề → Thêm ngôn ngữ. Credit trong mô tả dịch giữ nguyên tiếng Anh. Thumbnail dùng chung.
      </p>
      <div className="space-y-4">
        {locs.map((l) => (
          <div key={l.lang} className="rounded border border-ink-800 p-3">
            <div className="mb-2 flex flex-wrap items-center gap-2 text-sm">
              <Badge tone={tone[l.check]}>{label[l.check]}</Badge>
              <span className="font-mono text-xs text-ink-500">{l.lang}</span>
              <span>{l.name_vi}</span>
              <span className="text-xs text-ink-500">({l.youtube_name}) · {l.status === 'ready' ? 'bản dịch xong' : 'nháp'} · phụ đề {l.subtitle.cues} cue · mô tả {l.description_chars}/5000</span>
              {l.subtitle.path && <PathLink path={l.subtitle.path} />}
            </div>
            {[...l.problems, ...l.warnings].length > 0 && (
              <ul className="mb-2 list-disc pl-5 text-xs text-amber-300">{[...l.problems, ...l.warnings].map((p) => <li key={p}>{p}</li>)}</ul>
            )}
            <CopyField label="Tiêu đề" value={l.title} rows={1} />
            <CopyField label="Mô tả" value={l.description} rows={8} />
          </div>
        ))}
      </div>
    </Card>
  );
}

function HandoffFilesCard({ id, vid, files, ready, problems, busy, pending, onMake, onZip }: {
  id: string;
  vid: string;
  files: YoutubeHandoffFiles | undefined;
  ready: boolean;
  problems: string[];
  busy: boolean;
  pending: boolean;
  onMake: () => void;
  onZip: () => void;
}) {
  if (!files) return null;
  const zip = files.zip;
  const lowSpace = files.free_bytes !== null && files.free_bytes - files.total_bytes < 1024 ** 3;
  return (
    <Card
      title={`Thư mục bàn giao ${vid} (${ready ? 'sẵn sàng' : 'chưa sẵn sàng'})`}
      actions={
        <>
          <button className={button} disabled={busy} onClick={onMake}>Tạo lại gói bàn giao</button>
          <ConfirmButton confirm={zip ? 'Bấm lần nữa: nén lại (ghi đè zip cũ)' : 'Bấm lần nữa để nén'} className={primaryButton}
            disabled={busy || !files.files.length || lowSpace} onConfirm={onZip}>
            {pending ? 'Đang nén… (vài phút với video lớn)' : zip ? 'Nén lại thành ZIP' : 'Nén thành 1 file ZIP'}
          </ConfirmButton>
        </>
      }
    >
      <div className="space-y-3 text-sm">
        <div className="flex flex-wrap items-center gap-2">
          <PathLink path={files.folder} />
          <span className="text-xs text-ink-500">{files.files.length} file · {gb(files.total_bytes)}{files.free_bytes !== null ? ` · ổ còn trống ${gb(files.free_bytes)}` : ''}</span>
        </div>
        {!ready && problems.length > 0 && (
          <ul className="list-disc pl-5 text-xs text-amber-300">{problems.map((p) => <li key={p}>{p}</li>)}</ul>
        )}
        {files.files.length ? (
          <table className="w-full text-xs">
            <thead className="text-left text-ink-500">
              <tr><th className="py-1">File</th><th>Dung lượng</th><th>Cập nhật</th><th /></tr>
            </thead>
            <tbody className="divide-y divide-ink-800">
              {files.files.map((f) => (
                <tr key={f.name}>
                  <td className="py-1 font-mono">{f.name}</td>
                  <td>{gb(f.bytes)}</td>
                  <td className="text-ink-400">{timeAgo(f.modified_at)}</td>
                  <td className="text-right">
                    {f.name === 'index.html' ? (
                      <a className="text-sky-300 hover:underline" href={`/api/projects/${id}/youtube/handoff/${vid}`} target="_blank" rel="noreferrer">Mở</a>
                    ) : /\.(jpe?g|png)$/i.test(f.name) ? (
                      <a className="text-sky-300 hover:underline" href={mediaUrl(id, f.path)} target="_blank" rel="noreferrer">Xem</a>
                    ) : null}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        ) : (
          <p className="text-xs text-ink-500">Chưa có file. Bấm “Tạo lại gói bàn giao”.</p>
        )}
        {lowSpace && <p className="text-xs text-red-300">Ổ không đủ chỗ để nén (cần ~{gb(files.total_bytes)} và giữ lại 1 GB).</p>}
        <div className="rounded border border-ink-700 p-2">
          <div className="mb-1 text-xs font-semibold">File ZIP để gửi người upload</div>
          {zip ? (
            <div className="space-y-1 text-xs">
              <div className="flex flex-wrap items-center gap-2">
                <span className="font-mono">{zip.name}</span>
                <span className="text-ink-400">{gb(zip.bytes)} · nén {timeAgo(zip.created_at)}</span>
                {zip.stale_vi.length ? <Badge tone="review">Cũ: nén lại</Badge> : <Badge tone="done">Khớp thư mục</Badge>}
                <a className="text-sky-300 hover:underline" href={`/api/projects/${id}/youtube/handoff/${vid}/zip`}>Tải về</a>
              </div>
              {zip.stale_vi.length > 0 && <div className="text-amber-300">{zip.stale_vi.join('; ')}</div>}
              <PathLink path={zip.path} />
            </div>
          ) : (
            <p className="text-xs text-ink-500">Chưa nén. Video giữ nguyên (không nén lại), file ZIP lớn gần bằng cả thư mục.</p>
          )}
        </div>
      </div>
    </Card>
  );
}

export function YoutubePage() {
  const { id = '' } = useParams();
  const { data, error, isLoading } = useYoutube(id);
  const act = useAct(id);
  const [videoId, setVideoId] = useState<string | null>(null);
  const [url, setUrl] = useState('');
  const [publishedAt, setPublishedAt] = useState('');
  const [onlyProblems, setOnlyProblems] = useState(true);
  if (isLoading) return <Spinner />;
  if (error || !data) return <div className="p-6"><ErrorBox error={error ?? 'Không tải được dữ liệu YouTube'} /></div>;
  const vids = Object.keys(data.videos);
  if (!vids.length) {
    return (
      <div className="mx-auto max-w-4xl space-y-4 p-6">
        <h1 className="font-mono text-2xl font-semibold">{id} · YouTube</h1>
        <p className="text-sm text-ink-300">
          Chưa có gói YouTube. Gói được tạo sau khi user duyệt draft CapCut chứa part cuối của video (skill scp-youtube-packaging):
          <code className="ml-1">python3 tools/youtube/youtube_tool.py init --episode {id}</code>
        </p>
      </div>
    );
  }
  const vid = videoId && data.videos[videoId] ? videoId : vids[0];
  const v = data.videos[vid];
  const rec = v.record;
  const live = v.live;
  const rev = data.revision;
  const run = (body: ActionBody) => act.mutate({ ...body, video: vid, revision: rev } as YoutubeAction);
  const pkg = rec.package;
  const active = [...rec.schedule].reverse().find((e) => e.status !== 'cancelled') ?? null;
  const unverified = live.checks.find((c) => c.id === 'unverified-licence' && c.status === 'needs_creator')?.asset_ids ?? [];
  const problemIds = new Set(live.checks.filter((c) => c.status !== 'pass').flatMap((c) => c.asset_ids ?? []));
  const credits = onlyProblems ? live.credits.filter((c) => problemIds.has(c.asset_id) || c.kind === 'by-sa' || c.kind === 'by') : live.credits;
  const decided = (d: { value: boolean | null; by: string | null }) =>
    d.by === 'user' ? (d.value ? 'Có' : 'Không') + ' (bạn chốt)' : d.value === null ? 'Chưa chốt' : `Đề xuất: ${d.value ? 'Có' : 'Không'}`;

  return (
    <div className="mx-auto max-w-6xl space-y-5 p-6">
      <header className="flex flex-wrap items-center gap-3">
        <h1 className="font-mono text-2xl font-semibold">
          <Link to={`/projects/${id}`} className="hover:underline">{id}</Link> · YouTube
        </h1>
        {vids.length > 1 && (
          <select className={field} value={vid} onChange={(e) => setVideoId(e.target.value)}>
            {vids.map((x) => <option key={x}>{x}</option>)}
          </select>
        )}
        <Badge tone={GATE_TONE[live.status]}>Kiểm tra hiện tại: {GATE_LABEL[live.status]}</Badge>
        <Badge tone={GATE_TONE[rec.gate.status]}>Gate đã ghi: {GATE_LABEL[rec.gate.status]} · {timeAgo(rec.gate.checked_at)}</Badge>
        <span className="ml-auto font-mono text-[11px] text-ink-500">rev {rev}</span>
      </header>
      <p className="text-xs text-ink-500">
        Trang này không upload, không đặt lịch, không public trên YouTube. Mọi nút chỉ ghi quyết định của bạn vào
        <code className="mx-1">data/youtube.json</code>.
      </p>
      {act.error && <ErrorBox error={act.error} />}

      <Card
        title={`Kiểm tra (${live.checks.filter((c) => c.status !== 'pass').length} mục chưa đạt)`}
        actions={
          <>
            <button className={button} disabled={act.isPending} onClick={() => run({ action: 'gate' })} title="Băm export, đối chiếu spans/SRT/thumbnail/credit, ghi kết quả">
              Chạy final gate
            </button>
            <button className={button} disabled={act.isPending} onClick={() => run({ action: 'handoff' })}>Tạo gói bàn giao</button>
            {rec.handoff.path && (
              <a className={button} href={`/api/projects/${id}/youtube/handoff/${vid}`} target="_blank" rel="noreferrer">
                Mở bàn giao ({rec.handoff.ready ? 'sẵn sàng' : 'chưa sẵn sàng'})
              </a>
            )}
          </>
        }
      >
        <ul className="divide-y divide-ink-800">
          {live.checks.map((c) => (
            <li key={c.id} className="flex gap-3 py-2">
              <div className="w-20 shrink-0"><Badge tone={CHECK_TONE[c.status]}>{CHECK_LABEL[c.status]}</Badge></div>
              <div className="min-w-0 text-sm">
                <span className="mr-2 font-mono text-[11px] text-ink-500">{c.id}</span>
                {c.detail_vi}
                {c.status !== 'pass' && c.asset_ids && c.asset_ids.length > 0 && (
                  <div className="mt-0.5 font-mono text-[11px] text-ink-500">{c.asset_ids.join(', ')}</div>
                )}
              </div>
            </li>
          ))}
        </ul>
        {rec.handoff.path && <div className="mt-2"><PathLink path={rec.handoff.path} /> · {timeAgo(rec.handoff.generated_at)}</div>}
      </Card>

      <HandoffFilesCard id={id} vid={vid} files={v.handoff_files} ready={rec.handoff.ready} problems={v.handoff_problems_vi}
        busy={act.isPending} pending={act.isPending && act.variables?.action === 'handoff-zip'}
        onMake={() => run({ action: 'handoff' })} onZip={() => run({ action: 'handoff-zip' })} />

      <LocalizationsCard vid={vid} locs={live.localizations} />

      <Card title={`Cặp title + thumbnail (${pkg.status === 'selected' ? 'đã chọn' : 'chờ chọn'})`}>
        <div className="space-y-3">
          {[...pkg.pairs].filter((p) => p.status !== 'rejected').map((p) => (
            <PairCard key={p.id} id={id} pair={p} title={pkg.titles.find((x) => x.id === p.title_id)?.text}
              candidates={live.thumbnail_candidates?.find((c) => c.pair === p.id)?.items ?? []}
              busy={act.isPending} onSelect={() => run({ action: 'select', pair: p.id, user_said: `Studio: chọn ${p.id}` })} />
          ))}
        </div>
        {pkg.pairs.some((p) => p.status === 'rejected') && (
          <details className="mt-3">
            <summary className="cursor-pointer text-xs text-ink-300">Cặp đã loại ({pkg.pairs.filter((p) => p.status === 'rejected').length})</summary>
            <div className="mt-2 space-y-3 opacity-70">
              {pkg.pairs.filter((p) => p.status === 'rejected').map((p) => (
                <PairCard key={p.id} id={id} pair={p} title={pkg.titles.find((x) => x.id === p.title_id)?.text}
                  candidates={live.thumbnail_candidates?.find((c) => c.pair === p.id)?.items ?? []} busy onSelect={() => undefined} />
              ))}
            </div>
          </details>
        )}
        <details className="mt-3">
          <summary className="cursor-pointer text-xs text-ink-300">Tất cả hướng title ({pkg.titles.length})</summary>
          <ul className="mt-2 space-y-1 text-xs">
            {pkg.titles.map((t) => (
              <li key={t.id}><span className="font-mono text-ink-500">{t.id}</span> {t.text} <span className="text-ink-500">— {t.promise_vi}</span></li>
            ))}
          </ul>
        </details>
        {live.thumbnail && (
          <div className="mt-4 flex flex-wrap items-end gap-4">
            <img src={mediaUrl(id, live.thumbnail.path)} alt="thumbnail" className="w-[480px] max-w-full rounded" />
            <img src={mediaUrl(id, live.thumbnail.path)} alt="thumbnail 320" className="h-[180px] w-[320px] rounded" />
            <div className="space-y-2 text-xs text-ink-300">
              <div>{live.thumbnail.width}×{live.thumbnail.height} · {Math.round(live.thumbnail.bytes / 1024)} KB</div>
              <div>Kiểm cỡ nhỏ: {pkg.thumbnail.mobile_qa ? `${pkg.thumbnail.mobile_qa.result} · ${pkg.thumbnail.mobile_qa.note_vi}` : 'chưa'}</div>
              <div className="flex gap-2">
                <button className={button} onClick={() => run({ action: 'thumbnail-qa', result: 'pass', note_vi: 'Studio: đọc rõ ở 320×180' })}>Đọc rõ ở cỡ nhỏ</button>
                <button className={button} onClick={() => run({ action: 'thumbnail-qa', result: 'fail', note_vi: 'Studio: khó đọc ở 320×180' })}>Khó đọc</button>
              </div>
            </div>
          </div>
        )}
      </Card>

      <Card title="Nội dung copy vào YouTube">
        <div className="space-y-3">
          <CopyField label="Tiêu đề" value={v.title || '(chưa chọn cặp)'} />
          <CopyField label="Mô tả (gồm chương + credit)" value={live.description} rows={16} note={`${live.description_chars}/5000 ký tự`} />
          <CopyField label="Tags" value={pkg.tags.join(', ')} />
          {pkg.pinned_comment && <CopyField label="Bình luận ghim (credit chi tiết)" value={pkg.pinned_comment} rows={10} note={`${pkg.pinned_comment.length} ký tự`} />}
        </div>
      </Card>

      <div className="grid gap-5 lg:grid-cols-2">
        <Card title="Cài đặt khi upload">
          {(['made_for_kids', 'ai_disclosure'] as const).map((key) => (
            <div key={key} className="flex flex-wrap items-center justify-between gap-2 py-1.5 text-sm">
              <span>{key === 'made_for_kids' ? 'Dành cho trẻ em' : 'Khai báo AI (Altered or synthetic content)'}</span>
              <span className="flex items-center gap-2">
                <span className="text-xs text-ink-300">{decided(rec.upload_settings[key])}</span>
                <button className={button} onClick={() => run({ action: 'settings', [key]: true, user_said: `Studio: ${key} = Có` } as any)}>Có</button>
                <button className={button} onClick={() => run({ action: 'settings', [key]: false, user_said: `Studio: ${key} = Không` } as any)}>Không</button>
              </span>
            </div>
          ))}
          <div className="mt-2 text-xs text-ink-500">Ngôn ngữ: {rec.upload_settings.language} · Danh mục: {rec.upload_settings.category}</div>
        </Card>

        <Card title="Lịch đăng (chỉ ghi cục bộ)">
          <div className="text-sm">{v.schedule_label}</div>
          {active && (
            <div className="mt-2 space-y-2">
              <div className="flex flex-wrap items-center gap-2">
                <Badge tone={active.status === 'proposed' ? 'review' : 'done'}>{SCHEDULE_LABEL[active.status]}</Badge>
                <span className="text-xs text-ink-500">{active.reason_vi}</span>
              </div>
              <div className="flex flex-wrap gap-2">
                {active.status === 'proposed' && (
                  <ConfirmButton confirm="Bấm lần nữa để chốt" className={primaryButton}
                    onConfirm={() => run({ action: 'schedule-record', status: 'confirmed', reason_vi: 'Chốt ngày đề xuất', user_said: 'Studio: chốt lịch' })}>Chốt lịch này</ConfirmButton>
                )}
                {active.status === 'confirmed' && (
                  <button className={button} onClick={() => run({ action: 'schedule-record', status: 'scheduled', reason_vi: 'Người upload đã đặt lịch trên YouTube', user_said: 'Studio: đã đặt lịch' })}>
                    Đã đặt lịch trên YouTube
                  </button>
                )}
                {active.status === 'scheduled' && (
                  <span className="flex gap-2">
                    <input className={field} placeholder="2026-12-19T22:00+07:00" value={publishedAt} onChange={(e) => setPublishedAt(e.target.value)} />
                    <button className={button} disabled={!publishedAt} onClick={() => run({ action: 'schedule-record', status: 'published', actual_published_at: publishedAt, reason_vi: 'Đã public', user_said: 'Studio: đã public' })}>
                      Ghi đã public
                    </button>
                  </span>
                )}
              </div>
              <p className="text-[11px] text-ink-500">Đổi ngày: nhờ trợ lý chạy <code>youtube_tool.py schedule plan --reschedule</code> (giữ lịch cũ trong lịch sử).</p>
            </div>
          )}
        </Card>
      </div>

      <Card title={`Bản quyền & credit (${live.credits.length} asset)`}
        actions={<label className="flex items-center gap-1 text-xs"><input type="checkbox" checked={onlyProblems} onChange={(e) => setOnlyProblems(e.target.checked)} /> Chỉ asset cần ghi công / có vấn đề</label>}>
        {unverified.length > 0 && (
          <div className="mb-3 flex flex-wrap items-center gap-2 rounded border border-amber-600/40 bg-amber-500/10 p-2 text-xs">
            <span>{unverified.length} asset không có license rõ ràng: {unverified.join(', ')}</span>
            <ConfirmButton confirm="Bấm lần nữa: chấp nhận rủi ro" className={button}
              onConfirm={() => run({ action: 'risk', asset_ids: unverified, decision_vi: 'Chấp nhận rủi ro license (Studio)', user_said: 'Studio: chấp nhận rủi ro' })}>
              Chấp nhận rủi ro
            </ConfirmButton>
          </div>
        )}
        <div className="max-h-[480px] overflow-y-auto">
          <table className="w-full text-xs">
            <thead className="text-left text-ink-500">
              <tr><th className="py-1">Asset</th><th>Loại</th><th>License</th><th>Tác giả</th><th>Trạng thái</th><th>Thấy trong</th></tr>
            </thead>
            <tbody className="divide-y divide-ink-800">
              {credits.map((c) => (
                <tr key={c.asset_id} className={problemIds.has(c.asset_id) ? 'text-amber-200' : ''}>
                  <td className="py-1 font-mono">{c.asset_id}{c.via && <span className="text-ink-500"> ← {c.via}</span>}</td>
                  <td>{KIND_LABEL[c.kind]}</td>
                  <td className="max-w-[220px] truncate" title={c.license ?? ''}>{c.license}</td>
                  <td>{c.creators.join(', ') || '—'}</td>
                  <td>{c.status}</td>
                  <td className="text-ink-500">{c.evidence.length ? [...new Set(c.evidence.map((e) => e.split(':')[0]))].join(', ') : 'không phát hiện'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {rec.rights.risk_acceptances.length > 0 && (
          <div className="mt-3 space-y-1 text-[11px] text-ink-500">
            {rec.rights.risk_acceptances.map((r, i) => (
              <div key={i}>Chấp nhận rủi ro {timeAgo(r.at)}: {r.asset_ids.join(', ')} — “{r.user_said}”</div>
            ))}
          </div>
        )}
      </Card>

      <div className="grid gap-5 lg:grid-cols-2">
        <Card title="Duyệt đăng">
          {rec.publication_approval.status === 'approved' ? (
            <p className="text-sm">Đã duyệt đăng export <code>{rec.publication_approval.video_sha256?.slice(0, 12)}</code> · {timeAgo(rec.publication_approval.at)}</p>
          ) : (
            <ConfirmButton confirm="Bấm lần nữa: duyệt đăng đúng export này" className={primaryButton}
              disabled={rec.gate.status !== 'ready_for_publish_approval'}
              onConfirm={() => run({ action: 'approve-publication', user_said: 'Studio: duyệt đăng' })}>
              Duyệt đăng export đã gate
            </ConfirmButton>
          )}
          <p className="mt-2 text-[11px] text-ink-500">Chỉ bật khi gate đã ghi = đạt. Export đổi thì duyệt cũ tự huỷ.</p>
        </Card>
        <Card title="Ghi nhận đã upload">
          {rec.upload.status === 'uploaded' ? (
            <p className="text-sm">
              Đã upload: <a className="text-sky-300 hover:underline" href={rec.upload.youtube_url!} target="_blank" rel="noreferrer">{rec.upload.youtube_url}</a>
              <span className="ml-2 text-xs text-ink-500">ghi {timeAgo(rec.upload.recorded_at)} (không có nghĩa là đã public)</span>
            </p>
          ) : (
            <div className="flex gap-2">
              <input className={`${field} flex-1`} placeholder="https://youtu.be/…" value={url} onChange={(e) => setUrl(e.target.value)} />
              <button className={button} disabled={!url} onClick={() => run({ action: 'record-upload', url, user_said: 'Studio: đã upload' })}>Ghi link</button>
            </div>
          )}
        </Card>
      </div>
    </div>
  );
}
