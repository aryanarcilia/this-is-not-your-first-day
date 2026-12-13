// Pure derivations for the project dashboard: progress, next stage and the
// "what to do next" list. Nothing here is stored; it is recomputed from the
// data files on every request (data contract rule 6: derive, don't duplicate).
import type { EpisodeDoc, StageProgress, StageStatus, Todo, TodoSeverity, Video } from '@studio/shared';

export const STAGE_ORDER = ['research', 'outline', 'intro', 'script', 'voice', 'visuals', 'sound', 'edit', 'qa', 'publish'];

export const STAGE_LABEL_VI: Record<string, string> = {
  research: 'Nghiên cứu',
  outline: 'Outline',
  intro: 'INTRO',
  script: 'Script',
  voice: 'Voice',
  visuals: 'Hình/VFX',
  sound: 'SFX/Âm thanh',
  edit: 'Dựng CapCut',
  qa: 'QA',
  publish: 'Đóng gói & đăng',
};

const WEIGHT: Record<StageStatus, number> = {
  unknown: 0,
  not_started: 0,
  in_progress: 0.4,
  blocked: 0.4,
  review: 0.75,
  done: 1,
};

/** Loose shapes of the optional data documents (see tools/studio/schemas). */
export interface ProjectData {
  id: string;
  episode: EpisodeDoc | null;
  index: any | null;
  images: { requests: { id: string; status: string; scene_id?: string | null }[] } | null;
  sounds: { cues: { id: string; status: string; kind?: string }[] } | null;
  assets: { assets: { id: string; status: string; type: string; path: string | null; license?: { class?: string } }[] } | null;
  voiceCast: { roles: Record<string, { status: string; voice?: string }> } | null;
  validation: { ok: boolean; problems: string[] } | null;
  folders: { research: boolean; production: boolean; scripts: boolean };
  docsExist: Record<string, boolean>;
}

export function stageList(episode: EpisodeDoc | null): StageProgress[] {
  return STAGE_ORDER.map((key) => {
    const s = episode?.stages?.[key];
    return { key, status: s?.status ?? 'unknown', note_vi: s?.note_vi ?? '', updated_at: s?.updated_at ?? null };
  });
}

export function progressOf(stages: StageProgress[]): number {
  if (!stages.length) return 0;
  return Math.round((stages.reduce((n, s) => n + WEIGHT[s.status], 0) / stages.length) * 1000) / 1000;
}

export function nextStage(stages: StageProgress[]): string | null {
  return stages.find((s) => s.status !== 'done')?.key ?? null;
}

/** Same rule as studio_store.effective_videos: no explicit list = one implicit V01 with every part. */
export function effectiveVideos(episode: EpisodeDoc | null): Video[] {
  if (episode?.videos?.length) return episode.videos;
  return [
    {
      id: 'V01',
      title: episode?.title ?? '',
      status: 'in_progress',
      note_vi: '',
      parts: (episode?.parts ?? []).map((p) => p.part),
      implicit: true,
    },
  ];
}

const count = <T>(items: T[] | undefined, pred: (t: T) => boolean) => (items ?? []).filter(pred).length;

export function deriveTodos(d: ProjectData): Todo[] {
  const todos: Todo[] = [];
  const data = `production/${d.id}/data`;
  const add = (severity: TodoSeverity, area: string, id: string, title_vi: string, paths: string[], extra: Partial<Todo> = {}) =>
    todos.push({ id: `${area}:${id}`, severity, area, title_vi, paths, ...extra });

  if (!d.episode) {
    add('blocker', 'setup', 'init', 'Project chưa có data/episode.json', [`production/${d.id}`], {
      detail_vi: `Chạy: python3 tools/studio/studio.py init --episode ${d.id}`,
    });
  }
  if (d.validation && !d.validation.ok) {
    add('blocker', 'data', 'validate', `Dữ liệu có ${d.validation.problems.length} lỗi kiểm tra`, [data], {
      detail_vi: d.validation.problems.slice(0, 8).join('\n'),
      count: d.validation.problems.length,
    });
  }

  // Stages
  const stages = stageList(d.episode);
  for (const s of stages) {
    const label = STAGE_LABEL_VI[s.key] ?? s.key;
    if (s.status === 'blocked') add('blocker', 'stage', s.key, `${label} đang bị chặn`, [], { detail_vi: s.note_vi || undefined });
    if (s.status === 'review') add('review', 'stage', s.key, `${label} chờ bạn duyệt`, [], { detail_vi: s.note_vi || undefined });
  }
  const next = nextStage(stages);
  if (d.episode && next) {
    const s = stages.find((x) => x.key === next)!;
    if (s.status === 'unknown' || s.status === 'not_started') {
      add('info', 'stage', `next-${next}`, `Bước tiếp theo: ${STAGE_LABEL_VI[next] ?? next}`, [], {
        detail_vi: s.status === 'unknown' ? 'Trạng thái chưa được ghi. Cập nhật stage để dashboard chính xác.' : undefined,
      });
    }
  }

  // Documents
  const docs = d.episode?.docs ?? {};
  const doneOrLater = (key: string) => STAGE_ORDER.indexOf(next ?? 'publish') > STAGE_ORDER.indexOf(key) || next === null;
  if (d.episode && !docs.brief) add('todo', 'docs', 'brief', 'Chưa có EPISODE_BRIEF.md', [`production/${d.id}`]);
  if (d.episode && !docs.research_notes && !doneOrLater('research'))
    add('todo', 'docs', 'research', 'Chưa có research notes', [`research/${d.id}`]);
  if (d.episode && !docs.outline && !doneOrLater('outline'))
    add('todo', 'docs', 'outline', 'Chưa có outline', [`scripts-en/${d.id}`]);
  for (const [key, ok] of Object.entries(d.docsExist)) {
    if (!ok) add('blocker', 'docs', `missing-${key}`, `episode.json trỏ tới tài liệu không còn tồn tại (${key})`, [data + '/episode.json']);
  }

  // Script parts
  for (const p of d.episode?.parts ?? []) {
    if (p.status === 'draft') add('todo', 'script', p.part, `${p.part}: script còn bản nháp`, [p.script_path], { detail_vi: p.note_vi || undefined });
    if (p.status === 'review') add('review', 'script', p.part, `${p.part}: script chờ bạn duyệt`, [p.script_path], { detail_vi: p.note_vi || undefined });
  }

  // Voice
  const castRoles = d.voiceCast?.roles ?? {};
  const scriptRoles = new Set<string>((d.index?.script?.parts ?? []).flatMap((p: any) => p.roles ?? []));
  const uncast = [...scriptRoles].filter((r) => castRoles[r]?.status !== 'approved').sort();
  if (uncast.length) {
    add('review', 'voice', 'cast', `${uncast.length} vai chưa được duyệt giọng`, [`${data}/voice_cast.json`], {
      detail_vi: uncast.join(', '),
      count: uncast.length,
    });
  }
  for (const vp of d.index?.voice?.parts ?? []) {
    const st = vp.states ?? {};
    const n = (k: string) => Number(st[k] ?? 0);
    const partFile = `${data}/voice/part${String(vp.part).slice(1)}.json`;
    if (n('needs_retake')) add('todo', 'voice', `${vp.part}-retake`, `${vp.part}: ${n('needs_retake')} line cần thu lại`, [partFile], { count: n('needs_retake') });
    if (n('stale')) add('todo', 'voice', `${vp.part}-stale`, `${vp.part}: ${n('stale')} line voice cũ hơn script`, [partFile], { count: n('stale') });
    if (n('rendered')) add('review', 'voice', `${vp.part}-listen`, `${vp.part}: ${n('rendered')} line đã render, chờ bạn nghe duyệt`, [partFile], { count: n('rendered') });
    const anyVoice = n('rendered') + n('approved') + n('stale') + n('needs_retake');
    if (n('not_rendered') && anyVoice) add('info', 'voice', `${vp.part}-todo`, `${vp.part}: ${n('not_rendered')} line chưa render`, [partFile], { count: n('not_rendered') });
  }
  for (const tp of d.index?.timeline?.parts ?? []) {
    if (tp.stale) add('todo', 'timeline', tp.part, `${tp.part}: timeline/SRT cũ hơn voice hoặc script, cần build lại`, [`${data}/timeline`]);
  }

  // Images
  const req = d.images?.requests ?? [];
  const drafts = count(req, (r) => r.status === 'draft');
  if (drafts) add('review', 'images', 'draft', `${drafts} prompt ảnh chờ bạn duyệt`, [`${data}/images.json`, `production/${d.id}/prompts`], { count: drafts });
  const generated = count(req, (r) => r.status === 'generated');
  if (generated) add('review', 'images', 'generated', `${generated} ảnh đã tạo, chờ chọn giữ/loại`, [`${data}/images.json`, `production/${d.id}/assets`], { count: generated });
  const failed = count(req, (r) => r.status === 'failed');
  if (failed) add('todo', 'images', 'failed', `${failed} yêu cầu ảnh bị lỗi`, [`${data}/images.json`], { count: failed });

  // Sounds
  const cues = d.sounds?.cues ?? [];
  const open = count(cues, (c) => c.status === 'open');
  if (open) add('todo', 'sound', 'open', `${open} cue âm thanh chưa có ứng viên`, [`${data}/sounds.json`], { count: open });
  const shortlisted = count(cues, (c) => c.status === 'shortlisted');
  if (shortlisted) add('review', 'sound', 'shortlisted', `${shortlisted} cue âm thanh chờ bạn chọn`, [`${data}/sounds.json`], { count: shortlisted });
  const selected = count(cues, (c) => c.status === 'selected');
  if (selected) add('todo', 'sound', 'selected', `${selected} cue đã chọn, chưa tải về`, [`${data}/sounds.json`], { count: selected });
  const gaps = count(cues, (c) => c.status === 'gap');
  if (gaps) add('info', 'sound', 'gap', `${gaps} cue không tìm được nguồn phù hợp`, [`${data}/sounds.json`], { count: gaps });

  // Assets
  const assets = d.assets?.assets ?? [];
  const missing = count(assets, (a) => a.status === 'missing');
  if (missing) add('todo', 'assets', 'missing', `${missing} asset đã đăng ký nhưng chưa có file`, [`${data}/assets.json`], { count: missing });
  const rights = count(assets, (a) => ['downloaded', 'generated', 'inspected'].includes(a.status));
  if (rights) add('review', 'assets', 'rights', `${rights} asset chưa xác nhận quyền sử dụng`, [`${data}/assets.json`], { count: rights });

  // YouTube (index.youtube: per video gate / upload / schedule, from data/youtube.json)
  const GATE_VI: Record<string, string> = {
    not_run: 'chưa chạy final gate (cần export)', blocked: 'final gate đang bị chặn',
    needs_creator: 'final gate chờ quyết định của bạn', ready_for_publish_approval: 'gói đã đạt gate, chờ bạn duyệt đăng',
  };
  for (const [vid, y] of Object.entries<any>(d.index?.youtube ?? {})) {
    if (y.upload === 'uploaded') continue;
    const sev: TodoSeverity = y.gate === 'ready_for_publish_approval' || y.package === 'ready_for_selection' ? 'review' : 'todo';
    const what = y.package === 'ready_for_selection' ? 'gói YouTube chờ bạn chọn title + thumbnail' : GATE_VI[y.gate] ?? y.gate;
    add(sev, 'youtube', vid, `${vid}: ${what}`, [`${data}/youtube.json`], {
      detail_vi: y.schedule ? `Lịch đăng: ${y.schedule}` : 'Chưa có lịch đăng',
    });
  }

  const order: Record<TodoSeverity, number> = { blocker: 0, review: 1, todo: 2, info: 3 };
  return todos.sort((a, b) => order[a.severity] - order[b.severity]);
}

export function todoCounts(todos: Todo[]): Record<TodoSeverity, number> {
  const out: Record<TodoSeverity, number> = { blocker: 0, review: 0, todo: 0, info: 0 };
  for (const t of todos) out[t.severity]++;
  return out;
}
