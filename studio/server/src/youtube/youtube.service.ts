import { BadRequestException, Injectable, NotFoundException } from '@nestjs/common';
import type { YoutubeAction, YoutubeReport } from '@studio/shared';
import { PythonService } from '../python/python.service';
import { PROJECT_RE, RepoService } from '../repo/repo.service';

const TOOL = 'tools/youtube/youtube_tool.py';

/**
 * YouTube packaging page. Reads are computed by youtube_tool.py report (credit rules,
 * chapters and gate checks live in Python only); writes go through studio.py youtube,
 * revision-checked. Nothing here talks to YouTube.
 */
@Injectable()
export class YoutubeService {
  constructor(
    private readonly repo: RepoService,
    private readonly python: PythonService,
  ) {}

  private check(id: string) {
    if (!PROJECT_RE.test(id)) throw new BadRequestException('ID project phải có dạng SCP-6820');
    if (!this.repo.projectIds().includes(id)) throw new NotFoundException(`Không có project ${id}`);
  }

  async report(id: string): Promise<YoutubeReport> {
    this.check(id);
    if (!this.repo.exists(`production/${id}/data/youtube.json`)) return { revision: 0, videos: {} };
    return this.python.readTool<YoutubeReport>(TOOL, ['report', '--episode', id, '--json']);
  }

  async act(id: string, body: YoutubeAction): Promise<YoutubeReport> {
    this.check(id);
    if (!body || typeof body.action !== 'string' || typeof body.revision !== 'number') {
      throw new BadRequestException('Cần action và revision');
    }
    // Zipping a full export (several GB) takes minutes; everything else is quick.
    const timeout = body.action === 'handoff-zip' ? 30 * 60_000 : undefined;
    await this.python.write(['youtube', '--episode', id, '--payload', JSON.stringify(body)], timeout);
    return this.report(id);
  }

  handoffZipPath(id: string, video: string): string {
    this.check(id);
    if (!/^V\d{2}$/.test(video)) throw new BadRequestException('Video dạng V01');
    const rel = `production/${id}/handoff/${id}-${video}-handoff.zip`;
    if (!this.repo.exists(rel)) throw new NotFoundException('Chưa nén gói bàn giao');
    return this.repo.abs(rel);
  }

  handoffPath(id: string, video: string): string {
    this.check(id);
    if (!/^V\d{2}$/.test(video)) throw new BadRequestException('Video dạng V01');
    const rel = `production/${id}/handoff/${video}/index.html`;
    if (!this.repo.exists(rel)) throw new NotFoundException('Chưa tạo gói bàn giao');
    return this.repo.abs(rel);
  }
}
