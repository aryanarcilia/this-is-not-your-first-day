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
before the user has approved a new batch (user decision, 2026-11-28).
Defect-fix revisions of a rejected image are the exception (§6).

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
- a copy of one specific artwork, or a named artist's style. Use the real
  file once cleared instead. Characters and SCPs that already have a look
  follow §1b: keep their identifying traits, never trace one picture;
- anything the episode brief forbids (spoilers, identity hints, other SCPs
  the brief chose not to show) - re-check the brief's "không/không dùng" lines;
- a picture whose job a found image already does adequately.

If generation would only add decoration, say so and leave the gap to a hold,
black frame or sound-led beat as the visual plan prefers.

## 1b. Named characters and SCPs: reference first (user rule, 2026-11-30)

Applies to every named character, and to every SCP or object that appears in
a dossier: this episode's subject, other SCPs it mentions, recurring staff.
Pictures must stay close to the look already used for them.

1. **Search before drafting any prompt.** Record each place checked and what
   it gave in `knowledge/CHARACTER_VISUALS.md` (one entry per character or
   SCP, shared by all episodes):
   - the dossier's own images;
   - the character's or SCP's canon pages: personnel file, SCP article, hub,
     author page;
   - the channel's earlier episodes: old `Image/` folders and CapCut drafts,
     to keep the channel consistent;
   - licensed community art, as reference only unless cleared.
2. **A suitable, licensed image exists → use it.** Credit it per file; a
   recolour or crop is a recorded change. Exception: the channel's own earlier
   AI depictions are **appearance references only**. Re-generate the
   character in the current episode's style; do not reuse the old file (user,
   2026-11-30).
3. **Otherwise generate from the reference:**
   - write the anchor from the canon text traits plus the established look
     (hair, age, build, clothing, signature objects);
   - cite each trait's source in the entry;
   - if one specific CC BY-SA picture is the main reference, treat the result
     as an adaptation and credit that artist;
   - never invent a look that contradicts an established one.
4. **Check facts the text fixes:** gender and pronouns, rank, era, injuries,
   prostheses. Never default unnamed or unknown people to one gender;
   "they" in the source means no gender cues.
5. **Episode decisions still apply on top** (for example, no visible faces in
   SCP-6820). Then match everything except the face: hair, clothing, objects.
6. **When the established look conflicts with the episode style** (sticker
   art vs. photoreal), keep the identifying traits, not the drawing style.
7. **No reference found:** say so in the entry. The first kept image becomes
   the anchor for later episodes.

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
- Prefer framings that tolerate cropping: Gemini returned ~1376×768 for 16:9;
  cx/gpt-image returns 1672×941 for 16:9, still below 1080p. Avoid deep
  zooms/crops.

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
- default model `cx/gpt-image-2.6-sunburst` (since 2026-11-30; 16:9 returns 1672×941; Gemini disabled upstream);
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

After `--revise`, rewrite the prompt with `request`, which puts it back to draft.

After `--keep` (and for every found/wiki/stock image put into use), add the image to
`production/SCP-XXXX/CREDITS.md`: wiki files by per-file author, stock by
photographer, and the "Some illustrations are AI-generated" line for generated
images (`.agents/skills/scp-capcut-builder/SKILL.md` §7).

**Defect-fix revisions need no prompt approval** (user decision, 2026-11-30:
the user cannot judge a prompt, only the picture). When the user rejects an
image and the new prompt only fixes its defects, run `approve` yourself and
regenerate, then show the image for review. Defects include artifacts, blur,
pseudo-text, a forbidden element, wrong light or palette, and composition
drift. The note on `approve` must cite this standing rule.

The rule applies only while all of these stay the same:
- the image's job (`purpose_vi`), scene and line IDs;
- the subject and hero anchor;
- the narrative state.

Ask first, and show only a short Vietnamese description of what will change,
not the prompt, when:
- the content changes (new subject, different scene/state, a new anchor);
- the request is new;
- two consecutive auto-retries of the same request were rejected (cost guard).

Earlier attempts stay in the history and their files are never overwritten.

Crops, upscales and motion versions are derived assets. Put them in
`assets/visuals/derived/` and register them with
`studio.py asset --id IMG-M05-01-CROP --origin derived --parent IMG-M05-01 --path ...`.
Link the scene use in `SCENE_ASSET_MAP.md`.

Report honestly. These are different states: prompts drafted, approved,
images generated, inspected, kept. At upload time, remind the user to decide on
YouTube's synthetic-content disclosure for photoreal images. Do not decide it
for them.
