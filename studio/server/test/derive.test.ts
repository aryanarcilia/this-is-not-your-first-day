import { describe, expect, it } from 'vitest';
import type { EpisodeDoc } from '@studio/shared';
import { ProjectData, deriveTodos, effectiveVideos, nextStage, progressOf, stageList } from '../src/projects/derive';
import { frontmatter, titleOf } from '../src/handbook/handbook.service';

const stages = (over: Record<string, string> = {}) =>
  Object.fromEntries(
    ['research', 'outline', 'intro', 'script', 'voice', 'visuals', 'sound', 'edit', 'qa'].map((k) => [
      k,
      { status: over[k] ?? 'not_started', note_vi: '', updated_at: null },
    ]),
  );

const episode = (over: Partial<EpisodeDoc> = {}): EpisodeDoc =>
  ({
    schema_version: 1,
    episode: 'SCP-0000',
    updated_at: '2026-11-28T00:00:00+00:00',
    revision: 3,
    title: 'T',
    docs: { brief: 'production/SCP-0000/EPISODE_BRIEF.md', outline: null, research_notes: null },
    parts: [{ part: 'P01', script_path: 'scripts-en/SCP-0000/part01-review.md', status: 'review', note_vi: '' }],
    stages: stages({ research: 'done', outline: 'done' }) as EpisodeDoc['stages'],
    ...over,
  }) as EpisodeDoc;

const data = (over: Partial<ProjectData> = {}): ProjectData => ({
  id: 'SCP-0000',
  episode: episode(),
  index: null,
  images: null,
  sounds: null,
  assets: null,
  voiceCast: null,
  validation: { ok: true, problems: [] },
  folders: { research: true, production: true, scripts: true },
  docsExist: {},
  ...over,
});

describe('progress', () => {
  it('weights stage statuses and finds the first unfinished stage', () => {
    const list = stageList(episode({ stages: stages({ research: 'done', outline: 'review', intro: 'in_progress' }) as any }));
    expect(progressOf(list)).toBeCloseTo((1 + 0.75 + 0.4) / 10, 3); // 10 stages incl. publish
    expect(nextStage(list)).toBe('outline');
  });
  it('treats a missing episode as all unknown', () => {
    expect(progressOf(stageList(null))).toBe(0);
  });
});

describe('videos', () => {
  it('defaults to one implicit V01 with every part', () => {
    expect(effectiveVideos(episode())).toEqual([expect.objectContaining({ id: 'V01', parts: ['P01'], implicit: true })]);
  });
  it('uses the explicit list once the project is split', () => {
    const videos = [{ id: 'V02', title: '', parts: ['P01'], status: 'planned' as const }];
    expect(effectiveVideos(episode({ videos }))).toBe(videos);
  });
});

describe('todos', () => {
  it('asks for init when episode.json is missing', () => {
    const todos = deriveTodos(data({ episode: null }));
    expect(todos[0]).toMatchObject({ severity: 'blocker', id: 'setup:init' });
  });

  it('derives review items from data and sorts blockers first', () => {
    const todos = deriveTodos(
      data({
        validation: { ok: false, problems: ['x'] },
        index: {
          script: { parts: [{ part: 'P01', roles: ['NARRATOR', 'ROLE_GEARS'] }] },
          voice: { parts: [{ part: 'P01', states: { rendered: 2, stale: 1, not_rendered: 5 } }] },
          timeline: { parts: [{ part: 'P01', stale: true }] },
        },
        voiceCast: { roles: { NARRATOR: { status: 'approved' } } },
        images: { requests: [{ id: 'IMG-M05-01', status: 'draft' }, { id: 'IMG-M05-02', status: 'draft' }] },
        sounds: { cues: [{ id: 'C1', status: 'shortlisted' }] },
        assets: { assets: [{ id: 'MUS-1', status: 'downloaded', type: 'music', path: 'a.mp3' }] },
      }),
    );
    const ids = todos.map((t) => t.id);
    expect(todos[0].id).toBe('data:validate');
    expect(ids).toEqual(
      expect.arrayContaining([
        'script:P01',
        'voice:cast',
        'voice:P01-listen',
        'voice:P01-stale',
        'voice:P01-todo',
        'timeline:P01',
        'images:draft',
        'sound:shortlisted',
        'assets:rights',
      ]),
    );
    expect(todos.find((t) => t.id === 'voice:cast')?.detail_vi).toBe('ROLE_GEARS');
    expect(todos.find((t) => t.id === 'images:draft')?.count).toBe(2);
    // Outline stage is done, so a missing outline document is not nagged about.
    expect(ids).not.toContain('docs:outline');
  });

  it('does not report not-rendered voice before any voice work starts', () => {
    const todos = deriveTodos(data({ index: { voice: { parts: [{ part: 'P01', states: { not_rendered: 9 } }] } } }));
    expect(todos.map((t) => t.id)).not.toContain('voice:P01-todo');
  });
});

describe('frontmatter', () => {
  it('reads name/description and the first heading', () => {
    const text = '---\nname: scp-x\ndescription: "Does X"\n---\n\n# Title here\nbody';
    expect(frontmatter(text).meta).toEqual({ name: 'scp-x', description: 'Does X' });
    expect(titleOf(text, 'f')).toBe('Title here');
    expect(titleOf('no heading', 'f')).toBe('f');
  });
});
