import type { VoiceLineView, VoicePartView, VoiceReviewUpdate } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { Link } from 'react-router';
import { ApiError, api, keys } from '../lib/api';
import { CASTING_LABEL, VOICE_STATE_LABEL, roleName } from '../lib/labels';
import { MediaPreview } from './Media';
import { Badge, ErrorBox, button, field, primaryButton } from './ui';

/** One script line: a compact row that opens into its review panel. Stays mounted so drafts survive collapsing. */
export function VoiceReview({ project, part, line, open, onToggle, individualReason }: {
  project: string; part: VoicePartView; line: VoiceLineView; open: boolean; onToggle: () => void; individualReason?: string;
}) {
  const qc = useQueryClient();
  const initial = () => ({
    revision: part.revision, script_revision: part.script_revision, cast_revision: part.cast_revision,
    take: line.takes.find((t) => t.current)?.take ?? line.takes.at(-1)?.take ?? 0,
    note: line.review.notes,
  });
  // Retain the opened revisions while editing: background SSE must not silently rebase a verdict.
  const [draft, setDraft] = useState(initial);
  const [listened, setListened] = useState(false);
  const [dirty, setDirty] = useState(false);
  const [copied, setCopied] = useState<string | null>(null);
  const copyText = async () => {
    try {
      await navigator.clipboard.writeText(line.text);
      setCopied('Đã chép');
    } catch {
      setCopied('Lỗi chép');
    }
    setTimeout(() => setCopied(null), 1500);
  };
  const selected = line.takes.find((t) => t.take === draft.take);
  const changed = draft.revision !== part.revision || draft.script_revision !== part.script_revision || draft.cast_revision !== part.cast_revision;
  const playable = Boolean(selected?.file && (selected.file.exists || selected.file.on_drive));
  const eligible = playable && selected?.matches_text && selected?.matches_cast && selected.status !== 'failed';
  const write = useMutation({
    mutationFn: (status: VoiceReviewUpdate['status']) => api.reviewVoice(project, part.part, line.id, {
      revision: draft.revision, script_revision: draft.script_revision, cast_revision: draft.cast_revision, status,
      ...(status === 'approved' ? { choose: draft.take } : {}),
      note: draft.note,
    }),
    onSuccess: (next) => {
      qc.setQueryData(keys.assets(project), next);
      qc.invalidateQueries({ queryKey: keys.project(project) });
      qc.invalidateQueries({ queryKey: keys.projects });
      const updated = next.voice.find((p) => p.part === part.part)!;
      setDraft((d) => ({ ...d, revision: updated.revision, script_revision: updated.script_revision, cast_revision: updated.cast_revision }));
      setListened(false);
      setDirty(false);
    },
    onError: (err) => {
      if (err instanceof ApiError && err.conflict) qc.invalidateQueries({ queryKey: keys.assets(project) });
    },
  });
  useEffect(() => {
    if (!dirty && !write.isPending) {
      setDraft(initial());
      setListened(false);
    }
  }, [part.revision, part.script_revision, part.cast_revision, dirty, write.isPending]);
  const disabled = write.isPending || changed;
  const tone = line.state === 'approved' ? 'done' : line.state === 'needs_retake' || line.state === 'stale' ? 'review' : 'info';

  return (
    <article className={individualReason ? 'border-l-2 border-amber-400 bg-amber-500/10' : open ? 'bg-ink-850' : undefined}>
      {/* Not a <button>: browsers do not let button text be selected, and the line must be copyable. */}
      <div onClick={() => { if (!window.getSelection()?.toString()) onToggle(); }}
        className="grid w-full cursor-pointer grid-cols-[minmax(0,1fr)_auto] items-center gap-x-4 gap-y-1 px-4 py-2.5 text-left hover:bg-ink-850 md:grid-cols-[9rem_minmax(0,1fr)_auto]">
        {/* Keyboard toggle; its click bubbles to the row. */}
        <button aria-expanded={open} className="col-span-2 text-left md:col-span-1">
          <span className="block truncate text-xs font-semibold">{roleName(line.role)}</span>
          <span className="block font-mono text-[10px] text-ink-500">{line.id}</span>
        </button>
        <span className={`cursor-text select-text text-sm ${open ? '' : 'truncate'}`}>{line.text}</span>
        <span className="flex items-center gap-3">
          <button className={`${button} text-[11px]`} aria-label={`Chép câu tiếng Anh ${line.id}`} title="Chép câu tiếng Anh"
            onClick={(e) => { e.stopPropagation(); void copyText(); }}>{copied ?? 'Chép'}</button>
          <span className="hidden w-16 truncate text-right text-xs text-ink-500 sm:inline" title={line.planned_provider === 'elevenlabs' ? `ElevenLabs ${line.planned_voice ?? ''}` : undefined}>{line.planned_voice_name ?? line.planned_voice ?? '—'}</span>
          <span className="w-24 text-right"><Badge tone={tone}>{VOICE_STATE_LABEL[line.state]}</Badge></span>
        </span>
        {individualReason && <span className="col-span-full text-xs text-amber-300">
          <strong>Cần nghe riêng:</strong> {individualReason}
        </span>}
      </div>

      {open && (
        <div className="space-y-3 px-4 pb-4 md:pl-[11rem]">
          {line.text_vi && <p className="text-xs text-ink-500">{line.text_vi}</p>}
          <p className="text-xs text-ink-300">
            Giọng dự kiến <strong>{line.planned_voice_name ?? line.planned_voice ?? 'chưa gán'}</strong>
            {line.planned_provider === 'elevenlabs' ? ' · ElevenLabs' : ' · Aryice'} ({CASTING_LABEL[line.casting_status]}){' · '}
            <Link className="text-sky-300 hover:underline" to={`/projects/${project}/assets?tab=auditions&role=${line.role}`}>Mở casting</Link>
          </p>

          {line.delivery && <p className="text-xs text-ink-300">Biểu cảm gửi đi (ElevenLabs): <span className="font-mono">{line.delivery}</span></p>}

          {!line.takes.length ? <p className="text-xs text-ink-500">Chưa có audio cho đoạn này.</p> : (
            <>
              <div className="flex flex-wrap items-center gap-3">
                <select aria-label={`Take ${line.id}`} className={`${field} max-w-full`} value={draft.take} disabled={disabled}
                  onChange={(e) => { setDraft({ ...draft, take: Number(e.target.value) }); setDirty(true); setListened(false); write.reset(); }}>
                  {line.takes.map((t) => (
                    <option key={t.take} value={t.take}>
                      Take {t.take} · {t.voice}{t.current ? ' · hiện dùng' : ''}{!t.matches_text ? ' · text cũ' : !t.matches_cast ? ' · giọng cũ' : t.status === 'failed' ? ' · lỗi' : ''}
                    </option>
                  ))}
                </select>
                {selected && line.redacted_preview && <span className="text-[11px] text-ink-500">Take gốc (đọc “redacted”)</span>}
                {selected && <MediaPreview key={selected.file?.path ?? selected.take} project={project} file={selected.file} onPlay={() => setListened(true)} />}
                {selected && <span className="text-[11px] text-ink-500">
                  {selected.duration_s == null ? '' : `${selected.duration_s.toFixed(1)} s · `}
                  khớp chữ {selected.text_match == null ? '—' : `${(selected.text_match * 100).toFixed(0)}%`}
                </span>}
              </div>
              {line.redacted_preview && (
                <div className="flex flex-wrap items-center gap-3">
                  <span className="text-xs font-semibold">Bản đã ghép tiếng nhiễu (take {line.redacted_preview.take})</span>
                  {/* The key changes with each part revision so a rebuilt file is reloaded. */}
                  <MediaPreview key={`${line.redacted_preview.file.path}:${line.redacted_preview.file.bytes}:${line.redacted_preview.stale}`}
                    project={project} file={line.redacted_preview.file}
                    onPlay={() => { if (!line.redacted_preview?.stale && line.redacted_preview?.take === draft.take) setListened(true); }} />
                  {line.redacted_preview.stale
                    ? <span className="text-[11px] text-amber-300">Bản ghép đã cũ, cần build lại timeline</span>
                    : line.redacted_preview.take !== draft.take && <span className="text-[11px] text-amber-300">Khác take đang chọn</span>}
                </div>
              )}
              {selected && !selected.matches_text && <p className="text-xs text-amber-300">Take dùng text cũ: chỉ nghe đối chiếu, không duyệt được.</p>}
              {selected && selected.matches_text && !selected.matches_cast && <p className="text-xs text-amber-300">Giọng hoặc phát âm không khớp casting đã chốt: không duyệt được.</p>}
              <textarea aria-label={`Ghi chú ${line.id}`} rows={2} className={`${field} block w-full`} placeholder="Ghi chú (bắt buộc nếu cần thu lại)"
                value={draft.note} disabled={disabled} onChange={(e) => { setDraft({ ...draft, note: e.target.value }); setDirty(true); write.reset(); }} />
              <div className="flex flex-wrap items-center gap-2">
                <button className={primaryButton} disabled={disabled || !eligible || !listened}
                  title={listened ? undefined : 'Bấm nghe take trước khi duyệt'} onClick={() => write.mutate('approved')}>
                  Duyệt take {selected?.take ?? ''}
                </button>
                <button className={`${button} text-amber-300`} disabled={disabled || !draft.note.trim()}
                  title="Chỉ ghi yêu cầu, không tự render" onClick={() => write.mutate('needs_retake')}>Cần thu lại</button>
                <button className={button} disabled={disabled} title="Lưu ghi chú và đưa đoạn này về chờ duyệt"
                  onClick={() => write.mutate('pending')}>Lưu ghi chú / bỏ duyệt</button>
                {eligible && !listened && <span className="text-xs text-ink-500">Nghe take để mở nút duyệt</span>}
                {write.isPending && <span className="text-xs text-ink-500">Đang lưu…</span>}
                {write.isSuccess && !changed && <span role="status" className="text-xs text-emerald-300">Đã lưu</span>}
              </div>
            </>
          )}
          {changed && <div className="flex flex-wrap items-center gap-2 text-xs text-amber-300">
            Dữ liệu vừa thay đổi. Ghi chú đang nhập sẽ được thay bằng bản đã lưu.
            <button className={button} onClick={() => { setDraft(initial()); setListened(false); setDirty(false); write.reset(); }}>Tải bản mới</button>
          </div>}
          {write.error && <ErrorBox error={write.error} />}
        </div>
      )}
    </article>
  );
}
