import type { PartStatus, ProjectDetail, StageStatus, Todo } from '@studio/shared';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link, useParams } from 'react-router';
import { Badge, Card, ErrorBox, PathLink, Progress, Spinner } from '../components/ui';
import { ApiError, api, keys, useMeta, useProject } from '../lib/api';
import { PART_STATUS_LABEL, SEVERITY_LABEL, STAGE_LABEL, STAGE_STATUS_LABEL, VIDEO_STATUS_LABEL, timeAgo } from '../lib/labels';

function useWrite(id: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (fn: () => Promise<ProjectDetail>) => fn(),
    onSuccess: (detail) => {
      qc.setQueryData(keys.project(id), detail);
      qc.invalidateQueries({ queryKey: keys.projects });
    },
    onError: (err) => {
      // On a conflict the data on disk is newer: refetch so the user edits the latest version.
      if (err instanceof ApiError && err.conflict) qc.invalidateQueries({ queryKey: keys.project(id) });
    },
  });
}

const ASSET_TAB: Record<string, string> = { images: 'images', sound: 'sounds', assets: 'registered', voice: 'voice', timeline: 'outputs' };

function TodoList({ project, todos }: { project: string; todos: Todo[] }) {
  if (!todos.length) return <p className="text-sm text-ink-500">Không có việc tồn đọng nào suy ra được từ dữ liệu.</p>;
  return (
    <ul className="divide-y divide-ink-800">
      {todos.map((t) => (
        <li key={t.id} className="flex gap-3 py-2.5">
          <div className="w-24 shrink-0 pt-0.5">
            <Badge tone={t.severity}>{SEVERITY_LABEL[t.severity]}</Badge>
          </div>
          <div className="min-w-0 flex-1">
            <div className="text-sm">{t.title_vi}</div>
            {t.detail_vi && <pre className="mt-1 whitespace-pre-wrap font-sans text-xs text-ink-500">{t.detail_vi}</pre>}
            {t.paths.length > 0 && (
              <div className="mt-1 flex flex-col gap-0.5">
                {t.paths.map((p) => (
                  <PathLink key={p} path={p} />
                ))}
              </div>
            )}
          </div>
          <div className="flex shrink-0 flex-col items-end gap-1 pt-0.5">
            <span className="font-mono text-[10px] text-ink-500">{t.area}</span>
            {t.area === 'youtube' && (
              <Link to={`/projects/${project}/youtube`} className="text-[11px] text-sky-300 hover:underline">
                Mở YouTube →
              </Link>
            )}
            {ASSET_TAB[t.area] && (
              <Link to={`/projects/${project}/assets?tab=${ASSET_TAB[t.area]}`} className="text-[11px] text-sky-300 hover:underline">
                Mở Assets →
              </Link>
            )}
          </div>
        </li>
      ))}
    </ul>
  );
}

function StageRow({ project, stage }: { project: ProjectDetail; stage: ProjectDetail['stages'][number] }) {
  const meta = useMeta();
  const write = useWrite(project.id);
  const [note, setNote] = useState(stage.note_vi);
  const [editing, setEditing] = useState(false);
  const save = (status: StageStatus, note_vi?: string) =>
    write.mutate(() => api.setStage(project.id, stage.key, { status, note_vi, revision: project.revision! }), {
      onSuccess: () => setEditing(false),
    });
  return (
    <tr className="align-top">
      <td className={`py-2 pr-3 text-sm ${stage.key === project.next_stage ? 'font-semibold text-ink-100' : 'text-ink-300'}`}>{STAGE_LABEL[stage.key]}</td>
      <td className="py-2 pr-3">
        <select
          className="rounded border border-ink-700 bg-ink-850 px-2 py-1 text-xs disabled:opacity-50"
          value={stage.status}
          disabled={!project.initialized || write.isPending}
          onChange={(e) => save(e.target.value as StageStatus)}
        >
          {meta.data?.stage_statuses.map((s) => (
            <option key={s} value={s}>
              {STAGE_STATUS_LABEL[s]}
            </option>
          ))}
        </select>
      </td>
      <td className="py-2 pr-3 text-xs text-ink-300">
        {editing ? (
          <div className="flex gap-2">
            <input
              className="flex-1 rounded border border-ink-700 bg-ink-850 px-2 py-1 text-xs"
              value={note}
              autoFocus
              onChange={(e) => setNote(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && save(stage.status, note)}
            />
            <button className="rounded bg-ink-700 px-2 text-xs hover:bg-ink-500" onClick={() => save(stage.status, note)}>
              Lưu
            </button>
            <button className="text-xs text-ink-500" onClick={() => (setNote(stage.note_vi), setEditing(false))}>
              Huỷ
            </button>
          </div>
        ) : (
          <button className="w-full text-left hover:text-ink-100 disabled:cursor-default" disabled={!project.initialized} onClick={() => setEditing(true)}>
            {stage.note_vi || <span className="text-ink-700">+ ghi chú</span>}
          </button>
        )}
        {write.error && <div className="mt-1 text-red-300">{(write.error as Error).message}</div>}
      </td>
      <td className="py-2 text-right text-[11px] text-ink-500">{timeAgo(stage.updated_at)}</td>
    </tr>
  );
}

function PartRow({ project, part }: { project: ProjectDetail; part: ProjectDetail['parts_detail'][number] }) {
  const meta = useMeta();
  const write = useWrite(project.id);
  return (
    <tr className="align-top">
      <td className="py-2 pr-3 font-mono text-sm">{part.part}</td>
      <td className="py-2 pr-3">
        <select
          className="rounded border border-ink-700 bg-ink-850 px-2 py-1 text-xs"
          value={part.status}
          disabled={write.isPending}
          onChange={(e) => write.mutate(() => api.setPart(project.id, part.part, { status: e.target.value as PartStatus, revision: project.revision! }))}
        >
          {meta.data?.part_statuses.map((s) => (
            <option key={s} value={s}>
              {PART_STATUS_LABEL[s]}
            </option>
          ))}
        </select>
        {write.error && <div className="mt-1 text-xs text-red-300">{(write.error as Error).message}</div>}
      </td>
      <td className="py-2 pr-3">
        <PathLink path={part.script_path} />
      </td>
      <td className="py-2 text-xs text-ink-500">{part.note_vi}</td>
    </tr>
  );
}

export function ProjectPage() {
  const { id = '' } = useParams();
  const { data: p, error, isLoading } = useProject(id);
  const write = useWrite(id);
  if (isLoading) return <Spinner />;
  if (error || !p) return <div className="p-6"><ErrorBox error={error ?? 'Không tải được project'} /></div>;

  return (
    <div className="mx-auto max-w-6xl space-y-5 p-6">
      <header>
        <div className="flex flex-wrap items-baseline gap-3">
          <h1 className="font-mono text-2xl font-semibold">{p.id}</h1>
          <span className="text-ink-300">{p.title}</span>
          {p.revision !== null && <span className="font-mono text-[11px] text-ink-500">rev {p.revision}</span>}
          <Link to={`/projects/${p.id}/assets`} className="ml-auto rounded border border-ink-700 px-3 py-1 text-sm text-ink-100 hover:bg-ink-800">
            Assets →
          </Link>
          <Link to={`/projects/${p.id}/youtube`} className="rounded border border-ink-700 px-3 py-1 text-sm text-ink-100 hover:bg-ink-800">
            YouTube →
          </Link>
        </div>
        <div className="mt-3 flex items-center gap-3">
          <Progress value={p.progress} />
          <span className="w-12 text-right text-sm tabular-nums">{Math.round(p.progress * 100)}%</span>
        </div>
        <div className="mt-3 flex flex-wrap gap-x-5 gap-y-1">
          <PathLink path={p.folder_paths.research} label={`research/${p.id}`} />
          <PathLink path={p.folder_paths.production} label={`production/${p.id}`} />
          <PathLink path={p.folder_paths.scripts} label={`scripts-en/${p.id}`} />
        </div>
      </header>

      <Card
        title={`Việc cần làm tiếp (${p.todos.length})`}
        actions={
          <button
            className="rounded border border-ink-700 px-2 py-1 text-xs text-ink-300 hover:bg-ink-800 disabled:opacity-50"
            disabled={write.isPending}
            onClick={() => write.mutate(() => api.validate(p.id))}
            title="Chạy studio.py validate"
          >
            {write.isPending ? 'Đang kiểm…' : 'Kiểm tra dữ liệu'}
          </button>
        }
      >
        <TodoList project={p.id} todos={p.todos} />
        {p.validation && (
          <div className="mt-3 border-t border-ink-800 pt-2 text-[11px] text-ink-500">
            validate: {p.validation.ok ? 'OK' : `${p.validation.problems.length} lỗi`} · {timeAgo(p.validation.checked_at)}
          </div>
        )}
      </Card>

      <div className="grid gap-5 lg:grid-cols-[3fr_2fr]">
        <Card title="Tiến độ theo giai đoạn">
          <table className="w-full">
            <tbody className="divide-y divide-ink-800">
              {p.stages.map((s) => (
                <StageRow key={s.key} project={p} stage={s} />
              ))}
            </tbody>
          </table>
        </Card>

        <div className="space-y-5">
          <Card title="Video">
            <ul className="space-y-2">
              {p.videos.map((v) => (
                <li key={v.id} className="flex items-start justify-between gap-3 text-sm">
                  <div>
                    <span className="font-mono font-semibold">{v.id}</span> <span className="text-ink-300">{v.title}</span>
                    <div className="text-xs text-ink-500">Parts: {v.parts.join(', ') || '—'}</div>
                    {v.implicit && <div className="text-[11px] text-ink-500">Mặc định: 1 video chứa mọi part. Tách video khi cần.</div>}
                  </div>
                  <Badge tone={v.status}>{VIDEO_STATUS_LABEL[v.status]}</Badge>
                </li>
              ))}
            </ul>
          </Card>
          <Card title="Tài liệu">
            {p.docs.length ? (
              <ul className="space-y-1.5">
                {p.docs.map((d) => (
                  <li key={d.key} className="flex items-center justify-between gap-3 text-sm">
                    <span className="text-ink-300">{d.label_vi}</span>
                    {d.path ? (
                      d.exists ? <PathLink path={d.path} label={d.path.split('/').pop()} /> : <Badge tone="blocker">mất file</Badge>
                    ) : (
                      <span className="text-xs text-ink-700">chưa có</span>
                    )}
                  </li>
                ))}
              </ul>
            ) : (
              <p className="text-sm text-ink-500">Chưa có episode.json.</p>
            )}
          </Card>
        </div>
      </div>

      <Card title="Script parts">
        {p.parts_detail.length ? (
          <table className="w-full">
            <tbody className="divide-y divide-ink-800">
              {p.parts_detail.map((part) => (
                <PartRow key={part.part} project={p} part={part} />
              ))}
            </tbody>
          </table>
        ) : (
          <p className="text-sm text-ink-500">Chưa có part nào. Chạy studio.py sync-script.</p>
        )}
      </Card>
    </div>
  );
}
