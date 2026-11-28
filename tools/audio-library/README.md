# Sound-effect search and intake (`sfx_tool.py`)

Added 2026-11-28. Replaces the single-page `download_sfx.py` from
`/Volumes/PLExt/YOUTUBE/youtube-philosophy-ai/tools/audio-library/` (its
TiếngĐộng parsing and validation ideas were reused; the file was not copied).
Used by the `scp-sound-finder` skill. **SFX and ambience only - never music.**

## Sources (researched and live-tested 2026-11-28)

| Order | Source | Query language | File | Rights as found |
|---|---|---|---|---|
| 1 | TiếngĐộng.com | Vietnamese (English gives few, meme-heavy results) | MP3 | No explicit license. `/copyright` asks for credit ("Download hiệu ứng âm thanh miễn phí: https://TiengDong.com") and warns that background music and meme sounds can trigger platform copyright claims. Status is always `unverified`. |
| 2 | Mixkit SFX | English, **1-2 word tags** (`machine hum`, `metal door`); the tool retries the last two words if the full phrase finds nothing | WAV (full quality) | All SFX use the "Sound Effects Free License"; only stock video has a Restricted variant. The license text loads in a browser modal, so a tool cannot read it. **The user must confirm it once in a browser.** The User Terms forbid mass-download scripts, so the tool downloads selected files one at a time, with a pause between files. |
| 3 | Wikimedia Commons | English | original WAV/FLAC/MP3, or Commons' own MP3 transcode for Ogg/Opus (CapCut-safe; FFmpeg is not installed) | License and author are recorded per file (CC0 / Public domain / CC BY / CC BY-SA). Metadata is saved as license evidence. NC/ND files are dropped. BY-SA is flagged `sharealike` for a user decision. |

Rejected:
- **Pixabay**: returns 403 to scripts, and its API has no audio.
- **Freesound API**: its terms say the API is free "only for non-commercial purposes", and original files need OAuth2. Only reconsider it if the user obtains commercial API permission.
- **BBC Sound Effects**: the RemArc licence is non-commercial.

## Use

```sh
# 1. search (prints candidates; with --episode/--cue appends to SFX_CANDIDATES.csv)
python3 tools/audio-library/sfx_tool.py search \
  --query "metal door" --query-vi "cửa sắt" \
  --episode SCP-6820 --cue ADD2-03 [--sources tiengdong,mixkit,commons] [--limit 6] [--max-duration 300]

# 2. user auditions preview_url links; set status=selected and asset_id (SFX-.../AMB-...)
# 3. download selected rows
python3 tools/audio-library/sfx_tool.py fetch production/SCP-6820/SFX_CANDIDATES.csv --dry-run
python3 tools/audio-library/sfx_tool.py fetch production/SCP-6820/SFX_CANDIDATES.csv
```

Each download produces:
- `assets/<sfx|ambience>/found/<ASSET_ID>.<ext>`: `SFX-` IDs go to `sfx/`, `AMB-` IDs go to `ambience/`.
- `<ASSET_ID>.source.json`: page, audio URL, license, creator, credit text, conversion note, time and size. Git tracks this file.
- `assets/license-evidence/<ASSET_ID>.commons.json`: Commons downloads only.
- A row in the episode's `ASSET_MANIFEST.csv` with status `downloaded`. This status does **not** mean the file is cleared: someone still has to listen to it and check the rights.

Safety:
- Downloads come only from allowlisted hosts and paths.
- Files are checked by their bytes (WAV/MP3/FLAC/Ogg).
- Files over 60 MB are refused.
- Existing files are never overwritten.
- The CSV is updated after every file.

Layout and IDs: `production/ASSET_LAYOUT.md`.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_sfx_tool.py'`.

`download_sfx.py` was not imported; `sfx_tool.py fetch` covers it.
