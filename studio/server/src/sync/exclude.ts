// Exclude patterns for Drive sync (studio/media-sync.json → "exclude").
//
// Finished videos and other outputs must never go to Drive (user 2026-12-02):
// only the ingredients that let another machine rebuild the edit are synced.
// Patterns follow a small, gitignore-like syntax on repo-relative paths:
//
//   *.production.*            no "/": matches the file name in any folder
//   production/*/exports/     trailing "/": that folder and everything below it
//   production/*/capcut/**    contains "/": matched against the whole path
//   # comment                 ignored; blank lines too
//
// "*" stays inside one path segment, "**" crosses folders, "?" is one character.
// Matching ignores case (macOS file names are case-insensitive).

export interface ExcludeRule {
  pattern: string;
  test: (rel: string) => boolean;
}

const escape = (s: string) => s.replace(/[.+^${}()|[\]\\]/g, '\\$&');

function globToRegex(glob: string): string {
  let out = '';
  for (let i = 0; i < glob.length; i++) {
    const c = glob[i];
    if (c === '*') {
      if (glob[i + 1] === '*') {
        // "**/" may also match zero folders
        if (glob[i + 2] === '/') {
          out += '(?:.*/)?';
          i += 2;
        } else {
          out += '.*';
          i += 1;
        }
      } else out += '[^/]*';
    } else if (c === '?') out += '[^/]';
    else out += escape(c);
  }
  return out;
}

export function cleanPatterns(input: unknown): string[] {
  const list = Array.isArray(input) ? input : typeof input === 'string' ? input.split(/\r?\n/) : [];
  const seen = new Set<string>();
  return list
    .map((p) => String(p ?? '').trim().replace(/^\.?\/+/, ''))
    .filter((p) => p && !p.startsWith('#') && !seen.has(p) && seen.add(p));
}

export function compileExclude(patterns: string[]): ExcludeRule[] {
  return cleanPatterns(patterns).map((pattern) => {
    const dir = pattern.endsWith('/');
    const body = dir ? pattern.replace(/\/+$/, '') : pattern;
    const anchored = body.includes('/');
    const core = globToRegex(body);
    // folder: the folder itself or anything inside it
    const tail = dir ? '(?:/.*)?' : '';
    const re = new RegExp(anchored ? `^${core}${tail}$` : `(?:^|/)${core}${dir ? '(?:/.*)?' : ''}$`, 'i');
    return { pattern, test: (rel: string) => re.test(rel) };
  });
}

/** The first pattern that excludes `rel`, or null. */
export function excludedBy(rules: ExcludeRule[], rel: string): string | null {
  for (const r of rules) if (r.test(rel)) return r.pattern;
  return null;
}
