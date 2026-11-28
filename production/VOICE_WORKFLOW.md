# Current voice workflow

Updated: 2026-11-27.

## Confirmed tool

- Tool: **Aryice Voice**.
- The user identifies this as software they wrote to create voice audio.
- This replaces Read Aloud as the active production-tool label.
- Editor: CapCut.
- Narrator voice: **`orbit`** (fixed, user decision 2026-11-28).
- Other roles: stable Aryice voices only, proposed per character by the
  `scp-voice-caster` skill and approved by the user in
  `production/SCP-XXXX/data/voice_cast.json`.
- Production: `scp-voice-producer` skill. Data per the studio contract
  (`scp-studio-data`): line spine `data/script/partNN.json`, takes/review
  `data/voice/partNN.json`; schemas in `tools/studio/schemas/`.
- API client: `tools/voice/voice_tool.py` (cast → audition → synth → review), reads
  the key from Aryice's config at runtime. Listening notes and the recurring-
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
