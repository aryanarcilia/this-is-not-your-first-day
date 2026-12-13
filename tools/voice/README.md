# Voice production through voice-gateway (`voice_tool.py`)

Updated 2026-11-29. Client for the local **voice-gateway**, which dispatches
requests to Aryice / voice-api-server nodes. Casting logic lives in the
`scp-voice-caster` skill. Gateway reference:
`/Volumes/PLExt/Projects/YOUTUBE-TOOL/my-general-tool/voice-gateway/README.md`;
live API docs: `http://localhost:8800/docs`.

## Connection

- URL `http://127.0.0.1:8800`. Override it with `VOICE_GATEWAY_URL`.
- **Configure the client key in `tools/voice/.env`:**

  ```sh
  cp tools/voice/.env.example tools/voice/.env   # first setup only
  ```

  ```dotenv
  VOICE_GATEWAY_URL=http://127.0.0.1:8800
  VOICE_GATEWAY_API_KEY=your-gateway-api-key
  ```

- Use the gateway's `apiKey` from
  `/Volumes/PLExt/Projects/YOUTUBE-TOOL/my-general-tool/voice-gateway/config.json`
  (or the server's custom `VOICE_GATEWAY_CONFIG` file), **not a node's key**.
  To rotate it, update the gateway config, restart the gateway, then update
  this client's `.env`.
- Exported environment variables take precedence over `tools/voice/.env`.
  The file is resolved relative to the tool, independent of the working directory.
  Values may be plain or quoted; this is not a shell script (no interpolation).
- `.env` is git-ignored. Keys never enter production data. Legacy `ARYICE_URL`,
  `ARYICE_API_KEY` and Aryice's app config are no longer read.
- Before rendering, the tool checks public `/health` for a healthy node and
  authenticated `/status` for valid client credentials. `status` also prints
  node availability. Verify setup with `python3 tools/voice/voice_tool.py status`.

## Data (data contract: `.agents/skills/scp-studio-data/SKILL.md`)

| File | Contents |
|---|---|
| `data/script/partNN.json` | The line spine, made by `tools/studio/studio.py sync-script`: scenes and lines with stable IDs (EN `text`, `text_marked`, `text_vi`, `text_hash`) |
| `data/voice_cast.json` | Role → voice, status, alternates, rationale, auditions (with verdicts), pronunciations |
| `data/voice/partNN.json` | For each line ID: the takes (voice, AAC/WAV, duration, text_match, status, text_hash) and the review (status, chosen take, notes, actor) |

Schemas: `tools/studio/schemas/`.

A line's state is derived, never stored. It is one of `not_rendered`, `stale`,
`rendered`, `needs_retake` or `approved`. A take is current only if its
text hash, approved assigned voice and effective spoken text match current inputs.
Profile/note-only edits do not invalidate takes; old audio/review history stays.

## Commands

```sh
python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/part01-review.md --episode SCP-XXXX   # spine first
python3 tools/voice/voice_tool.py status
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --role ROLE_X --voice cove [--alternates ember] [--profile-vi ..] [--rationale-vi ..]
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --role ROLE_X --voice cove --approve        # user's approval only
python3 tools/voice/voice_tool.py cast     --episode SCP-XXXX --pronounce "Drygioni=Dree-GYOH-nee"
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part 1 --role ROLE_X --voices cove,ember --line P01-M05-004 --confirm
python3 tools/voice/voice_tool.py audition --voices all --text "..." --confirm      # shared samples -> production/_shared/voice-samples/
python3 tools/voice/voice_tool.py synth    --episode SCP-XXXX --part 1 [--role R] [--only IDs] [--retake] [--dry-run | --confirm]
python3 tools/voice/voice_tool.py review   --episode SCP-XXXX --part 1 --line P01-M05-004 --choose 2 [--note ...]
python3 tools/voice/voice_tool.py review   --episode SCP-XXXX --part 1 --line P01-M05-004 --status needs_retake --note ...
python3 tools/voice/voice_tool.py report   --episode SCP-XXXX [--part 1]
```

Audio files:
- takes: `voice/raw/VO-<ROLE>-<line ID>-tNN.aac`, plus a `.wav` copy (afconvert, 16-bit);
- auditions: `voice/auditions/<ROLE>/`.

## Rules the tool enforces

- `NARRATOR` defaults to `orbit` and can be recast like any role.
- Voices must be stable (`supported: true` from `/voices`; there is a built-in fallback list).
- No two roles (narrator included) may share a voice, unless the cast sets `allow_shared_voices`.
- Script part must be approved in episode.json; **all roles in the requested
  scope** must have approved casting, otherwise zero jobs run. No silent skip.
- Actual production needs explicit batch consent (`--confirm`); dry-run is offline
  with respect to TTS. Audition needs its own consent or an approved plan.
- Requests use `strict: true` and AAC.
- The tool retries 429/503/504 with backoff. It stops on rate limits, an expired
  node session, invalid gateway credentials, or unavailable nodes after retries.
- Requests remain sequential; the gateway distributes long-text chunks across
  nodes. The client timeout is 2500 s, covering the default queue and node timeouts.
- It never overwrites a take, and a re-run continues where the last one stopped.
- It pauses 3 s between jobs (`--pause`).
- `pronunciations` in the cast file changes only the text that is spoken.

Measured 2026-11-28: a live audition in `orbit` and `fathom` matched 1.000.
The output was mono 24 kHz, and the WAV conversion worked.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_voice_tool.py'`.

Studio review: **Assets → Voice** lets the user select/listen to takes, approve,
request a retake with notes, or return to pending. It never starts rendering.
The server calls `studio.py --json voice-review`, delegating to the same
`cmd_review` as this CLI; `--revision`, `--script-revision`, `--cast-revision` reject stale edits.
Verdicts append to `review_history`. A successful new retake resets approval
to pending and makes the new take current; all old takes remain available.

Rights: Aryice's guide states that it uses ChatGPT's private endpoints against
OpenAI's terms, and that the voices belong to OpenAI. Monetised use is the
user's decision.

## Studio casting and audition batches

Assets → Audition lists all script roles even without samples. Save profiles,
proposed voice, candidates/reasons; separately approve saved casting. An existing
draft can be indexed for casting without changing its narrative approval.

Studio uses `studio.py --json voice-casting --episode SCP-XXXX --payload '<JSON>'`.
Common payload: `revision` (voice_cast), `script_revisions` (part → revision),
`role`, `action`. Actions: `propose` (voice/profile_vi/rationale_vi/candidates),
`approve` (voice), `plan` (line_id/voices), `approve-plan` (plan_id),
`audition-verdict` (audition_id/voice/verdict/listened/note).
Candidate objects: `{voice, rationale_vi}`. Save does not call gateway.

After the user approves a concrete audition plan in Studio:

```sh
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --plan AP-...
```

This does not approve casting, narrative or production takes. It checks current
role/text/pronunciation, records progress after each successful sample, uses
unique filenames, and will not replay a consumed batch. For failed/interrupted
batches inspect kept results, then create/approve a new batch for missing voices.
The Studio deliberately has no long-running render endpoint: execution remains
sequential CLI/assistant work outside the HTTP writer's 120-second timeout.

## ElevenLabs provider (2026-12-06)

Plan: `production/ELEVENLABS_INTEGRATION_PLAN.md`. Code: `elevenlabs.py`
(API, preview/approve/execute, ledger, post-processing), `delivery.py` (tag
lint). Tests: `tools/tests/test_elevenlabs.py` (network mocked).

- A role is `provider: aryice` (default) or `elevenlabs` (`voice` = ElevenLabs
  voice ID, `model_id` pinned, default `eleven_v4`; `voice_settings` null = not sent).
  Roles with rendered takes cannot switch provider without `--force-recast`.
- **Tags only for ElevenLabs roles**: `voice/delivery/partNN.md` →
  `voice_tool.py delivery`. The Aryice path refuses any `[tag]`.
- Key: `ELEVENLABS_API_KEY` in this folder's `.env`.
- Output `pcm_24000` → WAV 24 kHz mono (same rate as Aryice), plus character
  alignment JSON.

```sh
python3 tools/voice/voice_tool.py el preflight --episode SCP-XXXX                 # GET only
python3 tools/voice/voice_tool.py el search --episode SCP-XXXX --role ROLE_X --gender female --age young --previews 10
python3 tools/voice/voice_tool.py el shortlist --episode SCP-XXXX --role ROLE_X --search <file> --pick ID1,ID2 --why "ID1=..." --propose ID1
python3 tools/voice/voice_tool.py el add --episode SCP-XXXX --role ROLE_X --voice ID1 --confirm   # voice slot, no credits
python3 tools/voice/voice_tool.py cast --episode SCP-XXXX --role ROLE_X --provider elevenlabs --voice ID1 --approve   # user's word
python3 tools/voice/voice_tool.py delivery --episode SCP-XXXX --part N [--check]
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part N --role ROLE_X --line ID --provider elevenlabs --voices ID1,ID2 [--delivery "[tag] ..."]
python3 tools/voice/voice_tool.py synth --episode SCP-XXXX --part N --dry-run      # writes data/voice_runs/partNN/preview-vN.json
python3 tools/voice/voice_tool.py el approve --preview <file> --code <CODE> --user-said "<user's chat reply>"   # only from the user's own message
# (or, without --code, the user approves in their interactive terminal)
python3 tools/voice/voice_tool.py synth --episode SCP-XXXX --part N --preview <file> --confirm
python3 tools/voice/voice_tool.py el status --episode SCP-XXXX
```

Safety: preview = exact bytes + fingerprint; any change to script, delivery,
cast, model or pronunciation invalidates it. Execute: lock, ledger before/after
each POST, quota read before each POST, approved ceiling and part ceiling
(`voice_cast.json → elevenlabs.part_credit_ceiling`, default 10,000), no POST
retry, a `request-starting` entry blocks until the user settles Usage by hand.
