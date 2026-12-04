// End-to-end sync logic against an in-memory Drive: machine A pushes, machine B
// (a fresh clone with only git-tracked files) pulls and must end up with every file.
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { AssetsService } from '../src/assets/assets.service';
import { RepoService } from '../src/repo/repo.service';
import type { DriveApi, DriveMeta } from '../src/sync/drive.service';
import { pathKey } from '../src/sync/drive.service';
import { SyncJobsService } from '../src/sync/sync-jobs.service';
import { STATES_FOR, SyncOpsService } from '../src/sync/sync-ops.service';
import { SyncStateService } from '../src/sync/sync-state.service';
import { SyncConfig } from '../src/sync/sync.config';

const md5 = (b: Buffer) => crypto.createHash('md5').update(b).digest('hex');

class FakeDrive implements DriveApi {
  files = new Map<string, { name: string; parent: string; data: Buffer; rp: string; trashed?: boolean }>();
  folders = new Map<string, string>();
  uploads = 0;
  corrupt = false;
  private n = 0;
  private id = () => `id${++this.n}`;
  async ensureRoot() {
    return 'root';
  }
  async ensureFolder(rootId: string, relDir: string) {
    const key = `${rootId}:${relDir}`;
    if (!this.folders.has(key)) this.folders.set(key, this.id());
    return this.folders.get(key)!;
  }
  async findByRepoPath(rel: string): Promise<DriveMeta | null> {
    for (const [id, f] of this.files) if (f.rp === pathKey(rel) && !f.trashed) return this.meta(id);
    return null;
  }
  private meta(id: string): DriveMeta {
    const f = this.files.get(id)!;
    return { id, name: f.name, md5Checksum: md5(f.data), size: String(f.data.length), trashed: f.trashed };
  }
  async getMeta(id: string) {
    if (!this.files.has(id)) throw new Error('404');
    return this.meta(id);
  }
  async upload(abs: string, rel: string, o: { parentId: string | null; fileId: string | null }) {
    this.uploads++;
    const data = fs.readFileSync(abs);
    const id = o.fileId ?? this.id();
    this.files.set(id, { name: path.basename(abs), parent: o.parentId ?? this.files.get(id)!.parent, data, rp: pathKey(rel) });
    return this.meta(id);
  }
  async download(fileId: string, abs: string, o: { md5: string }) {
    let data = this.files.get(fileId)!.data;
    if (this.corrupt) data = Buffer.concat([data, Buffer.from('!')]);
    if (o.md5 && md5(data) !== o.md5) throw new Error('MD5 không khớp');
    fs.mkdirSync(path.dirname(abs), { recursive: true });
    fs.writeFileSync(abs, data);
    return md5(data);
  }
}

interface Machine {
  root: string;
  state: SyncStateService;
  ops: SyncOpsService;
  jobs: SyncJobsService;
}

const temps: string[] = [];
function tmp(prefix: string) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), prefix));
  temps.push(d);
  return d;
}

function write(root: string, rel: string, body: string | Buffer | object) {
  const abs = path.join(root, rel);
  fs.mkdirSync(path.dirname(abs), { recursive: true });
  fs.writeFileSync(abs, typeof body === 'string' || Buffer.isBuffer(body) ? body : JSON.stringify(body));
}

function machine(root: string, drive: DriveApi): Machine {
  process.env.STUDIO_REPO_ROOT = root;
  process.env.STUDIO_CONFIG_DIR = tmp('studio-cfg-');
  const repo = new RepoService();
  const cfg = new SyncConfig(repo);
  const state = new SyncStateService(repo, cfg, new AssetsService(repo, {} as any));
  const ops = new SyncOpsService(drive, state, repo);
  return { root, state, ops, jobs: new SyncJobsService(cfg, ops, state) };
}

const P = 'production/SCP-0000';
const MUS = `${P}/assets/music/found/MUS-BODY-01.mp3`;
const TAKE = `${P}/voice/raw/VO-NARR-P01-M05-001-t01.wav`;
const LOST = `${P}/assets/sfx/found/SFX-M05-01.wav`;

function repoA() {
  const root = tmp('studio-A-');
  write(root, 'AGENTS.md', '#');
  write(root, 'tools/studio/studio.py', '');
  fs.mkdirSync(path.join(root, 'studio'));
  fs.cpSync(path.join(new RepoService().root, 'tools/studio/schemas'), path.join(root, 'tools/studio/schemas'), { recursive: true });
  const asset = (id: string, p: string, status: string) => ({ id, type: 'music', origin: 'found', status, path: p, sidecar: null, parent_id: null, request: null, source: {}, license: { class: 'ok' }, tech: {}, uses: [], notes: '', updated_at: 'x' });
  write(root, `${P}/data/assets.json`, { assets: [asset('MUS-BODY-01', MUS, 'downloaded'), asset('SFX-M05-01', LOST, 'downloaded')] });
  write(root, MUS, Buffer.alloc(300_000, 7));
  write(root, TAKE, Buffer.from('wav-bytes-of-a-take')); // not registered in assets.json: still synced
  write(root, `${P}/EPISODE_BRIEF.md`, '# brief'); // text: git's job, never synced
  return root;
}

/** What `git clone` brings to machine B: everything except git-ignored media. */
function cloneWithoutMedia(src: string) {
  const dst = tmp('studio-B-');
  fs.cpSync(src, dst, { recursive: true, filter: (p) => !/\.(mp3|wav)$/.test(p) });
  return dst;
}

const states = (m: Machine) => Object.fromEntries(m.state.scopeStatus(P).files.map((f) => [f.path, f.state]));

afterEach(() => {
  delete process.env.STUDIO_REPO_ROOT;
  delete process.env.STUDIO_CONFIG_DIR;
  while (temps.length) fs.rmSync(temps.pop()!, { recursive: true, force: true });
});

describe('Drive sync between two machines', () => {
  it('an unregistered video (finished export) is blocked from upload', async () => {
    const drive = new FakeDrive();
    const root = repoA();
    const VID = `${P}/SCP-0000-V01-r5.mp4`;
    write(root, VID, Buffer.from('finished-video-bytes'));
    // temp repo has no tools/exports: the scan cannot run -> fail closed
    const A = machine(root, drive);
    expect(states(A)[VID]).toBe('export');
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, STATES_FOR.push));
    expect(drive.uploads).toBe(2);
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, ['local', 'modified', 'unchecked', 'export']));
    expect(drive.uploads).toBe(2);
  });

  it('excluded files are listed but never uploaded or pulled', async () => {
    const drive = new FakeDrive();
    const root = repoA();
    const OUT = `${P}/exports/V01.production.mp4`;
    write(root, OUT, Buffer.from('finished-video'));
    write(root, 'studio/media-sync.json', { exclude: ['*.production.*'] });
    const A = machine(root, drive);
    expect(states(A)[OUT]).toBe('excluded');
    const row = A.state.scopeStatus(P).files.find((f) => f.path === OUT)!;
    expect(row.excluded_by).toBe('*.production.*');
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, STATES_FOR.push));
    expect(drive.uploads).toBe(2);
    await A.ops.push([{ ...row, state: 'local' }]); // even a forced row is skipped
    expect(drive.uploads).toBe(2);
    const lock = JSON.parse(fs.readFileSync(path.join(A.root, P, 'media.lock.json'), 'utf8'));
    expect(Object.keys(lock.files)).not.toContain(OUT);
  });

  it('push on A, pull on B: nothing missing, md5 verified, lost files reported', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    expect(states(A)).toEqual({ [MUS]: 'local', [TAKE]: 'local', [LOST]: 'lost' });

    const pushed = await A.ops.push(A.ops.selectFiles({ scopes: [P] }, STATES_FOR.push));
    expect(pushed).toEqual({ ok: 2, failed: 0 });
    expect(states(A)).toEqual({ [MUS]: 'synced', [TAKE]: 'synced', [LOST]: 'lost' });
    const lock = JSON.parse(fs.readFileSync(path.join(A.root, P, 'media.lock.json'), 'utf8'));
    expect(Object.keys(lock.files)).toEqual([MUS, TAKE]);

    // Pushing again uploads nothing.
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, ['local', 'modified', 'unchecked', 'synced']));
    expect(drive.uploads).toBe(2);

    const B = machine(cloneWithoutMedia(A.root), drive);
    expect(states(B)).toEqual({ [MUS]: 'remote', [TAKE]: 'remote', [LOST]: 'lost' });
    const pulled = await B.ops.pull(B.ops.selectFiles({ scopes: [P] }, STATES_FOR.pull));
    expect(pulled).toEqual({ ok: 2, failed: 0 });
    expect(fs.readFileSync(path.join(B.root, MUS))).toEqual(fs.readFileSync(path.join(A.root, MUS)));
    expect(states(B)).toEqual({ [MUS]: 'synced', [TAKE]: 'synced', [LOST]: 'lost' });
  });

  it('modified file replaces the same Drive file; free keeps it streamable', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, STATES_FOR.push));
    const id = A.state.lockEntry(MUS)!.drive_id;

    write(A.root, MUS, Buffer.alloc(300_001, 9));
    expect(states(A)[MUS]).toBe('modified');
    await A.ops.push(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.push));
    expect(A.state.lockEntry(MUS)!.drive_id).toBe(id);
    expect(drive.files.get(id)!.data.length).toBe(300_001);

    const freed = await A.ops.free(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.free));
    expect(freed.ok).toBe(1);
    expect(fs.existsSync(path.join(A.root, MUS))).toBe(false);
    expect(states(A)[MUS]).toBe('remote');
  });

  it('free refuses when Drive does not hold the same bytes', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    await A.ops.push(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.push));
    drive.files.get(A.state.lockEntry(MUS)!.drive_id)!.data = Buffer.from('other');
    const res = await A.ops.free(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.free));
    expect(res).toEqual({ ok: 0, failed: 1 });
    expect(fs.existsSync(path.join(A.root, MUS))).toBe(true);
  });

  it('a lost lock entry is recovered from Drive without re-uploading', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    await A.ops.push(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.push));
    fs.rmSync(path.join(A.root, P, 'media.lock.json'));
    expect(states(A)[MUS]).toBe('local');
    await A.ops.push(A.ops.selectFiles({ paths: [MUS] }, STATES_FOR.push));
    expect(drive.uploads).toBe(1);
    expect(states(A)[MUS]).toBe('synced');
  });

  it('a corrupted download is rejected and leaves no file', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    await A.ops.push(A.ops.selectFiles({ scopes: [P] }, STATES_FOR.push));
    const B = machine(cloneWithoutMedia(A.root), drive);
    drive.corrupt = true;
    const res = await B.ops.pull(B.ops.selectFiles({ scopes: [P] }, STATES_FOR.pull));
    expect(res).toEqual({ ok: 0, failed: 2 });
    expect(fs.existsSync(path.join(B.root, MUS))).toBe(false);
  });

  it('jobs run in the background and report progress', async () => {
    const drive = new FakeDrive();
    const A = machine(repoA(), drive);
    const job = A.jobs.enqueue({ kind: 'push', scopes: [P] });
    expect(job.total).toBe(2);
    await A.jobs.idle();
    expect(A.jobs.list()[0]).toMatchObject({ status: 'done', ok: 2, failed: 0 });
    expect(() => A.jobs.enqueue({ kind: 'push', scopes: [P] })).toThrow(/Không có file/);
    expect(() => A.jobs.enqueue({ kind: 'free' })).toThrow(/chọn rõ/);
  });
});
