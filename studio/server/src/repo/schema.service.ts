import { Injectable } from '@nestjs/common';
import type { Meta } from '@studio/shared';
import { RepoService } from './repo.service';

/**
 * Status vocabularies come from tools/studio/schemas (the single source),
 * so the UI and server never drift from what Python accepts.
 */
@Injectable()
export class SchemaService {
  constructor(private readonly repo: RepoService) {}

  meta(): Meta {
    const ep = this.repo.readJson<any>('tools/studio/schemas/episode.schema.json');
    const stages: string[] = ep.properties.stages.required;
    return {
      repo_root: this.repo.root,
      project_name: 'NO, THIS IS NOT YOUR FIRST DAY',
      stages,
      stage_statuses: ep.properties.stages.properties[stages[0]].properties.status.enum,
      part_statuses: ep.properties.parts.items.properties.status.enum,
      video_statuses: ep.properties.videos?.items?.properties?.status?.enum ?? [],
    };
  }
}
