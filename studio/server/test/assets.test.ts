import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { AssetsService } from '../src/assets/assets.service';
import { currentTake, mediaKind, voiceState } from '../src/assets/media';
import { RepoService } from '../src/repo/repo.service';

describe('voice state (mirrors studio_store.voice_state)', () => {
  const take = (n: number, status: string, hash = 'h') => ({ take: n, status, text_hash: hash });
  it('covers every state', () => {
    expect(voiceState('h', undefined)).toBe('not_rendered');
    expect(voiceState('h', { takes: [take(1, 'generated')], review: { status: 'pending' } })).toBe('rendered');
    expect(voiceState('h', { takes: [take(1, 'generated')], review: { status: 'approved' } })).toBe('approved');
    expect(voiceState('h', { takes: [take(1, 'generated', 'old')], review: { status: 'approved' } })).toBe('stale');
    expect(voiceState('h', { takes: [take(1, 'generated')], review: { status: 'needs_retake' } })).toBe('needs_retake');
    expect(voiceState('h', { takes: [take(1, 'failed')], review: { status: 'pending' } })).toBe('not_rendered');
  });
  it('prefers the chosen take, else the latest', () => {
    expect(currentTake('h', { takes: [take(1, 'chosen'), take(2, 'generated')], review: { status: 'pending' } })?.take).toBe(1);
    expect(currentTake('h', { takes: [take(1, 'generated'), take(2, 'generated')], review: { status: 'pending' } })?.take).toBe(2);
  });
  it('classifies media by extension', () => {
    expect([mediaKind('a.PNG'), mediaKind('b.aac'), mediaKind('c.mov'), mediaKind('d.srt'), mediaKind('e.bin')]).toEqual([
      'image',
      'audio',
      'video',
      'text',
      'other',
    ]);
  });
});

describe('AssetsService library', () => {
  let root: string;
  let svc: AssetsService;
  const write = (rel: string, body: string | object) => {
    const abs = path.join(root, rel);
    fs.mkdirSync(path.dirname(abs), { recursive: true });
    fs.writeFileSync(abs, typeof body === 'string' ? body : JSON.stringify(body));
  };

  beforeAll(() => {
    root = fs.mkdtempSync(path.join(os.tmpdir(), 'studio-assets-'));
    write('AGENTS.md', '#');
    write('tools/studio/studio.py', '');
    const real = new RepoService();
    fs.mkdirSync(path.join(root, 'tools/studio/schemas'), { recursive: true });
    fs.copyFileSync(path.join(real.root, 'tools/studio/schemas/assets.schema.json'), path.join(root, 'tools/studio/schemas/assets.schema.json'));
    const p = 'production/SCP-0000';
    write(`${p}/data/assets.json`, {
      revision: 4,
      assets: [
        { id: 'MUS-BODY-01', type: 'music', origin: 'found', status: 'downloaded', path: `${p}/assets/music/found/MUS-BODY-01.mp3`, sidecar: null, parent_id: null, request: null, source: {}, license: { class: 'unverified' }, tech: {}, uses: [], notes: '', updated_at: 'x' },
        { id: 'SFX-M05-01', type: 'sfx', origin: 'found', status: 'downloaded', path: `${p}/assets/sfx/found/SFX-M05-01.wav`, sidecar: null, parent_id: null, request: null, source: {}, license: { class: 'ok' }, tech: {}, uses: [], notes: '', updated_at: 'x' },
      ],
    });
    write(`${p}/assets/music/found/MUS-BODY-01.mp3`, 'mp3');
    write(`${p}/data/images.json`, { requests: [{ id: 'IMG-M05-01', status: 'generated', attempts: [{ n: 1, status: 'generated', model: 'm', file: `${p}/assets/visuals/generated/IMG-M05-01-a01.png`, sidecar: `${p}/assets/visuals/generated/IMG-M05-01-a01.md` }] }] });
    write(`${p}/assets/visuals/generated/IMG-M05-01-a01.png`, 'png');
    write(`${p}/data/script/part01.json`, { part: 'P01', lines: [{ id: 'P01-M05-001', scene: 'M05', role: 'NARRATOR', text: 'Hi', text_hash: 'h' }] });
    write(`${p}/data/voice/part01.json`, { lines: { 'P01-M05-001': { takes: [{ take: 1, status: 'generated', text_hash: 'h', file: `${p}/voice/raw/a.aac`, wav: `${p}/voice/raw/a.wav` }], review: { status: 'pending' } } } });
    write(`${p}/voice/raw/a.aac`, 'aac');
    write(`${p}/voice/raw/a.wav`, 'wav');
    write(`${p}/assets/visuals/found/stray.jpg`, 'jpg');
    write(`${p}/EPISODE_BRIEF.md`, '# b');
    write('scripts-en/SCP-0000/part01-review.md', '# s');
    process.env.STUDIO_REPO_ROOT = root;
    svc = new AssetsService(new RepoService(), {} as any);
  });

  afterAll(() => {
    delete process.env.STUDIO_REPO_ROOT;
    fs.rmSync(root, { recursive: true, force: true });
  });

  it('joins registry, attempts, voice and finds missing + untracked files', () => {
    const lib = svc.library('SCP-0000');
    expect(lib.revisions.assets).toBe(4);
    expect(lib.registered.map((a) => [a.id, a.file?.exists])).toEqual([
      ['MUS-BODY-01', true],
      ['SFX-M05-01', false],
    ]);
    expect(lib.images[0].attempts[0].file?.exists).toBe(true);
    expect(lib.voice[0].states).toEqual({ rendered: 1 });
    expect(lib.voice[0].lines[0].takes[0]).toMatchObject({ current: true, file: { path: 'production/SCP-0000/voice/raw/a.aac' } });
    // The WAV twin of a take and attempt files are known; only the stray image is untracked.
    expect(lib.untracked.map((f) => f.path)).toEqual(['production/SCP-0000/assets/visuals/found/stray.jpg']);
    expect(lib.totals.missing).toBe(1);
    expect(lib.documents.map((d) => d.path)).toEqual(['production/SCP-0000/EPISODE_BRIEF.md', 'scripts-en/SCP-0000/part01-review.md']);
    expect(lib.vocab.asset_statuses).toContain('cleared');
  });

  it('only streams files of this project', () => {
    expect(svc.mediaPath('SCP-0000', 'production/SCP-0000/voice/raw/a.aac')).toBe(path.join(root, 'production/SCP-0000/voice/raw/a.aac'));
    expect(() => svc.mediaPath('SCP-0000', 'AGENTS.md')).toThrow();
    expect(() => svc.mediaPath('SCP-0000', 'production/SCP-0000/../../AGENTS.md')).toThrow();
    expect(() => svc.mediaPath('SCP-0000', 'production/SCP-0000/assets/sfx/found/SFX-M05-01.wav')).toThrow(/Không có file/);
  });
});
