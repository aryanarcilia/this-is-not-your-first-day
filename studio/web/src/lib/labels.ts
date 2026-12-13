import type { PartStatus, StageStatus, TodoSeverity, VideoStatus } from '@studio/shared';

export const STAGE_LABEL: Record<string, string> = {
  research: 'Nghiên cứu',
  outline: 'Outline',
  intro: 'INTRO',
  script: 'Script',
  voice: 'Voice',
  visuals: 'Hình/VFX',
  sound: 'SFX',
  edit: 'CapCut',
  qa: 'QA',
  publish: 'Đóng gói & đăng',
};

export const STAGE_STATUS_LABEL: Record<StageStatus, string> = {
  unknown: 'Chưa rõ',
  not_started: 'Chưa bắt đầu',
  in_progress: 'Đang làm',
  review: 'Chờ duyệt',
  done: 'Xong',
  blocked: 'Bị chặn',
};

export const PART_STATUS_LABEL: Record<PartStatus, string> = {
  draft: 'Nháp',
  review: 'Chờ duyệt',
  approved: 'Đã duyệt',
  superseded: 'Thay thế',
};

export const VIDEO_STATUS_LABEL: Record<VideoStatus, string> = {
  planned: 'Dự kiến',
  in_progress: 'Đang làm',
  review: 'Chờ duyệt',
  done: 'Xong',
  published: 'Đã đăng',
};

export const SEVERITY_LABEL: Record<TodoSeverity, string> = {
  blocker: 'Chặn',
  review: 'Cần bạn duyệt',
  todo: 'Cần làm',
  info: 'Ghi chú',
};

/** Tailwind classes per status tone. */
export const TONE: Record<string, string> = {
  done: 'bg-emerald-500/15 text-emerald-300 ring-emerald-500/30',
  approved: 'bg-emerald-500/15 text-emerald-300 ring-emerald-500/30',
  published: 'bg-emerald-500/15 text-emerald-300 ring-emerald-500/30',
  review: 'bg-amber-500/15 text-amber-300 ring-amber-500/30',
  in_progress: 'bg-sky-500/15 text-sky-300 ring-sky-500/30',
  blocked: 'bg-red-500/15 text-red-300 ring-red-500/30',
  blocker: 'bg-red-500/15 text-red-300 ring-red-500/30',
  todo: 'bg-sky-500/15 text-sky-300 ring-sky-500/30',
  info: 'bg-ink-700/60 text-ink-300 ring-ink-500/30',
  draft: 'bg-ink-700/60 text-ink-300 ring-ink-500/30',
  planned: 'bg-ink-700/60 text-ink-300 ring-ink-500/30',
  superseded: 'bg-ink-800 text-ink-500 ring-ink-700 line-through',
  not_started: 'bg-ink-800 text-ink-500 ring-ink-700',
  unknown: 'bg-ink-800 text-ink-500 ring-ink-700',
};

export function timeAgo(iso: string | null | undefined): string {
  if (!iso) return '—';
  const s = Math.round((Date.now() - new Date(iso).getTime()) / 1000);
  if (s < 60) return 'vừa xong';
  if (s < 3600) return `${Math.floor(s / 60)} phút trước`;
  if (s < 86400) return `${Math.floor(s / 3600)} giờ trước`;
  return new Date(iso).toLocaleDateString('vi-VN');
}

export const ASSET_STATUS_LABEL: Record<string, string> = {
  candidate: 'Ứng viên',
  missing: 'Thiếu file',
  downloaded: 'Đã tải',
  generated: 'Đã tạo',
  inspected: 'Đã xem',
  cleared: 'Đã xác nhận quyền',
  rejected: 'Loại',
};

export const LICENSE_LABEL: Record<string, string> = {
  ok: 'OK',
  sharealike: 'Share-alike',
  unverified: 'Chưa xác minh',
  reject: 'Không dùng được',
  generated: 'AI tạo',
};

export const ASSET_TYPE_LABEL: Record<string, string> = {
  image: 'Ảnh',
  clip: 'Video',
  sfx: 'SFX',
  ambience: 'Ambience',
  music: 'Nhạc',
};

export const CASTING_LABEL: Record<string, string> = {
  unassigned: 'Chưa gán',
  proposed: 'Chờ chốt',
  approved: 'Đã chốt',
};

export const GENDER_LABEL: Record<string, string> = { female: 'Nữ', male: 'Nam' };

export const PLAN_LABEL: Record<string, string> = {
  proposed: 'Chờ cho phép',
  approved: 'Chờ tạo audio',
  rendering: 'Đang tạo',
  completed: 'Xong',
  failed: 'Lỗi',
};

/** ROLE_O5_8 → O5 8, NARRATOR → Narrator. */
export function roleName(role: string): string {
  if (role === 'NARRATOR') return 'Narrator';
  const name = role.replace(/^ROLE_/, '').replace(/^O5_/, 'O5-').replace(/_/g, ' ');
  return name.startsWith('O5-') || name.length <= 4 ? name : name[0] + name.slice(1).toLowerCase();
}

export const VOICE_STATE_LABEL: Record<string, string> = {
  not_rendered: 'Chưa render',
  stale: 'Cũ hơn script',
  rendered: 'Chờ nghe',
  needs_retake: 'Cần thu lại',
  approved: 'Đã duyệt',
};

/** Tone for any of the asset-side statuses (images, sounds, voice, assets, licenses). */
export const ASSET_TONE: Record<string, string> = {
  cleared: 'done',
  kept: 'done',
  approved: 'done',
  fulfilled: 'done',
  ok: 'done',
  downloaded: 'in_progress',
  generated: 'review',
  rendered: 'review',
  shortlisted: 'review',
  selected: 'in_progress',
  inspected: 'review',
  draft: 'draft',
  candidate: 'draft',
  open: 'draft',
  manual: 'info',
  not_rendered: 'draft',
  stale: 'blocked',
  needs_retake: 'blocked',
  missing: 'blocked',
  failed: 'blocked',
  gap: 'blocked',
  reject: 'blocked',
  rejected: 'superseded',
  sharealike: 'review',
  unverified: 'review',
};
