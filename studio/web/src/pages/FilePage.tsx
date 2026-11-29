import { useNavigate, useSearchParams } from 'react-router';
import { Markdown } from '../components/Markdown';
import { ErrorBox, PathLink, Spinner } from '../components/ui';
import { useFile } from '../lib/api';
import { timeAgo } from '../lib/labels';

export function FilePage() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const path = params.get('path');
  const { data, error, isLoading } = useFile(path);
  if (!path) return <div className="p-6"><ErrorBox error="Thiếu ?path=" /></div>;

  return (
    <div className="mx-auto max-w-4xl p-6">
      <div className="mb-5 flex flex-wrap items-center justify-between gap-3 border-b border-ink-800 pb-3">
        <div className="flex min-w-0 items-center gap-3">
          <button className="text-sm text-ink-500 hover:text-ink-100" onClick={() => navigate(-1)}>
            ← Quay lại
          </button>
          <PathLink path={path} />
        </div>
        {data && <span className="text-[11px] text-ink-500">Sửa {timeAgo(data.updated_at)} · {(data.bytes / 1024).toFixed(1)} KB</span>}
      </div>
      {isLoading && <Spinner />}
      {error && <ErrorBox error={error} />}
      {data &&
        (path.endsWith('.md') ? (
          <Markdown text={data.content} path={path} />
        ) : (
          <pre className="overflow-x-auto rounded-md border border-ink-800 bg-ink-900 p-4 font-mono text-xs leading-relaxed text-ink-300">
            {path.endsWith('.json') ? JSON.stringify(JSON.parse(data.content), null, 2) : data.content}
          </pre>
        ))}
    </div>
  );
}
