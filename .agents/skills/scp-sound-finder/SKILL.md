---
name: scp-sound-finder
description: Find and download sound effects and ambience for an SCP episode's INTRO or main body - turn sound cues (SOUND_CUE_SHEET, INTRO beat map, sound-led beats) into Vietnamese + English search queries, search TiếngĐộng.com, then Mixkit and Wikimedia Commons as backups, shortlist candidates in data/sounds.json for the user to audition, download only the selected files with provenance and register them in data/assets.json. Music is handled manually: write a music brief and placeholders, never download music. Use when the user asks to "tìm SFX", "tìm tiếng động", "tải âm thanh", "sound cho intro/cảnh", fill a SOUND_CUE_SHEET, or when stage-5 preparation needs sounds. Not for voice/TTS, sound mixing, or generating audio.
---

# SCP Sound Finder

Sounds tell part of the story here, such as the heartbeat-machine pulse or the fixed
redaction-noise sting. They are not decoration. Choose each one for what the
listener must understand, then check where it came from and its rights.

Pipeline: **cue brief → queries → search (tiengdong → mixkit → commons) →
shortlist → user auditions and selects → fetch → user listens → record**.
Do not download before the user selects. The only exception is if the user explicitly
asks to "tải luôn" for a batch.

## Read first

1. `production/VISUAL_AND_SOUND_PREPARATION.md`: the "Sound storytelling" section
   (layers, sound-led beat spec) and the stage-5 deliverables.
2. The episode's `EPISODE_BRIEF.md`: locked sound decisions and forbidden sounds.
   Example from SCP-6820: no human voice or roar in the INTRO; one fixed
   short noise per redaction group, the same file every time.
3. `INTRO_vN.md` (INTRO beat map) and/or `SOUND_CUE_SHEET.md`, and the script part.
4. `tools/audio-library/README.md`: sources, rights status and commands.
5. `production/ASSET_LAYOUT.md`: folders, IDs and manifest columns.

## 1. Cue brief (one per sound need)

For each cue, write down (in Vietnamese for the user):
- the cue ID;
- the script/beat position;
- what the listener must understand;
- the layer (ambience / Foley / impact / designed / sting);
- distance and space (near/far, small room/vast hall);
- the length needed and whether it must loop;
- what to avoid (voices, music, recognisable meme sounds, sounds the brief forbids).

Reuse cues: one file serves every occurrence of a recurring signature sound.
Do not search again for each scene.

## 2. Queries

Write the queries from the physical source of the sound, not from its mood.
- **TiếngĐộng (`--query-vi`)**: short Vietnamese nouns and actions
  ("cửa sắt", "tiếng máy", "kim loại va", "tiếng tim đập"). Add a
  disambiguating word when a common meaning dominates ("máy chạy" returns
  motorbikes, so use "máy công nghiệp" or "nhà xưởng").
- **Mixkit (`--query`)**: 1-2 word English tags ("machine hum", "metal
  door", "drone", "heartbeat", "static"). Longer phrases fall back to the last
  two words.
- **Commons**: concrete English nouns. Results are mixed and include
  recordings of speech and soundwalks. Keep `--max-duration` low for short effects.
- Try 2-3 variants for each cue before declaring a gap. Note what was tried.

## 3. Register the cue, search, shortlist

Data contract: `.agents/skills/scp-studio-data/SKILL.md`. Cues and candidates
live in `production/SCP-XXXX/data/sounds.json`. Write them only through the tool.

```sh
python3 tools/audio-library/sfx_tool.py cue --episode SCP-XXXX --id ADD2-01 --kind sfx \
  --scene-id M05 --line-ids P01-M05-012 --brief-vi "Tiếng nhiễu ngắn cố định cho mọi vạch ẩn" \
  --query-vi "tiếng nhiễu" --query-en "static" --max-duration 3
python3 tools/audio-library/sfx_tool.py search --episode SCP-XXXX --cue ADD2-01 [--query ... --query-vi ...] [--limit 6]
python3 tools/audio-library/sfx_tool.py list --episode SCP-XXXX
```

Search appends candidates (`C01`, `C02`…) to the cue and drops NC/ND licenses
and results longer than `max_duration_s`. You cannot hear the files. Judge
only from the title, duration, tags and license, and say so. Reject clearly
wrong candidates with a reason (wrong object, voice or music inside, too short
to loop):
`sfx_tool.py reject --episode SCP-XXXX --cue ADD2-01 --candidates C03 C05 --note "..."`.

Present the shortlist to the user in Vietnamese, 2-4 candidates per cue. For
each, give the cue, why the candidate might fit, its duration, source and
license class, and the `preview_url` to listen to.

For an in-context audio or video comparison created locally, use
`scp-media-review`: one playable HTML page with separate A/B players and the
moment to compare. Keep the page and append a new round after feedback.
A preview comparison does not select a candidate or authorize downloading
the full asset.

When the fit is similar, rank in this order:
1. `ok` licenses (Mixkit, Commons CC0/PD/CC BY);
2. TiếngĐộng `unverified`;
3. `sharealike`.

TiếngĐộng is still searched first, because it is the easiest to search in Vietnamese.

## 4. Record the user's pick and fetch

Only the user picks. Record the pick with an asset ID. The prefix must match
the cue kind: `SFX-` for sfx, `AMB-` for ambience.

```sh
python3 tools/audio-library/sfx_tool.py select --episode SCP-XXXX --cue ADD2-01 --candidate C02 --asset-id SFX-ADD2-01
python3 tools/audio-library/sfx_tool.py fetch --episode SCP-XXXX --dry-run
python3 tools/audio-library/sfx_tool.py fetch --episode SCP-XXXX
```

Fetch downloads the file to `assets/<sfx|ambience>/found/<ASSET_ID>.<ext>`.
It also writes a `.source.json` sidecar, saves Commons license evidence, and
registers the asset in `data/assets.json` with status `downloaded`. The cue
becomes `fulfilled`.

The user must still listen. `downloaded` does not mean usable or cleared.
Record the user's verdict after listening:
`studio.py asset --episode SCP-XXXX --id SFX-ADD2-01 --status inspected|cleared|rejected --note "..."`.
If no candidate works, run `sfx_tool.py reject ... --gap`.

Rights reminders. Report these; never resolve them silently:
- TiếngĐộng: no explicit license. Credit the site, and check YouTube's
  copyright check at upload.
- Mixkit: the user must confirm the Sound Effects Free License text in a
  browser once. Record the date in `progress/CURRENT_STATE.md`.
- Commons: use the credit text in `assets.json`. BY-SA needs a user decision
  before use.
- Credits: when a file is downloaded for use (and when music is registered), add
  it to `production/SCP-XXXX/CREDITS.md` in the same turn: the description block
  and the licence-check table (`.agents/skills/scp-capcut-builder/SKILL.md` §7).

## 5. Gaps and music

If no source has a usable sound, offer one of these instead of forcing a bad match:
- a simpler layer (room tone plus one impact);
- CapCut's built-in library as a manual search (name the search terms);
- an edit (pitch or stretch in CapCut), registered as a `derived` asset with a `parent_id`.

Do not generate audio unless the user asks.

**Music is manual (user decision 2026-11-28).** For each music need, register a
cue with `--kind music`. Its status is `manual`, and the tool refuses to search
or download for it. Put the brief in `--brief-vi`:
- function, and tempo/energy curve;
- instruments to favour or avoid, and length;
- where it must drop to silence, and how it interacts with the voice;
- suggested search terms and sites.

Tell the user where to drop the file (`assets/music/found/<MUS-ID>.<ext>`) and
what license evidence to save. When the file arrives, register it:
`studio.py asset --episode SCP-XXXX --id MUS-BODY-01 --path <file> --license "..." --evidence <file> --use-scene M05`,
then link it to the cue:
`sfx_tool.py cue --episode SCP-XXXX --id <CUE> --add-asset MUS-BODY-01`. The cue
then becomes `fulfilled`.

## Honesty

A query, a candidate row and a downloaded file are three different states.
Never say a sound "works" or "fits" unless the user has listened to it. Never
claim a sound was mixed, timed or placed in CapCut.
