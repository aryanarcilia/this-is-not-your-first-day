import { describe, expect, it } from 'vitest';
import { RepoService } from '../src/repo/repo.service';

describe('RepoService path guard', () => {
  const repo = new RepoService();

  it('resolves repo-relative paths inside the repo', () => {
    expect(repo.abs('AGENTS.md').startsWith(repo.root)).toBe(true);
    expect(repo.exists('tools/studio/studio.py')).toBe(true);
  });

  it.each(['../etc/passwd', '/etc/passwd', 'production/../../x', '.git/config', 'studio/node_modules/x', ''])('rejects %s', (p) => {
    expect(() => repo.abs(p)).toThrow();
  });

  it('lists SCP project folders', () => {
    expect(repo.projectIds()).toContain('SCP-6820');
  });
});
