// API contract between studio/server and studio/web. Types only.
// Data documents themselves are defined by tools/studio/schemas/*.schema.json;
// the shapes here are the subset the studio reads, plus derived views.

export type StageStatus = 'unknown' | 'not_started' | 'in_progress' | 'review' | 'done' | 'blocked';
export type PartStatus = 'draft' | 'review' | 'approved' | 'superseded';
export type VideoStatus = 'planned' | 'in_progress' | 'review' | 'done' | 'published';

export interface Stage {
  status: StageStatus;
  note_vi: string;
  updated_at: string | null;
}

export interface Part {
  part: string;
  script_path: string;
  status: PartStatus;
  note_vi: string;
}

export interface Video {
  id: string;
  title: string;
  parts: string[];
  status: VideoStatus;
  note_vi?: string;
  youtube_url?: string | null;
  /** true when episode.json has no `videos` (default single video). */
  implicit?: boolean;
}

/** data/episode.json (the PROJECT registry; field `episode` is the project ID). */
export interface EpisodeDoc {
  schema_version: 1;
  episode: string;
  updated_at: string;
  revision?: number;
  title: string;
  docs: Record<string, string | string[] | null>;
  parts: Part[];
  stages: Record<string, Stage>;
  videos?: Video[];
}

export type TodoSeverity = 'blocker' | 'review' | 'todo' | 'info';

/** A derived "what to do next" item. Never stored; recomputed from data. */
export interface Todo {
  id: string;
  severity: TodoSeverity;
  area: string;
  title_vi: string;
  detail_vi?: string;
  /** Repo-relative files/folders to look at. */
  paths: string[];
  count?: number;
}

export interface StageProgress {
  key: string;
  status: StageStatus;
  note_vi: string;
  updated_at: string | null;
}

export interface ProjectSummary {
  id: string;
  title: string;
  initialized: boolean;
  revision: number | null;
  updated_at: string | null;
  /** 0..1, weighted by stage status. */
  progress: number;
  stages: StageProgress[];
  next_stage: string | null;
  videos: Video[];
  parts: number;
  todo_counts: Record<TodoSeverity, number>;
  folders: { research: boolean; production: boolean; scripts: boolean };
}

export interface DocLink {
  key: string;
  label_vi: string;
  path: string | null;
  exists: boolean;
}

export interface ProjectDetail extends ProjectSummary {
  episode: EpisodeDoc | null;
  index: Record<string, unknown> | null;
  docs: DocLink[];
  parts_detail: Part[];
  todos: Todo[];
  validation: { ok: boolean; problems: string[]; checked_at: string } | null;
  folder_paths: { research: string; production: string; scripts: string };
}

export interface Meta {
  repo_root: string;
  project_name: string;
  stages: string[];
  stage_statuses: StageStatus[];
  part_statuses: PartStatus[];
  video_statuses: VideoStatus[];
}

export interface SkillInfo {
  name: string;
  description: string;
  path: string;
  files: string[];
  updated_at: string;
}

export interface HandbookDoc {
  path: string;
  title: string;
  updated_at: string;
}

export interface HandbookGroup {
  key: string;
  label_vi: string;
  docs: HandbookDoc[];
}

export interface Handbook {
  skills: SkillInfo[];
  groups: HandbookGroup[];
}

export interface FileContent {
  path: string;
  content: string;
  updated_at: string;
  bytes: number;
}

/** Body of every write; `revision` is the episode.json revision the edit is based on. */
export interface StageUpdate {
  status: StageStatus;
  note_vi?: string;
  revision: number;
}
export interface PartUpdate {
  status: PartStatus;
  note_vi?: string;
  revision: number;
}

export interface ApiError {
  statusCode: number;
  message: string;
  conflict?: boolean;
}

// ------------------------------------------------------------------ assets (step 3)

export type MediaKind = 'image' | 'video' | 'audio' | 'text' | 'other';
export type AssetType = 'image' | 'clip' | 'sfx' | 'ambience' | 'music';
export type AssetStatus = 'candidate' | 'missing' | 'downloaded' | 'generated' | 'inspected' | 'cleared' | 'rejected';
export type LicenseClass = 'ok' | 'sharealike' | 'unverified' | 'reject' | 'generated';
export type VoiceState = 'not_rendered' | 'stale' | 'rendered' | 'needs_retake' | 'approved';

/** A file on disk referenced by the data (or found untracked). */
export interface FileRef {
  path: string;
  exists: boolean;
  /** Recorded in media.lock.json: safe on Google Drive (streamable even when not on this disk). */
  on_drive?: boolean;
  bytes: number | null;
  media: MediaKind;
  mime: string;
}

/** Entry of data/assets.json plus disk facts. */
export interface AssetItem {
  id: string;
  type: AssetType;
  origin: string;
  status: AssetStatus;
  file: FileRef | null;
  sidecar: string | null;
  parent_id: string | null;
  request: { kind: string; id: string } | null;
  source: { site: string | null; page_url: string | null; file_url: string | null; creator: string | null };
  license: { name: string | null; class: LicenseClass; evidence: string | null; credit_text: string | null };
  tech: Record<string, unknown>;
  uses: { scene_id: string | null; line_ids: string[]; note: string }[];
  notes: string;
  updated_at: string;
}

export interface ImageAttemptView {
  n: number;
  status: string;
  model: string;
  file: FileRef | null;
  width: number | null;
  height: number | null;
  error: string | null;
  created_at: string;
}

export interface ImageRequestView {
  id: string;
  status: string;
  scene_id: string | null;
  purpose_vi: string;
  prompt: string;
  aspect_ratio: string;
  asset_id: string | null;
  attempts: ImageAttemptView[];
  updated_at: string;
}

export interface SoundCandidateView {
  id: string;
  source: string;
  title: string;
  duration_s: number | null;
  license: string;
  license_class: string;
  creator: string;
  page_url: string;
  preview_url: string;
  status: string;
  asset_id: string | null;
  notes: string;
}

export interface SoundCueView {
  id: string;
  kind: string;
  status: string;
  scene_id: string | null;
  brief_vi: string;
  queries: { vi: string; en: string };
  candidates: SoundCandidateView[];
  asset_ids: string[];
  updated_at: string;
}

export interface VoiceTakeView {
  take: number;
  voice: string;
  status: string;
  file: FileRef | null;
  duration_s: number | null;
  text_match: number | null;
  qc_flags: string[];
  /** 'aryice' or 'elevenlabs'. */
  provider: string;
  model_id: string | null;
  /** Tagged text sent to ElevenLabs, when it differs from the spoken line. */
  delivery_text: string | null;
  current: boolean;
  matches_text: boolean;
  matches_cast: boolean;
}

export interface VoiceLineView {
  id: string;
  scene: string;
  role: string;
  /** Script line as shown and copied: redactions appear as █████, not as the spoken placeholder. */
  text: string;
  text_vi: string;
  /** The line with the redaction noise, as built into the part's voice track. */
  redacted_preview: { file: FileRef; take: number; stale: boolean } | null;
  planned_voice: string | null;
  /** 'aryice' (default) or 'elevenlabs'; ElevenLabs voices are IDs, so show the name. */
  planned_provider: string;
  planned_voice_name: string | null;
  /** Compiled audio-tag delivery (ElevenLabs roles only). */
  delivery: string | null;
  casting_status: 'unassigned' | 'proposed' | 'approved';
  state: VoiceState;
  review: { status: string; chosen_take: number | null; notes: string; actor: string | null };
  takes: VoiceTakeView[];
}

export interface VoicePartView {
  part: string;
  revision: number;
  script_revision: number;
  cast_revision: number;
  states: Partial<Record<VoiceState, number>>;
  lines: VoiceLineView[];
}

export interface VoiceReviewUpdate {
  revision: number;
  script_revision: number;
  cast_revision?: number;
  status: 'pending' | 'approved' | 'needs_retake';
  choose?: number;
  note?: string;
}

/** Approve the current take of several routine lines in one write (all or nothing). */
export interface VoiceBulkReview {
  revision: number;
  script_revision: number;
  cast_revision: number;
  lines: string[];
}

export interface AuditionView {
  id: string;
  role: string;
  text: string;
  created_at: string;
  results: { voice: string; verdict: string | null; notes: string; file: FileRef | null }[];
}

export interface VoiceInfo {
  id: string;
  gender: string;
  description_vi: string;
}

export interface CastingRoleView {
  role: string;
  voice: string | null;
  status: 'unassigned' | 'proposed' | 'approved';
  profile_vi: string;
  rationale_vi: string;
  candidates: { voice: string; rationale_vi: string }[];
  parts: string[];
  scenes: string[];
  lines: { id: string; text: string; text_vi: string }[];
}

export interface AuditionPlanView {
  id: string;
  role: string;
  part: number;
  line_id: string;
  text: string;
  voices: string[];
  status: 'proposed' | 'approved' | 'rendering' | 'completed' | 'failed';
}

export interface CastingUpdate {
  revision: number;
  script_revisions: Record<string, number>;
  role: string;
  action: 'propose' | 'approve' | 'plan' | 'approve-plan' | 'audition-verdict';
  voice?: string;
  profile_vi?: string;
  rationale_vi?: string;
  candidates?: { voice: string; rationale_vi: string }[];
  /** With `propose`: the user confirmed using a voice another role already has. */
  allow_shared?: boolean;
  line_id?: string;
  voices?: string[];
  plan_id?: string;
  audition_id?: string;
  verdict?: string | null;
  listened?: boolean;
  note?: string;
}

export interface OutputView {
  label_vi: string;
  part: string | null;
  file: FileRef;
  note?: string;
}

export interface AssetLibrary {
  project: string;
  revisions: { assets: number; cast: number; scripts: Record<string, number> };
  registered: AssetItem[];
  images: ImageRequestView[];
  sounds: SoundCueView[];
  voice: VoicePartView[];
  auditions: AuditionView[];
  casting: CastingRoleView[];
  audition_plans: AuditionPlanView[];
  voice_catalog: VoiceInfo[];
  outputs: OutputView[];
  documents: FileRef[];
  untracked: FileRef[];
  totals: { files: number; bytes: number; missing: number; untracked: number };
  vocab: { asset_statuses: AssetStatus[]; license_classes: LicenseClass[] };
}

export interface AssetUpdate {
  revision: number;
  status?: AssetStatus;
  license_class?: LicenseClass;
  license?: string;
  credit?: string;
  note?: string;
}

export interface AssetBulkClear {
  revision: number;
  ids: string[];
}

// ------------------------------------------------------------------ Drive sync (step 4)

export type FileState = 'synced' | 'local' | 'modified' | 'remote' | 'unchecked' | 'lost' | 'excluded' | 'export';
export type SyncKind = 'push' | 'pull' | 'free';

export interface ScopeFile {
  path: string;
  state: FileState;
  size: number;
  local: boolean;
  drive_id: string | null;
  uploaded_at: string | null;
  /** Exclude pattern that keeps this file off Drive (state 'excluded'). */
  excluded_by: string | null;
  /** Span label of a suspected finished export (V01, V01-INTRO…), state 'export'. */
  export_label: string | null;
}

export interface ScopeStatus {
  /** production/SCP-XXXX */
  scope: string;
  label: string;
  summary: Partial<Record<FileState, { count: number; bytes: number }>>;
  files: ScopeFile[];
  lock_file: string;
}

export interface SyncAuth {
  configured: boolean;
  loggedIn: boolean;
  expired: boolean;
  expiredAt: number | null;
  mode: 'testing' | 'production';
  obtainedAt: number | null;
  expiresAt: number | null;
  problem: string | null;
  clientFile: string | null;
  clientAtRisk: boolean;
  configDir: string;
  login: { pending: boolean; error: string | null };
}

export interface SyncJob {
  id: string;
  kind: SyncKind;
  scopes: string[];
  paths: string[];
  resumeOf: string | null;
  resumedBy?: string;
  status: 'queued' | 'running' | 'done' | 'partial' | 'failed' | 'cancelled' | 'interrupted' | 'resumed';
  phase: string | null;
  total: number;
  index: number;
  bytesTotal: number;
  bytesDone: number;
  current: string | null;
  currentDone: number;
  currentTotal: number;
  speed: number;
  eta: number | null;
  ok: number;
  failed: number;
  errors: { path: string | null; message: string }[];
  created: number;
  started?: number;
  finished?: number;
  note?: string | null;
  authExpired?: boolean;
}

export interface SyncState {
  auth: SyncAuth;
  account: { name: string | null; email: string | null; usage: number | null; limit: number | null } | null;
  accountError: string | null;
  drive_root: { id: string | null; name: string | null };
  repo_config_file: string;
  scopes: string[];
  selected: string[] | null;
  /** studio/media-sync.json → exclude: files never synced (finished videos, renders…). */
  exclude: string[];
  hashing: { running: boolean; done: number; total: number; current: string | null };
  busy: boolean;
}

// ---------------------------------------------------------------- YouTube (data/youtube.json)
// Computed by tools/youtube/youtube_tool.py report --json; schema tools/studio/schemas/youtube.schema.json.

export type YoutubeCheckStatus = 'pass' | 'warn' | 'needs_creator' | 'fail';
export type YoutubeGateStatus = 'not_run' | 'blocked' | 'needs_creator' | 'ready_for_publish_approval';

export interface YoutubeCheck {
  id: string;
  status: YoutubeCheckStatus;
  detail_vi: string;
  asset_ids?: string[];
}

export interface YoutubeDecision {
  value: boolean | null;
  by: 'user' | 'proposed' | null;
  user_said: string | null;
  at: string | null;
}

export interface YoutubeScheduleEntry {
  id: string;
  publish_at: string;
  timezone: string;
  status: 'proposed' | 'confirmed' | 'scheduled' | 'published' | 'cancelled';
  reason_vi: string;
  evidence: string;
  created_at: string;
  actual_published_at: string | null;
  history: { at: string; status: string; source: string; reason_vi: string }[];
}

export interface YoutubeVideoRecord {
  package: {
    status: 'empty' | 'draft' | 'ready_for_selection' | 'selected';
    source_work: { title: string; authors: string[]; url: string; license: string; license_url: string };
    titles: { id: string; text: string; angle: string; promise_vi: string; status: 'candidate' | 'selected' | 'rejected' }[];
    pairs: {
      id: string; title_id: string; concept_vi: string; overlay: string; honesty_vi: string;
      image_request_ids: string[]; status: 'candidate' | 'selected' | 'rejected';
    }[];
    description: string;
    credits_block: string;
    pinned_comment: string | null;
    tags: string[];
    chapters: { label: string; anchor: string; offset_s?: number }[];
    thumbnail: { asset_id: string | null; mobile_qa: { at: string; result: 'pass' | 'fail'; note_vi: string } | null; style_vi?: string };
    creator_decisions_vi?: string[];
    updated_at: string | null;
  };
  upload_settings: { made_for_kids: YoutubeDecision; ai_disclosure: YoutubeDecision; language: string; category: string; captions: string | null };
  rights: {
    risk_acceptances: { asset_ids: string[]; decision_vi: string; user_said: string; at: string }[];
    exclusions: { asset_id: string; reason_vi: string; user_said: string; at: string }[];
  };
  gate: {
    status: YoutubeGateStatus;
    checked_at: string | null;
    render: { path: string; sha256: string; bytes: number; duration_s: number | null; draft: string | null; expected_duration_s: number | null } | null;
    checks: YoutubeCheck[];
    description_chars: number | null;
  };
  publication_approval: { status: 'none' | 'approved'; video_sha256: string | null; user_said: string | null; at: string | null };
  schedule: YoutubeScheduleEntry[];
  upload: { status: 'waiting_upload' | 'uploaded'; youtube_url: string | null; video_id: string | null; recorded_at: string | null };
  observations: { window_hours: number; observed_at: string; source: string; metrics: Record<string, number> }[];
  handoff: { generated_at: string | null; path: string | null; ready: boolean; problems_vi: string[] };
}

export interface YoutubeCredit {
  asset_id: string;
  type: string;
  origin: string;
  status: string;
  license: string | null;
  license_class: string | null;
  kind: 'by-sa' | 'by' | 'generated' | 'site-credit' | 'free';
  creators: string[];
  evidence: string[];
  via: string | null;
}

export interface YoutubeLive {
  video: string;
  status: Exclude<YoutubeGateStatus, 'not_run'>;
  checks: YoutubeCheck[];
  description: string;
  description_chars: number;
  chapters: { at_s: number; label: string }[];
  credits: YoutubeCredit[];
  thumbnail: { asset_id: string; path: string; width: number; height: number; bytes: number } | null;
  thumbnail_candidates: YoutubeThumbCandidates[];
  /** extra languages: translated title + description and subtitles (tools/youtube/subtitles_tool.py) */
  localizations?: YoutubeLocalization[];
}

export interface YoutubeLocalization {
  lang: string;
  youtube_name: string;
  name_vi: string;
  title: string;
  description: string;
  description_chars: number;
  status: 'draft' | 'ready';
  subtitle: { status: 'pass' | 'warn' | 'fail'; problems: string[]; warnings: string[]; cues: number; path: string | null };
  problems: string[];
  warnings: string[];
  check: 'pass' | 'warn' | 'fail';
}

export interface YoutubeThumbCandidate {
  /** mock = local mock-up in capcut/thumbnail-drafts; layer = AI image request; composed = IMG-THUMB asset */
  kind: 'mock' | 'layer' | 'composed';
  label: string;
  status: string;
  path: string | null;
  small_path: string | null;
  note_vi: string;
  prompt?: string;
}

export interface YoutubeThumbCandidates {
  pair: string;
  items: YoutubeThumbCandidate[];
}

export interface YoutubeReport {
  revision: number;
  videos: Record<string, { record: YoutubeVideoRecord; live: YoutubeLive; handoff_problems_vi: string[]; handoff_files: YoutubeHandoffFiles; schedule_label: string; title: string }>;
}

export interface YoutubeHandoffFile {
  name: string;
  path: string;
  bytes: number;
  modified_at: string;
}

export interface YoutubeHandoffFiles {
  folder: string;
  exists: boolean;
  files: YoutubeHandoffFile[];
  total_bytes: number;
  free_bytes: number | null;
  zip: { name: string; path: string; bytes: number; created_at: string; files: string[]; stale_vi: string[] } | null;
}

export type YoutubeAction =
  | { action: 'select'; video: string; revision: number; pair: string; user_said?: string }
  | { action: 'settings'; video: string; revision: number; made_for_kids?: boolean; ai_disclosure?: boolean; user_said?: string }
  | { action: 'risk'; video: string; revision: number; asset_ids: string[]; decision_vi?: string; user_said?: string }
  | { action: 'thumbnail-qa'; video: string; revision: number; result: 'pass' | 'fail'; note_vi?: string }
  | { action: 'schedule-record'; video: string; revision: number; status: 'confirmed' | 'scheduled' | 'published' | 'cancelled'; reason_vi?: string; actual_published_at?: string; user_said?: string }
  | { action: 'record-upload'; video: string; revision: number; url: string; user_said?: string }
  | { action: 'approve-publication'; video: string; revision: number; user_said?: string }
  | { action: 'gate' | 'handoff' | 'handoff-zip'; video: string; revision: number };
