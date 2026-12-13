# Current voice workflow

Updated: 2026-11-29.

## Confirmed tool

- Tool: **voice-gateway**, dispatching to Aryice Voice / voice-api-server nodes.
- The user identifies this as software they wrote to create voice audio.
- This replaces Read Aloud as the active production-tool label.
- Editor: CapCut.
- Narrator voice: default **`orbit`**, recastable (user decision 2026-11-29).
- Other roles: stable Aryice voices, or ElevenLabs `eleven_v4` voices for new
  roles from SCP-6820 P05 on (user 2026-12-06; roles already voiced keep their
  voice), proposed per character by the `scp-voice-caster` skill and approved by
  the user in `production/SCP-XXXX/data/voice_cast.json`. ElevenLabs voice search
  happens at casting, after the part's script is synced (role inventory);
  spending is approved in chat by preview code. Provider per role is decided
  from an emotional peak scan of the whole episode (`voice/EMOTION_MAP.md`,
  caster skill §2b): any high/peak moment → ElevenLabs for the whole episode;
  quality before credits (user, 2026-12-13). Plan:
  `production/ELEVENLABS_INTEGRATION_PLAN.md`.
- Production: `scp-voice-producer` skill. Data per the studio contract
  (`scp-studio-data`): line spine `data/script/partNN.json`, takes/review
  `data/voice/partNN.json`; schemas in `tools/studio/schemas/`.
- API client: `tools/voice/voice_tool.py` (cast → audition → synth → review),
  default gateway `http://127.0.0.1:8800`. Set `VOICE_GATEWAY_API_KEY` and optional
  `VOICE_GATEWAY_URL` in `tools/voice/.env` (git-ignored); exported environment
  variables override that file. Use the gateway's key, not a node key.
  Aryice's app config is no longer read. Listening notes and the recurring-
  character registry: `production/VOICE_LIBRARY.md`.
- Aryice backend (from its docs): ChatGPT Read Aloud via private endpoints;
  output mono 24 kHz AAC. Rights for monetised use: user decision, open.

## Workflow boundaries

- Prepare English narration separately from performance and editing notes.
- Keep narrator and dialogue roles identifiable without inventing voice names.
- Use Aryice Voice for voice production; do not assume its API, controls,
  export formats, backend or model without inspecting documentation or code.
- Retain original audio separately from edited takes so narration is replaceable:
  `production/SCP-XXXX/voice/raw/` (as exported) vs `voice/edited/`, takes named
  `VO-<ROLE>-<line ID>-tNN.aac/.wav` and logged in `data/voice/partNN.json`
  (see `production/ASSET_LAYOUT.md`).
- Check pronunciation and continuity before handing audio to CapCut.
- Record the actual backend/model and applicable voice rights when known.
  User ownership of the app does not by itself establish third-party rights.
- Historical ChatGPT-specific rights notes are not a determination about
  Aryice Voice's undocumented backend.

## Historical references

`production/VOICE_STRATEGY.md` is a historical draft, not the current casting
or tool configuration. `progress/CURRENT_STATE.md` records current decisions.

## Studio casting after scripts (2026-11-29)

1. Keep authored `scripts-en` unchanged. Index an existing draft if needed for
   casting review; never treat indexing as narrative approval.
2. Assets → Voice: every line shows planned assigned voice/status separately
   from actual take voice. Open its casting link.
3. Assets → Audition: all active roles, scenes/parts, counts, profiles, proposed
   voice and candidate rationales, representative EN/VI line. Save proposal.
4. Optional: choose exact sample line/voices, create batch, explicitly approve
   batch. This only records permission; execute approved plan using voice CLI.
5. Listen to samples, record verdicts, separately approve each role's casting.
6. Script part must be approved in episode.json. Dry-run requested production
   scope, obtain explicit render request, then synth with `--confirm`.
7. Listen and approve production takes; assemble timeline after final choices.

No automatic TTS in Studio; sample approval does not approve a voice or take.
Unapproved roles block the whole requested synth scope (not partial skip).
Voice/pronunciation changes make incompatible takes stale; histories and files
remain. Notes alone do not invalidate takes. Narrator defaults to orbit. The local
catalog has 15 supported voices, including fable/nova; ridge/reef API labels are
female. These labels and reported traits are not verified listening impressions.
