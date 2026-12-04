import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import type { AssetItem } from '@studio/shared';
import { ApiError, api, keys } from '../lib/api';
import { LICENSE_LABEL } from '../lib/labels';
import { PathLink } from './ui';

const button = 'rounded border border-ink-700 px-2 py-1 text-xs disabled:opacity-40';
const pending = (a: AssetItem) => ['downloaded', 'generated', 'inspected'].includes(a.status);

export function assetRightsIssues(a: AssetItem): string[] {
  if (!pending(a)) return [];
  const issues: string[] = [];
  if (!a.file?.path) issues.push('Thiếu đường dẫn file');
  if (!a.license.name?.trim()) issues.push('Thiếu tên giấy phép');
  if (!['ok', 'sharealike', 'generated'].includes(a.license.class)) {
    issues.push(a.license.class === 'reject' ? 'Giấy phép không phù hợp' : 'Giấy phép chưa xác minh');
  }
  return issues;
}

export function AssetBulkClear({ project, revision, rows }: {
  project: string; revision: number; rows: AssetItem[];
}) {
  const qc = useQueryClient();
  const [batch, setBatch] = useState<{ revision: number; rows: AssetItem[] } | null>(null);
  const [selected, setSelected] = useState<string[]>([]);
  const ready = rows.filter((a) => pending(a) && !assetRightsIssues(a).length);
  const write = useMutation({
    mutationFn: (body: { revision: number; ids: string[] }) => api.bulkClearAssets(project, body),
    onSuccess: (next) => {
      qc.setQueryData(keys.assets(project), next);
      void qc.invalidateQueries({ queryKey: keys.project(project) });
      void qc.invalidateQueries({ queryKey: keys.projects });
      setBatch(null);
    },
    onError: (err) => {
      if (err instanceof ApiError && err.conflict) void qc.invalidateQueries({ queryKey: keys.assets(project) });
    },
  });
  if (!batch) return (
    <div className="mb-3 flex flex-wrap items-center gap-2">
      <button type="button" className={button} disabled={!ready.length} onClick={() => {
        write.reset();
        setSelected([]);
        setBatch({ revision, rows: ready });
      }}>Duyệt nhanh quyền ({ready.length})</button>
      {write.isSuccess && <span role="status" className="text-xs text-emerald-300">Đã xác nhận quyền cho {write.variables.ids.length} asset.</span>}
    </div>
  );

  const changed = revision !== batch.revision || (write.error instanceof ApiError && write.error.conflict);
  return (
    <section className="mb-3 space-y-2 rounded-lg border border-sky-500/40 bg-ink-900 p-3 text-xs">
      <h2 className="text-sm font-semibold">Xác nhận quyền sử dụng hàng loạt</h2>
      <p className="text-ink-300">Chỉ chọn những asset bạn đã kiểm tra quyền và điều kiện sử dụng. Thao tác không thay đổi giấy phép hay credit.</p>
      <div className="max-h-72 space-y-1 overflow-y-auto">
        {batch.rows.map((a) => (
          <div key={a.id} className="flex flex-wrap items-center gap-x-3 gap-y-1 py-1">
            <label className="flex items-center gap-2">
              <input type="checkbox" checked={selected.includes(a.id)} disabled={changed || write.isPending}
                onChange={(e) => {
                  const checked = e.target.checked;
                  setSelected((ids) => checked ? [...ids, a.id] : ids.filter((id) => id !== a.id));
                }} />
              <span className="font-mono">{a.id}</span>
              <span>{a.license.name} · {LICENSE_LABEL[a.license.class]}</span>
            </label>
            {a.source.page_url && <a href={a.source.page_url} target="_blank" rel="noreferrer" className="text-sky-300">Nguồn</a>}
            {a.license.evidence && <PathLink path={a.license.evidence} label="Bằng chứng" />}
          </div>
        ))}
      </div>
      <div className="flex flex-wrap gap-2">
        <button type="button" className={button} disabled={changed || write.isPending || batch.rows.length > 500}
          onClick={() => setSelected(selected.length === batch.rows.length ? [] : batch.rows.map((a) => a.id))}>
          {selected.length === batch.rows.length ? 'Bỏ chọn tất cả' : 'Chọn tất cả'}
        </button>
        <button type="button" className={`${button} border-sky-500 text-sky-200`}
          disabled={changed || write.isPending || !selected.length || selected.length > 500}
          onClick={() => write.mutate({ revision: batch.revision, ids: selected })}>
          {write.isPending ? 'Đang lưu…' : `Xác nhận quyền cho ${selected.length} asset`}
        </button>
        <button type="button" className={button} disabled={write.isPending} onClick={() => setBatch(null)}>Đóng</button>
      </div>
      {batch.rows.length > 500 && <p className="text-amber-300">Tối đa 500 asset mỗi lượt. Hãy chọn ít hơn hoặc thu hẹp bộ lọc.</p>}
      {changed ? <p role="alert" className="text-amber-300">Danh sách đã thay đổi. Đóng và mở lại để chọn trên dữ liệu mới.</p>
        : write.error && <p role="alert" className="text-red-300">{write.error.message}</p>}
    </section>
  );
}
