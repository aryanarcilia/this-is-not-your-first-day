---
name: scp-image-prompter
description: Turn an approved SCP episode script/scene map into AI image prompts for scenes where no suitable found image exists - search-first gate, a per-episode Visual Bible (style chosen per episode), verbatim hero anchors for consistency, spoiler/identity guards, a reviewable IMAGE_PROMPTS.csv manifest, batch generation through the local 9router gateway only after user approval, and post-generation inspection. Use when the user asks to "tạo ảnh", "gen ảnh", "tạo prompt ảnh", fill visual gaps, make images for a scene/INTRO, or when stage-5 visual preparation finds scenes with no usable asset. Not for thumbnails' text layout, diagrams, document/text cards or video generation.
---

# SCP Image Prompter

Generated images fill **gaps** in an episode's visual plan. They are
illustrations of a fictional archive, never evidence, and never a shortcut
past searching for real, rights-checked media.

Pipeline: **search → gap list → Visual Bible → prompts (draft) → user
approves the batch → generate → inspect → record**. Do not call the API
before the user has approved the batch (user decision, 2026-11-28).

## Read before writing prompts

1. `AGENTS.md`, `production/EDITORIAL_CONTRACT.md` - scope and spoiler rules.
2. `production/VISUAL_AND_SOUND_PREPARATION.md` - asset statuses, rights,
   repetition, stage-5 deliverables. This skill plugs into that stage.
3. The episode's `production/SCP-XXXX/EPISODE_BRIEF.md` (locked palette,
   forbidden imagery, identity/spoiler decisions), the script/outline in
   `scripts-en/SCP-XXXX/`, and `SCENE_ASSET_MAP.md` if it exists.
4. `references/prompt-anatomy.md` - prompt structure, wording rules,
   consistency technique, model behaviour observed on this gateway.
5. `tools/image-generation/README.md` - tool usage and limits.

## 1. Search-first gate: decide per scene whether to generate

For each scene/beat that needs a picture, record what was searched before
proposing generation (`search_note` column). Order of preference:

1. Wiki imagery for this article, checked per file (box credit ≠ file credit).
2. Rights-documented stock (Pexels/Pixabay/Mixkit Free, per-file license).
3. Generate - only when one of these holds:
   - no candidate shows the specific narrative need (object state, view,
     scale, setting) and a generic substitute would mislead or confuse;
   - the episode needs one **consistent hero** (the machine, a room, an
     object) across several views/states that stock cannot keep coherent;
   - candidates fail rights checks or are NC/Restricted;
   - an abstract/atmospheric plate is needed that stock only offers with
     unwanted logos, people or modern details.

Do **not** generate:

- text, documents, redaction bars, title cards, UI or maps → build in CapCut
  or as an original diagram (models garble lettering);
- real people, real organisations, real places presented as real;
- recreations of existing SCP wiki artwork or a named artist's style
  (e.g. do not imitate an article's own illustration; use the real file once
  cleared, or design something visibly different);
- anything the episode brief forbids (spoilers, identity hints, other SCPs
  the brief chose not to show) - re-check the brief's "không/không dùng" lines;
- a picture whose job a found image already does adequately.

If generation would only add decoration, say so and leave the gap to a hold,
black frame or sound-led beat as the visual plan prefers.

## 2. Visual Bible (once per episode, user approves)

The user chose **style per episode**. Before the first prompt of an episode,
write `production/SCP-XXXX/VISUAL_BIBLE.md` and get approval:

- **Two style options** with a short Vietnamese rationale tied to the source
  (e.g. photoreal cinematic plates that cut seamlessly with stock vs.
  painterly concept art that reads clearly as illustration). Note how each
  mixes with the found assets already chosen.
- Locked palette (copy hex values from the brief; do not invent a theme red).
- Light, camera language (lenses, height, typical shot sizes), texture
  (grain, haze, wear), era/technology level, scale cues.
- **Hero anchors**: for each recurring subject, one fixed English
  description (40-70 words) that is pasted **verbatim** into every prompt
  showing it. Changing an anchor means a new anchor version, recorded.
- **Style tail**: one fixed closing sentence (medium + palette + texture +
  constraints) appended verbatim to every prompt of the episode.
- **Forbidden list** copied from the brief (spoiler states, identity hints,
  creatures, numbers, symbols) plus "no text, no logos".

Never carry another episode's look over by default.

## 3. Write prompts

Follow `references/prompt-anatomy.md`. Summary:

`[medium/style] + [hero anchor verbatim] + [state/action in this beat] +
[setting] + [composition: shot size, angle, lens, placement, space for
captions] + [lighting + palette hex] + [atmosphere/texture] + [constraints] +
[style tail]`

- English, concrete nouns and physical light; ~70-140 words.
- One image = one narrative job. Write the job first (Vietnamese, for the
  user), then the prompt.
- Match the narrative state at that point in the episode: never show a
  later-revealed state early (chronology vs. reveal order per AGENTS.md).
- Plan variants from the same hero (wide/detail/POV/changed state) rather
  than new subjects, consistent with the repetition rules.
- Prefer framings that tolerate cropping: the gateway returned ~1376×768 for
  16:9 in testing, below 1080p. Avoid planning deep zooms/crops on these.

## 4. Manifest and approval

Write rows to `production/SCP-XXXX/IMAGE_PROMPTS.csv` (template:
`templates/IMAGE_PROMPTS_TEMPLATE.csv`), all `status=draft`:

| column | content |
|---|---|
| `prompt_id` | `IMG-<scene>-<nn>` e.g. `IMG-INTRO-01`; a retry is a new ID with `-v2` |
| `scene_id`, `voice_segment` | link to SCENE_ASSET_MAP / script |
| `purpose` | Vietnamese: what the viewer must understand from this image |
| `search_note` | what was searched and why it failed |
| `aspect_ratio` | `16:9` unless the scene needs another |
| `output` | `production/SCP-XXXX/assets/visuals/generated/<prompt_id>.png` |
| `prompt` | the full, self-contained English prompt |
| `status` | `draft` → `approved` → `generated`/`failed` → `kept`/`rejected`/`replaced` |
| `result_path`, `generated_at` | filled by the batch tool |
| `notes` | review remarks, rejection reasons, anchor version |

Then show the user **in Vietnamese**: a compact table (ID, cảnh, vì sao phải
tạo, mô tả ngắn hình sẽ ra) and the path of the CSV holding full prompts.
State how many API calls the batch will make. Wait. The user may approve all,
some, or request edits. Only then set the approved rows to `approved`.

## 5. Generate

```sh
python3 tools/image-generation/generate_batch.py production/SCP-XXXX/IMAGE_PROMPTS.csv --dry-run
python3 tools/image-generation/generate_batch.py production/SCP-XXXX/IMAGE_PROMPTS.csv
```

`--only IMG-...` limits the run. The tool never overwrites, writes a
provenance `.md` sidecar per image, and updates the manifest after each row.
Gateway: local 9router (`localhost:20128`), default model
`ag/gemini-3.1-flash-image`, key from the ignored project `.env`. Do not
switch to another paid/external service without asking. A local URL does
not mean local inference; the router may forward prompts upstream.

## 6. Inspect every image, then record

View each file (Read tool) before reporting it. Check:

- matches the job and narrative state; no spoiler/forbidden element leaked;
- hero matches its anchor and earlier kept images (shape, colour, scale);
- artifacts: pseudo-text or signage, warped geometry, duplicated parts,
  stray people/faces, logos, watermark-like marks;
- palette/light within the Bible; works at the planned crop/size.

Mark `kept` or `rejected` with a reason. For a retry, revise the prompt
(name the fix in `notes`) as a new `-v2` row → draft → approval again,
unless the user pre-approved retries for that batch. Never overwrite a file.

Folder layout, IDs and manifest columns: `production/ASSET_LAYOUT.md`.
Generated files stay in `assets/visuals/generated/`; crops, upscales and
motion versions go to `assets/visuals/derived/` with `parent_id` set.

For kept images, add rows to `production/SCP-XXXX/ASSET_MANIFEST.csv`
(source: AI-generated, model, sidecar path, license: "provider terms not
verified" unless checked) and link them in `SCENE_ASSET_MAP.md`. Report
honestly: prompts written ≠ images generated ≠ images inspected/kept. At
upload time remind the user to decide on YouTube's synthetic-content
disclosure for photoreal images; do not decide it for them.
