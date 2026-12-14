import * as path from 'node:path';
import { Body, Controller, Get, Param, Put, Res } from '@nestjs/common';
import type { YoutubeAction } from '@studio/shared';
import type { Response } from 'express';
import { YoutubeService } from './youtube.service';

@Controller('api/projects/:id/youtube')
export class YoutubeController {
  constructor(private readonly youtube: YoutubeService) {}

  @Get()
  report(@Param('id') id: string) {
    return this.youtube.report(id);
  }

  @Put()
  act(@Param('id') id: string, @Body() body: YoutubeAction) {
    return this.youtube.act(id, body);
  }

  /** The handoff zip, as a download. */
  @Get('handoff/:video/zip')
  handoffZip(@Param('id') id: string, @Param('video') video: string, @Res() res: Response) {
    const file = this.youtube.handoffZipPath(id, video);
    res.download(file, path.basename(file));
  }

  /** The self-contained recipient page (opens in a new tab). */
  @Get('handoff/:video')
  handoff(@Param('id') id: string, @Param('video') video: string, @Res() res: Response) {
    res.sendFile(this.youtube.handoffPath(id, video), { headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-cache' } });
  }
}
