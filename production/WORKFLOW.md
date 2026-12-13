# Current production workflow

Updated: 2026-11-28. Governing scope: `production/EDITORIAL_CONTRACT.md`.
Default: detailed narrative retelling, not a condensed video essay.
Structured data for every stage: `production/SCP-XXXX/data/` per
`.agents/skills/scp-studio-data/SKILL.md` (start with `studio.py init`; check
with `studio.py validate`).
Previous workflow preserved in `production/archive/WORKFLOW_before_narrative_correction.md`.

## 1. Research the complete dossier

First read `knowledge/README.md` and `knowledge/STYLE_SYNTHESIS.md`, then
classify the episode on separate presentation-form, continuity and source-
version axes using `knowledge/CORPUS_REGISTER.md` and relevant episode
dossiers. Select evidence by narrative problem, not just the same SCP number
or two historical samples. Record exact text/AV scope. If relevant sources
remain partial, mark the style comparison provisional.
Read the primary article, including revised files, addenda, logs, tables,
footnotes and ending material. Check `research/SCP-XXXX/inbox/` for supplied sources.
Apply `research/RESEARCH_SOURCE_WORKFLOW.md` for retrieval and provenance.
Create a per-unit coverage map and distinguish fiction dates from reveal order.
Verify linked dependencies needed for the script; mark gaps rather than invent.
Community explanation can help interpretation but never replaces primary text.

## 2. Develop the detailed outline and INTRO

Use `templates/NARRATIVE_RETELLING.md`. Plan each material event, exchange,
experiment and consequence; no fixed beat count or sample-of-tests limit.
Explain flashbacks, term introductions, revised knowledge and spoiler boundaries.
Classify every source dialogue (type 1 / type 2, reason, split boundary); the
user approves that table before drafting (editorial contract).
Use the INTRO director skill for two topic-specific atmospheric proposals.
Keep INTRO approval separate from story completeness; neither implies the other.
Review the narrative plan with the user, not a compulsory thesis or runtime.

## 3. Write and review the full English script

Use `.agents/skills/scp-script-writer/SKILL.md`.

Write all narration and dialogue in readable continuous prose, with clear
Vietnamese scene explanations and review notes outside the spoken text.
Follow `production/DIALOGUE_HANDLING.md`: type 1 dialogue verbatim, type 2 may
be retold in detail. Compare every type 1 line against the primary text before
review.
Mark planned sound-led gaps now; they cannot erase important causal information.
Map every material source unit to scenes; log duplication/omissions explicitly.
No runtime or word cap. Estimate duration only after the complete draft.
Do not call a partial script, table or outline the complete master.
After narrative approval: `studio.py part --status approved`, then
`studio.py sync-script` builds the stable-ID line spine (`data/script/partNN.json`).

## 4. Produce and check dry voice in Aryice Voice

Post-script addition only: existing scripts can be indexed for casting review
without revising or approving their narrative. In Studio Assets → Voice, inspect
planned voice per line; Assets → Audition lists every script role, character
profile, proposed voice/candidates and optional audition batch. Sample-batch
approval, casting approval and production-take approval are separate. No TTS
on opening/saving/approving a Studio card. Production requires the script part
and every role in the requested scope approved, then an explicit render request.
The research → outline/INTRO → script-writing process is unchanged.

Follow `production/VOICE_WORKFLOW.md` and `.agents/skills/scp-voice-caster/SKILL.md`:
narrator defaults to `orbit` (recastable); roles cast from stable Aryice voices or, for new roles
from SCP-6820 P05 on, ElevenLabs voices found with `el search` at this stage (caster skill "Second
provider"; spending approved in chat by preview code), user-approved, then
`.agents/skills/scp-voice-producer/SKILL.md` (spine → synth → review, takes in
`data/voice/partNN.json`); the user listens to every take.
Keep dry takes, role assignments, pronunciation and retake records.
Keep pauses, mix instructions and effect tags out of clean speech inputs.
Long episodes may use recording sessions; do not shorten story to fit a session.
Then `tools/timeline/timeline_tool.py build` per part: assembled voice WAV,
English SRT and a time-coded line/asset map for picture planning.

## 5. Prepare whole-episode visuals, VFX and sound

Follow `production/VISUAL_AND_SOUND_PREPARATION.md` for BOTH INTRO and main body.
Map each beat to the images/video and all audio and VFX layers. Acquisition
placeholders belong to preparation only; resolve them or get a concrete
alternative approved before the production build.
Use economical coherent scene kits without reducing narrative coverage.
Prepare music/ambience/SFX and sound-led sequences against dry voice.
Use `production/CAPCUT_EFFECTS_GUIDE.md` and label unverified effect names.
Record acquisition, reuse, source/license evidence and unresolved rights.
Where search finds no suitable image, use `.agents/skills/scp-image-prompter/SKILL.md`:
draft prompts → user approves the batch → generate via local 9router → inspect.
SFX/ambience: `.agents/skills/scp-sound-finder/SKILL.md` (TiếngĐộng → Mixkit →
Commons; user auditions and selects before download). Music: manual acquisition;
write a brief, then use the actual approved file (or an approved decision to
omit music) before building. No automatic music download.

## 6. Assemble in CapCut

Automatic build: `.agents/skills/scp-capcut-builder/SKILL.md`. One builder per
part, all parts appended into ONE full-video CapCut draft (`tools/capcut/scpXXXX_v01.py`),
subtitles as a separate SRT for YouTube (never burned in), `CREDITS.md` kept current.

Enter this stage only with the approved per-part CapCut handoff. Check actual
draft placements against that handoff before saving a production draft.
Don't use a rough assembly with missing tracks or stand-ins as the production
handoff. See `templates/CAPCUT_EDIT_TEMPLATE.md`.

**When the user approves the draft containing a part, run that part's
learning pass automatically** (script + voice + edit;
`.agents/skills/scp-capcut-builder/SKILL.md` §8). No separate request needed.

Follow actual voice and designed sound timing, not an old sample timeline.
Keep speech, atmosphere, SFX and music separable. Check audio-only comprehension.
Do not claim app testing, playback, generated assets or rendering without doing it.

## 7. Full QA and release preparation

Check complete source coverage, chronology/reveals, dialogue fidelity,
pronunciation, readable review text, audiovisual continuity and credits.
Credits and licence checks: `production/SCP-XXXX/CREDITS.md` (description block + table).
Verify real asset/voice permissions and rendered output before release claims.
No implicit purchase, upload or publication authorization.
Track unresolved checks and actual production effort; older throughput estimates
are not a reason to cut the story.
