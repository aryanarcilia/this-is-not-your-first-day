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

## Use (data contract: scp-studio-data)

Cues and candidates live in `production/SCP-XXXX/data/sounds.json`. Downloaded
files are registered in `data/assets.json`.

```sh
python3 tools/audio-library/sfx_tool.py cue    --episode SCP-6820 --id ADD2-01 --kind sfx --scene-id M05 \
        --line-ids P01-M05-012 --brief-vi "..." --query-vi "tiếng nhiễu" --query-en "static" --max-duration 3
python3 tools/audio-library/sfx_tool.py search --episode SCP-6820 --cue ADD2-01 [--sources ...] [--limit 6]
python3 tools/audio-library/sfx_tool.py search --query "metal door" --query-vi "cửa sắt"      # preview only, writes nothing
python3 tools/audio-library/sfx_tool.py list   --episode SCP-6820
python3 tools/audio-library/sfx_tool.py reject --episode SCP-6820 --cue ADD2-01 --candidates C03 --note "..." [--gap]
python3 tools/audio-library/sfx_tool.py select --episode SCP-6820 --cue ADD2-01 --candidate C02 --asset-id SFX-ADD2-01   # user's pick
python3 tools/audio-library/sfx_tool.py fetch  --episode SCP-6820 [--dry-run]
python3 tools/audio-library/sfx_tool.py cue    --episode SCP-6820 --id MUSIC-BODY --kind music --brief-vi "..."      # manual music cue
python3 tools/audio-library/sfx_tool.py cue    --episode SCP-6820 --id MUSIC-BODY --add-asset MUS-BODY-01            # after studio.py asset
```

Each download produces:
- `assets/<sfx|ambience>/found/<ASSET_ID>.<ext>`. The prefix must match the cue
  kind: `SFX-` for sfx, `AMB-` for ambience.
- `<ASSET_ID>.source.json`, a portable provenance copy: page, audio URL,
  license, creator, credit text, conversion note, time and size.
- `assets/license-evidence/<ASSET_ID>.commons.json` (Commons downloads only).
- An entry in `data/assets.json` with status `downloaded`. This status does
  **not** mean the file is cleared: someone still has to listen to it and check
  the rights. Record the verdict with `studio.py asset --status ...`.

Safety:
- Downloads come only from allowlisted hosts and paths.
- Files are checked by their bytes (WAV/MP3/FLAC/Ogg), and files over 60 MB are refused.
- Existing files are never overwritten.
- Data is saved after every file.
- Music cues cannot be searched or downloaded.

Layout and IDs: `production/ASSET_LAYOUT.md`.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_sfx_tool.py'`.

`download_sfx.py` was not imported; `sfx_tool.py fetch` covers it.
