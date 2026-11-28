---
name: scp-studio-data
description: The project's central data contract - how every episode's structured data (script spine, voice, images, sounds, assets, stages) is stored as schema-validated JSON under production/SCP-XXXX/data/, linked by stable IDs, written only through tools, and kept ready for a future management web app. Use BEFORE building or changing any tool, skill or workflow that stores production data; when adding a new domain (subtitles, thumbnails, VFX cues, uploads...); when the user mentions the web app, review studio, dashboard, UI, database, schema, migration or "dữ liệu tập trung"; or when data looks inconsistent (validate). Domain skills (scp-voice-producer, scp-image-prompter, scp-sound-finder, scp-voice-caster) follow this contract.
---

# SCP Studio Data Contract

Decided 2026-11-28 with the user. Every part of production should be
manageable later from **one web app**. To make that possible, all structured
data follows one design. Build to this contract. Do not invent a new format
for each tool.

## 1. Storage decision (and why)

**A file-based JSON document store**, with one schema per document, written only
through tools, plus a derived index.

Why not CSV: it has no nesting, no validation, and AI hand-edits break it.

Why not SQLite yet:
- Files diff and review in git.
- The AI reads them directly.
- No server is needed.
- They survive any future stack.

A web app can either use the same Python library as its backend, or load the files
into a database as a cache or index. **The files stay the source of truth**
until the user decides otherwise. That decision would be a migration with its
own plan.

## 2. Where things live

```
production/SCP-XXXX/
├── data/                         ← ALL structured data (git-tracked)
│   ├── episode.json              identity, doc pointers, parts, stage status
│   ├── script/partNN.json        THE ID SPINE: scenes + lines (EN, VI, marks)
│   ├── voice_cast.json           role → voice, auditions, pronunciations
│   ├── voice/partNN.json         takes + review per line ID
│   ├── images.json               AI image requests → attempts → review
│   ├── sounds.json               sound cues → candidates → selection
│   ├── assets.json               every media file: provenance, license, status, uses
│   └── index.json                DERIVED summary for dashboards (never edit)
├── assets/ voice/raw/ voice/auditions/   ← media binaries (git-ignored)
└── *.md                          ← human documents (brief, INTRO, Visual Bible…)
scripts-en/SCP-XXXX/partNN-review.md      ← authored script (Markdown stays the source)
```

| Layer | Format | Who writes |
|---|---|---|
| Authored prose: script, brief, INTRO, outline, research | Markdown | AI and the user, by editing |
| Structured production state | JSON in `data/` | **Tools only** |
| Media | Binary files at the paths in `assets.json` / `voice/` | Tools, or the user's downloads registered with `studio.py asset` |
| Per-file provenance copies (`.md`, `.source.json` sidecars) | Travel with the file | Tools. `assets.json` is authoritative |

Schemas live in `tools/studio/schemas/*.schema.json`. The library is
`tools/studio/studio_store.py`. The hub CLI is `tools/studio/studio.py`.
Layout details for media: `production/ASSET_LAYOUT.md`.

### Script Markdown contract (input to the spine)

`studio.py sync-script` reads the review script. Keep this format:

| Element | Format |
|---|---|
| Scene | `## M05 — title`. The ID is letters followed by digits (`M05`, `B10`). Headings without such an ID are ignored. |
| Scene notes | `**Giải thích cảnh:** …` and `**Coverage:** …` |
| Spoken line | one line: `**NARRATOR:** text` or `**ROLE_NAME:** text` |
| Vietnamese meaning | `> …` line(s) directly under the spoken line |
| Inline non-spoken cue | `[REDACTION SFX]`. It becomes a spoken pause, and `text_marked` keeps its position. Any other `[…]` is stripped with a warning. |
| Standalone cue | `[AUDIO_SCENE ID: note]`, `[VISUAL …]`, `[SFX …]` or `[MUSIC …]` on its own line. It is recorded in the scene's `cues`. |

Everything else (review tables, QA notes) is ignored by the parser and stays
for human readers.

## 3. Rules every tool must follow

1. **Write through `studio_store.save()`.** It validates against the schema,
   applies the optimistic lock, replaces the file atomically and rebuilds
   `index.json`. Invalid data is never written. Never `json.dump` a data file directly.
2. **Optimistic lock.** Each document has a `revision`. A writer must save the
   revision it loaded. A stale writer gets `ConflictError`: reload, re-apply, save.
   The web app must keep this rule, so a UI edit and a CLI run cannot silently overwrite each other.
3. **Stable, opaque IDs.** Once created, an ID never changes meaning and is
   never reused. Other documents reference it by ID, never by row number or
   position.
   - Script lines: `P01-M05-003`. Assigned once. They stay the same through
     revisions and moves (`studio.py sync-script` matches lines by text, then by
     position). Removed IDs are reserved in `removed[]`.
   - Scenes: the heading ID (`M05`). `INTRO` may be referenced before the INTRO
     has a script part.
   - Assets: `IMG-…`, `CLIP-…`, `SFX-…`, `AMB-…`, `MUS-…`. The asset ID is also
     the filename stem.
   - Requests and cues: `IMG-M05-01`, `ADD2-03`. Candidates: `C01`. Takes: `1, 2…`.
     Image attempts: `n` (file `<ID>-aNN`).
4. **Cross-links use the spine.** Anything that belongs to a moment of the
   episode carries `scene_id` and/or `line_ids` (images, sound cues, asset
   uses, voice). `studio.py validate` checks that the references resolve.
5. **Change detection by hash, not by flags.** Lines carry
   `text_hash = hash(role + text)`. Dependent work stores the hash it was made
   from. "Stale" is *derived* (the hashes differ), so it can never get out of sync.
6. **Derive, don't duplicate.** Counts, states and totals are computed (index,
   `voice_state()`), not stored twice. One fact has one home. For example, an
   asset's license lives in `assets.json`; a sidecar is only a portable copy.
7. **Status vocabularies are closed enums** in the schema. Add a value by
   changing the schema and the tools together. Never write a free-form status.
8. **Human approval is data.** Approval gates are explicit states written only
   on the user's word:
   - `images.approve` (draft → approved);
   - `voice_cast` role `approved`;
   - voice `review` with `actor: user`;
   - sound `select`.
   The AI may record a verdict the user gave in chat. It must never invent one.
9. **Paths** are repository-relative POSIX. **Times** are UTC ISO-8601.
   Fields meant for the user in Vietnamese end in `_vi`; audience English has no suffix.
10. **History is kept, not overwritten:**
    - takes, attempts and candidates are append-only (marked `rejected`, never deleted);
    - removed script lines go to `removed[]`;
    - media files are never overwritten.
11. **Secrets never enter `data/`.** API keys stay in `.env` or the app's own config.
12. **Schema evolution.** `schema_version` is 1. Adding an optional field is
    allowed at any time; readers must ignore fields they do not know. A breaking
    change bumps the version and ships with a migration in `studio.py`, and the
    old files keep loading until they are migrated.

## 4. Status lifecycles (reference)

| Domain | States | Approval point |
|---|---|---|
| episode stage | unknown · not_started · in_progress · review · done · blocked | user |
| script part | draft · review · approved · superseded | user approves the narrative |
| voice line (derived) | not_rendered · stale · rendered · needs_retake · approved | user listens → `review` |
| voice take | generated · failed · chosen · rejected | — |
| image request | draft · approved · generated · failed · kept · rejected | user approves the prompt, then keeps the image |
| sound cue | open · shortlisted · selected · fulfilled · gap · manual (music) | user selects a candidate |
| sound candidate | candidate · rejected · selected · downloaded · failed | — |
| asset | candidate · missing · downloaded · generated · inspected · cleared · rejected | user clears the rights |

## 5. Daily commands

```sh
python3 tools/studio/studio.py init --episode SCP-XXXX [--title "..."]
python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/part01-review.md --episode SCP-XXXX
python3 tools/studio/studio.py part  --episode SCP-XXXX --part 1 --status approved
python3 tools/studio/studio.py stage --episode SCP-XXXX --stage voice --status in_progress --note "..."
python3 tools/studio/studio.py asset --episode SCP-XXXX --id MUS-BODY-01 --path <file> --license "..." --use-scene M05
python3 tools/studio/studio.py validate [--episode SCP-XXXX]
python3 tools/studio/studio.py show --episode SCP-XXXX
```

Domain tools:
- `tools/voice/voice_tool.py` for cast, audition, synth, review and report;
- `tools/image-generation/image_tool.py` for request, approve, generate, review and list;
- `tools/audio-library/sfx_tool.py` for cue, search, select, reject, fetch and list.

Run `validate` after any multi-step session and before reporting a stage as
done.

## 6. Adding a new domain (subtitles, thumbnails, VFX cues, uploads…)

1. Write `tools/studio/schemas/<domain>.schema.json`. It needs `schema_version`,
   `episode`, `updated_at` and `revision`, closed enums, and `scene_id`/`line_ids`
   where the data relates to the story.
2. Register the kind in `studio_store.KINDS`, add its default to `empty()`, add
   summary counts to `build_index()`, and add reference checks to `validate_episode()`.
3. Write the tool on top of `studio_store` (load → change → save). Give it
   explicit approval commands, and test it offline with
   `tools/tests/studio_fixture.py`.
4. Document the domain in its skill and in the data map above.

## 7. Notes for the future web app

- **Read:** `index.json` for dashboards; part files for the script/voice
  review view (join `script/partNN.json` lines with `voice/partNN.json` by line
  ID); `assets.json` for the media library.
- **Write:** go through the same library (or an API wrapping it) so validation,
  locking and the index stay correct. Send `revision` with every edit.
- **Media:** serve the files at the paths stored in the data (`file`, `wav`,
  `path`). Do not move media after CapCut has imported it.
- The Markdown script stays the authored source. An in-app script editor would
  edit the Markdown and then re-run `sync-script`. It should not edit the JSON spine.

## Not in scope (yet)

Research notes, knowledge library, corpus registers and CURRENT_STATE stay
Markdown. Ask the user before structuring them.
