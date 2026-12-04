---
name: scp-english-narration
description: The English-prose craft layer for the channel's spoken narration - how to write NARRATOR lines that are cinematic, clear by ear and TTS-friendly, checked against a growing house exemplar library and cited external craft sources, plus the learning loop that upgrades this skill after every approved part (harvest approved lines, record user corrections, promote recurring patterns to rules, log TTS problems). Use whenever English narration is drafted, revised or style-checked (called by scp-script-writer steps 4-5 and handoff), when the user comments on English wording, tone, "văn phong", "câu tiếng Anh", "điện ảnh", "nghe phẳng", or after a part is approved or voiced. Not for type 1 source dialogue (never rewritten), INTRO design (scp-teaser-director) or voice casting.
---

# SCP English Narration

Rules for **how the English reads and sounds**. What to say, in which order and
with what fidelity is decided elsewhere (`production/EDITORIAL_CONTRACT.md`,
`scp-script-writer`). Accuracy and the contract win every conflict.

Created 2026-12-02 at the user's request: the project had narrator *moves* but
no English writing standard, and a flat, meta line passed QA in SCP-6820 P02.
This skill is meant to **improve over time**: every approved part feeds it.

## 1. What to read before writing English narration

1. `knowledge/NARRATOR_MOVES_EN.md`: Part A (writing for the ear), Part B
   (channel moves), Part E (cinematic body narration, the house standard).
2. `references/EXEMPLARS.md`: approved house lines and before/after pairs.
   Read the section for the kind of passage you are writing (place/scale,
   mechanism, document change, investigation, ending a part…).
3. `references/TTS_NOTES.md`: what the narrator voice (`orbit`) has done with
   real lines; patterns to avoid or to test.
4. `references/SOURCES.md` only when a rule's basis is in question.

## 2. Writing rules (summary; details in Part E and the references)

- Put the listener in a place, with scale and one physical detail from the
  source. Comparisons are allowed, plainly the narrator's, logged as ĐC.
- Transitions happen inside the story ("Start with its mind."), never as an
  editor's note about the script.
- Verbs and agents, not filing language ("the next document is dated…").
- Short sentences, one idea each; mix in longer ones to open space; key word
  last. Lead with what a thing does, then its name.
- End each beat on an image or a turn, not a summary.
- No empty intensifiers, clichés or ornate metaphors.
- TTS: a stand-alone line of one to three words is fragile (one came back
  silent); prefer the punch word as its own sentence at the end of a longer
  line, or expect a retake. Lines with numbers are listen-first.
- TTS: avoid parentheses and brackets in spoken text. Treat colons and
  long dashes as "test" items (`references/TTS_NOTES.md`). Spell numbers and
  dates the way they should be spoken; no ALL CAPS for emphasis.
- Narration adds what the material cannot say for itself: context, scale,
  why it matters. It does not repeat a performed line before or after it.

## 3. Style pass (run on every draft or revision)

Procedure: `knowledge/NARRATOR_MOVES_EN.md` Part E3. Output for an existing
part: `scripts-en/SCP-XXXX/partNN-style-pass.md` (before/after table with flag,
reason and source for any new image), shown to the user before editing.

## 4. Learning loop: upgrade this skill after every part

Run when the user **approves a part** (script), and again when its **voice
takes are reviewed**. Record everything in the changelog below.

1. **Harvest.** From the approved script, pick lines that clearly meet a rule
   and add them to `references/EXEMPLARS.md` with: line, part/scene, which
   rule it shows, status `approved`. Pick few and good (3–8 per part), not all.
2. **Corrections.** Every line the user changed, rejected or criticised goes
   into `EXEMPLARS.md` as a before/after pair with the user's reason (their
   words, date). These are the most valuable entries.
3. **Promote.** When the same kind of correction or praise appears in two or
   more parts, or the user states it as a rule, add or sharpen a rule in
   `knowledge/NARRATOR_MOVES_EN.md` Part E (or Part A for ear/TTS rules), citing
   the exemplar entries. Never promote a rule from your own unreviewed draft.
4. **Demote.** If a rule produced lines the user rejected, narrow it or add an
   exception, with the evidence.
5. **TTS.** After voice review, add every line that rendered badly (or
   surprisingly well) to `references/TTS_NOTES.md`: text, take, what happened,
   fix used, whether the fix worked.
6. **Sources.** Add a new external source to `references/SOURCES.md` only after
   reading it directly (URL, date read, what was taken). Search snippets are
   not sources.
7. Report in Vietnamese what was added, promoted or changed.

## Changelog

| Date | Change | Evidence |
|---|---|---|
| 2026-12-02 | Skill created; Part E in NARRATOR_MOVES_EN; seeds: SOURCES (7 read sources), EXEMPLARS (P01 approved lines, P02 style-pass pairs), TTS_NOTES (P00 number-drop) | User criticism of P02 M12 line; P02 style pass (20 flags) |
| 2026-12-02 | Learning loop run 1 (SCP-6820 P02 approved): 6 new approved exemplars (sections 2, 3, 7); 10 P02 style-pass pairs moved from proposed to approved. No rule promoted: the only user correction so far (editor's aside, M12) appears in one part; promote if it recurs. TTS items still untested (P02 not voiced) | P02 approval 2026-12-02 |
| 2026-12-02 | TTS rules 1–4 added (silent one-word take, text_match unreliable, listen-first short/number lines, attach-to-neighbour fallback); `audio_qc` in voice_tool | User: P02 M16-010 silent; P00 dropped number |
