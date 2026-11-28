"""Originality check for a review script against secondary (community) sources.

usage: python3 tools/originality/check_overlap.py <script.md> <primary.txt> <secondary1> [secondary2 ...]

What it extracts as "spoken/on-screen English":
- text after a **NARRATOR** line, until the next heading (# ...), '---', a
  '**Điểm…' / '**Production' / '**Ghi chú' note, or a table row;
- role lines written **NAME:** text (any case, spaces allowed, e.g. **O5-8:**, **Dir. Gears:**);
- fenced ``` code blocks (used for on-screen cards / title text).
Lines starting with '>' (Vietnamese gloss) are skipped.

It reports 5-word sequences shared with a secondary source but NOT with the primary
text. Shared primary wording is expected; secondary-only overlap is a red flag.
Limits: lexical only. It cannot see borrowed ideas, framing, examples or walk-through
order. A result of 0 is a gate, not proof of originality; do the idea check separately
(in a different session that may open the secondary source but does not rewrite).
"""
import re, sys

NOTE = ('**Điểm', '**Production', '**Ghi chú', 'Ghi chú', '**Coverage', '**Giải thích')


def extract(path):
    out, scenes, mode, fence, scene = [], {}, False, False, 'start'
    for line in open(path, encoding='utf-8').read().splitlines():
        t = line.strip()
        if t.startswith('```'):
            fence = not fence; continue
        if fence:
            out.append(t); scenes[scene] = scenes.get(scene, 0) + len(t.split()); continue
        if t.startswith('#'):
            mode = False; scene = t.lstrip('# ')[:50]; continue
        if t.startswith(('---', '|')) or t.startswith(NOTE):
            mode = False; continue
        if re.match(r'\*\*NARRATOR\*\*', t):
            mode = True; continue
        m = re.match(r'\*\*([^*:\n]{1,40}):\*\*\s*(.*)', t)
        if m:
            out.append(m.group(2)); scenes[scene] = scenes.get(scene, 0) + len(m.group(2).split()); continue
        if mode and t and not t.startswith('>'):
            out.append(t); scenes[scene] = scenes.get(scene, 0) + len(t.split())
    return ' '.join(out), scenes


toks = lambda s: re.findall(r"[a-z0-9']+", s.lower())
grams = lambda w, n: {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}

if __name__ == '__main__':
    script, primary, secondaries = sys.argv[1], sys.argv[2], sys.argv[3:]
    text, scenes = extract(script)
    w = toks(text); g = grams(w, 5)
    print(f"extracted English words: {len(w)}  (~{len(w) / 150:.1f} min at 150 wpm)")
    run = 0
    for sc, n in scenes.items():
        run += n
        print(f"   {n:5d} words | cum {run / 150:5.1f} min | {sc}")
    P = grams(toks(open(primary, encoding='utf-8', errors='ignore').read()), 5)
    bad = 0
    for s in secondaries:
        S = grams(toks(open(s, encoding='utf-8', errors='ignore').read()), 5)
        hit = sorted((g & S) - P)
        bad += len(hit)
        print(f"{s}: {len(hit)} secondary-only 5-grams")
        for h in hit:
            print('   ', h)
    print("NOTE: lexical check only; ideas/structure need a separate review.")
    sys.exit(1 if bad else 0)
