# Episode media layout (images, footage, voice, SFX, ambience, music)

Decided: 2026-11-28. One layout for every media type so tools, manifests and
CapCut links never need to move. **CapCut links media by absolute path:
put files in their final folder before importing; do not reorganise after.**

## Per episode

```
production/SCP-XXXX/
├── EPISODE_BRIEF.md, INTRO_vN.md, VISUAL_BIBLE.md
├── ASSET_MANIFEST.csv        # every media file used: images, clips, SFX, ambience, music, voice
├── IMAGE_PROMPTS.csv         # AI image prompts (scp-image-prompter)
├── SCENE_ASSET_MAP.md, VFX_CUE_SHEET.md, SOUND_CUE_SHEET.md, CAPCUT_HANDOFF.md
├── voice/
│   ├── scripts/              # clean per-role English text fed to Aryice Voice
│   ├── raw/                  # dry takes exactly as exported - never edited
│   ├── edited/               # trimmed/cleaned takes used in CapCut
│   └── VOICE_TAKES.csv       # role, segment, take, chosen?, pronunciation/retake notes
├── assets/
│   ├── visuals/
│   │   ├── found/            # downloaded wiki/stock images and clips, original files
│   │   ├── generated/        # AI images + .md provenance sidecars
│   │   └── derived/          # crops, upscales, still_to_motion MP4s, layered cut-outs
│   ├── sfx/        {found, generated, derived}/
│   ├── ambience/   {found, generated, derived}/
│   ├── music/      {found, generated, derived}/
│   └── license-evidence/     # license page captures/PDFs, named <ASSET_ID>.<ext>
└── capcut/                   # exported CapCut project notes, renders/previews (not the app's own draft folder)
```

Rules:

- **found / generated / derived** in every media type. Originals are never
  overwritten; any edit is a new file in `derived/` recording its parent ID.
- AI audio (if ever used) follows the image pattern: `SFX_PROMPTS.csv` etc.
  at episode root, files in `<type>/generated/` with a provenance sidecar.
- Create folders on demand; empty folders are not required.
- Never write media loose in `production/` or in `scripts-en/`.

## File names = asset IDs

`<PREFIX>-<scene>-<nn>[-vN].<ext>`, ASCII, no spaces. The ID is the filename
stem and the `asset_id` in `ASSET_MANIFEST.csv`.

| Prefix | Type | Example |
|---|---|---|
| `IMG` | still image | `IMG-INTRO-01.jpg`, `IMG-S04-02-v2.jpg` |
| `CLIP` | video footage | `CLIP-S07-01.mp4` |
| `SFX` | sound effect / Foley | `SFX-ADD2-03.wav` |
| `AMB` | ambience bed | `AMB-INTRO-01.wav` |
| `MUS` | music | `MUS-BODY-01.mp3` |
| `VO` | voice take | `VO-NARR-P01-012-t02.wav` (role, part, segment, take) |
| `DRV` suffix | derivative | `IMG-INTRO-01-crop-detail.jpg`, `IMG-INTRO-01-motion.mp4` |

A repeated cue (e.g. the fixed redaction-noise sting) keeps **one** ID and
file reused everywhere; uses are listed in the manifest, not copied files.

## ASSET_MANIFEST.csv (all media types)

Template: `templates/ASSET_MANIFEST_TEMPLATE.csv`. Columns:
`asset_id, type, origin (found|generated|recorded|derived), path, parent_id,
source_url, creator, license, license_evidence, status (candidate|downloaded|
inspected|cleared|missing|rejected), scene_uses, credit_text, notes`.
Generated rows: `creator` = model, `license` = "AI-generated; provider terms
not verified" until checked, `license_evidence` = sidecar path.

## Shared across episodes

Reusable primitives (neutral textures, room tones, UI-free noise beds) live
in `production/_shared/assets/<type>/{found,generated,derived}/`, indexed in
`production/ASSET_LIBRARY.csv`. Episode hero imagery, motifs and signature
sounds stay in the episode folder.

## Git and disk

- Media binaries are git-ignored (see `.gitignore`); manifests, sidecars
  (`.md`), prompt CSVs and license evidence text are tracked. **Git is
  therefore not a backup of media**: back up `production/SCP-*/assets/` and
  `voice/` separately.
- 2026-11-28: internal disk ~12 GB free, `/Volumes/PLExt` ~5.8 GB free (both
  98% full). Check space before bulk footage/WAV downloads. If media is later
  moved to another drive, do it **before** importing into CapCut.
