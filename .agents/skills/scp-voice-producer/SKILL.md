---
name: scp-voice-producer
description: Turn an approved SCP review script into voice audio end to end - extract every NARRATOR/ROLE line into the stable-ID script spine (EN text, Vietnamese meaning, scene notes, redaction marks), resolve each role to the voice approved in data/voice_cast.json, render through the local Aryice API in safe batches, keep every take and the user's review verdicts in JSON for the future review studio UI, and handle script revisions without losing approved takes. Use when the user says "tạo voice", "đọc kịch bản", "render voice part N", "làm voice cho SCP-xxxx", "retake", "cập nhật voice sau khi sửa kịch bản", or asks for voice progress. Casting itself (choosing voices) is scp-voice-caster.
---

# SCP Voice Producer

Pipeline: **script approved → sync spine → cast check → dry-run → render
batches → user listens → review verdicts → (script revised → re-sync →
re-render stale lines)**.

Data contract: `.agents/skills/scp-studio-data/SKILL.md`. The future review
studio reads these files directly, so write them only through the tools:

| File | Contents | Written by |
|---|---|---|
| `data/script/partNN.json` | THE SPINE: scenes (title, Giải thích cảnh, Coverage, cues) and lines with **stable IDs** (EN `text`, `text_marked` with `[REDACTION]`, `text_vi`, role, order, `text_hash`), plus `removed[]` | `studio.py sync-script` |
| `data/voice_cast.json` | role → voice, status, auditions, pronunciations | `voice_tool.py cast` / `audition` |
| `data/voice/partNN.json` | for each line ID: every take (voice, AAC/WAV, duration, text_match, status, text_hash) and the review (status, chosen take, notes, actor) | `voice_tool.py synth` / `review` |
| `data/index.json` | derived counts per state and rendered duration | automatic |

A line's voice state is **derived** by comparing take hashes with the spine:
`not_rendered`, `stale`, `rendered`, `needs_retake` or `approved`.

## 0. Preconditions (check, then say which are missing)

1. The script part has narrative approval (`progress/CURRENT_STATE.md` / the
   user). The review file is the input: `scripts-en/SCP-XXXX/partNN-review.md`.
2. Lines use `**NARRATOR:**` / `**ROLE_X:**`. The Vietnamese goes in `>` lines
   right below each line. Scenes use `## M05 — title`. Non-spoken cues
   (`[REDACTION SFX]`, `[PAUSE…]`, `[AUDIO_SCENE…]`) stay inside brackets.
3. `data/voice_cast.json` has every role in the part `approved`. If not,
   run `scp-voice-caster` first. NARRATOR is always `orbit`.
4. Aryice is ready: `python3 tools/voice/voice_tool.py status`.

## 1. Extract (the spine)

```sh
python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/partNN-review.md --episode SCP-XXXX
```

Report to the user:
- lines and characters per role;
- the number of scenes;
- every WARNING (removed tags, unspeakable lines);
- on a re-sync, the ID statistics (kept / revised / added / removed);
- any role in the part with no approved cast.

Spot-check 3-5 lines in `data/script/partNN.json`:
- a narrator line;
- a dialogue line;
- one with `redactions` > 0 (compare `text` with `text_marked`);
- one with a number or an unusual term.

## 2. Plan the render

```sh
python3 tools/voice/voice_tool.py synth --episode SCP-XXXX --part N --dry-run
```

State the job count: one line is one Aryice job, run one at a time, about
10-60 s each. Default batch order:
1. **one dialogue scene**, as a pilot, so the user can judge the cast in context;
2. the remaining dialogue roles (`--role ROLE_X`);
3. the narrator.

For a batch over ~40 jobs, tell the user how long it may take. Aryice drives
the user's ChatGPT account, which can be rate-limited. Never run renders in
parallel.

## 3. Render

```sh
python3 tools/voice/voice_tool.py synth --episode SCP-XXXX --part N [--role ROLE_X | --only IDs]
```

The tool renders only approved roles. It renders lines that are
`not_rendered`, `stale` or `needs_retake`, and skips ones that already have a
current take. It retries transient errors. It **stops** on an expired ChatGPT
session or on rate limiting; the user then signs in or waits, and a re-run
continues from there. Files are written to `voice/raw/VO-<ROLE>-<line ID>-tNN.aac`
plus a `.wav` copy, and each take is recorded in the part JSON.

After each batch, run `report` and give the user a Vietnamese listening list:
- takes with `text_match` < 1;
- every line with `redactions` > 0, where the clip must be split for the sting;
- the first line of each role;
- the scene openings.

## 4. Review verdicts (the user listens; you record)

```sh
voice_tool.py review --episode SCP-XXXX --part N --line P01-M05-004 --choose 2 --note "nhấn đúng"
voice_tool.py review --episode SCP-XXXX --part N --line P01-M05-004 --status needs_retake --note "đọc sai Drygioni"
voice_tool.py review --episode SCP-XXXX --part N --line P01-M05-004 --status approved
```

Fixes, by type:
- **Mispronunciation:** add a spoken spelling to `pronunciations` in
  `voice_cast.json` (`voice_tool.py cast --episode SCP-XXXX --pronounce WRITTEN=SPOKEN`),
  mark the line `needs_retake`, then run `synth` again.
- **Wrong delivery:** retake. If retakes fail, propose a script-shape change
  (punctuation, a shorter sentence) to the user. That is a script edit, so it
  needs approval and a re-sync.
- **Voice wrong for the character:** this is a casting change. Go back to
  `scp-voice-caster`. After the change, re-render that role with
  `--role X --retake`.

Never mark anything `approved` that the user has not listened to and approved.

## 5. Script revised after rendering

Re-run `studio.py sync-script` on the revised file. Line IDs are stable:
- **Unchanged lines** keep their ID wherever they moved, together with their takes and review.
- **Revised lines** keep their ID, but their takes no longer match the new text
  hash, so they become `stale`. The old takes stay as history.
- **Removed lines** go to `removed[]`. Their IDs are never reused, and their
  voice records stay in the voice file as history.
- **New lines** get fresh IDs.

Then run `synth`, which renders only the stale and new lines. Tell the user
what changed.

## 6. Timeline, assembled voice and subtitles

Build these once a part's lines have takes. Before that, run with
`--estimate` to get a provisional time map for planning pictures; it marks the
durations as estimates and writes no WAV.

```sh
python3 tools/timeline/timeline_tool.py build --episode SCP-XXXX --part N [--estimate]
python3 tools/timeline/timeline_tool.py show  --episode SCP-XXXX --part N
```

The build writes four outputs:
- `voice/assembled/partNN.wav`: chosen takes, trimmed, joined with the planned gaps;
- `subtitles/partNN.en.srt`;
- `subtitles/partNN.map.md`: a time-coded table of lines with their linked images and sounds;
- `data/timeline/partNN.json`.

The timeline goes stale whenever a take, the text or the settings change.
`show` and `data/index.json` report this. Rebuild after every review session
that changes takes.

Report to the user:
- the total duration and the number of cues;
- warnings: reading speed over 21 chars/s, cues over 7 s, AUDIO_SCENE markers without a duration;
- whether the result is PROVISIONAL.

Method and limits are in `tools/timeline/README.md`:
- line start/end is exact;
- cue splits inside a line are proportional and snapped to real pauses;
- word-level timing would need whisper.cpp, which the user has not installed (2026-11-28).

Before building, set subtitle names during casting with
`voice_tool.py cast --display-name "O5-8"`.

## 7. Handoff to CapCut

The part is ready when every line is `approved`. Hand over:
- `voice/assembled/partNN.wav`, `subtitles/partNN.en.srt` and `partNN.map.md`,
  built from the final takes (not STALE);
- the chosen take per line in the spine's `order`, with its `.wav` path, for line-level fixes;
- the redaction split points (`text_marked`);
- the total duration from `data/index.json` (`studio.py show`).

Placement, pauses and the sting are editing tasks. Do not claim they are done.

## Honesty

- A synced line, a rendered take and an approved take are three different states.
- You cannot hear audio. Report `text_match` and duration, never "sounds good".
- Rights for monetised use of Aryice/ChatGPT voices are an open user decision
  (`progress/CURRENT_STATE.md`).
