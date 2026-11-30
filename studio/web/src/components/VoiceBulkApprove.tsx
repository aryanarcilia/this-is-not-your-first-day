import type { VoiceBulkReview, VoiceLineView, VoicePartView } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { api, keys } from '../lib/api';
import { roleName } from '../lib/labels';
import { ErrorBox, button, primaryButton } from './ui';

/** Why a waiting line must still be reviewed one by one (the Python writer enforces the same rules). */
function singleOnly(line: VoiceLineView): string | null {
  if (line.text.includes('█')) return 'có vạch ẩn';
  if (line.takes.find((t) => t.current)?.text_match !== 1) return 'khớp chữ dưới 100%';
  if (line.review.notes) return 'có ghi chú';
  return null;
}

/** Approve many routine lines at once: the lines shown by the current filter, each can be unticked. */
export function VoiceBulkApprove({ project, part, lines }: { project: string; part: VoicePartView; lines: VoiceLineView[] }) {
  const qc = useQueryClient();
  // Frozen when the panel opens, so a background change gives a conflict instead of approving unseen lines.
  const [batch, setBatch] = useState<{ request: VoiceBulkReview; part: string; lines: VoiceLineView[]; held: string[] } | null>(null);
  const [skipped, setSkipped] = useState<Set<string>>(new Set());
  const waiting = lines.filter((l) => l.state === 'rendered');
  const eligible = waiting.filter((l) => !singleOnly(l));
  const write = useMutation({
    mutationFn: (v: { part: string; body: VoiceBulkReview }) => api.bulkReviewVoice(project, v.part, v.body),
    onSuccess: (next) => {
      qc.setQueryData(keys.assets(project), next);
      qc.invalidateQueries({ queryKey: keys.project(project) });
      qc.invalidateQueries({ queryKey: keys.projects });
      setBatch(null);
    },
    onError: () => qc.invalidateQueries({ queryKey: keys.assets(project) }),
  });
  const open = () => {
    write.reset();
    setSkipped(new Set());
    setBatch({
      part: part.part,
      request: { revision: part.revision, script_revision: part.script_revision, cast_revision: part.cast_revision, lines: [] },
      lines: eligible,
      held: waiting.filter(singleOnly).map((l) => `${l.id} (${singleOnly(l)})`),
    });
  };

  if (!batch || batch.part !== part.part) {
    return (
      <div className="mb-3 flex flex-wrap items-center gap-2">
        <button className={button} disabled={!eligible.length} onClick={open}>Duyệt nhanh {eligible.length} câu đang lọc…</button>
        <span className="text-[11px] text-ink-500">Lọc theo vai trước, ví dụ Narrator.</span>
        {write.isSuccess && <span role="status" className="text-xs text-emerald-300">Đã duyệt</span>}
      </div>
    );
  }
  const picked = batch.lines.filter((l) => !skipped.has(l.id));
  const changed = batch.request.revision !== part.revision || batch.request.script_revision !== part.script_revision ||
    batch.request.cast_revision !== part.cast_revision;
  return (
    <div className="mb-3 space-y-2 rounded-lg border border-sky-500/40 bg-ink-900 p-3">
      <p className="text-xs text-ink-300">Bỏ tick câu bạn muốn nghe riêng. Các câu còn tick được duyệt take đang dùng, không cần nghe.</p>
      <div className="max-h-72 space-y-1 overflow-y-auto">
        {batch.lines.map((l) => (
          <label key={l.id} className="flex cursor-pointer items-start gap-2 text-sm">
            <input type="checkbox" className="mt-1" checked={!skipped.has(l.id)}
              onChange={() => setSkipped((s) => { const next = new Set(s); if (!next.delete(l.id)) next.add(l.id); return next; })} />
            <span className="w-44 shrink-0 text-xs"><strong>{roleName(l.role)}</strong> <span className="font-mono text-[10px] text-ink-500">{l.id}</span></span>
            <span>{l.text}</span>
          </label>
        ))}
      </div>
      {batch.held.length > 0 && <p className="text-xs text-amber-300">Không gộp, cần duyệt riêng: {batch.held.join(', ')}</p>}
      <div className="flex flex-wrap items-center gap-2">
        <button className={primaryButton} disabled={!picked.length || changed || write.isPending}
          onClick={() => write.mutate({ part: batch.part, body: { ...batch.request, lines: picked.map((l) => l.id) } })}>
          Duyệt {picked.length} câu
        </button>
        <button className={button} onClick={() => setSkipped(skipped.size ? new Set() : new Set(batch.lines.map((l) => l.id)))}>
          {skipped.size ? 'Tick tất cả' : 'Bỏ tick tất cả'}
        </button>
        <button className={button} onClick={() => setBatch(null)}>Đóng</button>
        {changed && <span className="text-xs text-amber-300">Dữ liệu vừa thay đổi: đóng rồi mở lại.</span>}
      </div>
      {write.error && <ErrorBox error={write.error} />}
    </div>
  );
}
