# Detailed episode writing template

Governing direction: `production/EDITORIAL_CONTRACT.md`.
This is a working schema, not a runtime or fixed chapter formula.
For channel-craft evidence, consult `knowledge/STYLE_SYNTHESIS.md` and the
relevant episode dossier. Borrow audience-facing clarity and scene techniques
selectively; do not force one voice, hook, mood or ending onto every SCP.

## File location

Save as `scripts-en/SCP-XXXX/partNN-review.md` (outline: `scripts-en/SCP-XXXX/outline.md`;
overlap output: `scripts-en/SCP-XXXX/partNN-overlap-report.txt`; superseded drafts:
`scripts-en/SCP-XXXX/archive/`).

## Draft status

- Episode / source revision / authors:
- Actual scope written and reviewed:
- Source coverage map:
- Unresolved source/dependency checks:
- INTRO proposal / approval state / spoiler ceiling:
- Presentation order and dated flashbacks:
- Duration: estimate only after complete spoken draft; no cap.
- Dialogue classification (user-approved before drafting; editorial contract
  "Source dialogue: two types"): exchange / source span / type 1 or 2 / reason /
  split boundary; role list for casting.
- Redaction policy: how bars (███) in quoted speech are voiced (episode decision; SCP-6820 uses one fixed SFX).

## Gates before and after drafting (added 2026-11-28)

Before drafting:
- Know the whole SCP: read the WHOLE primary article in this session, or the episode's complete
  source digest (`research/SCP-XXXX/SOURCE_DIGEST.md`, `templates/SOURCE_DIGEST_TEMPLATE.md`) plus
  the primary spans of this part and of every plant/payoff linked to it. Secrecy applies to the
  script, not to the writer, who must know where planted details pay off. Write the understanding
  check in the header (skill `scp-script-writer` step 1).
- Design the part's structure for this SCP (`production/STRUCTURE_DESIGN.md`); document order is
  one option, not the default. User approves before drafting.
- Term check order: the article's own notes/footnotes → wiki guide pages (Anomaly Classification
  System, Object Classes) → wiki complete lists (esoteric classes, K-Class) → mark unverified. If
  pages disagree, record it and follow the article's usage.
- If the user asks for "about N minutes": estimate at 150 words/min (or measured Aryice pace), stop
  at the nearest natural source boundary at or after N, and give a per-scene running-minute table.
  Never cut source detail to hit N.
- Decisions made for the INTRO (what it hides) apply only to the INTRO unless the brief says they
  carry into the body.
- Read `knowledge/NARRATOR_MOVES_EN.md` (moves, ear rules, register mapping) and pick the moves each scene needs.
- Read the old channel passages that did the same job (series intro, file header,
  concept explanation, conference scene) and list their P numbers in the draft header.
- Write from the primary text. Close secondary sources (declass, explainers) while writing;
  use them only afterwards to check comprehension/facts.
- Verify every term definition on the wiki's own guide pages.

After drafting:
- Run `python3 tools/originality/check_overlap.py <draft.md> <primary> <secondary...>`;
  any secondary-only overlap must be rewritten. Also compare ideas/structure by hand.
- State in the header: corpus passages consulted, secondary sources consulted and when.

## Repeat for each source-supported scene

### Scene ID / title / source unit

**Giải thích cảnh bằng tiếng Việt:** Describe what is happening, who is present,
what the listener needs to understand, and how it follows the previous scene.
Use ordinary readable Vietnamese in the completed document.

**English narration and dialogue:** Write every spoken line in continuous,
recordable prose. Identify actual speakers; copy type 1 lines verbatim from
the primary text, retell type 2 in narrator prose, and keep both distinct from
optional invented dramatization. Do not write instructions
such as "summarize the remaining tests" in place of finished speech.

**Ý nghĩa / điểm cần review:** Explain difficult English passages in Vietnamese
and identify ambiguities or intended clues without presenting inference as fact.

**Production notes (not spoken):** Image/action, atmosphere, SFX-only interval,
voice intention and transition. Timings remain provisional before audio.

**Coverage:** Source span, material details retained, omitted duplication and
reason, unresolved checks. For tests: intention -> setup -> interaction ->
result -> consequence.

## Whole-draft QA

- Every material source unit mapped; no unexplained missing logs or tests.
- Causal transitions and time jumps understandable by audio alone.
- Unknown identities and missing data stay unknown until supported.
- No recap/thesis substituted for a multi-stage scene.
- All narration/dialogue written; no mandatory duration-driven cuts.
- Every type 1 line checked against the primary text; any non-technical change
  listed and approved by the user.
- Split exchanges read aloud as one coherent scene.
- User reviews this readable document, not only a production table.
- Clean voice exports match the approved spoken draft exactly.
