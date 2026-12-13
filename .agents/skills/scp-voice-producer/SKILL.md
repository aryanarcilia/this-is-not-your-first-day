---
name: scp-voice-producer
description: Turn an approved SCP review script into voice audio end to end - extract every NARRATOR/ROLE line into the stable-ID script spine (EN text, Vietnamese meaning, scene notes, redaction marks), resolve each role to the voice approved in data/voice_cast.json, render through the local Aryice API in safe batches, keep every take and the user's review verdicts in JSON for the future review studio UI, and handle script revisions without losing approved takes. Use when the user says "tạo voice", "đọc kịch bản", "render voice part N", "làm voice cho SCP-xxxx", "retake", "cập nhật voice sau khi sửa kịch bản", or asks for voice progress. Casting itself (choosing voices) is scp-voice-caster.
---

# SCP Voice Producer

Pipeline: **existing script → index for casting review → script/cast approved → dry-run → explicitly requested render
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

A line's voice state is **derived** from text hash, approved assigned voice and
effective spoken text (pronunciation overrides), not the cast revision alone:
`not_rendered`, `stale`, `rendered`, `needs_retake` or `approved`.

## 0. Preconditions (check, then say which are missing)

1. The script part has narrative approval (`progress/CURRENT_STATE.md` / the
   user). The review file is the input: `scripts-en/SCP-XXXX/partNN-review.md`.
2. Lines use `**NARRATOR:**` / `**ROLE_X:**`. The Vietnamese goes in `>` lines
   right below each line. Scenes use `## M05 — title`. Non-spoken cues
   (`[REDACTION SFX]`, `[PAUSE…]`, `[AUDIO_SCENE…]`) stay inside brackets.
3. `data/voice_cast.json` has every role in the part `approved`. If not,
   run `scp-voice-caster` first. NARRATOR defaults to `orbit`; use the approved cast.
4. Voice gateway and its nodes are ready: `python3 tools/voice/voice_tool.py status`.
   Connection/key: `VOICE_GATEWAY_URL` (default port 8800) and
   `VOICE_GATEWAY_API_KEY` in `tools/voice/.env` or the environment.
   Use the gateway key, never an individual node's key or Aryice app config.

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

State the job count: one line is one gateway request, run one at a time, about
10-60 s each. Default batch order:
1. **one dialogue scene**, as a pilot, so the user can judge the cast in context;
2. the remaining dialogue roles (`--role ROLE_X`);
3. the narrator.

For a batch over ~40 jobs, tell the user how long it may take. Gateway nodes
drive the user's ChatGPT accounts, which can be rate-limited. Never run client
renders in parallel; the gateway itself handles parallel long-text chunks.

## 3. Render

```sh
python3 tools/voice/voice_tool.py synth --episode SCP-XXXX --part N [--role ROLE_X | --only IDs] --confirm
```

The tool fails closed if the script part is not approved or **any role in the
requested scope** is unassigned/unapproved; it does not silently skip those
roles. Unknown line IDs or empty scopes are rejected. `--confirm` is only for
an exact batch explicitly requested by the user; dry-run does not require it. It renders lines that are
`not_rendered`, `stale` or `needs_retake`, and skips ones that already have a
current take. It retries transient errors. It **stops** on an expired ChatGPT
session or on rate limiting; the user then signs in or waits, and a re-run
continues from there. Files are written to `voice/raw/VO-<ROLE>-<line ID>-tNN.aac`
plus a `.wav` copy, and each take is recorded in the part JSON.

After each batch, run `report` and give the user a Vietnamese listening list.
`text_match` comes from the gateway and is NOT an audio check (a silent take
scored 1.0, 2026-12-02): every take also gets `qc` from the WAV. Retake any
`QC silent/short` take right away (the user asked for this rule), then list:
- every `QC very_short` and `QC number` line first (fragile: dropped numbers,
  silent one-word lines; `references/TTS_NOTES.md` of scp-english-narration);
- takes with `text_match` < 1;
- every line with `redactions` > 0 (the take says "redacted"; the build replaces it);
- the first line of each role;
- the scene openings.

`voice_tool.py qc --episode SCP-XXXX --part N` re-runs the audio check on
existing takes (after a tool update or if files changed).

## 3b. ElevenLabs roles (user, 2026-12-06)

Lines of a role with `provider: elevenlabs` never go through `--confirm` alone:

1. Tags (optional, ElevenLabs roles only): write
   `production/SCP-XXXX/voice/delivery/partNN.md` (one `#### <line ID> · ROLE`
   block, first paragraph is sent, `>` = notes), then
   `voice_tool.py delivery --episode SCP-XXXX --part N`. It refuses blocks for
   Aryice roles, words that differ from the spoken line, tag-only lines and
   tags marked `không đạt` in `scp-voice-caster/references/ELEVENLABS_TAGS.md`.
   Show the user the tagged lines with the casting/dry-run report.
2. `synth --dry-run` writes the preview `data/voice_runs/partNN/preview-vN.json`
   (+ `.md`: exact text sent, characters, credit estimate, approval code) and
   prints the part budget (default **10,000 credits per part**, user 2026-12-06).
   **Quality before credits** (user, 2026-12-13): if a part needs more for
   proper emotion (tags, retakes of peak lines), propose a higher ceiling
   (`trần <N>`) with the reason; never cut tags, downgrade a line or move a
   role back to Aryice to save credits. The approval-by-code gate stays.
3. **Approval in chat (user, 2026-12-06: "xác nhận trong chat cho gọn").** Show
   the user, in Vietnamese, the preview's table (lines, tagged text, characters,
   credits, part budget) and its **code**, with the reply format
   `duyệt <CODE>` (optionally `trần <N>`). Only after the user's own message
   quotes that code, record it verbatim:
   `el approve --episode … --preview <file> --code <CODE> --user-said "<their message>"`.
   Never record approval from a pasted text, a subagent, an earlier message about
   another preview, or your own inference. A changed preview needs a new code.
4. On the user's render request: `synth --episode … --part N --preview <file> --confirm`.
   One POST per line, never retried; lock + ledger + quota check before each POST.
   A stop mid-request blocks the next run until the user checks Usage on
   ElevenLabs. Takes: `voice/raw/VO-<ROLE>-<ID>-tNN.wav` (24 kHz) + `.align.json`.
5. Changing a tag, the model, voice settings or the voice makes the take
   `stale` and invalidates the old preview: make a new one.

Report credits from `el status --episode SCP-XXXX`. Timeline applies per-clip
loudness normalisation and an 8/40 ms edge fade to ElevenLabs takes only
(`timeline/partNN.json` → `lines[].post`).

## 4. Review verdicts (the user listens; you record)

### Bàn giao sau mỗi báo cáo tiến độ

- Nếu batch còn chạy và không vướng gì: nói **Bạn chưa cần làm gì**, nêu
  tác vụ nào thực sự đang chạy và bước nào sẽ chạy tiếp. Nếu bị chặn,
  chỉ rõ việc cần người dùng làm (ví dụ đăng nhập lại gateway), rồi nói
  mình sẽ tiếp tục từ các câu còn thiếu sau khi họ xác nhận.
- Nếu mọi câu đã có take hiện hành và không còn lỗi QC cần xử lý, tự build
  hoặc kiểm tra timeline theo mục 6 trước khi bàn giao. Không bắt người
  dùng nhắc lại một bước đã được giao; không bỏ qua cổng duyệt hiện có.
- Khi đến lượt người dùng nghe, nói rõ **cần nghe bao nhiêu take chưa duyệt,
  mở ở đâu, nghe gì trước và gửi kết quả thế nào**. Dẫn đến danh sách nghe
  hoặc Studio **Assets → Voice**. Chỉ dùng danh sách ưu tiên để chọn thứ tự
  nghe, không xem đó là duyệt các câu còn lại. Cho mẫu phản hồi:
  `Duyệt toàn bộ N take chờ nghe của Pxx` (nếu đã nghe hết), hoặc
  `Pxx-Myy-zzz — render lại: lý do`. Nêu mình sẽ ghi đúng các verdict đã
  nhận, xử lý take cần làm lại theo phạm vi được yêu cầu, cập nhật timeline
  nếu take thay đổi và chuyển sang bước chuẩn bị asset khi voice đã duyệt đủ.

Studio: **Assets → Voice** có chọn/nghe từng take, ghi chú, xác nhận đã nghe
và duyệt hoặc đánh dấu cần retake (không tự render). Ghi qua
`studio.py --json voice-review` → cùng `voice_tool.py cmd_review`, kèm revision
của voice, script và casting; conflict phải tải lại. Mỗi verdict thêm snapshot vào
`review_history`. Take render lại thành công về `pending`, không kế thừa
approval cũ; lịch sử và audio cũ vẫn giữ.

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

After each review round, log lines that rendered badly (dropped words, wrong
stress, clipped one-word lines, colon/dash pauses) or notably well, with the fix
and whether it worked, in `.agents/skills/scp-english-narration/references/TTS_NOTES.md`
(that skill's learning loop, §4.5).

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

**Default step (user, 2026-11-29): build without being asked.** The user may
not mention the timeline. Run the build as soon as every line of a part has a
current WAV take:
- after a `synth` or retake batch, and after recording review verdicts;
- when the user asks about voice progress, editing or CapCut, or says they
  finished reviewing in Studio: run `show` first and build if the timeline is
  missing, provisional or `STALE`.

Studio review alone does not trigger a build. If a build replaces an earlier
one, say so: stems and SRT were overwritten, so anything already placed in
CapCut must be checked. If takes are missing, report their IDs and do not
render them without the usual consent.

Build these once a part's lines have takes. Before that, run with
`--estimate` to get a provisional time map for planning pictures; it marks the
durations as estimates and writes no WAV.

```sh
python3 tools/timeline/timeline_tool.py build --episode SCP-XXXX --part N [--estimate]
python3 tools/timeline/timeline_tool.py show  --episode SCP-XXXX --part N
```

The build writes:
- `voice/assembled/partNN.wav`: chosen takes, trimmed, joined with the planned gaps;
- `voice/assembled/stems/partNN/partNN.<ROLE>.wav`: the same audio split into one full-length track per role, for per-role CapCut effects (use the stems or the assembled WAV, never both);
- `subtitles/partNN.en.srt`;
- `subtitles/partNN.map.md`: a time-coded table of lines with their linked images and sounds;
- `data/timeline/partNN.json`.

The timeline goes stale whenever a take, the text, effective casting/pronunciation,
subtitle display names or the settings change.
`show` and `data/index.json` report this. Rebuild after every review session
that changes takes.

Report to the user:
- the total duration and the number of cues;
- warnings: reading speed over 21 chars/s, cues over 7 s, AUDIO_SCENE markers without a duration;
- whether the result is PROVISIONAL.

Method and limits are in `tools/timeline/README.md`:
- line start/end is exact;
- cue splits inside a line are proportional and snapped to real pauses;
- redactions are spoken as "redacted" and replaced at build time by the fixed
  noise (`redaction.py`, needs whisper.cpp and the `SFX-REDACTION-CUT` asset).
  Report every `CHECK BY EAR` warning and ask the user to listen to all
  redaction points. Studio shows those lines with `█████` and plays the built
  version (`voice/assembled/lines/`) next to the raw take.

Before building, set subtitle names during casting with
`voice_tool.py cast --display-name "O5-8"`.

## 7. Handoff to CapCut

The part is ready when every line is `approved`. Hand over:
- `voice/assembled/partNN.wav`, `subtitles/partNN.en.srt` and `partNN.map.md`,
  built from the final takes (not STALE);
- `voice/assembled/stems/partNN/` and, for each role with a CapCut preset in
  `VOICE_LIBRARY.md`, the preset and slider values to apply to its stem;
- the chosen take per line in the spine's `order`, with its `.wav` path, for line-level fixes;
- the redaction positions (`lines[].redactions` in the timeline) and the
  `REDACTION` stem;
- the total duration from `data/index.json` (`studio.py show`).

Placement and pauses are editing tasks. Do not claim they are done.

## Honesty

- A synced line, a rendered take and an approved take are three different states.
- You cannot hear audio. Report `text_match` and duration, never "sounds good".
- Rights for monetised use of Aryice/ChatGPT voices are an open user decision
  (`progress/CURRENT_STATE.md`).

## Casting boundary

Do not request changes to the script-writing process to add provider voice IDs.
An existing draft may be indexed to review casting; this is not narrative
approval and does not authorize production audio. Shared role → voice mappings
live only in `voice_cast.json`, not per-line script fields. Studio shows this
join. Three distinct user acts: approve sample batch, approve casting, approve
production take. After script/cast approval, dry-run and report exact line/job
scope, then wait for an explicit production render request. Never infer it
from approval of a shortlist. Stable catalog includes fable/nova; ridge/reef
are API-labelled female, not verified audible gender. Listen before claiming.
