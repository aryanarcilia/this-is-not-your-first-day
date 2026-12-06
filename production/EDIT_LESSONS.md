# Edit lessons: what the user kept, changed or rejected in picture, sound and timing

Cross-project log for the CapCut stage, the edit-side twin of
`.agents/skills/scp-english-narration/references/EXEMPLARS.md`. Read it before
writing a part's edit plan (`templates/CAPCUT_EDIT_TEMPLATE.md`) and before
proposing review variants. Technical build rules (how to place, measure,
harvest CapCut effects) stay in `.agents/skills/scp-capcut-builder/SKILL.md`;
effect values stay in `tools/capcut/templates.json` and
`production/character_voice_fx.json`.

**Status:** `rule` = the user stated it as a rule, or the same choice came up
in two or more parts. `observed` = one decision in one place; use it as the
default proposal, not as a fixed rule. Promote or narrow with evidence, as in
the narration skill's learning loop (§4).

**When to add:** after each part's edit plan is approved and after each
draft the user reviews. Record the user's decision with date and where it
came from (chat, review page verdict). Then run
`python3 tools/learning/learning_audit.py record --phase edit …`.

## 1. Pictures

| Lesson | Status | Evidence |
|---|---|---|
| The body follows the P01 look: dark cinematic images with slow motion, little text on screen. Avoid repeating P01 images in later parts. | rule | SCP-6820 P02, user 2026-12-03 (dropped the v7 concept of images as backgrounds for text cards) |
| No "academic" pictures full of labels and text. Diagrams only when they carry a story point, and simple. | observed | P02 M12–M14 v7, user 2026-12-03: "không thích ảnh có chữ kiểu học thuật" |
| A still background must move (e.g. Zoom In), even behind a red note. | observed | P03 r15 → r16, user 2026-12-04 (H01/H02/H04 backgrounds) |
| When a named thing is revealed (project name, protocol), cut to a full-screen title card at the spoken word, not before it. | observed | P01 ANTIKILL card moved from "neutralize" (241.55 s) to the word "ANTIKILL" (242.92 s); P03 OVERKILL card, user 2026-12-04 |
| A diagram that has done its job is simplified to what the line needs (P01 C6: only SCP-6820 → SCP-6820-A), then cut to the card. | observed | P01 C6, user 2026-12-04 |
| Clear footage of the subject beats an illustration when it exists and is licensed. | observed | P03 OVERKILL picture: user chose A (RAGE-STATE footage), 2026-12-04 |
| Check a clip's identity by looking at frames, never by metadata such as a recorded duration. | rule (my error) | P03 r13 placed the two wiki clips swapped; fixed in r14 |

## 2. Text on screen

| Lesson | Status | Evidence |
|---|---|---|
| A word the user may restyle or animate is a CapCut text layer, not a PNG. | rule | P03 r15, user 2026-12-04 ("RAGE STATE", Typewriter) |
| Display text drops the hyphen ("RAGE STATE"); a caption quoted from the source keeps the source form ("RAGE-STATE"). | observed | P03 r17 → r18, user 2026-12-04 |
| Labels the narration no longer reads (protocol names, file numbers) belong on a card. | rule | P02 M16, user 2026-12-03; narration rule E1.9 |

## 3. Sound and music

| Lesson | Status | Evidence |
|---|---|---|
| Music under narration sits well below the voice: about 6 dB lower while words play. A hit must not mask the voice. | observed | P03 OVERKILL X2, user 2026-12-04; music then lowered another 15 % after r15 |
| Quiet stretches still need a sound bed; a near-silent bed is no bed. | observed | P01 ANTIKILL card: "không/ít nhạc nhưng phải có âm" (user 2026-12-04); P03 M22 ARC rejected after r13 because it was nearly silent in the gaps; bed C14 chosen |
| A riser or sting must decay naturally; one that stops abruptly at its peak is rejected. | observed | INTRO #790 dropped, user 2026-12-02 ("bị cắt") |
| Role dialogue framed as a recording, log or transcript gets CapCut Lo-Fi 40; the narrator stays clean. | rule | user 2026-12-04 (r11 → r12), `character_voice_fx.json` |
| Intrusive red notes: narrator voice with CapCut Glitchy 100, red glitch text, short sting. When a red note cuts a phrase, both words of the cut phrase must stay audible. | observed | P03 r16–r17 (Glitchy), M22-009 W1 note "nghe rõ cả RAGE và STATE", user 2026-12-04 |

## 4. Timing and silence

| Lesson | Status | Evidence |
|---|---|---|
| A pause is kept only when something happens in it (a card, a sting, a held image). A pause after a line that only repeats the picture is cut. | observed | P03 W1: 2.5 s after "Witness." removed with its line; 1.8 s after "OVERKILL." kept with the title card, user 2026-12-04 |
| Opening cards appear just before the voice (about 1.2 s), and on-screen lines follow the words they show. | observed | P01 NOTICE card, r5, user 2026-12-02 |

## 5. Review process

| Lesson | Status | Evidence |
|---|---|---|
| A review page only for comparing variants; a single file is linked in chat with what to check. | rule | user 2026-12-03 (AGENTS.md) |
| A sample-level "OK" approves only what that sample showed, not the whole edit plan. | rule | P02 v1–v2, 2026-12-03 (`scp-media-review` scoped verdicts) |
