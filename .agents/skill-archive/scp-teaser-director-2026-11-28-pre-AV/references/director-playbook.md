# Director playbook

## Design

### User correction — 2026-11-28

The SCP-6820 opening about a weapon still running after erasure was rejected.
It previews the experiment's reported result and turns atmosphere into an
expository puzzle. Do not reuse “The record says it worked”, “So why is the
machine still running”, or the retained-copy explanation as this INTRO's hook.

The desired INTRO first creates awe, menace, mystery and oppressive scale.
Prefer testing picture/music/SFX alone; silence from the narrator is a valid
finished choice, not missing script. Dialogue, when genuinely useful, should
be suggestive and performance-led, not an essay summary or explicit rhetorical
question by default. No ban on dialogue or on other topic-specific forms.

For this SCP, build anticipation up to a threshold, not a sequence showing
erasure followed by continuing operation. A metallic chamber, red light or
machine rhythm can foreshadow intent without describing the outcome. Distinguish
illustrative cinematic staging from article events; a cool invented shot is not
canon. Avoid replacing exposition with an arbitrary monster growl.

An intro can make the viewer feel the story before explaining its argument.
Atmosphere is purposeful when its images, scale and sound belong to this
particular episode. Do not replace a cinematic treatment with an essay diagram.
First write an easy-to-picture viewing description; then supply edit details.

Research the subject's own imagery, conceptual mechanism, scale, emotional
stakes and useful non-spoiler clues before choosing a form. Consult additional
relevant creative references when they help, without copying their distinctive
execution. Explain the link from source idea to creative decision. SCP-6747's
music-led symbolism and SCP-6659's voice takeover are reference lessons, not
an exhaustive menu. Seek a different grammar when the new SCP warrants one.

For each concept, ask: what does the viewer learn or suspect about this SCP,
and what detail will they recognize differently after the episode? Plant
source-grounded clues or clearly labeled adaptation, not arbitrary mystery.
Do not explain the twist in the intro just to prove its relevance.

The following are possibilities, not mandatory visual grammars for a series:

| Topic | Visual grammar | Sound idea | Avoid |
|---|---|---|---|
| SCP-6820, current user direction | colossal machine, industrial mass, red light | machinery that begins to resemble a voice | reducing the opening to forms and labels |
| SCP-6488, user's contrasting example | spider/web imagery, technological green | branching signals and controlled digital textures | treating this as SCP-6820 recolored |
| Institutional investigation, when appropriate | orderly forms contradicting their own results | procedure-like pulse losing synchronization | making paperwork the default for all ADMONITION |
| Memory/antimemetics | repeated framing with a missing mark or name | recurring sound with an absent expected beat | universal glitch preset |
| Department briefing | one task, one human consequence, one case | work-specific Foley and restrained bed | organizational chart before a reason to care |
| Dialogue-led episode | one verified consequential line and a response gap | clean dialogue before ambience | unreadable transcript wall |

These are editorial metaphors, not claims that any particular SCP contains
the depicted event. Label invented documents/visuals as illustrative in the
production notes and, where necessary for audience clarity, on screen.

Optional 22-second composition, not the channel's fixed intro format:

- 0-4: specific image/problem, not generic branding.
- 4-9: evidence fragment or narrator's question.
- 9-15: second image contradicts the first.
- 15-19: title; do not add an unrelated second promise.
- 19-22: music drops and the first explanatory sentence begins.

A cold open may precede this; do not repeat its information. A shorter version
should preserve the question and cut redundant texture, not simply speed up
every shot. Reserve branded text for where it belongs, not as a mandatory
recitation at the start of every episode.

## Sound

Describe musical attributes: sparse pulse, restrained strings, low midrange
drone, tension without melodic resolution. Do not ask for an imitation of a
specific composer or treat a famous score as licensed.

Use a sound motif that means something in the argument. A paper tear, a
missing keystroke or a stopped ventilation hum can replace a generic impact.
Keep dialogue intelligible on phone speakers. Duck against actual recordings,
not fixed volume percentages. Do not instruct a drop "to 0" when you mean
silence: 0 dB gain is not mute.

Starting engineering targets, not platform mandates: speech-led final mix
around -16 to -14 LUFS integrated, true peak no higher than -1 dBTP, verified
with a meter if available. Low-frequency-only tension must have an audible
midrange layer. Avoid painful hiss spikes and sudden excessive level jumps.

## CapCut handoff

Record installed CapCut version before providing exact UI paths. Interface,
effects and export controls vary by platform/version; never invent a menu.
Give operation-based instructions when the UI has not been inspected:

1. Use the main project's frame rate; convert second boundaries to frames.
2. Import rights-checked assets, voice takes and sound files.
3. Arrange a base visual layer, image/text overlays, narration/dialogue,
   music and separate SFX layers as supported by the installed editor.
4. For stills, use restrained scale/position keyframes or split an asset into
   foreground/background if justified. Prefer a moving light/shadow or
   document change over repetitive zooms on every shot.
5. Align cuts to meaningful sound events; silence is allowed. Keep title
   inside phone-safe margins and test at actual playback size.
6. Set speech levels, then mix music/SFX around speech. Listen in mono and
   on headphones and phone speakers.
7. Keep an editable duplicate or reusable project; do not promise that a
   desktop app has a "My Templates" export path.
8. Render a review cut if available, check first/last frames and transitions.
   State plainly when CapCut/rendering has not been tested.

Retain editable source files and a shotlist. A baked intro export is convenient,
but do not discard the ability to revise the title, rights or sound mix.

---

## Voice Takeover (kỹ thuật giọng thực thể)

Áp dụng khi SCP có yếu tố "thực thể lấn át con người". Chi tiết đầy đủ
trong `intro-reference-library.md`. Tóm tắt kỹ thuật:

- Cùng một nguồn voice (Aryice Voice), hai layer xử lý khác nhau
- Layer A (Giọng Người): không hiệu ứng, tự nhiên
- Layer B (Giọng Thực Thể): reverb lớn, pitch shift xuống, stacking 2-3 bản
  lệch nhau vài ms, distortion nhẹ ở tần số thấp
- Volume automation: Layer A 100%→gần 0, Layer B gần 0→gần 100% qua các câu
- Thu dry take trước — xử lý trong timeline, KHÔNG xử lý trực tiếp trên take gốc
- Khoảng lặng trong kịch bản = cắt timeline, không phải instruction TTS

Chỉ dùng khi phù hợp với SCP. Không áp dụng mặc định cho mọi INTRO.

## Art Direction Framework

Trước khi chọn bất kỳ yếu tố thị giác/âm thanh nào, trả lời 4 câu hỏi:
1. Cơ chế đặc biệt của SCP này là gì?
2. Quy mô của nó: cá nhân / tổ chức / vũ trụ?
3. Cảm xúc cốt lõi viewer cần có trước khi hiểu rõ?
4. Hình ảnh nào từ chính SCP có thể dùng làm visual motif?

Xem bảng ví dụ đã xác nhận trong `intro-reference-library.md`.
