import { BadRequestException, Injectable, NotFoundException } from '@nestjs/common';
import type { DocLink, EpisodeDoc, PartUpdate, ProjectDetail, ProjectSummary, StageUpdate } from '@studio/shared';
import fs from 'node:fs';
import path from 'node:path';
import { PythonService } from '../python/python.service';
import { PROJECT_RE, RepoService } from '../repo/repo.service';
import { SchemaService } from '../repo/schema.service';
import { ProjectData, deriveTodos, effectiveVideos, nextStage, progressOf, stageList, todoCounts } from './derive';

const DOC_LABEL_VI: Record<string, string> = {
  brief: 'Episode brief',
  intro: 'INTRO',
  visual_bible: 'Visual Bible',
  outline: 'Outline',
  research_notes: 'Research notes',
};

@Injectable()
export class ProjectsService {
  private validation = new Map<string, { signature: string; result: ProjectDetail['validation'] }>();

  constructor(
    private readonly repo: RepoService,
    private readonly python: PythonService,
    private readonly schemas: SchemaService,
  ) {}

  private check(id: string) {
    if (!PROJECT_RE.test(id)) throw new BadRequestException('ID project phải có dạng SCP-6820');
    if (!this.repo.projectIds().includes(id)) throw new NotFoundException(`Không có project ${id}`);
  }

  private load(id: string): ProjectData {
    const data = `production/${id}/data`;
    const episode = this.repo.readJson<EpisodeDoc>(`${data}/episode.json`);
    const docsExist: Record<string, boolean> = {};
    for (const [key, value] of Object.entries(episode?.docs ?? {})) {
      const list = Array.isArray(value) ? value : value ? [value] : [];
      list.forEach((p, i) => (docsExist[list.length > 1 ? `${key}[${i}]` : key] = this.repo.exists(p)));
    }
    return {
      id,
      episode,
      index: this.repo.readJson(`${data}/index.json`),
      images: this.repo.readJson(`${data}/images.json`),
      sounds: this.repo.readJson(`${data}/sounds.json`),
      assets: this.repo.readJson(`${data}/assets.json`),
      voiceCast: this.repo.readJson(`${data}/voice_cast.json`),
      validation: this.validation.get(id)?.result ?? null,
      folders: {
        research: this.repo.isDir(`research/${id}`),
        production: this.repo.isDir(`production/${id}`),
        scripts: this.repo.isDir(`scripts-en/${id}`),
      },
      docsExist,
    };
  }

  private summary(d: ProjectData): ProjectSummary {
    const stages = stageList(d.episode);
    return {
      id: d.id,
      title: d.episode?.title ?? '',
      initialized: Boolean(d.episode),
      // A document written before revisions existed counts as revision 0 (same rule as studio.py).
      revision: d.episode ? (d.episode.revision ?? 0) : null,
      updated_at: d.episode?.updated_at ?? null,
      progress: progressOf(stages),
      stages,
      next_stage: d.episode ? nextStage(stages) : null,
      videos: d.index?.videos ?? effectiveVideos(d.episode),
      parts: d.episode?.parts.length ?? 0,
      todo_counts: todoCounts(deriveTodos(d)),
      folders: d.folders,
    };
  }

  list(): ProjectSummary[] {
    return this.repo.projectIds().map((id) => this.summary(this.load(id)));
  }

  async detail(id: string): Promise<ProjectDetail> {
    this.check(id);
    await this.validate(id);
    const d = this.load(id);
    const docs: DocLink[] = [];
    for (const [key, value] of Object.entries(d.episode?.docs ?? {})) {
      const list = Array.isArray(value) ? value : [value];
      list.forEach((p, i) =>
        docs.push({
          key: list.length > 1 ? `${key}[${i}]` : key,
          label_vi: `${DOC_LABEL_VI[key] ?? key}${list.length > 1 ? ` ${i + 1}` : ''}`,
          path: p ?? null,
          exists: p ? this.repo.exists(p) : false,
        }),
      );
    }
    return {
      ...this.summary(d),
      episode: d.episode,
      index: d.index,
      docs,
      parts_detail: d.episode?.parts ?? [],
      todos: deriveTodos(d),
      validation: this.validation.get(id)?.result ?? null,
      folder_paths: { research: `research/${id}`, production: `production/${id}`, scripts: `scripts-en/${id}` },
    };
  }

  /** Signature of everything under data/ (paths + mtimes + sizes) to know when validation is stale. */
  private dataSignature(id: string): string {
    const root = this.repo.abs(`production/${id}/data`);
    const parts: string[] = [];
    const walk = (dir: string) => {
      let entries: fs.Dirent[] = [];
      try {
        entries = fs.readdirSync(dir, { withFileTypes: true });
      } catch {
        return;
      }
      for (const e of entries) {
        const abs = path.join(dir, e.name);
        if (e.isDirectory()) walk(abs);
        else {
          const st = fs.statSync(abs);
          parts.push(`${abs}:${st.mtimeMs}:${st.size}`);
        }
      }
    };
    walk(root);
    return parts.sort().join('|');
  }

  /** Run studio.py validate when data changed since the last run. */
  async validate(id: string, force = false): Promise<ProjectDetail['validation']> {
    if (!this.repo.isDir(`production/${id}/data`)) return null;
    const signature = this.dataSignature(id);
    const hit = this.validation.get(id);
    if (!force && hit && hit.signature === signature) return hit.result;
    const res = await this.python.raw(['validate', '--episode', id]);
    const problems = res.output
      .split('\n')
      .filter((l) => l.startsWith('  '))
      .map((l) => l.trim());
    const result = { ok: res.ok, problems, checked_at: new Date().toISOString() };
    this.validation.set(id, { signature: this.dataSignature(id), result });
    return result;
  }

  // ------------------------------------------------------------ writes (all through studio.py)

  async setStage(id: string, stage: string, body: StageUpdate) {
    this.check(id);
    const meta = this.schemas.meta();
    if (!meta.stages.includes(stage)) throw new BadRequestException(`Stage không hợp lệ: ${stage}`);
    if (!meta.stage_statuses.includes(body?.status)) throw new BadRequestException(`Trạng thái không hợp lệ: ${body?.status}`);
    const args = ['stage', '--episode', id, '--stage', stage, '--status', body.status, ...this.revision(body)];
    if (body.note_vi !== undefined) args.push('--note', String(body.note_vi));
    await this.python.write(args);
    return this.detail(id);
  }

  async setPart(id: string, part: string, body: PartUpdate) {
    this.check(id);
    const m = /^P(\d{2,})$/.exec(part);
    if (!m) throw new BadRequestException('Part có dạng P01');
    if (!this.schemas.meta().part_statuses.includes(body?.status)) throw new BadRequestException(`Trạng thái không hợp lệ: ${body?.status}`);
    const args = ['part', '--episode', id, '--part', String(Number(m[1])), '--status', body.status, ...this.revision(body)];
    if (body.note_vi !== undefined) args.push('--note', String(body.note_vi));
    await this.python.write(args);
    return this.detail(id);
  }

  private revision(body: { revision?: unknown }): string[] {
    if (!Number.isInteger(body?.revision)) throw new BadRequestException('Thiếu revision (cần để chống ghi đè).');
    return ['--revision', String(body.revision)];
  }
}
