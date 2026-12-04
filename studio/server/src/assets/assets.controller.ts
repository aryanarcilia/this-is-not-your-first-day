import { Body, Controller, Get, NotFoundException, Param, Put, Query, Req, Res } from '@nestjs/common';
import type { AssetBulkClear, AssetUpdate, VoiceReviewUpdate, VoiceBulkReview, CastingUpdate } from '@studio/shared';
import type { Request, Response } from 'express';
import fs from 'node:fs';
import { AuthService } from '../sync/auth.service';
import { DriveService } from '../sync/drive.service';
import { SyncStateService } from '../sync/sync-state.service';
import { AssetsService } from './assets.service';
import { mimeOf } from './media';

@Controller('api/projects/:id')
export class AssetsController {
  constructor(
    private readonly assets: AssetsService,
    private readonly sync: SyncStateService,
    private readonly auth: AuthService,
    private readonly drive: DriveService,
  ) {}

  @Get('assets')
  library(@Param('id') id: string) {
    return this.assets.library(id);
  }

  @Put('assets/bulk-clear')
  bulkClear(@Param('id') id: string, @Body() body: AssetBulkClear) {
    return this.assets.bulkClear(id, body);
  }

  @Put('assets/:assetId')
  update(@Param('id') id: string, @Param('assetId') assetId: string, @Body() body: AssetUpdate) {
    return this.assets.update(id, assetId, body);
  }

  @Put('voice/:part/:line/review')
  review(@Param('id') id: string, @Param('part') part: string, @Param('line') line: string, @Body() body: VoiceReviewUpdate) {
    return this.assets.reviewVoice(id, part, line, body);
  }

  @Put('voice/:part/bulk-review')
  bulkReview(@Param('id') id: string, @Param('part') part: string, @Body() body: VoiceBulkReview) {
    return this.assets.bulkReviewVoice(id, part, body);
  }

  @Put('casting')
  casting(@Param('id') id: string, @Body() body: CastingUpdate) {
    return this.assets.updateCasting(id, body);
  }

  /**
   * Stream a project file (Range supported so audio/video can seek). A file that is
   * not on this machine but recorded in media.lock.json streams from Google Drive.
   */
  @Get('media')
  async media(@Param('id') id: string, @Query('path') rel: string, @Req() req: Request, @Res() res: Response) {
    const abs = this.assets.checkMediaPath(id, rel);
    if (fs.existsSync(abs)) {
      res.sendFile(abs, { dotfiles: 'deny', acceptRanges: true, cacheControl: false, headers: { 'Cache-Control': 'no-cache' } });
      return;
    }
    const entry = this.sync.lockEntry(rel);
    if (!entry?.drive_id) throw new NotFoundException(`Không có file ${rel} trên máy này, cũng chưa có trên Drive`);
    if (!this.auth.status().loggedIn) throw new NotFoundException('File chỉ có trên Drive. Đăng nhập Google ở trang Đồng bộ để xem.');
    await this.drive.proxy(entry.drive_id, req, res, mimeOf(rel));
  }
}
