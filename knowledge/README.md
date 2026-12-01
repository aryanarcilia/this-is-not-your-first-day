# Project knowledge library

This is the evidence-backed reference for the legacy SCP channel corpus and
current writing decisions. It distinguishes archived channel material from
SCP primary sources, community analysis, production proposals and actual
rendered-media review.

## Start here

1. `../production/EDITORIAL_CONTRACT.md` — current product requirements.
2. `STYLE_SYNTHESIS.md` — cross-corpus craft observations, counterexamples and
   the specific SCP-6820 application.
3. `NARRATOR_MOVES_EN.md` — the channel's narrator moves with corpus evidence,
   English frames and writing-for-the-ear rules (NPR, CBC, RNZ).
4. `CORPUS_REGISTER.md` and `READ_LEDGER.json` — source inventory and honest
   read/AV-review status.
5. `episodes/` — cited title/family observations and version-specific risks.
6. `comparisons/` — generated textual diffs; mechanical comparisons are not
   themselves semantic analysis.

## Evidence boundary

The library contains 43 archived text-bearing source files. As of 2026-11-28,
41 are marked full-text read, one partial and one empty.
These are file counts, not unique videos. Full text read is not equivalent to
watching/listening: **no rendered work has been fully AV-reviewed in this
audit**. Do not infer pacing, voice acting, sound mix, visuals or final-cut
status from a script alone.
Exception (2026-11-28): the INTRO segments of four rendered videos (SCP-6747, Department of Deletions 0:00-0:35, SCP-6659 0:00-0:50, SCP-6488 1:13-2:05) were measured (frames, cuts, loudness, spectrum, phrase timing) and their CapCut drafts read; see `../analysis/INTRO_REFERENCE_REVIEW.md`. This is segment-level signal analysis, not a full watch/listen of any episode.
Character and SCP looks across episodes (reference-first rule): `CHARACTER_VISUALS.md`.
Body visuals/effects/music (2026-11-30): whole-timeline CapCut draft statistics for 8 episodes plus random-frame samples of 8 exports; see `VISUAL_SOUND_CORPUS.md`. Still not a full watch/listen.

`originals/` holds copied source files; `units/` and `source-text/` are
derivative extractions. The extraction is not layout-faithful and may expose
tracked changes or omit visual meaning. Never silently edit or replace
archived originals. Cite extracted DOCX paragraphs as P numbers and text/HTML
lines as L numbers.

The analysis dossiers are living notes, not canon or a universal style rule.
Only promote a general rule when examples and counterexamples support it.
Current episode scope is governed by the editorial contract, not an old sample.
