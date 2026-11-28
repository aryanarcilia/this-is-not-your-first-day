# Voice production through Aryice (`voice_tool.py`)

Added 2026-11-28. Client for the local **Aryice** app (docs:
`/Volumes/PLExt/Projects/YOUTUBE-TOOL/my-general-tool/aryice/docs/`). Aryice
must be running and signed in to ChatGPT. Casting logic lives in the
`scp-voice-caster` skill.

## Connection

- URL `http://127.0.0.1:8787`. Override it with `ARYICE_URL`.
- Key: taken from `ARYICE_API_KEY`, or else read at runtime from
  `~/Library/Application Support/Aryice/config.json`. The key is never copied
  into this project, so rotating it in Aryice needs no change here.
- Before rendering, the tool checks `/health` and stops if the ChatGPT window
  is not ready.

## Data (data contract: `.agents/skills/scp-studio-data/SKILL.md`)

| File | Contents |
|---|---|
| `data/script/partNN.json` | The line spine, made by `tools/studio/studio.py sync-script`: scenes and lines with stable IDs (EN `text`, `text_marked`, `text_vi`, `text_hash`) |
| `data/voice_cast.json` | Role → voice, status, alternates, rationale, auditions (with verdicts), pronunciations |
| `data/voice/partNN.json` | For each line ID: the takes (voice, AAC/WAV, duration, text_match, status, text_hash) and the review (status, chosen take, notes, actor) |

Schemas: `tools/studio/schemas/`.

A line's state is derived, never stored. It is one of `not_rendered`, `stale`,
`rendered`, `needs_retake` or `approved`. A take is current only if its
`text_hash` equals the line's hash.

## Commands

```sh
python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/part01-review.md --episode SCP-XXXX   # spine first
python3 tools/voice/voice_tool.py status
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --role ROLE_X --voice cove [--alternates ember] [--profile-vi ..] [--rationale-vi ..]
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --role ROLE_X --voice cove --approve        # user's approval only
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --pronounce "Drygioni=Dree-GYOH-nee"
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part 1 --role ROLE_X --voices cove,ember --line P01-M05-004
python3 tools/voice/voice_tool.py audition --voices all --text "..."      # shared samples -> production/_shared/voice-samples/
python3 tools/voice/voice_tool.py synth    --episode SCP-XXXX --part 1 [--role R] [--only IDs] [--retake] [--dry-run]
python3 tools/voice/voice_tool.py review   --episode SCP-XXXX --part 1 --line P01-M05-004 --choose 2 [--note ...]
python3 tools/voice/voice_tool.py review   --episode SCP-XXXX --part 1 --line P01-M05-004 --status needs_retake --note ...
python3 tools/voice/voice_tool.py report   --episode SCP-XXXX [--part 1]
```

Audio files:
- takes: `voice/raw/VO-<ROLE>-<line ID>-tNN.aac`, plus a `.wav` copy (afconvert, 16-bit);
- auditions: `voice/auditions/<ROLE>/`.

## Rules the tool enforces

- `NARRATOR` must be `orbit`.
- Voices must be stable (`supported: true` from `/voices`; there is a built-in fallback list).
- No role may use `orbit`.
- No two roles may share a voice, unless the cast sets `allow_shared_voices`.
- Only roles with status `approved` in `data/voice_cast.json` are rendered.
- Requests use `strict: true` and AAC.
- The tool retries 429/503/504 with backoff. It stops on rate limits and on an expired ChatGPT session.
- It never overwrites a take, and a re-run continues where the last one stopped.
- It pauses 3 s between jobs (`--pause`).
- `pronunciations` in the cast file changes only the text that is spoken.

Measured 2026-11-28: a live audition in `orbit` and `fathom` matched 1.000.
The output was mono 24 kHz, and the WAV conversion worked.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_voice_tool.py'`.

Rights: Aryice's guide states that it uses ChatGPT's private endpoints against
OpenAI's terms, and that the voices belong to OpenAI. Monetised use is the
user's decision.
