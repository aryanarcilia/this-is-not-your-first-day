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
  voice?: string;
  spoken_text?: string | null;
  /** 'aryice' when absent; ElevenLabs takes also carry model, settings and tagged delivery. */
  provider?: string;
  model_id?: string;
  voice_settings?: Record<string, unknown> | null;
  delivery_text?: string | null;
  /** Hand-set [start_s, end_s] cuts for the redaction noise (tools/timeline/redaction.py). */
  redaction_cuts?: number[][];
}
export interface VoiceLineLike<T extends TakeLike = TakeLike> {
  takes: T[];
  review: { status: string };
  /** Compiled audio-tag delivery (ElevenLabs roles only). */
  delivery?: { text: string } | null;
}

export function spokenText(text: string, cast: any): string {
  for (const [written, spoken] of Object.entries(cast?.pronunciations ?? {})) {
    const escaped = written.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    text = text.replace(new RegExp(`(?<![\\p{L}\\p{N}_])${escaped}(?![\\p{L}\\p{N}_])`, 'gu'), () => String(spoken));
  }
  return text;
}

const ELEVENLABS_DEFAULT_MODEL = 'eleven_v4';

/** Mirror of take_matches() in tools/studio/studio_store.py. */
export function takeMatches(lineHash: string, take: TakeLike, line?: { role: string; text: string }, cast?: any,
  voiceLine?: { delivery?: { text: string } | null }): boolean {
  if (take.text_hash !== lineHash) return false;
  if (!line || !cast) return true;
  const entry = cast.roles?.[line.role];
  const spoken = spokenText(line.text, cast);
  if (!(entry?.status === 'approved' && take.voice === entry.voice && (take.spoken_text || line.text) === spoken)) return false;
  const provider = entry.provider || 'aryice';
  if ((take.provider || 'aryice') !== provider) return false;
  if (provider === 'elevenlabs') {
    const model = entry.model_id || cast.elevenlabs?.default_model || ELEVENLABS_DEFAULT_MODEL;
    if (take.model_id !== model) return false;
    if (JSON.stringify(take.voice_settings ?? null) !== JSON.stringify(entry.voice_settings ?? null)) return false;
    const expected = voiceLine?.delivery?.text || spoken;
    if ((take.delivery_text || spoken) !== expected) return false;
  }
  return true;
}

export function currentTake<T extends TakeLike>(lineHash: string, voice: VoiceLineLike<T> | undefined, line?: { role: string; text: string }, cast?: any): T | null {
  const takes = (voice?.takes ?? []).filter((t) => (t.status === 'generated' || t.status === 'chosen') && takeMatches(lineHash, t, line, cast, voice));
  const chosen = takes.filter((t) => t.status === 'chosen');
  const pool = chosen.length ? chosen : takes;
  return pool.length ? pool[pool.length - 1] : null;
}

export function voiceState(lineHash: string, voice: VoiceLineLike | undefined, line?: { role: string; text: string }, cast?: any): VoiceState {
  const v = voice ?? { takes: [], review: { status: 'pending' } };
  const current = currentTake(lineHash, v, line, cast);
  if (v.review.status === 'approved' && current) return 'approved';
  if (v.review.status === 'needs_retake') return 'needs_retake';
  if (current) return 'rendered';
  if (v.takes.length) return v.takes.some((t) => !takeMatches(lineHash, t, line, cast, v)) ? 'stale' : 'not_rendered';
  return 'not_rendered';
}
