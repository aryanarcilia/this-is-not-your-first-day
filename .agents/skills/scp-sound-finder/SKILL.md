---
name: scp-sound-finder
description: Find and download sound effects and ambience for an SCP episode's INTRO or main body - turn sound cues (SOUND_CUE_SHEET, INTRO beat map, sound-led beats) into Vietnamese + English search queries, search TiếngĐộng.com, then Mixkit and Wikimedia Commons as backups, shortlist candidates in SFX_CANDIDATES.csv for the user to audition, download only the selected files with provenance and manifest rows. Music is handled manually: write a music brief and placeholders, never download music. Use when the user asks to "tìm SFX", "tìm tiếng động", "tải âm thanh", "sound cho intro/cảnh", fill a SOUND_CUE_SHEET, or when stage-5 preparation needs sounds. Not for voice/TTS, sound mixing, or generating audio.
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

## 3. Search and shortlist

```sh
python3 tools/audio-library/sfx_tool.py search --query "<en>" --query-vi "<vi>" \
  --episode SCP-XXXX --cue <CUE> --limit 6 --max-duration <s>
```

This appends rows (status `candidate`) to `production/SCP-XXXX/SFX_CANDIDATES.csv`.
NC/ND licenses are dropped automatically. You cannot hear the files. Judge only
from the title, duration, tags and license, and say so. Prune clearly wrong rows to
`rejected` with a reason (wrong object, voice or music inside, too short to loop).

Present the shortlist to the user in Vietnamese, 2-4 candidates per cue, with:
the cue, why each candidate might fit, duration, source, license class, and the
`preview_url` to listen to. Ranking preference when the fit is similar:
`ok` licenses (Mixkit, Commons CC0/PD/CC BY) before tiengdong `unverified`,
and both before `sharealike`. TiếngĐộng stays first for searching, because it is
easiest to search in Vietnamese.

## 4. Fetch the selection

The user picks. Set `status=selected` and assign `asset_id` (`SFX-<cue>-<nn>` or
`AMB-<scene>-<nn>`; the prefix decides the folder). Then run:

```sh
python3 tools/audio-library/sfx_tool.py fetch production/SCP-XXXX/SFX_CANDIDATES.csv --dry-run
python3 tools/audio-library/sfx_tool.py fetch production/SCP-XXXX/SFX_CANDIDATES.csv
```

Report the files saved. The user must still listen to them: `downloaded` does
not mean usable or cleared. After listening, the user decides the `ASSET_MANIFEST.csv`
status (`inspected` / `cleared` / `rejected`). Link each asset in `SOUND_CUE_SHEET.md`.

Rights reminders, as reported, never resolved silently:
- tiengdong: no explicit license. Credit the site and check YouTube's copyright
  check at upload.
- Mixkit: the user must confirm the Sound Effects Free License text in a browser
  once; record the date in `progress/CURRENT_STATE.md`.
- Commons: give the credit text from the sidecar. BY-SA needs a user decision
  before use.

## 5. Gaps and music

If no source has a usable sound, offer one of these instead of forcing a bad match:
- a simpler layer (room tone plus one impact),
- CapCut's built-in library as a manual search (name the search terms),
- an edit (pitch/stretch in CapCut, kept as a `derived/` file).

Do not generate audio unless the user asks.

**Music is manual (user decision 2026-11-28).** For each music need, write a
brief: cue/section, function, tempo/energy curve, instruments to favour or avoid,
length, where it must drop to silence, interaction with voice, and suggested search
terms and sites. Add `MUS-...` rows to `ASSET_MANIFEST.csv` with status `missing`.
Tell the user where to drop the file (`assets/music/found/<MUS-ID>.<ext>`) and
what license evidence to save. Never search-and-download music with the tool.

## Honesty

A query, a candidate row and a downloaded file are three different states.
Never say a sound "works" or "fits" unless the user has listened to it. Never
claim a sound was mixed, timed or placed in CapCut.
