---
name: scp-capcut-builder
description: Build an SCP episode's CapCut project automatically from the repo - one builder per part (and one for the opening ADMONITION ident + series preamble + INTRO), all parts appended into ONE full-video CapCut draft, a matching SRT for YouTube (subtitles are never burned in), the episode CREDITS.md kept in sync, and safe handling of the user's CapCut drafts. Use when the user says "dựng capcut", "dựng part N", "ghép/nối video", "gộp intro với part", "xuất phụ đề/srt", "credit", "description", or when a part has voice + timeline + approved assets and is ready for CapCut. Not for choosing assets (scp-image-prompter, scp-sound-finder) or voice (scp-voice-producer).
---

# SCP CapCut Builder

The user is a solo, non-professional CapCut editor (memory: feasible-found-asset
editing). The builders do the mechanical edit (pictures on the beat, cards,
effects, voice clips, levels, SFX); the user only reviews and tweaks.
Established on SCP-6820 (2026-12-01/02). Tools live in `tools/capcut/`.

## 1. Files

| File | Role |
|---|---|
| `tools/capcut/capcut_draft.py` | Draft writer: `Draft` (photo/text/effect/audio/save), `Shifted` (same API, everything `offset` s later), keyframes (`kf=`), voice changers / voice filters, effect + animation resource ids |
| `tools/capcut/templates.json` | Element templates cloned from the user's drafts (personal paths/email removed). New CapCut effects are harvested into it (§5) |
| `tools/capcut/cards.py` | Card/label text as exact transparent PNG layers (Metropolis = CapCut system font, fallback glyphs) |
| `tools/capcut/scpXXXX_pNN.py` | One builder per part; `build(name, stage, into=None, offset=0)` |
| `tools/capcut/timeline_guard.py`, `timeline_times.py` | Stop on STALE/PROVISIONAL timeline; times by line ID/phrase |
| `tools/capcut/scpXXXX_intro.py` | Opening: ident + P00 preamble + INTRO; `build(name, stage, into=None)` returns the end time |
| `tools/capcut/scpXXXX_v01.py` | **Full video**: opening → P01 → P02 … in one draft + `subtitles/V01.en.srt` |
| `production/character_voice_fx.json` | Cross-episode voice identity: CapCut voice changer/filter per character, context filters, clip gains, loudness targets |
| `production/SCP-XXXX/CREDITS.md` | Description-ready credit block + per-source licence check (§7) |

## 2. Inputs a part needs before building

- script part `approved`, every line has an approved take, timeline built
  (`tools/timeline/timeline_tool.py build`, not STALE);
- images/SFX the user approved, registered in `data/assets.json`;
- the part's edit plan (`P0N_CAPCUT_EDIT.md` / `SCENE_ASSET_MAP.md`): image per
  span, motion, cards, effects, sound cues.

Every part builder starts with `timeline_guard.require_fresh(EPISODE, part)`.
It stops the build when the timeline is STALE or PROVISIONAL (user 2026-12-02).
`STUDIO_ALLOW_STALE=1` bypasses it, only for a deliberate test.

**Timing by line ID, not fixed seconds (user 2026-12-02, from P02 on).**
Place card text, image changes and effects that follow the voice with
`timeline_times.Times(EPISODE, part)`:
- `.line(id)` / `.line(id, end=True)` for a line's speech start or end;
- `.phrase(id, "words")` for the subtitle cue that holds those words.

These times then move with the voice when takes or gaps change. Use fixed
seconds only for beats that do not depend on speech, such as the opening fade.
P01 keeps its fixed times, which were checked by hand. That drift is why its
NOTICE text appeared late, fixed in V01-r5.

Role voices are placed as **one short clip per spoken line** (speech regions,
0.3 s pad), never one long stem: CapCut voice characters (David) invent noise
on silence. Clip gains and CapCut voice effects come from
`character_voice_fx.json` (`context_defaults`, per-character `clip_gain_db`).
An audio material with a voice effect must carry `check_flag` 3, or CapCut shows
the effect but does not play it (fixed in `capcut_draft.audio`).

## 3. One full CapCut project per video

Answer to "do I get a full CapCut project?": **yes**. `scpXXXX_v01.py` writes
one draft (`SCP-XXXX-V01…`) that contains every part on one timeline; the user
opens it, checks, makes last manual touches and exports the whole video once.

Assembly rules:
- Each builder places its own content at its own local times. `v01` passes a
  `Shifted(draft, offset)` view so a part starts exactly where the previous one
  ends; adding a part = one more `build(..., into=D, offset=end_of_previous)`.
- Every rebuild writes a **new** draft name (builder refuses to overwrite). After
  the user accepts a new version, move superseded drafts to
  `~/.Trash/CapCut-SCP-XXXX-old-drafts-<date>/` and remove them from
  `root_meta_info.json` (backup first) **only when the user asks** to delete.
- Manual edits made in CapCut are lost on the next rebuild. Ask the user to report
  edits worth keeping (effect name, value, where) and move them into the
  builder/config; otherwise do manual touches only after the last rebuild.
- Internal timeline edits that are not in the WAV/SRT (e.g. SCP-6820 P01 beep
  gaps `SHIFTS`) live in the builder as data; `p01.sh()` / `srt()` apply them,
  so pictures, voices and subtitles stay in sync.

## 4. Subtitles: separate SRT, never burned in (user, 2026-12-02)

- Builders do not add subtitle tracks (`BURN_SUBS=1` only restores the old way).
- `scpXXXX_v01.py` writes `production/SCP-XXXX/subtitles/V01.<lang>.srt` from the
  parts' timeline SRTs with the exact draft offsets (preamble start, each part's
  start, internal shifts) and asserts cues never overlap.
- Verify after every build: compare 3+ cues with the voice clip starts in the
  draft (start of each part, after every internal shift). Report the check.
- Other languages: same cue times, translated text, user-reviewed; YouTube
  upload = one SRT per language. Leave the lower quarter of the frame free.

## 5. CapCut safety and harvesting effects

- Never modify the user's own drafts; build new ones from the skeleton draft.
  Backups of `root_meta_info.json` go to `draft-backups/`.
- CapCut must be closed while writing: `Draft.save()` quits it the normal way
  (AppleScript quit = Cmd+Q, saves first; user OK 2026-12-02), never kill -9.
- Media are copied into `<draft>/media/` (sandbox). Cloud ids are cleared.
- A CapCut effect/filter/voice effect we have no template for: ask the user to
  apply it once in any draft, then read that draft's material (resource id,
  params, category) into `templates.json` and the config. Record name + values.
- Keyframes: `KFTypeScaleX` (uniform scale), `KFTypePositionX/Y` (half-canvas
  units), `KFTypeAlpha` are verified in the user's drafts. Keyframed motion is
  not seen playing until the user opens the draft: ask them to check it.
- Measure the mix after each build: `python3 tools/capcut/mix_measure.py <draft>`
  (needs ffmpeg: system `ffmpeg` or `FFMPEG=`). CapCut-side
  effects (voice changers, Lo-Fi) are not simulated: say so, and say where peaks
  come from rather than calling the mix final.

## 6. Report after a build

Draft name, duration, part start times, what is missing/stand-in, SRT cue count
and the sync check, measured loudness/peak with caveats, which drafts were
superseded. Record it in `progress/CURRENT_STATE.md`.

## 7. Credits (user, 2026-12-02): keep `CREDITS.md` current

Every episode has `production/SCP-XXXX/CREDITS.md` with:
1. **A copy-paste English block for the YouTube description**: source article
   (authors, URL, CC BY-SA 3.0 + licence URL) and the share-alike line
   ("This video and its narration script are released under CC BY-SA 3.0
   (third-party music and sound effects remain under their own licenses)"),
   images (wiki per-file authors, stock photographers), music, SFX sites,
   AI-illustration and synthetic-voice notes.
2. **A per-source licence check table** in Vietnamese: what was verified, what
   is unverified, what the user still has to do.
3. Rejected assets (no credit needed).

Whenever an asset is kept/downloaded or a part is added to the video, add it to
both the block and the table in the same turn (sound-finder, image-prompter and
voice work point here). Build the list from `data/assets.json` (non-rejected
assets actually used), not from memory. Never mark a licence verified that was
not read; e.g. Mixkit SFX licence text needs the user to confirm it in a
browser once, TiếngĐộng has no explicit licence.
