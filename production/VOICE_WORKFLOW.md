# Current voice workflow

Updated: 2026-11-27.

## Confirmed tool

- Tool: **Aryice Voice**.
- The user identifies this as software they wrote to create voice audio.
- This replaces Read Aloud as the active production-tool label.
- Editor: CapCut.
- Specific narrator and dialogue voices have not been selected.

## Workflow boundaries

- Prepare English narration separately from performance and editing notes.
- Keep narrator and dialogue roles identifiable without inventing voice names.
- Use Aryice Voice for voice production; do not assume its API, controls,
  export formats, backend or model without inspecting documentation or code.
- Retain original audio separately from edited takes so narration is replaceable:
  `production/SCP-XXXX/voice/raw/` (as exported) vs `voice/edited/`, takes named
  `VO-<ROLE>-<part>-<segment>-t<nn>.wav` and logged in `voice/VOICE_TAKES.csv`
  (see `production/ASSET_LAYOUT.md`).
- Check pronunciation and continuity before handing audio to CapCut.
- Record the actual backend/model and applicable voice rights when known.
  User ownership of the app does not by itself establish third-party rights.
- Historical ChatGPT-specific rights notes are not a determination about
  Aryice Voice's undocumented backend.

## Historical references

`production/VOICE_STRATEGY.md` is a historical draft, not the current casting
or tool configuration. `progress/CURRENT_STATE.md` records current decisions.
