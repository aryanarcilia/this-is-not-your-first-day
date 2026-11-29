// Pure helpers: media types by extension, and the voice-line state rule shared
// with tools/studio/studio_store.py (voice_state / current_take). Keep in step.
import type { MediaKind, VoiceState } from '@studio/shared';

const MIME: Record<string, string> = {
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.svg': 'image/svg+xml',
  '.mp4': 'video/mp4',
  '.m4v': 'video/mp4',
  '.mov': 'video/quicktime',
  '.webm': 'video/webm',
  '.wav': 'audio/wav',
  '.mp3': 'audio/mpeg',
  '.aac': 'audio/aac',
  '.m4a': 'audio/mp4',
  '.ogg': 'audio/ogg',
  '.flac': 'audio/flac',
  '.aif': 'audio/aiff',
  '.aiff': 'audio/aiff',
  '.md': 'text/markdown; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.srt': 'text/plain; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.csv': 'text/csv; charset=utf-8',
  '.pdf': 'application/pdf',
};

export const ext = (p: string) => {
  const m = /\.[^./]+$/.exec(p);
  return m ? m[0].toLowerCase() : '';
};

export const mimeOf = (p: string) => MIME[ext(p)] ?? 'application/octet-stream';

export function mediaKind(p: string): MediaKind {
  const m = mimeOf(p);
  if (m.startsWith('image/')) return 'image';
  if (m.startsWith('video/')) return 'video';
  if (m.startsWith('audio/')) return 'audio';
  if (m.startsWith('text/') || m.startsWith('application/json')) return 'text';
  return 'other';
}

/** Binary media the edit may use (what "untracked" scanning looks for). */
export const isMedia = (p: string) => ['image', 'video', 'audio'].includes(mediaKind(p));

export interface TakeLike {
  take: number;
  status: string;
  text_hash: string;
}
export interface VoiceLineLike<T extends TakeLike = TakeLike> {
  takes: T[];
  review: { status: string };
}

export function currentTake<T extends TakeLike>(lineHash: string, voice: VoiceLineLike<T> | undefined): T | null {
  const takes = (voice?.takes ?? []).filter((t) => (t.status === 'generated' || t.status === 'chosen') && t.text_hash === lineHash);
  const chosen = takes.filter((t) => t.status === 'chosen');
  const pool = chosen.length ? chosen : takes;
  return pool.length ? pool[pool.length - 1] : null;
}

export function voiceState(lineHash: string, voice: VoiceLineLike | undefined): VoiceState {
  const v = voice ?? { takes: [], review: { status: 'pending' } };
  const current = currentTake(lineHash, v);
  if (v.review.status === 'approved' && current) return 'approved';
  if (v.review.status === 'needs_retake') return 'needs_retake';
  if (current) return 'rendered';
  if (v.takes.length) return v.takes.some((t) => t.text_hash !== lineHash) ? 'stale' : 'not_rendered';
  return 'not_rendered';
}
