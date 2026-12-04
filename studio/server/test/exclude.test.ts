import { describe, expect, it } from 'vitest';
import { cleanPatterns, compileExclude, excludedBy } from '../src/sync/exclude';

const R = compileExclude(['*.production.*', 'production/*/exports/', 'production/SCP-6820/capcut/**/*.mp4', '# note', '', 'preview/']);
const hit = (p: string) => excludedBy(R, p);

describe('exclude patterns', () => {
  it('file-name patterns match in any folder, case-insensitive', () => {
    expect(hit('production/SCP-6820/V01.production.mp4')).toBe('*.production.*');
    expect(hit('production/SCP-6820/assets/x/clip.PRODUCTION.MOV')).toBe('*.production.*');
    expect(hit('production/SCP-6820/assets/x/production.mp4')).toBeNull();
  });
  it('folder patterns cover the folder and everything below', () => {
    expect(hit('production/SCP-6820/exports/V01.mp4')).toBe('production/*/exports/');
    expect(hit('production/SCP-0001/exports/a/b/c.wav')).toBe('production/*/exports/');
    expect(hit('production/SCP-6820/assets/exports.wav')).toBeNull();
    expect(hit('production/SCP-6820/assets/sfx/derived/preview/t.wav')).toBe('preview/');
  });
  it('anchored globs: * stays in a folder, **/ also matches zero folders', () => {
    expect(hit('production/SCP-6820/capcut/V01.mp4')).toBe('production/SCP-6820/capcut/**/*.mp4');
    expect(hit('production/SCP-6820/capcut/r/V01.mp4')).toBe('production/SCP-6820/capcut/**/*.mp4');
    expect(hit('production/SCP-6820/capcut/V01.wav')).toBeNull();
    expect(hit('production/SCP-6820/assets/visuals/derived/IMG-M04-01.mp4')).toBeNull();
  });
  it('cleans comments, blanks, duplicates and leading ./', () => {
    expect(cleanPatterns('a\n# x\n\n ./b \na')).toEqual(['a', 'b']);
  });
});
