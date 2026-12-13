---
name: scp-youtube-upload-handoff
description: Prepare the uploader handoff for a packaged SCP video - one self-contained Vietnamese HTML page (plus TXT) in production/SCP-XXXX/handoff/<VIDEO>/ with the export (hard link), thumbnail and English SRT beside it, copy-ready English title/description/tags/pinned comment, explicit made-for-kids and AI-disclosure answers with YouTube Studio steps and embedded screenshots, and a concrete proposed date and time; plus the local publishing calendar across projects (proposed → confirmed → scheduled → published, history kept) and Analytics snapshots for later timing decisions. Use after scp-youtube-packaging, when the user says "bàn giao", "gói upload", "người upload", "lịch đăng", "ngày đăng", "đặt lịch", "đã public", "analytics", or after the final gate passes. Never uploads, schedules on YouTube, publishes or shares files.
---

# SCP YouTube Upload Handoff

User decision 2026-12-13: another person uploads; the finished result of a
video is a **handoff package** the user can send. Read
`../scp-youtube-packaging/SKILL.md` first: packaging, credits and the final gate
are its job. Read [publishing.md](references/publishing.md) before proposing,
changing or recording a date, or using Analytics.

## Deliverable

`youtube_tool.py handoff --episode SCP-XXXX --video V01` writes
`production/SCP-XXXX/handoff/V01/` (git-ignored, regenerated at will):

| File | Content |
|---|---|
| `index.html` | One page for the uploader, in Vietnamese, works offline: readiness banner, proposed date/time (Viet Nam, UTC, New York, London), copy boxes for title, description (chapters + credits included), tags, settings, pinned comment, ordered YouTube Studio steps, three embedded screenshots (`tools/youtube/upload-guide/`) |
| `ban-giao.txt` | Same text without images |
| `SCP-XXXX-V01.mp4` | Hard link of `exports/V01.production.mp4` (no extra disk; Drive-excluded) |
| `thumbnail.jpg` | The selected, QA-passed thumbnail |
| `SCP-XXXX-V01.en.srt` | Upload as English captions ("with timing") |

The page never contains internal reviews, QC dumps, local paths of other
files, or a second chapter list. It never calls itself publication approval.
When anything is missing it says **CHƯA SẴN SÀNG ĐĂNG** with the reasons and
tells the uploader to save as Private.

`handoff.ready` is true only when: the live checks have no fail or
needs-creator item, the recorded gate is `ready_for_publish_approval`, there is
an upcoming date, both settings are the user's decisions, and tags exist.

## Workflow

1. Packaging done and gate run (packaging skill). Do not pick files by age: the
   export is exactly `exports/<VIDEO>.production.mp4`, bound by sha256.
2. Dates: `youtube_tool.py schedule list` (all projects), then `schedule plan`
   for the video if it has none. Proposed only; confirmed only on the user's
   words (`schedule record --status confirmed --source "..."`).
3. Generate the handoff after every change that the uploader would see
   (title, description, thumbnail, settings, date). Open `index.html` yourself
   and check it renders.
4. Hand over: link the Studio page and the `index.html` path; say whether it is
   ready; if not, the exact user decisions left, with a reply format.
5. After the uploader acts: `scheduled` when the user reports the YouTube
   schedule is set, `record-upload` with the link (packaging skill,
   upload-record.md), `published` with the actual public time.

## Rules

- Never upload, schedule on YouTube, publish, change sharing, or send files.
- Settings per video: decisions are not extrapolated to other videos unless
  the user makes them a standing rule (then record it in AGENTS.md).
- "Not made for kids" is not an 18+ age restriction.
- Before materially changing uploader instructions, re-read current YouTube
  Help pages (links in publishing.md) and update the date there.
