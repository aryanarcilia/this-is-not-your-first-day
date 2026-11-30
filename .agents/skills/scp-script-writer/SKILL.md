---
name: scp-script-writer
description: Write or revise the main-body review script of an SCP episode, one part at a time - source-grounded narrative retelling in the channel voice, with source dialogue classified into type 1 (verbatim) or type 2 (retold), user approval of that table before drafting, a verbatim check against the primary text, overlap and coherence QA, then handoff for user review. Use when the user says "viết kịch bản", "viết part N", "sửa kịch bản", "sửa thoại", "phân loại thoại", "đối chiếu với bài gốc", or asks for a before/after comparison with the source. Not for research/outline research notes, the INTRO (scp-teaser-director) or voice (scp-voice-caster, scp-voice-producer).
---

# SCP Script Writer

This skill orders the work. The rules live in the files it points to; if this
file and `production/EDITORIAL_CONTRACT.md` disagree, the contract wins. Do not
copy its rules here.

## 0. Inputs

Read, in this order: `AGENTS.md` → `production/EDITORIAL_CONTRACT.md` (all of
it, including "Source dialogue: two types") → `production/DIALOGUE_HANDLING.md`
→ `templates/NARRATIVE_RETELLING.md` (with its Gates) → `knowledge/README.md`,
`STYLE_SYNTHESIS.md`, `NARRATOR_MOVES_EN.md`, `CORPUS_REGISTER.md` and the
relevant episode dossier → the WHOLE primary article in
`research/SCP-XXXX/sources/scp-wiki/` → `research/SCP-XXXX/notes.md`,
`production/SCP-XXXX/EPISODE_BRIEF.md`, `scripts-en/SCP-XXXX/outline.md`.

Stop and say what is missing if the primary text, brief or outline is absent.

**Quarantine:** do not open `research/SCP-XXXX/inbox/`, Reddit files or any
declass while drafting. Tools may read them; you may not. If this session has
already read one, do not write spoken copy here: give the user a clean-session
prompt (`templates/NEW_SCP_SESSION_PROMPTS.md`, session 3).

## 1. Classify the dialogue (gate)

For every exchange in the part, the table in `outline.md` ("Phân loại thoại")
gives: source section and TXT line range, scenes, type 1 or 2, reason, split
boundary, user approval. Fill missing rows, show the user in Vietnamese, and
**stop until they approve**. Never mark a row approved without their words.

## 2. Draft or revise

- Type 1: copy each turn from the primary text. Follow the contract's list of
  allowed technical changes; ask before anything else. One source turn may be
  split into several script lines or scenes only at sentence boundaries.
- Narrator and type 2: new prose in the channel voice. State the old-channel
  passages consulted (P numbers) in the draft header.
- Format: `## M05 — tiêu đề`; `**Giải thích cảnh:**`; `**NARRATOR:**` or
  `**ROLE_X:**` with the text on the same line; Vietnamese `>` right below;
  unspoken cues in brackets; `**Coverage:**`.
- Revising an existing part: keep the old file in `scripts-en/SCP-XXXX/archive/`
  and **show the before/after table to the user before editing the script**.
  Update scene notes and Coverage that describe the old wording.

## 3. Check

1. Verbatim, once per type 1 exchange:

   ```sh
   python3 tools/originality/check_dialogue.py scripts-en/SCP-XXXX/partNN-review.md \
     research/SCP-XXXX/sources/scp-wiki/<file>.txt --source-lines A-B --scenes M05,M06 \
     --speaker "Name in source=ROLE_X" --report scripts-en/SCP-XXXX/partNN-dialogue-check.md
   ```

   Exit 0 is required (for several exchanges, give each its own report name,
   `partNN-dialogue-check-<scene>.md`). Exit 1: fix the line, or list the
   difference for the user to approve. Exit 2: the input was not fully parsed;
   nothing was verified. The tool does not check italics, narrator lines or
   whether the classification is right.
2. Overlap with secondary sources (all of them as arguments):
   `python3 tools/originality/check_overlap.py <script> <primary.txt> <secondary...>`
   → `partNN-overlap-report.txt`.
3. Read through by hand: coverage of every source unit; coherence at each type
   split and scene boundary; narrator lines that restate a role, interrupt a
   turn without need, or claim more certainty than the source.

## 4. Handoff

Report in Vietnamese: scope written, check results with exit codes, remaining
differences, what was not verified. The user reviews the script. Only on their
approval: `studio.py part --status approved`, then `studio.py sync-script`,
`studio.py validate`, and hand over to the voice skills. A revised approved
part goes back to `draft` until the user approves it again. After a re-sync,
changed lines are stale; re-rendering needs the user's request, and the
timeline is rebuilt afterwards (producer skill, step 6).
