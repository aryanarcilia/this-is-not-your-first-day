---
name: scp-script-writer
description: Write or revise the main-body review script of an SCP episode, one part at a time. Every session first proves it knows the whole SCP (full primary read or the episode's complete source digest + the part's spans), then designs the part's presentation structure for the SCP's nature (not automatically document order) and gets it approved, classifies source dialogue into type 1 (verbatim) or type 2 (retold) for approval, drafts in the channel voice, runs verbatim/overlap/plant-payoff QA and hands over for user review. Use when the user says "viết kịch bản", "viết part N", "sửa kịch bản", "sửa thoại", "phân loại thoại", "bố cục", "đối chiếu với bài gốc", or asks for a before/after comparison with the source. Not for research notes (session 1), the INTRO (scp-teaser-director) or voice (scp-voice-caster, scp-voice-producer).
---

# SCP Script Writer

This skill orders the work. The rules live in the files it points to; if this
file and `production/EDITORIAL_CONTRACT.md` disagree, the contract wins. Do not
copy its rules here.

The steps are the same for every AI and every session. Each gate leaves a
written artifact; a later step may not start until the artifact exists and,
where marked, the user has approved it. Report to the user in Vietnamese.

Applies from SCP-6820 P02 onward (user, 2026-12-02). P01 of SCP-6820 was the
pilot and is not re-done under this version unless the user asks.

## 0. Inputs

Read, in this order: `AGENTS.md` → `production/EDITORIAL_CONTRACT.md` (all of
it, including "Source dialogue: two types" and "Sequence and reveals") →
`production/DIALOGUE_HANDLING.md` → `templates/NARRATIVE_RETELLING.md` (with
its Gates) → `knowledge/README.md`, `STYLE_SYNTHESIS.md`,
`NARRATOR_MOVES_EN.md`, `CORPUS_REGISTER.md` and the relevant episode dossier
→ `research/SCP-XXXX/notes.md`, `production/SCP-XXXX/EPISODE_BRIEF.md`,
`scripts-en/SCP-XXXX/outline.md` → the parts already written
(`scripts-en/SCP-XXXX/partNN-review.md`), so the new part continues them.

Stop and say what is missing if the primary text, brief or outline is absent.

**Quarantine:** do not open `research/SCP-XXXX/inbox/`, Reddit files or any
declass while drafting. Tools may read them; you may not. If this session has
already read one, do not write spoken copy here: give the user a clean-session
prompt (`templates/NEW_SCP_SESSION_PROMPTS.md`, session 3).

## 1. Know the whole SCP (gate, every session)

The writer must know what the SCP is, how the whole dossier unfolds and where
every planted detail pays off, before writing any part. Secrecy applies to the
script, never to the writer.

1. **Source digest.** `research/SCP-XXXX/SOURCE_DIGEST.md` is the complete,
   primary-only version of the dossier ("bản đủ ý"). Format and rules:
   `templates/SOURCE_DIGEST_TEMPLATE.md`. If it is missing, or its recorded
   source revision differs from the primary snapshot in use, build or update it
   now: that requires reading the WHOLE primary text in this session.
2. **Reading path, pick one and record it in the draft header:**
   - A. Read the WHOLE primary text in this session; or
   - B. Read the WHOLE digest, then the primary text of: the part's own spans;
     every span the digest's plant/payoff map links to this part (both
     directions); and any span whose digest entry is marked unclear.
   The digest never replaces the primary text for type 1 lines, exact numbers,
   dates or names: copy those from the primary text.
3. **Understanding check.** Before planning, write in the draft header, in
   Vietnamese and in your own words (not copied from the digest):
   - what the SCP is and how it works;
   - the central turn(s) and when the dossier reveals them;
   - what the listener knows entering this part and must know leaving it;
   - which plants this part must lay, and which earlier plants it pays off.
   If you cannot write this from what you read, go back to step 2.

## 2. Design the part's structure (gate, user approves)

Do not default to document order. Choose the presentation that best meets the
contract's criteria for this SCP's nature. The method, options and scoring
sheet are in `production/STRUCTURE_DESIGN.md`.

- Give at most two (rarely three) concrete structures for the part. Each is a
  scene list mapped to source units, scored against the criteria in
  `production/STRUCTURE_DESIGN.md`. Recommend one.
- Record every moved unit in a presentation-order map (source unit → scene),
  so coverage stays checkable after reordering.
- Write the approved structure into `outline.md` (the part's scene list plus
  a line "Bố cục P0N: <option>, user duyệt <date>"). **Stop until the user
  approves.**

## 3. Classify the dialogue (gate, user approves)

For every exchange in the part, the table in `outline.md` ("Phân loại thoại")
gives: source section and TXT line range, scenes, type 1 or 2, reason, split
boundary, user approval. Non-dialogue first-person documents (reports, notes,
letters) that a role will perform are listed too. Fill missing rows, show the
user in Vietnamese, and **stop until they approve**. Steps 2 and 3 may be
shown to the user together. Never mark a row approved without their words.

## 4. Draft or revise

- Type 1: copy each turn from the primary text. Follow the contract's list of
  allowed technical changes; ask before anything else. One source turn may be
  split into several script lines or scenes only at sentence boundaries.
- Narrator and type 2: new prose in the channel voice, written with the
  `scp-english-narration` skill (read its EXEMPLARS and TTS_NOTES first),
  cinematic by the standard in `knowledge/NARRATOR_MOVES_EN.md` Part E (place the listener,
  images from the source, transitions inside the story, no editor's asides).
  State the old-channel passages consulted (P numbers) in the draft header,
  and which narrator moves each scene uses.
- Plants: lay each plant the digest assigns to this part at the strength the
  digest says (neutral mention / pointed / promised return). Never pay off
  early, and never hide what the dossier has already stated.
- Format: `## M05 — tiêu đề`; `**Giải thích cảnh:**`; `**NARRATOR:**` or
  `**ROLE_X:**` with the text on the same line; Vietnamese `>` right below;
  unspoken cues in brackets; `**Coverage:**`.
- Draft header must contain: reading path (step 1) with line ranges actually
  read; the understanding check; the approved structure and its
  presentation-order map; the dialogue table; corpus passages consulted;
  quarantine statement.
- Revising an existing part: keep the old file in `scripts-en/SCP-XXXX/archive/`
  and **show the before/after table to the user before editing the script**.
  Update scene notes and Coverage that describe the old wording.

## 5. Check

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
   whether the classification is right. A source block without "Speaker:"
   labels (a report, notes) can be checked on a labelled COPY of the primary
   text kept in the scratchpad; diff the copy against the primary text and
   state this in the report.
2. Overlap with secondary sources (all of them as arguments):
   `python3 tools/originality/check_overlap.py <script> <primary.txt> <secondary...>`
   → `partNN-overlap-report.txt`.
   Secondary means outside material only: `research/SCP-XXXX/notes.md`,
   `SOURCE_DIGEST.md`, `inbox/*`, `sources/reddit/*` and any declass. Do NOT
   list the project's own exemplar documents (`knowledge/NARRATOR_MOVES_EN.md`,
   `.agents/skills/scp-english-narration/references/EXEMPLARS.md`): they quote
   our approved lines, so they only produce circular hits (user, 2026-12-02).
   To catch pasted frames instead, run the tool once more with only
   `NARRATOR_MOVES_EN.md` and read any hit by hand: a hit on a Part B frame
   means a frame was pasted; a hit on a quoted house line is expected.
3. Plant/payoff check: for every digest entry touching this part, state laid /
   paid / deliberately held, and that nothing is revealed earlier than the
   approved structure allows.
4. Style pass (`knowledge/NARRATOR_MOVES_EN.md` Part E, user 2026-12-02):
   read every NARRATOR line aloud; flag meta/editor's asides, filing language,
   dossier recited in order, summary endings and empty intensifiers; fix them
   with images and turns that come from the source (narrator comparisons
   labelled). Accuracy wins every conflict. For an existing part, show the
   before/after table first.
   **The pass is a file, not a claim** (user, 2026-12-05): write
   `scripts-en/SCP-XXXX/partNN-style-pass.md` with one row per NARRATOR line
   (100%: OK or flag + reason), and link it from the draft's QA section. A QA
   line such as "read every line" without that table does not pass this gate.
   Besides the E2 list, check every line against: the source's own term and
   terms already approved in earlier parts (no stronger or different word for
   effect, e.g. "die" for "terminated/destroyed"); scene openings across the
   whole part (no repeated frame such as "The Nth attempt…" in a row); and
   the previous part's closing lines (the opening must not restate them).
   Do the pass as a separate read after drafting, in order, aloud.
5. Read through by hand: coverage of every source unit (use the
   presentation-order map when units moved); causal logic and time jumps
   followable by ear; coherence at each type split and scene boundary;
   narrator lines that restate a role, interrupt a turn without need, invent an
   action, or claim more certainty than the source.

## 6. Handoff

Report in Vietnamese: reading path, scope written, structure used, check
results with exit codes, remaining differences, what was not verified. The
user reviews the script. Only on their approval: `studio.py part --status
approved`, then `studio.py sync-script`, `studio.py validate`, run the
learning loop of `scp-english-narration` (§4: harvest approved lines, record the
user's corrections, promote recurring patterns, changelog), and hand over to
the voice skills. A revised approved part goes back to `draft` until the user
approves it again. After a re-sync, changed lines are stale; re-rendering needs
the user's request, and the timeline is rebuilt afterwards (producer skill,
step 6). Record the state in `progress/CURRENT_STATE.md`.
