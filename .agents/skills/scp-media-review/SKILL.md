---
name: scp-media-review
description: Create and maintain a local HTML review page with separate playable audio/video variants, comparison context, and an append-only iteration history. Use when the user asks for an A/B media review, a review player, or to add a revised version after feedback. Not for authorizing, acquiring, or rendering source media.
---

# SCP Media Review

## When to use a review page — and when not (user rule, 2026-12-03)

Use a review page **only to compare**: two or more variants (A/B, options),
or a revision that must be judged against an earlier version.

**One file only** (a single video, audio or image, or a set of separate
files that are not alternatives): **no review page.** In chat, give each
file as a clickable link (`[name](relative/path)`, or the Studio playback
link for voice takes) and say in plain Vietnamese what to review: where to
look/listen (time or phrase), what to judge, and the reply format. Still do
your own technical QA first. Do not create or append a page "for
convenience", and do not start a server for a single file.


Use one local HTML file per review item, with an embedded browser player for
each variant. In this project put the page and preview media in the episode's
`capcut/` review folder. Keep the page at the same path for every revision.
It works from disk without Studio; the media files are linked relative to it
and must stay available.

**Before asking for a verdict:** finish the checks you can do yourself:
compare copy with the source, check for clipping, contrast, spoilers and
sync against the approved voice. Fix known defects; never use an “OK” to
transfer responsibility for technical QA. If no editorial decision remains,
report the check instead of requesting approval.

For each sample, state in the player note and handoff: **what decision and
why; where to look/listen (time or spoken phrase); what to judge; what an
OK will commit to the edit; what is temporary or outside scope.** Ask for
independent verdicts when decisions differ. A concept test can settle an
asset choice, not final text/layout/timing. To approve any such detail,
show its actual intended version; disclose playback differences. An “OK”
applies only to the named revision and question. If ambiguous, do not infer
broader approval. If a committed detail changes, show that change again,
not the whole part.

Example: “At 00:06 on ‘Section A’, the highlight switches to A. I checked
the cue starts with the word. Is that cut readable, or should the highlight
lead the voice? This decides only the cue; the header is not under review.”

1. Verify that the intended preview files exist and are browser-playable
   (prefer MP4/H.264/AAC for video, WAV or MP3 for audio). For A/B, use the
   same cut and voice unless the comparison specifically needs a difference.
2. Give the round a stable ID. Describe the story beat, what changes in each
   file, the intended effect, and where to listen or look. Include one clear
   review question rather than making the user infer the decision.
3. Use `scripts/review_page.py` to create or append. After feedback, use new
   filenames for revised media, record the feedback in the new round, and
   keep older rounds and their media untouched. If comparing a revision
   against an old file, it is fine to reference that old file again.
4. When the user decides, record it at once with `--verdict` (see below), so
   the page shows which rounds are settled.
5. Hand off a **verified browser URL in chat** (a labeled HTTP link), not
   just the HTML path. Studio's media endpoint does not serve HTML: serve
   the page with `scripts/serve_review.py <review.html> --port <port>` on
   loopback and keep the process running after handoff. **One port per page**
   (a server only serves the page it was started with): check `lsof` first and
   reuse the page's running server. The server exposes only the page and the
   audio/video/images it references under the page folder. Check that the URL
   returns `200` with `text/html` and that a player URL returns `200/206`.
   Provide the local file path only as a fallback. No upload is needed.

## Page template (standard for every review; user 2026-12-03)

The look lives in one file, `assets/review_template.html` (template v2:
system sans-serif font 17 px, line height 1.65, one column ≤1000 px, one
player per row at full width). Each page keeps its data in a JSON sidecar
next to it (`<page>.json`, oldest round first); the HTML is **always
rendered** from that data. Never hand-edit a page or its sidecar layout.
To change the look, edit the template, then `--rebuild` every review page
(`find production -name '*_review.html'`). A v1 page without a sidecar is
migrated automatically on its first `--rebuild` or new round.

Layout the template produces, in this order, per round:
1. Summary line: round ID, date, heading, status chip (*Chờ trả lời* /
   *Đã chốt: …*). Only the newest round is open; older rounds are collapsed.
2. **"Cần bạn trả lời" box first**, with the question and the reply buttons
   (click copies the reply text).
3. *Bối cảnh*, then *Phản hồi trước & đã đổi* (only for revisions).
4. Players, each followed by its clickable cue list.

Write the content so that layout works:
- `--heading`: what is being shown, ≤ 70 characters (`P02 · M15–M17 dựng lại bằng ảnh mới`).
- `--context`: 1–3 short sentences, or lines separated by `\n`; lines
  starting with `- ` become bullets. Say what is fixed and what is new; do
  not repeat the cue list.
- `--feedback`: what the user said, then what changed (bullets welcome).
- Media note: **one cue per line** (`\n`, or ` → ` between cues), each line
  starting with the time `mm:ss` or `mm:ss,d` followed by what happens
  (`00:03,7 thẻ 4 AUGUST 2021`). Each time becomes a button that seeks
  and plays. A line without a time is plain text (use for what to judge).
- `--question`: one decision, plain words, and what an OK commits to.
- `--reply`: one per answer option, in the exact format you want back
  (`v9: giữ`, `v9: sửa [mốc] – [ý]`). Repeat the flag per option.
- Labels in Vietnamese; English only for spoken lines, on-screen copy and
  file/asset IDs.

```sh
R=.agents/skills/scp-media-review/scripts/review_page.py
python3 $R <review.html> --title "<stable page title>" --round v1 \
  --heading "<round title>" --context $'<line 1>\n- <bullet>' \
  --question "<what to decide>" --reply "A: giữ" --reply "B: sửa [mốc]" \
  --media "A" <variant-a.mp4> $'00:02 <what happens>\n00:07,1 <what to judge>' \
  --media "B" <variant-b.mp4> $'00:02 …'
python3 $R <review.html> --verdict v1 "Chọn B (user 2026-12-03)"   # record decision
python3 $R <review.html> --rebuild                                  # after a template change
```

For a revision, use the same page, omit `--title`, pass a new `--round`
(`v2`), its own media, and `--feedback`. `--at <seconds>` adds one shared
cue to every player; use it only when the same time means the same thing in
all variants. Images (`.jpg/.png/.webp`) are allowed as media for picture
comparisons.

**Several decisions on one page (e.g. a SFX shortlist with many cues):** put
`--group "<CUE-ID> · <short name>" "<context>"` before each cue's `--media`
items (argument order matters). Each group renders as its own numbered box
with a sticky jump bar. Give the group context three lines: *Khi nào*
(time · line ID · the spoken line), *Hình* (what is on screen), *Mục đích*
(what the sound must make the listener understand, what to avoid). Keep the
per-player note short: entry time plus source/license. Added after the user
could not tell cues apart on a flat 38-player page (2026-12-04).
