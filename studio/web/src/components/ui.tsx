import { useState, type ReactNode } from 'react';
import { Link } from 'react-router';
import { useMeta } from '../lib/api';
import { TONE } from '../lib/labels';

export function Badge({ tone, children }: { tone: string; children: ReactNode }) {
  return (
    <span className={`inline-flex items-center rounded px-1.5 py-0.5 text-[11px] font-medium ring-1 ring-inset ${TONE[tone] ?? TONE.info}`}>
      {children}
    </span>
  );
}

export const field = 'rounded border border-ink-700 bg-ink-900 px-2.5 py-1.5 text-xs';
export const button = 'rounded border border-ink-700 px-3 py-1.5 text-xs hover:bg-ink-800 disabled:cursor-not-allowed disabled:opacity-40';
export const primaryButton =
  'rounded border border-emerald-600 bg-emerald-600/20 px-3 py-1.5 text-xs font-medium text-emerald-200 hover:bg-emerald-600/30 disabled:cursor-not-allowed disabled:opacity-40';

/** A button that asks for a second click when `confirm` is given; leaving it cancels. */
export function ConfirmButton({ confirm, onConfirm, className, disabled, children }: {
  confirm?: string; onConfirm: () => void; className?: string; disabled?: boolean; children: ReactNode;
}) {
  const [armed, setArmed] = useState(false);
  return (
    <button type="button" className={`${className ?? button} ${armed ? 'ring-2 ring-amber-400' : ''}`} disabled={disabled}
      onBlur={() => setArmed(false)}
      onClick={(e) => {
        if (confirm && !armed) { e.currentTarget.focus(); setArmed(true); return; }
        setArmed(false); onConfirm();
      }}>
      {armed ? confirm : children}
    </button>
  );
}

export function Progress({ value }: { value: number }) {
  return (
    <div className="h-1.5 w-full overflow-hidden rounded-full bg-ink-800" role="progressbar" aria-valuenow={Math.round(value * 100)}>
      <div className="h-full rounded-full bg-emerald-400/80 transition-all" style={{ width: `${Math.round(value * 100)}%` }} />
    </div>
  );
}

export function Card({ title, actions, children, className = '' }: { title?: ReactNode; actions?: ReactNode; children: ReactNode; className?: string }) {
  return (
    <section className={`rounded-lg border border-ink-800 bg-ink-900 ${className}`}>
      {(title || actions) && (
        <header className="flex items-center justify-between gap-3 border-b border-ink-800 px-4 py-2.5">
          <h2 className="text-sm font-semibold text-ink-100">{title}</h2>
          <div className="flex items-center gap-2">{actions}</div>
        </header>
      )}
      <div className="p-4">{children}</div>
    </section>
  );
}

const TEXT_EXT = /\.(md|json|txt|csv|ya?ml)$/i;

/**
 * A repo path: opens text files in the studio viewer, and always offers
 * "open in VS Code" (file or folder) via the vscode:// URL handler.
 */
export function PathLink({ path, label }: { path: string; label?: string }) {
  const meta = useMeta();
  const abs = meta.data ? `${meta.data.repo_root}/${path}` : null;
  return (
    <span className="inline-flex max-w-full items-center gap-1.5 font-mono text-xs">
      {TEXT_EXT.test(path) ? (
        <Link to={`/file?path=${encodeURIComponent(path)}`} className="truncate text-sky-300 hover:underline" title={path}>
          {label ?? path}
        </Link>
      ) : (
        <span className="truncate text-ink-300" title={path}>
          {label ?? path}
        </span>
      )}
      {abs && (
        <a href={`vscode://file${encodeURI(abs)}`} className="shrink-0 rounded px-1 text-[10px] text-ink-500 ring-1 ring-ink-700 hover:text-ink-100" title="Mở trong VS Code">
          VS Code
        </a>
      )}
    </span>
  );
}

export function Spinner({ label = 'Đang tải…' }: { label?: string }) {
  return <div className="p-6 text-sm text-ink-500">{label}</div>;
}

export function ErrorBox({ error }: { error: unknown }) {
  return (
    <div className="rounded-md border border-red-500/40 bg-red-500/10 p-3 text-sm text-red-200">
      {error instanceof Error ? error.message : String(error)}
    </div>
  );
}
