# Narrative direction audit

2026-11-28. Scope: project instructions, active production workflow, prompts,
style/originality rules, templates, SCP-6820 brief/outline and PT01 status.
This is an editorial audit, not a complete re-verification of SCP lore.

## Findings

1. `scripts-en/SCP-6820-outline-v1.md` explicitly selected two or three
   escalation examples and organized scenes around an argument. This loses
   the detailed unfolding requested by the user even without a runtime cap.
2. `tools/PROMPTS.md` requested cuts by theme and minutes; the older workflow
   requested five to seven beats and an ending drafted first. These can
   compress the story before the full record has been accounted for.
3. Legacy style/templates impose duration ranges, philosophical structure
   and character interiority. None is an appropriate default for this request.
4. Originality guidance encouraged replacing revelation order; shared canon
   was incorrectly treated as something to vary for editorial identity.
5. PT01 is a short technical/prose sample, not evidence that a complete
   recordable episode exists. Changing only its INTRO would not fix the body.

The old episode brief already left runtime open. Therefore the fault is
not simply a universal time limit: selective, thesis-led source coverage is
also a root cause.

## Corrections and current limits

- `production/EDITORIAL_CONTRACT.md` now governs narrative scope.
- Root `AGENTS.md`, current workflow, writing prompts and templates route to it.
- Superseded general guides remain available but are labeled non-default.
- SCP-6820 brief is corrected; outline v2 replaces v1 as the planning entry.
- Research now requires a per-source-unit completeness and reveal map.
- PT01 is retained for tracking, not promoted to the desired episode format.

No full episode has been written by this audit. The existing E1-E6 evidence
notes are insufficient by themselves for declaring exhaustive coverage.
Outline v2 is a direction/coverage scaffold: each source unit must still be
expanded into scenes and checked before the complete English draft.

## Validation

- INTRO skill quick validator passed.
- Local path references checked in eight current entry documents; a relative
  snapshot-path issue was corrected and the check rerun successfully.
- All 17 tracked experiment file sizes/hashes verified after README changes.
- Conflicting legacy entry points carry explicit supersession notices.
- No runtime code changed; no live media/tool execution or full lore QA claimed.
