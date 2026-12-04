# Episode file layout (data, media, documents)

Decided 2026-11-28. Revised the same day when all structured data moved to the
central JSON store; the data contract is in `.agents/skills/scp-studio-data/SKILL.md`.

There is one layout for every media type, so tools, data and CapCut links never
need to move. **CapCut links media by absolute path. Put files in their final
folder before importing, and do not reorganise them afterwards.**

## Per episode

```
production/SCP-XXXX/
├── EPISODE_BRIEF.md, INTRO_vN.md, VISUAL_BIBLE.md        # human documents (Markdown)
├── SCENE_ASSET_MAP.md, VFX_CUE_SHEET.md, SOUND_CUE_SHEET.md, CAPCUT_HANDOFF.md
├── data/                     # ALL structured data - JSON, schema-validated, written by tools only
│   ├── episode.json          # identity, doc pointers, script parts, stage status
│   ├── script/partNN.json    # line spine: scenes + lines with stable IDs (from scripts-en/…/partNN-review.md)
│   ├── voice_cast.json       # role -> voice, auditions, pronunciations
│   ├── voice/partNN.json     # takes + review per line ID
│   ├── images.json           # AI image requests, attempts, review
│   ├── sounds.json           # sound cues, candidates, selection (music cues = manual)
│   ├── assets.json           # registry of every media file: provenance, license, status, uses
│   ├── timeline/partNN.json  # line timings, gaps, subtitle cues (timeline_tool.py)
│   └── index.json            # derived summary (never edit)
├── voice/
│   ├── auditions/<ROLE>/     # casting samples
│   ├── raw/                  # takes as returned (AAC) + WAV copy - never edited
│   ├── assembled/partNN.wav  # chosen takes + planned gaps; same timebase as the SRT
│   └── edited/               # trimmed/cleaned takes used in CapCut
├── subtitles/                # partNN.en.srt + partNN.map.md (generated; rebuild, don't edit)
├── assets/
│   ├── visuals/
│   │   ├── found/            # downloaded wiki/stock images and clips, original files
│   │   ├── generated/        # AI images <ID>-aNN.<ext> + .md provenance sidecars
│   │   └── derived/          # crops, upscales, still_to_motion MP4s, layered cut-outs
│   ├── sfx/        {found, generated, derived}/
│   ├── ambience/   {found, generated, derived}/
│   ├── music/      {found, generated, derived}/
│   └── license-evidence/     # license captures/PDFs/metadata, named <ASSET_ID>.<ext>
├── capcut/                   # exported notes, renders/previews (not CapCut's own draft folder)
└── exports/                  # finished video exports (V01.production.mp4…): NOT in git, NOT on Drive
```

Rules:

- Every media type has **found / generated / derived** folders.
  - Originals are never overwritten.
  - An edit is a new file in `derived/`, registered with `parent_id`.
- Every media file the edit may use has an entry in `data/assets.json`.
  - Tools register their own downloads and generated images.
  - Files you bring in yourself (music, a stock clip) are registered with
    `tools/studio/studio.py asset`.
  - The `.md` / `.source.json` sidecars are portable copies; `assets.json` is authoritative.
- Create folders when they are needed; empty folders are not required.
- Never write media loose in `production/` or in `scripts-en/`.

## File names = asset IDs

The format is `<PREFIX>-<scene>-<nn>[-<suffix>].<ext>`: ASCII, no spaces. The
ID is the filename stem and the `id` in `data/assets.json`. Generated image
attempts add `-aNN` to the file name. The kept attempt is registered under the
request ID.

| Prefix | Type | Example |
|---|---|---|
| `IMG` | still image | `IMG-INTRO-01` (file `IMG-INTRO-01-a02.jpg`) |
| `CLIP` | video footage | `CLIP-M07-01.mp4` |
| `SFX` | sound effect / Foley | `SFX-ADD2-03.wav` |
| `AMB` | ambience bed | `AMB-INTRO-01.wav` |
| `MUS` | music | `MUS-BODY-01.mp3` |
| `VO` | voice take (in `data/voice/`, not in assets) | `VO-NARR-P01-M05-012-t02.wav` (role, line ID, take) |
| derived | suffix on the parent ID | `IMG-INTRO-01-CROP`, `IMG-INTRO-01-MOTION` |

A repeated cue, such as the fixed redaction-noise sting, keeps **one** ID and
one file, reused everywhere. Its uses are listed in `assets.json` `uses[]`;
the file is not copied.

## Shared across episodes (not built yet)

Reusable primitives (neutral textures, room tones, UI-free noise beds) will
live in `production/_shared/assets/<type>/{found,generated,derived}/`, with a
registry that uses the same asset schema. Ask before building it. Episode hero
imagery, motifs and signature sounds stay in the episode folder.

## Git and disk

- Media binaries are git-ignored (see `.gitignore`).
- Git tracks `data/*.json`, the sidecars and the license evidence text.
  **Git is therefore not a backup of the media.** Back up
  `production/SCP-*/assets/` and `voice/` separately.
- 2026-11-29: the media backup is **Google Drive, through SCP Studio's Sync page**
  (`studio/`). Every non-git media file in `production/SCP-XXXX/` is uploaded,
  registered or not. `production/SCP-XXXX/media.lock.json` (git-tracked, outside
  `data/`, written only by the studio) maps each path to its Drive file and md5.
  To set up another machine: `git pull`, open Sync, then **Pull**. Every file is
  md5-checked. "Lost" means the data references a file that is neither on this
  disk nor on Drive. Commit the lock files and `studio/media-sync.json` after
  each upload.
- 2026-11-28: the internal disk had about 12 GB free and `/Volumes/PLExt` about
  5.8 GB (both 98% full). Check space before bulk footage/WAV downloads. If
  media is moved to another drive, do it **before** importing into CapCut.
