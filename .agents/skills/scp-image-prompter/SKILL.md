---
name: scp-image-prompter
description: Turn an approved SCP episode script/scene map into AI image prompts for scenes where no suitable found image exists - search-first gate, a per-episode Visual Bible (style chosen per episode), verbatim hero anchors for consistency, spoiler/identity guards, reviewable requests in data/images.json, batch generation through the local 9router gateway only after user approval, and post-generation inspection. Use when the user asks to "tạo ảnh", "gen ảnh", "tạo prompt ảnh", fill visual gaps, make images for a scene/INTRO, or when stage-5 visual preparation finds scenes with no usable asset. Not for thumbnails' text layout, diagrams, document/text cards or video generation.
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

## 4. Record drafts and get approval

Data contract: `.agents/skills/scp-studio-data/SKILL.md`. Requests live in
`production/SCP-XXXX/data/images.json`. Write them only through the tool.
Put each prompt in a text file first if it is long.

```sh
python3 tools/image-generation/image_tool.py request --episode SCP-XXXX --id IMG-M05-01 \
  --scene-id M05 --line-ids P01-M05-001 P01-M05-002 \
  --purpose-vi "Cho thấy quy mô cỗ máy trước kích hoạt" \
  --search-note "Wiki: không có ảnh toàn cảnh; Pexels/Pixabay: nhà máy hiện đại có logo" \
  --prompt-file <scratch>/IMG-M05-01.txt
```

Rules:
- IDs look like `IMG-<scene>-<nn>`, for example `IMG-INTRO-01`.
- `scene_id` and `line_ids` must exist in `data/script/` (`INTRO` is allowed
  before the INTRO has a script part).
- A new request starts as `draft`. **Any later prompt change sets it back to `draft`.**

Then show the user, **in Vietnamese**:
- a compact table: ID, cảnh, vì sao phải tạo, mô tả ngắn hình sẽ ra;
- where the full prompts are (`image_tool.py list`, or `images.json`);
- how many API calls the batch will make.

Wait. The user may approve all requests, some of them, or ask for edits. Record
only what they approved:

```sh
python3 tools/image-generation/image_tool.py approve --episode SCP-XXXX IMG-M05-01 IMG-M05-02
```

## 5. Generate

```sh
python3 tools/image-generation/image_tool.py generate --episode SCP-XXXX --dry-run
python3 tools/image-generation/image_tool.py generate --episode SCP-XXXX [--only IMG-...]
```

The tool makes one attempt per approved request. It writes
`assets/visuals/generated/<ID>-aNN.<ext>` with a `.md` provenance sidecar,
never overwrites, and records each attempt (model, size, sha256) in `images.json`.

Gateway details:
- local 9router at `localhost:20128`;
- default model `ag/gemini-3.1-flash-image`;
- key from the ignored project `.env`.

Do not switch to another paid or external service without asking. A local URL
does not mean local inference: the router may forward prompts upstream.

## 6. Inspect every image, then record the verdict

View each file (Read tool) before reporting it. Check:

- it matches the job and the narrative state, and no spoiler or forbidden element leaked;
- the hero matches its anchor and the earlier kept images (shape, colour, scale);
- artifacts: pseudo-text or signage, warped geometry, duplicated parts,
  stray people or faces, logos, watermark-like marks;
- palette and light stay within the Bible, and the image works at the planned crop/size.

Propose a verdict and let the user confirm it. Then record it:

```sh
image_tool.py review --episode SCP-XXXX --id IMG-M05-01 --keep --note "..."            # registers asset IMG-M05-01 in data/assets.json
image_tool.py review --episode SCP-XXXX --id IMG-M05-01 --reject --revise --note "chữ giả trên biển"   # back to draft
image_tool.py review --episode SCP-XXXX --id IMG-M05-01 --drop --note "dùng ảnh wiki thay"
```

After `--revise`, rewrite the prompt with `request`, which puts it back to draft,
and get approval again. The only exception is a batch where the user approved
retries in advance. Earlier attempts stay in the history and their files are
never overwritten.

Crops, upscales and motion versions are derived assets. Put them in
`assets/visuals/derived/` and register them with
`studio.py asset --id IMG-M05-01-CROP --origin derived --parent IMG-M05-01 --path ...`.
Link the scene use in `SCENE_ASSET_MAP.md`.

Report honestly. These are different states: prompts drafted, approved,
images generated, inspected, kept. At upload time, remind the user to decide on
YouTube's synthetic-content disclosure for photoreal images. Do not decide it
for them.
