---
name: scp-youtube-packaging
description: Package a finished SCP episode video for YouTube - the title in the document's own name and series form (e.g. [ADMONITION] SCP-6820: Termination Attempt; standalone: SCP-XXXX: Name), a key-art thumbnail (the SCP's file image in its most threatening state, ghost double-exposure of related entities, SCP number + series mark; AI layers approved before any gateway call, text composed locally), a viewer description with chapters taken from the exact build offsets, and a rights/credit block that is checked against data/assets.json (CC BY-SA share-alike, per-author attribution, AI-illustration and synthetic-voice lines, unverified licences needing the user's risk acceptance); then the final gate bound to the exact export (sha256, duration vs spans.json, SRT, thumbnail, settings), publication approval, and the upload record when the user sends the link. Data lives in data/youtube.json via tools/youtube/youtube_tool.py; Studio shows it on the YouTube page. Use when the user approves the CapCut draft that contains a video's last part (automatic, after the learning pass), or says "đóng gói", "package", "title", "thumbnail", "mô tả YouTube", "description", "credit", "chapters", "gate", "export xong", "đã upload", or pastes a YouTube link for a project. Never uploads, schedules or publishes. Recipient file and publishing dates: scp-youtube-upload-handoff.
---

# SCP YouTube Packaging

Decided with the user 2026-12-13: after a video is finished, the project
produces an upload package. **Copyright and credits are the critical part**:
this channel retells CC BY-SA fiction with wiki art, stock, AI images, free SFX
and AI voices, and the channel is monetized.

This skill never uploads, schedules, publishes or calls a YouTube API. Every
status it writes is a proposal, a decision the user stated, or something the
user reported having done.

## Data and tools

| What | Where |
|---|---|
| Package, gate, settings, rights decisions, schedule, upload record | `production/SCP-XXXX/data/youtube.json` (schema `tools/studio/schemas/youtube.schema.json`), one record per video `V01`… |
| Tool (only writer) | `tools/youtube/youtube_tool.py` (Studio writes through `studio.py youtube --payload`) |
| Credit facts | `data/assets.json` (`source.creator`, `license.*`, `parent_id`, `uses`) - one fact, one home |
| Chapter times | `exports/spans.json` written by `tools/capcut/scpXXXX_v01.py` (exact draft offsets) |
| Export | `exports/<VIDEO>.production.mp4` (git- and Drive-excluded; `scp-capcut-builder` §6) |
| Subtitles | `subtitles/<VIDEO>.en.srt` |
| Studio | `/projects/SCP-XXXX/youtube` (checks, pairs, copy fields, settings, schedule, credits, approval, upload link) |
| Human summary | `production/SCP-XXXX/CREDITS.md` (Vietnamese licence table + rejected list) stays; the description block now lives in `youtube.json` |

References: [rights-and-credits.md](references/rights-and-credits.md) (read
before writing or checking any credit),
[promise-and-pairing.md](references/promise-and-pairing.md),
[upload-record.md](references/upload-record.md).

## When it runs (trigger)

1. **Initial package - automatic.** When the user approves the CapCut draft
   containing the **last part of a video** (e.g. "r33 ok" for P06 of V01), run
   that part's learning pass first (`scp-capcut-builder` §8), then in the same
   turn: `youtube_tool.py init`, write the package, register thumbnail prompt
   drafts, record proposed settings, propose a date (handoff skill), run
   `check`, generate the draft handoff, and hand over the decisions. Not before:
   chapters and credits depend on the final draft.
2. **Final gate - automatic** when an export appears at
   `exports/<VIDEO>.production.mp4` (the user says "export xong", or
   `exports_tool.py scan/sweep` moves one there). Run `gate`, then
   `handoff` (handoff skill).
3. **Re-check** after any change to the draft (new `spans.json`), assets,
   credits or the export: `check`; re-run `gate` when an export exists. A new
   export cancels an earlier publication approval automatically.
4. **Upload record** when the user says the video is uploaded and gives the link.
5. **Extra languages - automatic** once a pair is selected and the English SRT
   is final: `../scp-youtube-subtitles/SKILL.md` (es, pt-BR, fr, vi; subtitles,
   title, description; English credits verbatim). `check` shows one
   `lang-<code>` line per language. Re-localize when the English title or
   description changes.

## Process: initial package

Read first: `production/SERIES_IDENTITY.md` (the episode's series kit),
`EPISODE_BRIEF.md` (spoiler and identity decisions), the source
digest, the approved scripts' scene list, `VISUAL_BIBLE.md` (style, anchors,
ban list), `CREDITS.md`, `exports/spans.json`.

1. **Viewer promise.** What the video actually delivers, the first-minute
   payoff (the cold open/NOTICE), what must stay unspoiled (brief). Titles and
   thumbnails never reveal what the brief keeps hidden (e.g. the identity of a
   target SCP), and neither do chapters, description or tags unless the user
   decides otherwise (record it in `creator_decisions_vi`).
2. **Title = the document's own name, in its series' form** (user,
   2026-12-13). The channel keeps the fake-document voice and the darkness of
   the file; story-hook titles ("A File Sent from a Timeline That Didn't
   Survive", questions, "The Machine That…") were rejected because they make
   the file feel foreign. Default, from `production/SERIES_IDENTITY.md`:
   - series SCP: `<prefix> <name in series form>`, e.g.
     `[ADMONITION] SCP-6820: Termination Attempt`, `[DELETED] B L A C K B O X`;
   - standalone SCP: `SCP-XXXX: <Official name>`.
   Propose exactly this one title. Offer other angles only when the user asks.
   No series kit recorded for a series SCP → stop and ask (step 0 was missed).
3. **One pair** (title + thumbnail concept + overlay + honesty note,
   [promise-and-pairing.md](references/promise-and-pairing.md)). Overlay is
   the `SCP-XXXX` number large + the official name as a label, plus the
   series' thumbnail mark.
4. **Thumbnail = file key art** (user, 2026-12-13): a poster-like composite
   built from the file itself, not a story scene.
   - **Base:** the SCP's own wiki image (licence checked) shown in the most
     threatening state the file describes (e.g. 6820's core in RAGE-STATE),
     colour-graded to that state. No usable file image → an AI base made from
     the file's description (`scp-image-prompter` rules).
   - **Ghost layers (double exposure):** faint silhouettes of the related
     entities that matter in the episode (6820: SCP-682, SCP-3125, SCP-079)
     blended into the dark areas of the base, low opacity, readable as
     presences, not as the subject. Use their canon/licensed images first
     (`knowledge/CHARACTER_VISUALS.md`); generate only the missing ones.
     Each is a spoiler decision: name it to the user when proposing.
   - **Text:** `SCP-XXXX` large, official name as a label, the series mark
     (tag, stamp, logo) from the kit. Document typography, no exclamation,
     no invented quotes.
   - Composite of CC BY-SA images is a CC BY-SA derivative: credit every layer.
   Mock-ups for review go to `production/SCP-XXXX/capcut/thumbnail-drafts/
   <VIDEO>-<PAIR>-<name>.jpg` (+ `_320.jpg`): the Studio YouTube page shows them
   under their pair with the AI layer requests and composed thumbnails
   (`report` → `thumbnail_candidates`). Link that Studio page, not a scratch path.
   Register the AI-needed layers as `IMG-THUMB-<VIDEO>-NN` requests, **draft**;
   the user approves the batch before any gateway call.
   After the user keeps a base: `youtube_tool.py thumbnail compose --pair Pxx
   --base <asset>` writes `assets/images/thumbnails/IMG-THUMB-<V>-<P>.jpg`
   (1920x1080, ≤2 MB, Bebas Neue SIL OFL text) plus a 320x180 preview and
   registers the derived asset. Look at both sizes yourself, show the user, and
   record `thumbnail qa` only from what was actually seen. A brief or prompt is
   never the thumbnail.
5. **Description** (English): what the video is, scope ("complete narrative
   retelling… every addendum in order"), fiction note. The tool appends
   **CHAPTERS** (from `spans.json` anchors or user-verified `at:` points only,
   ≥3, first 0:00, each ≥10 s) and the **credit block**.
6. **Credit block + pinned comment** per
   [rights-and-credits.md](references/rights-and-credits.md): every legally
   required attribution in the description; the per-file list in the pinned
   comment (user decision 2026-12-13, option A). Total ≤5,000 characters,
   no `<` `>`.
7. **Tags**: SCP number variants, series, "SCP Foundation", genre terms; no
   spoiler names unless decided; ≤500 characters.
8. **Settings**: propose `made_for_kids` and `ai_disclosure` with
   `settings --proposed`; they become decisions only on the user's words
   (`--user-said`). Language English, category Entertainment.
9. `youtube_tool.py set --file pkg.json`, then `check --show-description`.
   Fix every `fail` that is yours (missing attribution, data gaps in
   `assets.json` with a recorded source). Report the rest as decisions.

## Process: final gate

`youtube_tool.py gate --episode SCP-XXXX --video V01` hashes the export and
checks: duration = `spans.json` length of that video (±1 s, same draft),
SRT exists and ends inside the video, chapters, description length/characters/
placeholders, title ≤100, tags ≤500, every credit rule, thumbnail file
(≥1280x720, 16:9, ≤2 MB, JPG/PNG) with a passing small-size check, both upload
settings decided by the user. Status: `blocked` (any fail) → `needs_creator`
(only user decisions left) → `ready_for_publish_approval`.

Only the user approves publication (`approve-publication --user-said`), bound to
that export's sha256. A review render or an export that does not match the
current draft never reaches `ready_for_publish_approval`.

## Rules

- Approvals are data written only on the user's word, with `--user-said`
  quoting it: pair selection, settings, risk acceptance, exclusions,
  publication approval, schedule confirmation, upload record.
- Never mark a licence verified that was not read. Never drop an attribution to
  save characters; move detail to the pinned comment instead.
- `not-detected` warnings mean an asset has uses but was not found in the
  builders or the draft: it is still credited. Exclude it only when the user
  confirms it is not in the video (`exclude --user-said`).
- When an asset is kept or downloaded after packaging, `check` again; update
  the credit block and `CREDITS.md` in the same turn (`scp-capcut-builder` §7).
- User-facing explanations in Vietnamese; all public copy in English.

## Handing over

Say what is ready (with the Studio page link and file paths), what the gate
shows, and the exact decisions with a reply format, e.g.
`chọn P01; duyệt 3 prompt; AI: có; trẻ em: không; lịch: ok`.
