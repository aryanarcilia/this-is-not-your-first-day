# Visual, VFX and sound preparation

Confirmed workflow addition: 2026-11-28. Applies to the INTRO and main episode.
This is a preparation/handoff stage, not a claim that media has been acquired,
audio mixed or a CapCut project rendered.

## Position in the episode workflow

1. Research and source verification.
2. Review detailed narrative coverage, outline and INTRO direction.
3. Write/review the complete English script and clean per-role voice inputs.
4. Produce/check dry narration and dialogue in Aryice Voice.
5. Prepare visual assets, footage, VFX, ambience and SFX for the whole episode.
6. Assemble INTRO and main body in CapCut; revise timing against actual audio.
7. Full audiovisual QA, credits and release checks.

Stage 5 follows voice production, as requested. Plan sound-only beats during
stage 3 so stage 4 does not record narration that will be removed. Acquisition,
sequence design and detailed timing happen in stage 5. Audio timing stays
provisional until the sound-only beats and transitions are assembled.

## Resource strategy: a small coherent scene kit, not endless footage

Default: illustrated detailed narrative retelling. Follow
`production/EDITORIAL_CONTRACT.md`; economical assets must not mean reduced
story coverage. Choose the cheapest medium
that clearly communicates the scene, not a moving clip for every sentence.

- Build episode-specific hero environments/objects for important reveals.
  Derive meaningful wide/detail/POV shots from a consistent design when
  source resolution allows; check crops at delivery resolution.
- Use restrained layered stills, occlusion, light/shadow changes and parallax
  when they add spatial information. Avoid applying one zoom to every image.
- Use original simple diagrams for conceptual explanation and maps of change.
  Their job is understanding, not hiding a shortage of footage.
- Reserve actual moving footage or expensive generation for moments where
  motion matters. Abstract light, industrial details or environments can
  support a scene but must not be passed off as documentary proof.
- Reuse technical primitives across episodes: masks, editable layouts,
  neutral textures and basic sound components. Rebuild the episode's motifs,
  hero imagery, palette, rhythm and sound signatures.

For SCP-6820, a possible kit is one coherent machine environment with several
useful views, a control space, selected document fragments and a clear
conceptual-boundary diagram. This is a proposal, not available media or an
approved shot count. Do not assume any armed encounter occurs in its source.

### Avoiding repetition

Do not promise absolute uniqueness. Track actual recurrence and judge it.
Register every acquired or generated file in the episode's `data/assets.json`
(through the tools or `studio.py asset`). Record its ID, path, source, creator,
license and evidence, credit text, status, and its uses by scene and line ID.
A cross-episode library with the same schema is planned but not built yet
(`production/ASSET_LAYOUT.md`).

For each episode, map scenes to assets before bulk downloading/generating.
Record shot purpose, view/variation, narrative state and previous use.
Revisiting the same machine can be intentional if it now reveals a changed
state; recoloring or mirroring the same clip is not a new narrative idea.
Review a contact sheet and sequence preview for adjacent repetition and
distinctive shots reused across episodes.

Do not set a universal number of images or seconds between cuts. Estimate
unique source needs from the real scene map; prioritize comprehension and
intentional holds over arbitrary visual churn. Offer an economical plan and
an enhanced plan with explicit added work, not guaranteed production hours.

## Asset research and acquisition

Search from a scene brief: subject, action, composition, palette, duration,
motion, intended use and acceptable substitute. Prefer suitable wiki imagery
with per-file checks; then rights-documented external media, self-created
diagrams/recordings, and targeted image generation if needed.

Candidate repositories include Wikimedia Commons for visual material. For
SFX/ambience use `tools/audio-library/sfx_tool.py` via the `scp-sound-finder`
skill (TiếngĐộng.com, Mixkit, Commons). Freesound's API is non-commercial-only
for free use, so it is not used by the tool. Check each file, not merely the repository:

- https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia
- https://freesound.org/help/faq/

For commercial plans, avoid NC-only assets unless separate permission covers
the intended use. Check edit restrictions, attribution and compatibility
with the project's distribution, including adaptation obligations.
Do not assume wiki article credit clears all embedded media.

Distinguish `candidate`, `downloaded`, `inspected`, `cleared`, `missing` and
`rejected`. Save actual files and license evidence when acquired. A link,
prompt or acquisition brief is not an acquired asset. If blocked, provide
the user a concrete brief, destination filename and a practical substitute.
No purchases, new subscriptions or uploads are implied.

## Three effect layers (user-approved 2026-11-30)

Evidence: `knowledge/VISUAL_SOUND_CORPUS.md` (8 old CapCut drafts, 9 exports).
Every picture moves, but not every picture gets an effect.

| Layer | Applies to | Rule |
|---|---|---|
| L1 Motion | Every still | Preset animation stretched over the whole clip (old drafts: Zoom Out, Zoom 1, Zoom 2, Fade In / Zoom In, Spooky Zoom, Pan Left/Right). Alternate direction; no keyframes needed |
| L2 Episode look | Whole episode | One look: a grade or overlay effect, plus optionally a fixed frame device. Test 2–3 candidates on a real 30 s sample before choosing |
| L3 Accents | Story events only | From the VFX cue sheet with a stated reason (redaction/intrusion → brief glitch; reality edit → Chromatic; impact → one Shake). Set a per-part budget; never on every image |

Frame device (a fixed scene that shows the content inside it, like the
SCP-6488 computer desk): use it only when it fits the SCP's concept (6488 is
about an AI, so a computer). It is decided per episode in the brief, and the
default is no.

Release format (one FULL video, or parts then a Full) is decided per episode
at the start. It changes whether each part needs its own ending, thumbnail and
music arc.

## Timing of visual and music work (user-approved 2026-11-30)

- Once per episode, before the first part's pictures: `VISUAL_BIBLE.md`
  (style, episode look, hero anchors, forbidden list), the motif map across
  all scenes, and a music brief (theme, 2–3 moods, candidate climaxes).
- Per part, after that part's voice and timeline exist: scene/asset map by
  line ID, search or generate, VFX cues, exact music entry/exit points and
  track choice. Part 1 is the pilot that calibrates effort and look.
- At CapCut assembly and whole-episode QA: place music, duck it under voice,
  even out levels across parts.
- Music default: a very quiet ambience bed with no melody; actual music only
  at a few marked climaxes. No continuous melodic bed under the whole body
  (the old channel's earlier habit; it reused the same tracks across episodes).

## Effects are a separate design task

Create a scene-linked VFX cue sheet: purpose, input assets, operation,
entry/exit, duration, editable layers, fallback and render-test status.
Examples: machine-light activation, localized distortion, diagram animation,
depth layers or an intentional image rupture. Do not add generic glitch
effects throughout the episode.

Give an exact verified CapCut name when available, or explicitly label a
search candidate with a manual fallback. Include the intended visual result,
clip/layer, timing and starting treatment, not just an abstract intention.
Read `production/CAPCUT_EFFECTS_GUIDE.md`. Do not invent effect names, controls
or Free/Pro availability; check the installed catalog before promising them.

Local image utilities: `tools/image-generation/generate_image.py` and
`tools/image-generation/still_to_motion.py`; read their README before use.
They generate images and make simple motion derivatives; neither searches
external image libraries. When search leaves a real gap, use the
`scp-image-prompter` skill: per-episode Visual Bible, draft prompts in
`data/images.json` via `tools/image-generation/image_tool.py`, user approval of
the batch, generation, per-image inspection, then keep/reject (kept images are
registered in `data/assets.json`). Never call the gateway before batch approval. Image search still needs web/approved source
research and per-file rights checks. Do not claim a search CLI was imported.

## Sound storytelling

Terms: Foley (performed physical detail), ambience (environment), sound
design (constructed sound), and audio-led scene / sound-only beat (action
communicated through sound rather than narrated explanation).

Use short sound-led passages where they clarify a source-supported action
or a clearly labeled dramatization. Sound must communicate an event and its
consequence, not merely provide an effects montage. Do not remove essential
plot information if the sounds alone remain ambiguous.

For every sound-led beat specify:

- Scene/beat ID, source span or DRAMATIZATION label, narrative purpose.
- Narration out/in: the last spoken line, deliberate VO gap, next spoken line.
- Listener position, environment, distance, direction and causal order.
- Separate layers: ambience, Foley, action/impacts, optional vocalizations,
  designed effects, music/intentional silence and reverb.
- Approximate relative cues first; lock global timecodes after assembly.
- A low-effort version and a fallback line if the event is unclear by ear.

### Illustrative sequence, not an SCP-6820 canon event

An approximately 12-second beat: someone approaches from behind, a short
struggle occurs, and movement stops. No tactical choreography is needed.

| Relative time | Audible story | Picture/edit intention |
|---|---|---|
| 0-3 s | Room tone, one distant walking rhythm; a second softer rhythm approaches | Hold a doorway or partial silhouette; no explicit combat animation required |
| 3-5 s | Steps stop, fabric movement and a sharp breath | Tight framing/occlusion; narrator stays silent |
| 5-8 s | Brief scuffle, uneven foot movement, restrained impacts | Cut to a displaced object or shifting shadow |
| 8-10 s | Weight hits the floor, a loose object rolls | Show aftermath, not a generic explosion |
| 10-12 s | One breath, room tone returns; VO resumes after the event | Establish who remains through a clear image or following line |

These sounds alone do not prove identities, death or intent. Preserve those
facts through source-grounded image/context or brief narration. Gunfire is
an optional source-driven event, not a default action punctuation.

Keep speech clean, avoid startling level spikes, and check spatial cues in
mono/on small speakers. Use reverb/distance consistently with the room.
Retain raw sources, edited components and a separate SFX/ambience mix so
sound can be revised without regenerating narration.

## Stage 5 handoff

Create these under `production/SCP-XXXX/` when producing an episode:

| Deliverable | Required contents |
|---|---|
| `SCENE_ASSET_MAP.md` | INTRO/body scene IDs, line IDs, visual purpose, asset IDs, expected duration, economical/enhanced treatment, coverage gaps. Timings come from `subtitles/partNN.map.md` (`timeline_tool.py`; `--estimate` before voice exists) |
| `data/assets.json` | Every media file: provenance, license and evidence, clearance status, uses by scene/line ID (written by tools / `studio.py asset`) |
| `data/images.json`, `data/sounds.json` | AI image requests and sound cues with candidates, each with its approval/selection state |
| `VISUAL_BIBLE.md` | Only if images are generated: the episode's style, palette and hero anchors (user-approved) |
| `VFX_CUE_SHEET.md` | Effects per scene, operations/layers, purpose, timing, fallback and test status |
| `SOUND_CUE_SHEET.md` | Ambience/Foley/SFX IDs, narration gaps, relative timing, perspective, music interaction and source status |
| `P0N_CAPCUT_EDIT.md` | Per-part approval and placement table for every beat: visual (image/video/intentional card), voice, SFX/ambience, music, VFX and why. Use `templates/CAPCUT_EDIT_TEMPLATE.md`. |
| `assets/visuals/`, `assets/sfx/`, `assets/ambience/`, `assets/music/`, `assets/license-evidence/`, `voice/` | Actual files only, each type split into `found/`, `generated/`, `derived/`; IDs and names per `production/ASSET_LAYOUT.md` |

Keep production instructions out of clean TTS text. In the master script,
use a marker such as `[AUDIO_SCENE ACT-01: provisional 12 s; no narration]`,
linked to the cue sheet. Generated audio, purchased media, subtitle timecodes,
project files and final renders are separate outputs, not automatically
delivered by this planning stage.

Gate to editing: each beat has the actual approved files, effects and timing
for its planned layers, or an explicit, approved alternative. A declared
placeholder alone does not pass. Intentional silence, a still instead of
footage, and text cards need a reason; don't add layers just to fill columns.
Sound-led beats retain intelligible cause/effect. Apply the gate to every
part being built, not just the INTRO. A preview or audio assembly must be
actually played before being called reviewed.
