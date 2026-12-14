import { ConflictException, Injectable, UnprocessableEntityException } from '@nestjs/common';
import { execFile } from 'node:child_process';
import path from 'node:path';
import { RepoService } from '../repo/repo.service';

export interface StudioResult {
  ok: boolean;
  command: string;
  episode: string | null;
  output: string;
  error: string | null;
  conflict: boolean;
}

/**
 * The ONLY write path into production/SCP-XXXX/data/: tools/studio/studio.py --json.
 * Python validates against the schema, applies the optimistic lock (--revision) and
 * rebuilds index.json. Calls are serialised so two UI writes never race each other.
 */
@Injectable()
export class PythonService {
  private queue: Promise<unknown> = Promise.resolve();
  private readonly python = process.env.STUDIO_PYTHON || 'python3';

  constructor(private readonly repo: RepoService) {}

  /** Run studio.py; returns the parsed result even when ok=false. */
  raw(args: string[], timeoutMs = 120_000): Promise<StudioResult> {
    const script = path.join(this.repo.root, 'tools/studio/studio.py');
    const run = () =>
      new Promise<StudioResult>((resolve, reject) => {
        execFile(
          this.python,
          [script, '--json', ...args],
          { cwd: this.repo.root, timeout: timeoutMs, maxBuffer: 32 * 1024 * 1024, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } },
          (err, stdout, stderr) => {
            const line = stdout.trim().split('\n').pop() || '';
            try {
              resolve(JSON.parse(line) as StudioResult);
            } catch {
              reject(new Error(`studio.py không trả JSON (${err?.message ?? 'no output'}): ${stderr.slice(0, 500)}`));
            }
          },
        );
      });
    const next = this.queue.then(run, run);
    this.queue = next.catch(() => undefined);
    return next;
  }

  /** Run a read-only domain tool that prints one JSON document (e.g. youtube_tool.py report --json). */
  readTool<T>(script: string, args: string[]): Promise<T> {
    const run = () =>
      new Promise<T>((resolve, reject) => {
        execFile(
          this.python,
          [path.join(this.repo.root, script), ...args],
          { cwd: this.repo.root, timeout: 120_000, maxBuffer: 32 * 1024 * 1024, env: { ...process.env, PYTHONIOENCODING: 'utf-8' } },
          (err, stdout, stderr) => {
            try {
              resolve(JSON.parse(stdout) as T);
            } catch {
              reject(new UnprocessableEntityException({ statusCode: 422, message: `${script}: ${(stderr || err?.message || 'no output').slice(0, 500)}` }));
            }
          },
        );
      });
    const next = this.queue.then(run, run);
    this.queue = next.catch(() => undefined);
    return next;
  }

  /** Run a write command; maps failures to HTTP 409 (conflict) / 422 (rejected). */
  async write(args: string[], timeoutMs?: number): Promise<StudioResult> {
    const res = await this.raw(args, timeoutMs);
    if (res.conflict) {
      throw new ConflictException({ statusCode: 409, conflict: true, message: `Dữ liệu vừa được sửa ở nơi khác. Tải lại rồi làm lại. (${res.error})` });
    }
    if (!res.ok) throw new UnprocessableEntityException({ statusCode: 422, message: res.error || 'studio.py từ chối thay đổi' });
    return res;
  }
}
