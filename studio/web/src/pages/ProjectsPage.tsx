import type { ProjectSummary } from '@studio/shared';
import { Link } from 'react-router';
import { Badge, ErrorBox, Progress, Spinner } from '../components/ui';
import { useProjects } from '../lib/api';
import { STAGE_LABEL, STAGE_STATUS_LABEL, timeAgo } from '../lib/labels';

function StageStrip({ p }: { p: ProjectSummary }) {
  const color: Record<string, string> = {
    done: 'bg-emerald-400/80',
    review: 'bg-amber-400/80',
    in_progress: 'bg-sky-400/80',
    blocked: 'bg-red-500',
    not_started: 'bg-ink-700',
    unknown: 'bg-ink-800',
  };
  return (
    <div className="grid grid-cols-9 gap-1">
      {p.stages.map((s) => (
        <div key={s.key} title={`${STAGE_LABEL[s.key] ?? s.key}: ${STAGE_STATUS_LABEL[s.status]}`}>
          <div className={`h-1.5 rounded-sm ${color[s.status]}`} />
          <div className={`mt-1 truncate text-[10px] ${s.key === p.next_stage ? 'text-ink-100' : 'text-ink-500'}`}>{STAGE_LABEL[s.key]}</div>
        </div>
      ))}
    </div>
  );
}

export function ProjectsPage() {
  const { data, error, isLoading } = useProjects();
  if (isLoading) return <Spinner />;
  if (error) return <div className="p-6"><ErrorBox error={error} /></div>;
  return (
    <div className="mx-auto max-w-6xl p-6">
      <h1 className="text-xl font-semibold">Projects</h1>
      <p className="mt-1 text-sm text-ink-500">Mỗi project là một SCP, gồm research/, production/ và scripts-en/. Mỗi project có một hoặc nhiều video.</p>
      <div className="mt-6 grid gap-4 md:grid-cols-2">
        {data!.map((p) => (
          <Link key={p.id} to={`/projects/${p.id}`} className="group rounded-lg border border-ink-800 bg-ink-900 p-4 transition hover:border-ink-700 hover:bg-ink-850">
            <div className="flex items-start justify-between gap-3">
              <div className="min-w-0">
                <div className="font-mono text-sm font-semibold">{p.id}</div>
                <div className="truncate text-sm text-ink-300">{p.title || <span className="text-ink-500">Chưa đặt tên</span>}</div>
              </div>
              <div className="flex shrink-0 flex-wrap justify-end gap-1">
                {!p.initialized && <Badge tone="blocker">Chưa init</Badge>}
                {p.todo_counts.blocker > 0 && <Badge tone="blocker">{p.todo_counts.blocker} chặn</Badge>}
                {p.todo_counts.review > 0 && <Badge tone="review">{p.todo_counts.review} chờ duyệt</Badge>}
                {p.todo_counts.todo > 0 && <Badge tone="todo">{p.todo_counts.todo} cần làm</Badge>}
              </div>
            </div>
            <div className="mt-4 flex items-center gap-3">
              <Progress value={p.progress} />
              <span className="w-10 text-right text-xs tabular-nums text-ink-300">{Math.round(p.progress * 100)}%</span>
            </div>
            <div className="mt-3">
              <StageStrip p={p} />
            </div>
            <div className="mt-3 flex flex-wrap items-center gap-x-4 gap-y-1 text-xs text-ink-500">
              <span>
                {p.videos.length} video · {p.parts} part
              </span>
              {p.next_stage && <span>Tiếp: <span className="text-ink-300">{STAGE_LABEL[p.next_stage]}</span></span>}
              <span>Cập nhật {timeAgo(p.updated_at)}</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  );
}
