import { QueryClient, useQuery, useQueryClient } from '@tanstack/react-query';
import type {
  AssetBulkClear,
  AssetLibrary,
  AssetUpdate,
  FileContent,
  Handbook,
  Meta,
  PartUpdate,
  ProjectDetail,
  ProjectSummary,
  ScopeStatus,
  StageUpdate,
  SyncJob,
  SyncKind,
  SyncState,
  VoiceReviewUpdate,
  VoiceBulkReview,
  CastingUpdate,
  YoutubeAction,
  YoutubeReport,
} from '@studio/shared';
import { useEffect } from 'react';

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
    readonly conflict = false,
  ) {
    super(message);
  }
}

async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, { ...init, headers: { 'Content-Type': 'application/json', ...init?.headers } });
  if (!res.ok) {
    let body: any = null;
    try {
      body = await res.json();
    } catch {
      // Non-JSON error.
    }
    const msg = Array.isArray(body?.message) ? body.message.join('; ') : body?.message || res.statusText;
    throw new ApiError(msg, res.status, Boolean(body?.conflict) || res.status === 409);
  }
  return res.json() as Promise<T>;
}

export const queryClient = new QueryClient({
  defaultOptions: { queries: { staleTime: 10_000, refetchOnWindowFocus: true, retry: 1 } },
});

export const keys = {
  meta: ['meta'] as const,
  projects: ['projects'] as const,
  project: (id: string) => ['project', id] as const,
  assets: (id: string) => ['assets', id] as const,
  youtube: (id: string) => ['youtube', id] as const,
  handbook: ['handbook'] as const,
  file: (path: string) => ['file', path] as const,
  syncState: ['sync', 'state'] as const,
  syncStatus: ['sync', 'status'] as const,
  syncScope: (scope: string) => ['sync', 'scope', scope] as const,
  syncJobs: ['sync', 'jobs'] as const,
};

export const useMeta = () => useQuery({ queryKey: keys.meta, queryFn: () => request<Meta>('/api/meta'), staleTime: Infinity });
export const useProjects = () => useQuery({ queryKey: keys.projects, queryFn: () => request<ProjectSummary[]>('/api/projects') });
export const useProject = (id: string) =>
  useQuery({ queryKey: keys.project(id), queryFn: () => request<ProjectDetail>(`/api/projects/${encodeURIComponent(id)}`) });
export const useAssets = (id: string) =>
  useQuery({ queryKey: keys.assets(id), queryFn: () => request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/assets`) });
export const useYoutube = (id: string) =>
  useQuery({ queryKey: keys.youtube(id), queryFn: () => request<YoutubeReport>(`/api/projects/${encodeURIComponent(id)}/youtube`) });
export const mediaUrl = (id: string, path: string) => `/api/projects/${encodeURIComponent(id)}/media?path=${encodeURIComponent(path)}`;
export const useHandbook = () => useQuery({ queryKey: keys.handbook, queryFn: () => request<Handbook>('/api/handbook') });
export const useFile = (path: string | null) =>
  useQuery({
    queryKey: keys.file(path ?? ''),
    queryFn: () => request<FileContent>(`/api/files?path=${encodeURIComponent(path!)}`),
    enabled: Boolean(path),
  });

const post = <T>(url: string, body?: unknown) => request<T>(url, { method: 'POST', body: body === undefined ? undefined : JSON.stringify(body) });

export const useSyncState = (fast: boolean) =>
  useQuery({ queryKey: keys.syncState, queryFn: () => request<SyncState>('/api/sync/state'), refetchInterval: fast ? 2000 : 15_000 });
export const useSyncStatus = (fast: boolean) =>
  useQuery({ queryKey: keys.syncStatus, queryFn: () => request<ScopeStatus[]>('/api/sync/status'), refetchInterval: fast ? 3000 : 30_000 });
export const useSyncScope = (scope: string | null, fast: boolean) =>
  useQuery({
    queryKey: keys.syncScope(scope ?? ''),
    queryFn: () => request<ScopeStatus>(`/api/sync/scope?scope=${encodeURIComponent(scope!)}`),
    enabled: Boolean(scope),
    refetchInterval: fast ? 3000 : false,
  });
export const useSyncJobs = (fast: boolean) =>
  useQuery({
    queryKey: keys.syncJobs,
    queryFn: () => request<{ jobs: SyncJob[]; hashing: SyncState['hashing'] }>('/api/sync/jobs'),
    refetchInterval: fast ? 1000 : 10_000,
  });

export const syncApi = {
  login: () => post<{ url: string }>('/api/sync/login'),
  cancelLogin: () => post('/api/sync/login/cancel'),
  logout: () => post('/api/sync/logout'),
  select: (scopes: string[]) => post<{ selected: string[] }>('/api/sync/selection', { scopes }),
  exclude: (patterns: string[]) => post<{ exclude: string[] }>('/api/sync/exclude', { patterns }),
  sweepExports: (scope: string) => post<{ moves: { path: string; to: string; label: string | null }[] }>('/api/sync/exports/sweep', { scope }),
  start: (kind: SyncKind, target: { scopes?: string[]; paths?: string[] }) => post<SyncJob>('/api/sync/jobs', { kind, ...target }),
  cancel: (id: string) => post<SyncJob>(`/api/sync/jobs/cancel?id=${encodeURIComponent(id)}`),
  resume: (id: string) => post<SyncJob>(`/api/sync/jobs/resume?id=${encodeURIComponent(id)}`),
};

export const api = {
  bulkClearAssets: (id: string, body: AssetBulkClear) =>
    request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/assets/bulk-clear`, { method: 'PUT', body: JSON.stringify(body) }),
  setCasting: (id: string, body: CastingUpdate) =>
    request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/casting`, { method: 'PUT', body: JSON.stringify(body) }),
  reviewVoice: (id: string, part: string, line: string, body: VoiceReviewUpdate) =>
    request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/voice/${encodeURIComponent(part)}/${encodeURIComponent(line)}/review`,
      { method: 'PUT', body: JSON.stringify(body) }),
  bulkReviewVoice: (id: string, part: string, body: VoiceBulkReview) =>
    request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/voice/${encodeURIComponent(part)}/bulk-review`,
      { method: 'PUT', body: JSON.stringify(body) }),
  setStage: (id: string, stage: string, body: StageUpdate) =>
    request<ProjectDetail>(`/api/projects/${encodeURIComponent(id)}/stages/${stage}`, { method: 'PUT', body: JSON.stringify(body) }),
  setPart: (id: string, part: string, body: PartUpdate) =>
    request<ProjectDetail>(`/api/projects/${encodeURIComponent(id)}/parts/${part}`, { method: 'PUT', body: JSON.stringify(body) }),
  setAsset: (id: string, assetId: string, body: AssetUpdate) =>
    request<AssetLibrary>(`/api/projects/${encodeURIComponent(id)}/assets/${assetId}`, { method: 'PUT', body: JSON.stringify(body) }),
  youtube: (id: string, body: YoutubeAction) =>
    request<YoutubeReport>(`/api/projects/${encodeURIComponent(id)}/youtube`, { method: 'PUT', body: JSON.stringify(body) }),
  validate: (id: string) => request<ProjectDetail>(`/api/projects/${encodeURIComponent(id)}/validate`, { method: 'POST' }),
};

/** Refetch whatever a file change on disk touches (AI/CLI edits show up without reload). */
export function useLiveRefresh() {
  const qc = useQueryClient();
  useEffect(() => {
    const es = new EventSource('/api/events');
    es.addEventListener('change', (e) => {
      const data = JSON.parse((e as MessageEvent).data) as { paths: string[]; projects: string[] };
      qc.invalidateQueries({ queryKey: keys.projects });
      data.projects.forEach((p) => {
        qc.invalidateQueries({ queryKey: keys.project(p) });
        qc.invalidateQueries({ queryKey: keys.assets(p) });
        qc.invalidateQueries({ queryKey: keys.youtube(p) });
      });
      if (data.paths.some((p) => p.endsWith('.md') || p.startsWith('.agents/'))) qc.invalidateQueries({ queryKey: keys.handbook });
      data.paths.forEach((p) => qc.invalidateQueries({ queryKey: keys.file(p) }));
    });
    return () => es.close();
  }, [qc]);
}
