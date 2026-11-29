import { BadRequestException, Injectable } from '@nestjs/common';
import type { FileContent, Handbook, HandbookDoc, HandbookGroup, SkillInfo } from '@studio/shared';
import path from 'node:path';
import { RepoService } from '../repo/repo.service';

/** Minimal frontmatter reader: `key: value` lines between leading `---` fences. */
export function frontmatter(text: string): { meta: Record<string, string>; body: string } {
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(text);
  if (!m) return { meta: {}, body: text };
  const meta: Record<string, string> = {};
  for (const line of m[1].split(/\r?\n/)) {
    const kv = /^([A-Za-z0-9_-]+):\s*(.*)$/.exec(line);
    if (kv) meta[kv[1]] = kv[2].replace(/^(['"])(.*)\1$/, '$2').trim();
  }
  return { meta, body: text.slice(m[0].length) };
}

export function titleOf(text: string, fallback: string): string {
  const h = /^#\s+(.+)$/m.exec(frontmatter(text).body);
  return h ? h[1].trim() : fallback;
}

const READABLE = new Set(['.md', '.json', '.txt', '.csv', '.yml', '.yaml']);
const MAX_BYTES = 4 * 1024 * 1024;

/**
 * Read-only view of how the whole channel project works: skills, AGENTS.md,
 * workflows, knowledge library, templates and tool READMEs.
 */
@Injectable()
export class HandbookService {
  constructor(private readonly repo: RepoService) {}

  handbook(): Handbook {
    return { skills: this.skills(), groups: this.groups() };
  }

  private skills(): SkillInfo[] {
    const out: SkillInfo[] = [];
    for (const d of this.repo.list('.agents/skills')) {
      if (!d.isDirectory()) continue;
      const rel = `.agents/skills/${d.name}/SKILL.md`;
      if (!this.repo.exists(rel)) continue;
      const { content, stat } = this.repo.readText(rel);
      const { meta } = frontmatter(content);
      out.push({
        name: meta.name || d.name,
        description: meta.description || '',
        path: rel,
        files: this.walk(`.agents/skills/${d.name}`).filter((f) => f !== rel),
        updated_at: stat.mtime.toISOString(),
      });
    }
    return out.sort((a, b) => a.name.localeCompare(b.name));
  }

  private walk(rel: string, depth = 3): string[] {
    if (depth < 0) return [];
    return this.repo.list(rel).flatMap((d) => {
      const child = `${rel}/${d.name}`;
      return d.isDirectory() ? this.walk(child, depth - 1) : READABLE.has(path.extname(d.name)) ? [child] : [];
    });
  }

  private doc(rel: string): HandbookDoc | null {
    const st = this.repo.stat(rel);
    if (!st?.isFile()) return null;
    const { content } = this.repo.readText(rel);
    return { path: rel, title: titleOf(content, path.basename(rel)), updated_at: st.mtime.toISOString() };
  }

  private mdIn(dir: string): HandbookDoc[] {
    return this.repo
      .list(dir)
      .filter((d) => d.isFile() && d.name.endsWith('.md'))
      .map((d) => this.doc(`${dir}/${d.name}`))
      .filter((d): d is HandbookDoc => Boolean(d))
      .sort((a, b) => a.path.localeCompare(b.path));
  }

  private groups(): HandbookGroup[] {
    const pick = (...rels: string[]) => rels.map((r) => this.doc(r)).filter((d): d is HandbookDoc => Boolean(d));
    const toolReadmes = this.repo
      .list('tools')
      .filter((d) => d.isDirectory())
      .map((d) => this.doc(`tools/${d.name}/README.md`))
      .filter((d): d is HandbookDoc => Boolean(d));
    const groups: HandbookGroup[] = [
      { key: 'core', label_vi: 'Quy tắc dự án', docs: pick('AGENTS.md', 'production/EDITORIAL_CONTRACT.md', 'progress/CURRENT_STATE.md') },
      { key: 'production', label_vi: 'Quy trình sản xuất', docs: this.mdIn('production').filter((d) => d.path !== 'production/EDITORIAL_CONTRACT.md') },
      { key: 'knowledge', label_vi: 'Thư viện phong cách (knowledge)', docs: this.mdIn('knowledge') },
      { key: 'templates', label_vi: 'Templates', docs: this.mdIn('templates') },
      { key: 'tools', label_vi: 'Tools', docs: toolReadmes },
    ];
    return groups.filter((g) => g.docs.length);
  }

  file(rel: string): FileContent {
    if (!READABLE.has(path.extname(rel || '').toLowerCase())) throw new BadRequestException('Chỉ xem được file văn bản (.md, .json, .txt, .csv, .yml)');
    const base = path.basename(rel);
    if (base === '.env' || base.startsWith('.env.')) throw new BadRequestException('Không đọc file bí mật');
    const st = this.repo.stat(rel);
    if (st && st.size > MAX_BYTES) throw new BadRequestException('File quá lớn để xem trong studio');
    const { content, stat } = this.repo.readText(rel);
    return { path: rel, content, updated_at: stat.mtime.toISOString(), bytes: stat.size };
  }
}
