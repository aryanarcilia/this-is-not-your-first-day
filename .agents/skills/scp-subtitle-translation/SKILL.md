---
name: scp-subtitle-translation
description: The craft and review layer for translated subtitles of the channel's SCP videos (vi, es, pt-BR, fr; extendable) - translate sentence by sentence from the scene, not word by word, in natural spoken target language with one register and form-of-address table per episode, terminology from the language's SCP branch wiki, condensation to the reading speed, line breaks that keep phrases whole, then a FAR-model review (functional equivalence, acceptability, readability) with penalty points, a back-translation/translationese pass and a per-language audit file. Use whenever subtitles or localized titles are translated, re-translated or reviewed (called by scp-youtube-subtitles step 3), when the user says a translation is "thô", "dịch máy", "không tự nhiên", "sai nghĩa", "đánh giá sub", "làm lại sub", or gives corrected lines. Not for the English master SRT (scp-capcut-builder) or English narration (scp-english-narration).
---

# SCP Subtitle Translation (craft + review)

Improve meaning and expression in each language; never change the story, the
timings, or the English master. `../scp-youtube-subtitles/SKILL.md` owns the
files, tools and handoff; this skill owns **how the text is written and judged**.

Origin (user, 2026-12-14): the first Vietnamese track read as raw machine
translation. Examples the user corrected are in
[lang-vi.md](references/lang-vi.md) "User corrections"; they define the bar for
every language: a viewer must read each cue once and understand it as if it had
been written in their language.

## Read first

1. [protocol.md](references/protocol.md): the passes, the FAR scorecard and the
   audit format. Required every time.
2. The target language file: [lang-vi.md](references/lang-vi.md),
   [lang-es.md](references/lang-es.md), [lang-fr.md](references/lang-fr.md),
   [lang-pt-BR.md](references/lang-pt-BR.md). A new language gets a new file
   built on the same headings before any translation.
3. The episode's `production/SCP-XXXX/subtitles/GLOSSARY.md` (terms, form-of-address
   table per language). Create or update it from the branch wiki first
   (protocol §1): **the SCP's own translated article in that branch comes
   before any other source** (title, terms, footnotes, forms of address;
   user, 2026-12-14).
4. Enough of the story to translate scenes, not strings: the episode's
   `research/SCP-XXXX/SOURCE_DIGEST.md` or outline, and the English cues around
   the chunk being translated (at least the whole scene).

Sources behind the rules are in [sources.md](references/sources.md).

## Process (per language, per chunk of about 150 cues)

1. **Scene read.** Read the English cues of the scene as running text. Mark each
   sentence that spans several cues.
2. **Draft from meaning** (protocol §2): close the English sentence, say the
   scene the way a native narrator would tell it, then fit it back onto the cues.
   Word order may move between the cues of one sentence; each cue must still
   match what is heard at that moment closely enough not to confuse (names,
   numbers, a speaker's line stay in their own cue).
3. **Condense** to the reading speed (protocol §3): a cue should not be longer
   than its English cue; drop fillers before meaning.
4. **Break lines** yourself for every two-line cue with `|` at a phrase boundary
   (required for vi; recommended for others).
5. **Passes** in order: terminology/register → translationese (back-translation
   test) → first-read referent test → segmentation. Note findings.
6. **Build and check** with `subtitles_tool.py build/check`; fix every problem
   and every dangling-break warning; reduce reading-speed warnings.
7. **FAR review** on the result (protocol §5): score a fixed sample (the
   episode's first 60 cues + 3 random scenes of 30 cues, plus every type 1
   dialogue scene). Fix every serious and standard error found, then re-score.
8. **Audit file** `production/SCP-XXXX/subtitles/<VIDEO>.<lang>.review.md`
   (protocol §6). A language is `ready` only when its FAR score is at or below
   the threshold and no serious error remains.

## Output contract

- `<VIDEO>.<lang>.json` (v2 keeps the old file as
  `subtitles/archive/<VIDEO>.<lang>.v1.json`), built `.srt`, updated
  `GLOSSARY.md`, `<VIDEO>.<lang>.review.md`.
- Report to the user in Vietnamese: before/after examples (for vi the user can
  judge directly; for other languages give a short Vietnamese gloss of what
  changed), FAR scores before/after, readability stats before/after, what is
  still a known limit.

## Quality gate

- FAR total ≤ 0.15 points per cue on the sample and no serious error
  (protocol §5); every user correction applied everywhere the same pattern occurs.
- No line > 42 characters, no cue > 2 lines, no break after an article,
  preposition, auxiliary or inside a Vietnamese word.
- Cues over 20 characters/second: no more than the English master has.
- Terms match GLOSSARY.md; one form of address per pair of characters for the
  whole episode; censored words censored as in the English.
- Type 1 dialogue keeps its force, register and form of address; it is
  translated faithfully, not paraphrased into narration.

## Learning loop

When the user corrects a line, record it in the language file under "User
corrections" (before → after → the rule it teaches), apply the rule to the whole
track, and promote it to protocol.md when it applies to all languages.
