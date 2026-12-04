import type { VoiceBulkReview, VoiceLineView, VoicePartView } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { api, keys } from '../lib/api';
import { roleName } from '../lib/labels';
import { ErrorBox, button, primaryButton } from './ui';

const QC_REASON: Record<string, string> = {
  silent: 'take bị báo im lặng',
  short: 'take có thể thiếu tiếng',
  unreadable: 'không kiểm tra được file âm thanh',
  number: 'có số, cần nghe lại',
  very_short: 'câu rất ngắn, cần nghe lại',
};

/** Match the eligibility checks in voice_tool.py; Python still enforces the write. */
export function voiceIndividualReason(line: VoiceLineView): string | null {
  if (line.state !== 'rendered') return null;
  if (line.text.includes('█')) return 'có vạch ẩn';
  const take = line.takes.find((t) => t.current);
  if (take?.text_match !== 1) return 'khớp chữ dưới 100%';
  const flags = (take.qc_flags ?? []).filter((flag) => Object.hasOwn(QC_REASON, flag));
  if (flags.length) return flags.map((flag) => QC_REASON[flag]).join(' · ');
  if (line.review.notes) return 'có ghi chú';
  return null;
}

/** Approve many routine lines at once: the lines shown by the current filter, each can be unticked. */
export function VoiceBulkApprove({ project, part, lines }: { project: string; part: VoicePartView; lines: VoiceLineView[] }) {
  const qc = useQueryClient();
  // Frozen when the panel opens, so a background change gives a conflict instead of approving unseen lines.
  const [batch, setBatch] = useState<{ request: VoiceBulkReview; part: string; lines: VoiceLineView[] } | null>(null);
  const [skipped, setSkipped] = useState<Set<string>>(new Set());
  const waiting = lines.filter((l) => l.state === 'rendered');
  const eligible = waiting.filter((l) => !voiceIndividualReason(l));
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
      {waiting.length > eligible.length && <p className="text-xs text-amber-300">
        {waiting.length - eligible.length} câu cần nghe riêng không có trong lượt duyệt này. Xem các dòng tô vàng trong danh sách Voice.
      </p>}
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
