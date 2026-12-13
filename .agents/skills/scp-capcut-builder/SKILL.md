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
| `tools/capcut/handoff_guard.py` | Stop a production build without an approved edit plan, or if actual placements don't match its beat table |
| `tools/capcut/scpXXXX_intro.py` | Opening: ident + P00 preamble + INTRO; `build(name, stage, into=None)` returns the end time |
| `tools/capcut/scpXXXX_v01.py` | **Full video**: opening → P01 → P02 … in one draft + `subtitles/V01.en.srt` |
| `production/character_voice_fx.json` | Cross-episode voice identity: CapCut voice changer/filter per character, context filters, clip gains, loudness targets |
| `production/SCP-XXXX/CREDITS.md` | Description-ready credit block + per-source licence check (§7) |

## 2. Inputs a part needs before building

- script part `approved`, every line has an approved take, timeline built
  (`tools/timeline/timeline_tool.py build`, not STALE);
- every planned image, video, SFX, ambience and music file selected/reviewed,
  available locally and registered in `data/assets.json`; real effects and
  parameters checked, or their alternatives approved;
- an approved `P0N_CAPCUT_EDIT.md` (use `templates/CAPCUT_EDIT_TEMPLATE.md`).
  Reuse existing recorded approvals; don't ask the user to approve an
  unchanged asset twice. Approve the assembled plan before production build.

**Complete means all planned layers, not just a running timeline.** For each
  beat record the visual treatment and the exact image/video, voice, SFX,
  ambience, music, and VFX used. Specify deliberate silence, stills instead
  of video, or deliberate cards/holds with their narrative purpose. An
  approved card is a real treatment; a temporary card in place of planned
  footage, an unexplained long hold, a missing effect, or unresolved media
  is not. Do not require music or effects in every scene. If a planned layer
  is missing, return to preparation or have the user approve a specific
  replacement. Do not turn a missing layer into an editorial omission.

**Two checks for a production draft.** Before assembling, verify the user
  approved the *current* handoff, file/provenance status and approved voices.
  Before `Draft.save()`, compare the handoff independently to actual segments:
  named visual coverage for each beat and all named audio/effect placements.
  Wire `handoff_guard` into new builders; SCP-6820 V01 enforces it for P02.
  Then inspect the saved draft, check representative rendered beats for the
  chosen framing, movement, mix and effects, and label any playback not yet
  verified. A test requested before preparation is complete must be labeled
  **rough assembly**, saved separately, and must not replace the production
  draft, SRT, spans, or status.

An approved video clip must be placed as playable footage. If the builder
only supports stills for that beat, implement/verify real video placement or
stop; a frame grab is not a substitute unless the user approved it.
`capcut_draft.Draft.video()` places real footage (SCP-6820 P03, 2026-12-04):
pre-render the clip with ffmpeg to its exact edit length, 1080p, grade and
speed baked in (ping-pong when it must run longer), so the segment keeps
speed 1.0 and the editor needs no CapCut speed curve. A clip named in
consecutive beats is placed once across them (see `scp6820_p03.py`). The same
clip in beats that are *not* consecutive is a separate run: render one file at
the longest run's length (the placement guard matches the edit-plan file name)
and place each run from the file's start. A union across all its beats would
cover everything in between (SCP-6820 P03 v2: RAGE-STATE at M21 and M22).
Word-level cuts that a subtitle cue cannot express (red notes, a title on one
word) are energy-measured, stored relative to their line, and pinned to the
take they were measured on, so a retake elsewhere does not invalidate them.
A word the user wants to restyle/animate in CapCut is a CapCut text layer, not
a PNG: write it in the edit plan as `text:<the text>` (the placement guard
matches it by its text) and harvest the user's later styling back into the
builder (SCP-6820 P03 r16: "RAGE STATE", Typewriter). A voice filter the user
applies by hand is harvested the same day into `templates.json` +
`character_voice_fx.json` (with any clip gain they set) and applied by the
builder to every matching clip (P03 r17: Glitchy 100 on all red notes).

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

**Every role track gets its voice effect from the builder (user 2026-12-04).**
For each new part, list every speaking role and decide its effect from
`character_voice_fx.json`: a character's own `capcut_voice_changer`, plus the
`context_defaults` filter when the line is presented as a recording, log or
transcript (beeps, room tone and "recorded" framing count). Narrator stays
clean. Write the decision in the part's edit plan, and have the builder call
`handoff_guard.check_voice_fx(draft, {track: effect or None})` for the narrator
and every role track, so a missing effect stops the build. Never leave an
effect the builder can apply as "user adds it in CapCut". If a role's framing
changes during review (for example, a recorder beep is added), decide its
effect again in the same round. Manual work is only for an effect with no
template; then ask the user to harvest it (§5). SCP-6820 P02 Gears missed
Lo-Fi in r10 because an earlier note said "user adds it" and the builder had
marked the lines as a "written report".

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

Before seeking approval from a preview, apply the scoped-verdict rule in
`scp-media-review`: the intended picture, copy, layout, color or timing
being approved must actually be shown. Record exactly which decision carries
into CapCut. A sample-level OK is not edit-plan approval. Verify technical
alignment yourself; ask the user only about remaining editorial choices.

Draft name, duration, part start times, which planned layers are in the draft
and intentional exceptions, SRT count/sync, measured loudness/peak with
caveats, what was actually played and which drafts were superseded. Record
it in `progress/CURRENT_STATE.md`. If a planned layer is still missing, the
draft is not ready for production review.

Finished exports go to `production/SCP-XXXX/exports/`, named
`<VIDEO>.production.mp4` (e.g. `V01.production.mp4`). Git and Drive sync both
exclude them (`.gitignore`, `studio/media-sync.json` → `exclude`; user
2026-12-02). Drive holds only the ingredients needed to rebuild the edit.
CapCut drafts live outside the repo and are not synced either.
Each `v01` build writes `exports/spans.json` (the length of the whole video and of
each segment). `tools/exports/exports_tool.py scan|sweep --episode SCP-XXXX` uses it
to catch an export saved anywhere else in the project. A catch is an unregistered
video of 10 s or more; the tool moves it to `exports/<VIDEO>[-SPAN].production.<ext>`.
Studio's Sync page blocks the upload of such a file and offers the same move. A
file the user takes back out of `exports/` is released (`export_released`) and is
never moved again.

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

From 2026-12-13 the publishable block lives in `data/youtube.json`
(`credits_block` + `pinned_comment`) and is checked against `assets.json` by
`tools/youtube/youtube_tool.py check` (`scp-youtube-packaging`); the block in
CREDITS.md is the history it was built from. Keep the Vietnamese table current.

Whenever an asset is kept/downloaded or a part is added to the video, add it to
both the block and the table in the same turn (sound-finder, image-prompter and
voice work point here). Build the list from `data/assets.json` (non-rejected
assets actually used), not from memory. Never mark a licence verified that was
not read; e.g. Mixkit SFX licence text needs the user to confirm it in a
browser once, TiếngĐộng has no explicit licence.

## 8. Learning loop: automatic after the draft is approved (user, 2026-12-05)

The project improves across parts only through files. Read
`production/EDIT_LESSONS.md` before writing an edit plan.

**Trigger: the user approves the CapCut draft that contains a part.** In the
same turn, without being asked, run the part's full learning pass:
1. `python3 tools/learning/learning_audit.py digest --project SCP-XXXX --part N`.
2. Script + voice: `scp-english-narration` §4 (exemplars, user corrections,
   promote/demote rules, TTS notes).
3. Edit: add what the user kept, changed or rejected across the part's
   review rounds and drafts (picture, text, sound, timing) to
   `EDIT_LESSONS.md` with date and evidence; effect values as in §5.
4. One `record` per phase: `learning_audit.py record --project SCP-XXXX
   --part N --phase script|voice|edit --summary "<Vietnamese>"`.
5. `learning_audit.py audit` must show the part `OK` with 0 open signals;
   include a short Vietnamese summary of what was learned in the reply.
6. If that part is the **last part of a video**, continue in the same turn with
   the YouTube package (`scp-youtube-packaging`, trigger 1).
