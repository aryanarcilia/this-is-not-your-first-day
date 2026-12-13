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

**Trigger (user, 2026-12-05): run automatically, without being asked, when
the user approves the CapCut draft that contains the part.** One pass then
covers the part's script corrections, voice review and edit decisions
(edit side: `scp-capcut-builder` §8). Do not run separate passes at script
or voice approval; the data (`text_history`, takes, review notes) keeps
everything until then. Record everything in the changelog below.

0. **Start from the data, not from memory.** Run
   `python3 tools/learning/learning_audit.py digest --project SCP-XXXX --part N`.
   It lists every revised line with its earlier wording (`sync-script` keeps
   `text_history` since 2026-12-05; whether the change came after approval),
   removed lines, same-text retakes, QC problems and the user's review notes,
   each marked `MỚI` or `đã có`.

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
7. **Record the pass**, even when nothing was promoted:
   `python3 tools/learning/learning_audit.py record --project SCP-XXXX --part N
   --phase script|voice --summary "<Vietnamese>" [--covered <IDs reviewed but
   not harvested>]`. A record covers every signal up to its time; later
   changes show up again in `audit`.
8. Report in Vietnamese what was added, promoted or changed.

`python3 tools/learning/learning_audit.py audit` lists, per part, approved
milestones (script, voice, edit) without a record (`CHƯA HỌC`) and correction
signals not yet in any lesson file. Run it at the start of a new part and
before closing an episode.

## Changelog

| Date | Change | Evidence |
|---|---|---|
| 2026-12-02 | Skill created; Part E in NARRATOR_MOVES_EN; seeds: SOURCES (7 read sources), EXEMPLARS (P01 approved lines, P02 style-pass pairs), TTS_NOTES (P00 number-drop) | User criticism of P02 M12 line; P02 style pass (20 flags) |
| 2026-12-02 | Learning loop run 1 (SCP-6820 P02 approved): 6 new approved exemplars (sections 2, 3, 7); 10 P02 style-pass pairs moved from proposed to approved. No rule promoted: the only user correction so far (editor's aside, M12) appears in one part; promote if it recurs. TTS items still untested (P02 not voiced) | P02 approval 2026-12-02 |
| 2026-12-02 | TTS rules 1–4 added (silent one-word take, text_match unreliable, listen-first short/number lines, attach-to-neighbour fallback); `audio_qc` in voice_tool | User: P02 M16-010 silent; P00 dropped number |
| 2026-12-04 | Learning loop run 2 (SCP-6820 P03 approved): 6 approved exemplars (new sections 8–9). User direction recorded in §9: compress administrative text, keep verbatim quotes at key points woven into narrator sentences. Not promoted (first occurrence). New TTS watch items: five one-word note lines (Suffer./Anguish./Witness./Despair./Mutual.) and "RAGE-STATE" in caps; record results at voice review | P03 approval 2026-12-04 |
| 2026-12-04 | Voice review SCP-6820 P03 (66/66 approved by user in Studio): TTS rule 3 gains a first fallback (spoken-only trailing ellipsis for a one-word line silent twice; worked on "Anguish.", "Despair."); "RAGE-STATE"→"rage state" pronunciation confirmed | TTS_NOTES 2026-12-04 rows |
| 2026-12-05 | Learning loop made checkable: `tools/learning/learning_audit.py` (audit/digest/record, log in `knowledge/learning_log.json`), `sync-script` keeps `text_history`; edit lessons in `production/EDIT_LESSONS.md`. Catch-up run over SCP-6820 P00–P03: EXEMPLARS §10–11 (P02 M16 label handoff + follow-up pass, P03 K2/W1); **rule E1.9 promoted** (labels on screen, voice follows a person) with E2 flag row; TTS rows PH-GOS and gateway TEXT_MISMATCH retake | User 2026-12-05 "Hãy làm cơ chế này"; evidence in EXEMPLARS §9–10 across P02 and P03 |
| 2026-12-05 | Style-pass gate tightened (user "quy trình: ok"): pass must be a 100% line table file; three E2 rows added (repeated frame across scenes, word stronger/different than source or approved term, opening restates previous part's close); script-writer §5.4 updated | SCP-6820 P04 draft 1: user caught "The weapon has to die." and a listy opener; self-check had only claimed a pass. Before/after in `scripts-en/SCP-6820/part04-style-pass.md` |
| 2026-12-05 | Trigger fixed: one automatic pass per part when the user approves the CapCut draft containing it (script + voice + edit); no separate passes at script/voice approval | User 2026-12-05 chose "Sau khi dựng xong part" |
| 2026-12-06 | Learning loop run 3 (SCP-6820 P04, CapCut draft V01-r22 approved): EXEMPLARS §12 (6 correction pairs: "die"→"destroyed", list-like opener, repeated scene frames, 2719 taught as one "title" rule, 16 s line split into 4, pause before "SCP-2521." by a separate line; 5 approved lines). **TTS rule 5 promoted** (spoken spelling for SCP designations; three drops in P00/P04). Candidate, not promoted (one part only): split a line of many short sentences into separate lines so the timeline gives the breath (P04 M27-011, M26-002) | P04 user corrections 2026-12-05/06; TTS_NOTES rows 2026-12-05/06 |
| 2026-12-12 | Learning loop run 4 (SCP-6820 P05, CapCut draft V01-r28 approved): EXEMPLARS §13 (3125 explainer v1→v2 correction; 7 approved lines). TTS_NOTES: bleep gaps by spoken-only override ("Oh... me.", "Wait..."), rule 5 applied pre-emptively (SCP-055, 3125: no drops), ElevenLabs O5 tag [serious] (rank sets composure). Candidate, not promoted (one part): explain a linked SCP only by what the current scene needs | P05 user decisions 2026-12-07/08/10; TTS_NOTES rows 2026-12-08 |
| 2026-12-13 | Learning loop run 5 (SCP-6820 P06, CapCut draft V01-r33 approved): EXEMPLARS §14 (6 corrections incl. the fragment-list pass, M41 'page … page' / 'click to view', one-line role retold by the narrator with the redaction kept, PA-B poem-as-ending with a spoken promise; 6 approved lines). **Rule E1.10 promoted** (no spoken fragment lists; P02, P04, P06) + E2 row. TTS_NOTES: 6 rows; **rule 6** (pronunciation keys are project-wide). Candidates, not promoted: a one-line role becomes narrator retelling (P06 only); let the listener connect the pieces instead of a narrator reading after the climax (P05 3125 brief + P06 M40, different forms) | P06 user decisions 2026-12-12/13; part06-style-pass.md; part06-structure.md §11–12b |

