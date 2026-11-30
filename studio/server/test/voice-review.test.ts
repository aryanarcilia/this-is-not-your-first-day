import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { AssetsService } from '../src/assets/assets.service';
import { PythonService } from '../src/python/python.service';
import { RepoService } from '../src/repo/repo.service';

describe('voice review through real Python writer (isolated repo, no gateway)', () => {
  let root: string;
  let assets: AssetsService;
  const project = 'SCP-0000';
  const line = 'P01-M05-001';
  const previousRoot = process.env.STUDIO_REPO_ROOT;

  beforeAll(() => {
    const real = new RepoService().root;
    root = fs.mkdtempSync(path.join(os.tmpdir(), 'studio-voice-review-'));
    fs.mkdirSync(path.join(root, 'tools'), { recursive: true });
    for (const folder of ['studio', 'voice']) {
      fs.cpSync(path.join(real, 'tools', folder), path.join(root, 'tools', folder), {
        recursive: true, filter: (p) => !p.includes('__pycache__') && !path.basename(p).startsWith('.env'),
      });
    }
    fs.mkdirSync(path.join(root, 'scripts-en', project), { recursive: true });
    fs.writeFileSync(path.join(root, 'scripts-en', project, 'part01-review.md'),
      '## M05 - Test\n**NARRATOR:** Hello there.\n> Xin chao.\n**ROLE_GEARS:** With respect.\n> Xin phep.\n');
    const python = process.env.STUDIO_PYTHON || 'python3';
    execFileSync(python, [path.join(root, 'tools/studio/studio.py'), 'sync-script',
      `scripts-en/${project}/part01-review.md`, '--episode', project], { cwd: root });
    execFileSync(python, ['-c', `
import sys
sys.path.insert(0, 'tools/studio')
import studio_store as s
script = s.load('${project}', 'script_part', 1)
take = dict(take=1, voice='orbit', text_hash=script['lines'][0]['text_hash'],
 spoken_text='Hello there.', file='production/${project}/voice/raw/test.wav', wav=None,
 duration_s=1.0, text_match=1.0, chunks=1, created_at=s.now(), status='generated', error=None, notes='')
doc = dict(part='P01', lines={'${line}': dict(takes=[take], review=dict(
 status='pending', chosen_take=None, notes='', actor=None, reviewed_at=None))})
s.save('${project}', 'voice_part', doc, part=1)
`], { cwd: root });
    fs.mkdirSync(path.join(root, `production/${project}/voice/raw`), { recursive: true });
    fs.writeFileSync(path.join(root, `production/${project}/voice/raw/test.wav`), 'audio fixture');
    process.env.STUDIO_REPO_ROOT = root;
    const repo = new RepoService();
    assets = new AssetsService(repo, new PythonService(repo));
  });

  afterAll(() => {
    if (previousRoot === undefined) delete process.env.STUDIO_REPO_ROOT;
    else process.env.STUDIO_REPO_ROOT = previousRoot;
    fs.rmSync(root, { recursive: true, force: true });
  });

  it('selects/approves a take, requests retake and rejects a stale browser revision', async () => {
    const opened = assets.library(project).voice[0];
    expect(opened.lines[0].takes[0]).toMatchObject({ current: true, matches_text: true });
    const body = { revision: opened.revision, script_revision: opened.script_revision, cast_revision: opened.cast_revision, status: 'approved' as const, choose: 1, note: 'ok' };
    const approved = await assets.reviewVoice(project, 'P01', line, body);
    expect(approved.voice[0].lines[0]).toMatchObject({ state: 'approved', review: { actor: 'user', chosen_take: 1, notes: 'ok' } });
    await expect(assets.reviewVoice(project, 'P01', line, body)).rejects.toMatchObject({ status: 409 });
    const vp = approved.voice[0];
    const retake = await assets.reviewVoice(project, 'P01', line, {
      revision: vp.revision, script_revision: vp.script_revision, cast_revision: vp.cast_revision, status: 'needs_retake', note: 'read slower',
    });
    expect(retake.voice[0].lines[0].state).toBe('needs_retake');
    const record = JSON.parse(fs.readFileSync(path.join(root, `production/${project}/data/voice/part01.json`), 'utf8')).lines[line];
    expect(record.review_history.map((r: any) => r.status)).toEqual(['approved', 'needs_retake']);
    expect(record.takes).toHaveLength(1);
  });

  it('bulk-approves routine lines and refuses lines that are not waiting', async () => {
    const vp = assets.library(project).voice[0];
    const body = { revision: vp.revision, script_revision: vp.script_revision, cast_revision: vp.cast_revision, lines: [line] };
    await expect(assets.bulkReviewVoice(project, 'P01', body)).rejects.toMatchObject({ status: 422 }); // needs_retake
    const reset = (await assets.reviewVoice(project, 'P01', line, { ...body, status: 'pending', note: '' })).voice[0];
    const fresh = { ...body, revision: reset.revision };
    await expect(assets.bulkReviewVoice(project, 'P01', { ...fresh, lines: [line, 'P01-M05-002'] })).rejects.toMatchObject({ status: 422 });
    expect(assets.library(project).voice[0].lines[0].state).toBe('rendered'); // all or nothing
    const done = await assets.bulkReviewVoice(project, 'P01', fresh);
    expect(done.voice[0].lines[0]).toMatchObject({ state: 'approved', review: { actor: 'user', chosen_take: 1 } });
    await expect(assets.bulkReviewVoice(project, 'P01', fresh)).rejects.toMatchObject({ status: 409 });
    await expect(assets.bulkReviewVoice(project, 'P01', { ...fresh, lines: ['--help'] })).rejects.toMatchObject({ status: 400 });
  });

  it('maps script conflicts to 409, bad takes/lines to 422 and malformed input to 400', async () => {
    const vp = assets.library(project).voice[0];
    const body = { revision: vp.revision, script_revision: vp.script_revision, cast_revision: vp.cast_revision, status: 'approved' as const, choose: 1 };
    await expect(assets.reviewVoice(project, 'P01', line, { ...body, script_revision: 0 })).rejects.toMatchObject({ status: 409 });
    await expect(assets.reviewVoice(project, 'P01', line, { ...body, choose: 99 })).rejects.toMatchObject({ status: 422 });
    await expect(assets.reviewVoice(project, 'P01', 'P01-M05-999', body)).rejects.toMatchObject({ status: 422 });
    for (const invalid of [null, {}, { ...body, status: 'done' }, { ...body, revision: -1 }, { ...body, choose: 0 }, { ...body, note: {} }]) {
      await expect(assets.reviewVoice(project, 'P01', line, invalid as any)).rejects.toMatchObject({ status: 400 });
    }
    await expect(assets.reviewVoice(project, 'P01', 'P02-M05-001', body)).rejects.toMatchObject({ status: 400 });
    await expect(assets.reviewVoice(project, '../SCP-0000', 'P01', line, body)).rejects.toMatchObject({ status: 400 });
  });
  it('lists every role before audio and writes casting/approved audition plans without generating', async () => {
    const opened = assets.library(project);
    expect(opened.casting.find((r) => r.role === 'ROLE_GEARS')).toMatchObject({ voice: null, status: 'unassigned' });
    expect(opened.voice[0].lines[1]).toMatchObject({ planned_voice: null, casting_status: 'unassigned', takes: [] });
    const body = { revision: opened.revisions.cast, script_revisions: opened.revisions.scripts,
      action: 'propose' as const, role: 'ROLE_GEARS', voice: 'cove',
      candidates: [{ voice: 'fable', rationale_vi: 'Listen before selecting' }] };
    const proposed = await assets.updateCasting(project, body);
    expect(proposed.casting.find((r) => r.role === 'ROLE_GEARS')).toMatchObject({ voice: 'cove', status: 'proposed', candidates: expect.arrayContaining(body.candidates) });
    expect(proposed.voice[0].lines[1].planned_voice).toBe('cove');
    await expect(assets.updateCasting(project, body)).rejects.toMatchObject({ status: 409 });
    const approved = await assets.updateCasting(project, { ...body, revision: proposed.revisions.cast, action: 'approve' });
    expect(approved.casting.find((r) => r.role === 'ROLE_GEARS')?.status).toBe('approved');
    const planned = await assets.updateCasting(project, { revision: approved.revisions.cast,
      script_revisions: approved.revisions.scripts, role: 'ROLE_GEARS', action: 'plan',
      line_id: 'P01-M05-002', voices: ['cove', 'fable'] });
    expect(planned.audition_plans[0]).toMatchObject({ status: 'proposed', voices: ['cove', 'fable'] });
    const allowed = await assets.updateCasting(project, { revision: planned.revisions.cast,
      script_revisions: planned.revisions.scripts, role: 'ROLE_GEARS', action: 'approve-plan', plan_id: planned.audition_plans[0].id });
    expect(allowed.audition_plans[0].status).toBe('approved');
    expect(allowed.auditions).toEqual([]);
    expect(allowed.voice[0].lines[1].takes).toEqual([]);
    await expect(assets.updateCasting(project, { ...body, revision: allowed.revisions.cast, script_revisions: {} })).rejects.toMatchObject({ status: 409 });
    await expect(assets.updateCasting(project, { ...body, revision: allowed.revisions.cast, voice: 'orbit' })).rejects.toMatchObject({ status: 422 });
    await expect(assets.updateCasting(project, {} as any)).rejects.toMatchObject({ status: 400 });
    await expect(assets.reviewVoice(project, 'P01', line, { revision: allowed.voice[0].revision,
      script_revision: allowed.voice[0].script_revision, cast_revision: 0, status: 'approved', choose: 1 })).rejects.toMatchObject({ status: 409 });
  }, 20000);

});
