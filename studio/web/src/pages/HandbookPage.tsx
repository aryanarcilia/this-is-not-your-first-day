import { useState } from 'react';
import { Link } from 'react-router';
import { Card, ErrorBox, PathLink, Spinner } from '../components/ui';
import { useHandbook } from '../lib/api';
import { timeAgo } from '../lib/labels';

export function HandbookPage() {
  const { data, error, isLoading } = useHandbook();
  const [q, setQ] = useState('');
  if (isLoading) return <Spinner />;
  if (error || !data) return <div className="p-6"><ErrorBox error={error} /></div>;
  const needle = q.trim().toLowerCase();
  const match = (...s: string[]) => !needle || s.some((x) => x.toLowerCase().includes(needle));
  const skills = data.skills.filter((s) => match(s.name, s.description));

  return (
    <div className="mx-auto max-w-6xl space-y-5 p-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="text-xl font-semibold">Skills &amp; thiết lập</h1>
          <p className="mt-1 text-sm text-ink-500">Cách cả kênh vận hành: skill của AI, quy tắc dự án, workflow, thư viện phong cách. Chỉ đọc; sửa bằng editor rồi trang tự cập nhật.</p>
        </div>
        <input
          className="w-64 rounded border border-ink-700 bg-ink-900 px-3 py-1.5 text-sm"
          placeholder="Lọc theo tên/mô tả…"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
      </div>

      <Card title={`Skills (${skills.length})`}>
        <div className="grid gap-3 md:grid-cols-2">
          {skills.map((s) => (
            <Link key={s.path} to={`/file?path=${encodeURIComponent(s.path)}`} className="block rounded-md border border-ink-800 bg-ink-850 p-3 hover:border-ink-700">
              <div className="flex items-baseline justify-between gap-2">
                <span className="font-mono text-sm font-semibold text-ink-100">{s.name}</span>
                <span className="shrink-0 text-[11px] text-ink-500">{timeAgo(s.updated_at)}</span>
              </div>
              <p className="mt-1 line-clamp-4 text-xs leading-relaxed text-ink-300">{s.description}</p>
              {s.files.length > 0 && <div className="mt-2 text-[11px] text-ink-500">+ {s.files.length} file kèm theo</div>}
            </Link>
          ))}
        </div>
      </Card>

      {data.groups.map((g) => {
        const docs = g.docs.filter((d) => match(d.title, d.path));
        if (!docs.length) return null;
        return (
          <Card key={g.key} title={`${g.label_vi} (${docs.length})`}>
            <ul className="divide-y divide-ink-800">
              {docs.map((d) => (
                <li key={d.path} className="flex items-center justify-between gap-4 py-1.5">
                  <Link to={`/file?path=${encodeURIComponent(d.path)}`} className="min-w-0 truncate text-sm hover:text-sky-300">
                    {d.title}
                  </Link>
                  <div className="flex shrink-0 items-center gap-3">
                    <PathLink path={d.path} label={d.path} />
                    <span className="w-20 text-right text-[11px] text-ink-500">{timeAgo(d.updated_at)}</span>
                  </div>
                </li>
              ))}
            </ul>
          </Card>
        );
      })}
    </div>
  );
}
