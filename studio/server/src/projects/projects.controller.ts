import { Body, Controller, Get, Param, Post, Put } from '@nestjs/common';
import type { PartUpdate, StageUpdate } from '@studio/shared';
import { ProjectsService } from './projects.service';

@Controller('api/projects')
export class ProjectsController {
  constructor(private readonly projects: ProjectsService) {}

  @Get()
  list() {
    return this.projects.list();
  }

  @Get(':id')
  detail(@Param('id') id: string) {
    return this.projects.detail(id);
  }

  @Post(':id/validate')
  async validate(@Param('id') id: string) {
    await this.projects.validate(id, true);
    return this.projects.detail(id);
  }

  @Put(':id/stages/:stage')
  setStage(@Param('id') id: string, @Param('stage') stage: string, @Body() body: StageUpdate) {
    return this.projects.setStage(id, stage, body);
  }

  @Put(':id/parts/:part')
  setPart(@Param('id') id: string, @Param('part') part: string, @Body() body: PartUpdate) {
    return this.projects.setPart(id, part, body);
  }
}
