# Voice library: listening notes and recurring characters

Cross-episode memory for `scp-voice-caster`. Only write what the **user heard**
(date, episode, line used). Do not write guesses. Catalog impressions live in
`.agents/skills/scp-voice-caster/references/voice-catalog.md`.

## Defaults

| Role | Voice | Since | Notes |
|---|---|---|---|
| NARRATOR | `orbit` | 2026-11-28 | Default for all episodes; recastable (user, 2026-11-29) |

## Listening notes per voice

| Voice | Date | Episode / line | User impression (age, weight, clarity, emotion range, long-line stability) |
|---|---|---|---|
| `orbit` | | | |
| `fathom` | | | |

| ElevenLabs `J64VNrjLE6uKFBKlxfSJ` Cate - Resonant, Deep and Elegant | 2026-12-08 | SCP-6820 O5-3 (Sophia); P05-M33-001 `[frustrated]`, P05-M35-002 `[firm]` | User chọn trong 4 (Cate/Jane/Annie K/Victoria); tag đạt. Cast ROLE_O5_3 |
| ElevenLabs `L1aJrPa7pLJEyYlh3Ilq` Oliver - Clean, British and Steady | 2026-12-08 | SCP-6820 O5-7; P05-M32-002 `[serious]` | User chọn trong 4 (Oliver/Sully/David/Thaddeus); tag đạt. Cast ROLE_O5_7 |
| ElevenLabs `2ajXGJNYBR0iNHpS4VZb` Rob - Tough & Calloused | 2026-12-08 | SCP-6820 O5-10; P05-M34-005 `[nervous]` | User chọn Rob thay đề xuất Michael (Michael/Adam/Jerry B./Rob); tag đạt. Cast ROLE_O5_10 |
| ElevenLabs `eaNNqnkhfRYVtX7U7VLj` Clara - Emotional, Dramatic and Polished | 2026-12-08 | SCP-6820 O5-12; P05-M33-007 `[panicked]` | User chọn trong 3 (Clara/Natasha/Tamsin); tag đạt. Cast ROLE_O5_12 |
| ElevenLabs `Vs5CmVCVJwW4odQS2pVf` Branok - Evil & Villainous | 2026-12-12 | SCP-6820 ROLE_ENTITY (6820-A / 682); P06-M39-014 `[slowly]`, P06-M39-002 `[slowly]`, P06-M44-015 `[whispers]` | User chọn trong 6 (Branok/Mortimer/Saurom/Obsidian/Whispered Truths/Lord Nyx), so riêng với Lord Nyx (khàn nhưng tiếng khàn lấp mọi khoảng lặng): "Branok, log thêm khàn khi dựng". Có ngừng tự nhiên ở chỗ xuống dòng thơ. Cast ROLE_ENTITY |

## Recurring Foundation characters (ElevenLabs, from SCP-6820)

O5-3 (Sophia) = Cate; O5-7 = Oliver; O5-10 = Rob; O5-12 = Clara (eleven_v4). Reuse if these Overseers return. Gender of O5-7/10/12 is a creative choice (source silent), user-approved 2026-12-08.

(Audition files from 2026-11-28 exist for `orbit` and `fathom` on SCP-6820
P01-M07-002 in `production/SCP-6820/voice/auditions/ROLE_GEARS/`. These were
made as a tool test and have not been listened to yet.)

## CapCut voice presets

Rules: `scp-voice-caster` skill, "CapCut voice presets". Only what the user
reports. No preset = the voice is used as rendered.

Machine-readable copy: `production/character_voice_fx.json` (resource ids,
context filters, loudness). `tools/capcut` builders read it, so a returning
character gets the same preset automatically. Keep both in sync.

Order when a character has a preset and a context filter: **voice changer →
filter (e.g. rec-room-E) → loudness**. A voice character re-synthesises the
voice, so a filter applied before it is lost (user, 2026-12-01). Put voice
changers only on speech-only clips; on long silent stretches David invents noise.

**Superseded 2026-12-02 by Lo-Fi (CapCut), which stacks with David in one pass; kept for rec-room-E only.** **Reminder: PHMD (David + rec-room-E).** rec-room-E is **not a CapCut effect**: it is an
ffmpeg chain made in this project and baked into the audio file. It cannot be added
inside CapCut, so the order is:
1. David on each PHMD clip (CapCut: Voice changer → Voice characters → David); the
   builder attaches it automatically in pass 1.
2. Play the PHMD lines once so CapCut renders David; quit CapCut (⌘Q).
3. Ask Claude for pass 2 (`VC_FROM_DRAFT=<draft name>`): harvest the David render, apply
   rec-room-E and −13.5 LUFS. PHMD then carries no voice changer in the new draft.

| Character (continuity) | Role ID | Episode | Aryice voice | CapCut preset (group) | Slider values | Sample / line | Date | Verdict and user note |
|---|---|---|---|---|---|---|---|---|
| Placeholder (PHMD; source: Place H., M.D., Ph.D.) | ROLE_PHMD | SCP-6820 | orbit (same as narrator) | David (Voice characters) + Lo-Fi (Voice filters) in recordings | David: none reported; Lo-Fi strength 40 (50 until 2026-12-04); clip volume +8 dB | P01 PHMD lines (M05-007, M07-011, M09-006) | 2026-12-01 | Kept by user to separate PHMD from narrator. Combine with rec-room-E in recorded scenes |

## Context filters

| ID | Use when | Chain / level | Approved |
|---|---|---|---|
| capcut-glitchy-100 (**default** for red notes, user 2026-12-04) | Chữ đỏ: lời SCP-6820-A chen vào (Suffer, Anguish, Witness, Despair, Mutual). Mỗi chữ một clip trên track riêng | CapCut Voice filters → **Glitchy**, strength 100, resource 7665993783284190471; clip gain đưa mỗi chữ về −13.5 LUFS trước filter (user đặt tay H01 +3,0 dB, H03 +1,05 dB). Builder P03 áp cho cả 5 chữ | user 2026-12-04, SCP-6820 V01-r16 (làm trên P03-H01-suffer) |
| capcut-distorted-60-40 | SCP-6820-A nói thành câu (ROLE_ENTITY, giọng Branok): "You are… disgusting…" ở log Addendum B và cả bài thơ RESULT (P06) | CapCut Voice filters → **Distorted**, pitch 60, timbre 40, resource 7021052602091573761; câu log bỏ Lo-Fi; thơ: vang nhẹ nướng sẵn rồi Distorted | user 2026-12-13, SCP-6820 V01-r30 (user tự áp trong CapCut, "khàn: 0" cho bản nướng) |
| capcut-lofi-40 (**default** for recordings, user 2026-12-04) | Character lines inside a recording/transcript. Never on narrator | CapCut Voice filters → **Lo-Fi**, strength 40, resource 7025484400313766402; plain stem −13.5 LUFS + clip volume 0 dB (PHMD +8). Stacks with David on the same clip. Builder applies it to every role clip in P01 and P02 | user 2026-12-04, SCP-6820 V01-r11 (lowered from 50 after hearing Gears) |
| capcut-lofi-50 (superseded 2026-12-04 by capcut-lofi-40) | Character lines inside a recording/transcript. Never on narrator | CapCut Voice filters → **Lo-Fi**, strength 50, resource 7025484400313766402; plain stem −13.5 LUFS + clip volume 0 dB (PHMD +8), user 2026-12-02 final P01. Stacks with David on the same clip | user 2026-12-02, SCP-6820 P01 v9 |
| rec-room-E | Character lines inside a recording/transcript. Never on narrator | `character_voice_fx.json` → `filters.rec-room-E`; roles −13.5 LUFS, narrator −14 | user 2026-12-01, SCP-6820 P01 (picked from samples A–G) |

## Recurring characters registry

Reuse the approved voice when a character returns, unless the continuity
differs. Record changes with a reason.

| Character (continuity) | Role ID used | Voice | Episode approved | Notes |
|---|---|---|---|---|
| Placeholder (PHMD; source: Place H., M.D., Ph.D.) | ROLE_PHMD | orbit + CapCut David | SCP-6820 (2026-12-01) | Shares narrator voice; David keeps him distinct |
