import ReactMarkdown from 'react-markdown';
import { Link } from 'react-router';
import remarkGfm from 'remark-gfm';

/** Strip YAML frontmatter and show it as a small key/value table instead. */
function split(text: string): { meta: [string, string][]; body: string } {
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(text);
  if (!m) return { meta: [], body: text };
  const meta = m[1]
    .split(/\r?\n/)
    .map((l) => /^([A-Za-z0-9_-]+):\s*(.*)$/.exec(l))
    .filter((x): x is RegExpExecArray => Boolean(x))
    .map((x) => [x[1], x[2]] as [string, string]);
  return { meta, body: text.slice(m[0].length) };
}

/** Resolve a relative markdown link against the current document's folder. */
function resolve(base: string, href: string): string | null {
  if (/^[a-z]+:/i.test(href) || href.startsWith('#')) return null;
  const parts = (href.startsWith('/') ? [] : base.split('/').slice(0, -1)).concat(href.replace(/^\//, '').split('#')[0].split('/'));
  const out: string[] = [];
  for (const p of parts) {
    if (p === '..') out.pop();
    else if (p && p !== '.') out.push(p);
  }
  return out.join('/');
}

export function Markdown({ text, path }: { text: string; path: string }) {
  const { meta, body } = split(text);
  return (
    <div>
      {meta.length > 0 && (
        <dl className="mb-6 grid grid-cols-[max-content_1fr] gap-x-4 gap-y-1 rounded-md border border-ink-800 bg-ink-850 p-3 text-xs">
          {meta.map(([k, v]) => (
            <div key={k} className="contents">
              <dt className="font-mono text-ink-500">{k}</dt>
              <dd className="text-ink-300">{v}</dd>
            </div>
          ))}
        </dl>
      )}
      <article className="prose-studio">
        <ReactMarkdown
          remarkPlugins={[remarkGfm]}
          components={{
            a: ({ href = '', children }) => {
              const target = resolve(path, href);
              return target ? <Link to={`/file?path=${encodeURIComponent(target)}`}>{children}</Link> : <a href={href} target="_blank" rel="noreferrer">{children}</a>;
            },
          }}
        >
          {body}
        </ReactMarkdown>
      </article>
    </div>
  );
}
