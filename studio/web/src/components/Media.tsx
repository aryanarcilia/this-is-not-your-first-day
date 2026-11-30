import type { FileRef } from '@studio/shared';
import { useState } from 'react';
import { mediaUrl } from '../lib/api';
import { Badge } from './ui';

export function formatBytes(n: number | null | undefined): string {
  if (n == null) return '—';
  if (n < 1024) return `${n} B`;
  if (n < 1024 ** 2) return `${(n / 1024).toFixed(1)} KB`;
  if (n < 1024 ** 3) return `${(n / 1024 ** 2).toFixed(1)} MB`;
  return `${(n / 1024 ** 3).toFixed(2)} GB`;
}

/** Shows a project file: thumbnail / player when it is on this machine, a "missing" badge otherwise. */
export function MediaPreview({ project, file, size = 'sm', onPlay }: { project: string; file: FileRef | null; size?: 'sm' | 'lg'; onPlay?: () => void }) {
  const [open, setOpen] = useState(false);
  if (!file) return <span className="text-xs text-ink-700">không có file</span>;
  if (!file.exists && !file.on_drive) return <Badge tone="blocker">thiếu (không có trên Drive)</Badge>;
  const url = mediaUrl(project, file.path);
  const drive = !file.exists && <span className="ml-1 align-middle"><Badge tone="info">Drive</Badge></span>;
  if (!file.exists && file.media === 'image') {
    // Not on this disk: stream on demand rather than pulling every thumbnail from Drive.
    return (
      <a href={url} target="_blank" rel="noreferrer" className="text-xs text-sky-300 hover:underline">
        Xem từ Drive {drive}
      </a>
    );
  }
  if (file.media === 'image') {
    return (
      <>
        <button onClick={() => setOpen(true)} className="block overflow-hidden rounded border border-ink-800 bg-ink-950" title="Phóng to">
          <img src={url} loading="lazy" alt="" className={size === 'lg' ? 'h-40 w-auto object-contain' : 'h-14 w-20 object-cover'} />
        </button>
        {open && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/85 p-8" onClick={() => setOpen(false)}>
            <img src={url} alt="" className="max-h-full max-w-full object-contain" />
            <div className="absolute bottom-4 left-1/2 -translate-x-1/2 font-mono text-xs text-ink-300">{file.path}</div>
          </div>
        )}
      </>
    );
  }
  if (file.media === 'audio')
    return (
      <span className="inline-flex items-center">
        <audio controls preload="none" src={url} onPlay={onPlay} className="h-8 w-64 max-w-full" />
        {drive}
      </span>
    );
  if (file.media === 'video') return <video controls preload={file.exists ? 'metadata' : 'none'} src={url} className={size === 'lg' ? 'max-h-64 rounded' : 'h-14 w-24 rounded bg-black object-cover'} />;
  return <span className="text-xs text-ink-500">{file.mime}</span>;
}
