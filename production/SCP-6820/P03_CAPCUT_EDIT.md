# CapCut edit plan: SCP-6820 / P03 (M20–M24, File 2) / v2.3

Build approval: user-approved / chat 2026-12-04 sau r17: "Gạch nối: bỏ ở thẻ tóm tắt" (v2.3); sau r16: "Duyệt … apply filter voice cho các chữ như Suffer … RAGE STAGE at 30:19 must be red color" (v2.2); sau r15: "29:39,9 … ảnh phải zoom … RAGE STAGE … dùng chữ capcut … 27:49,4 nhạc nhỏ thêm 15%" (v2.1); v2: "1. OK"; v1: ("Duyệt P03 edit | giọng chữ đỏ: b | nhạc: a")

## Thay đổi v2 (2026-12-04, sau r13)

- Câu OVERKILL viết lại (K2) + câu mới `P03-M21-011`; M22 viết lại (W1): bỏ `P03-M22-011` "Recent footage…" và bỏ 2,5 s lặng sau "Witness.".
- Cú lộ OVERKILL (trang `capcut/P03_overkill_review.html`, user chốt v2): thẻ ANTIKILL trên nền cỗ máy cầu bình thường `IMG-M04-03` → dấu DEPRECATED **đè lên tên** ở chữ "deprecated" → tối dần sau "a new name" → đúng chữ "OVERKILL." cắt sang footage RAGE-STATE `CLIP-M22-01` + tiêu đề `PROJECT OVERKILL` (hình duyệt `P03_overkill_preview/P03-overkill-title.jpg`), chớp trắng 0,12 s; **chèn 1,8 s lặng** sau "OVERKILL."; nhạc **M1** + hit **H1 nhỏ** (X2).
- M22: `SFX-P03-ARC` bỏ, thay bằng nền trầm `AMB-P03-M22-BED` (C14).
- Đối xứng P01: thẻ ANTIKILL toàn màn hình cùng nền `IMG-M04-03` (xem `P01_CAPCUT_EDIT.md` C6 v2).

## Thay đổi v2.3 (2026-12-04, sau r17)

- Thẻ tóm tắt M22-012: "RAGE STATE" không gạch nối (đồng bộ với chữ nhấn ở điểm cắt). Chú thích H03 giữ "RAGE-STATE" vì trích nguyên văn.

## Thay đổi v2.2 (2026-12-04, sau r16)

- Voice filter Glitchy 100 cho mọi chữ đỏ; RAGE-STATE đỏ trong chú thích H03 (giữ gạch nối vì là chú thích trích nguồn).

## Thay đổi v2.1 (2026-12-04, sau r15, user yêu cầu)

- Chữ đỏ H01, H02, H04: ảnh nền tối có **Zoom In** như các ảnh khác (r15 đứng yên).
- Chữ "RAGE-STATE" / "RAGE-STATE EVENT" trên màn hình ở điểm cắt: **chữ CapCut** (không còn ảnh PNG), **không gạch nối**: "RAGE STATE", "RAGE STATE EVENT", hiệu ứng vào Typewriter. User tự chỉnh trong CapCut rồi báo để builder học theo.
- Chữ đỏ: voice filter **Glitchy 100** cho cả 5 chữ (user làm mẫu trên H01 trong r16). Chú thích H03 "SCP-6820, Section A in RAGE-STATE." có chữ **RAGE-STATE màu đỏ** (user r16).
- Nhạc OVERKILL (`MUS-INTRO`) nhỏ hơn **15 %** (×0,85 ≈ −1,4 dB), giữ nguyên duck/dip.

## Đầu vào đã duyệt

- Kịch bản: `scripts-en/SCP-6820/part03-review.md` (duyệt 2026-12-04), 66 câu NARRATOR.
- Voice: 66 câu; M21-003 t02 + M21-011 t01 user duyệt 2026-12-04; M22-009 t02 user duyệt 2026-12-04 ("nghe rõ cả RAGE và STATE"). Timeline `data/timeline/part03.json` build lại 2026-12-04 (08:56,40, sha d2aee2d0e728).
- Kế hoạch hình 45 nhịp: `SCENE_ASSET_MAP.md` mục "P03 — Chuẩn bị hình và âm thanh" (user duyệt 2026-12-04).
- Ảnh AI giữ: `IMG-M20-01`, `IMG-M21-01`, `IMG-M21-02`, `IMG-M22-01…03`, `IMG-M23-01`, `IMG-M23-02`, `IMG-M24-01`, `IMG-M24-02`. Clip wiki cleared: `CLIP-M21-01`, `CLIP-M22-01`. Ảnh dùng lại: `IMG-M04-01/02/03`, `IMG-M05-01/02`, `IMG-M10-01`, `IMG-M11-02`, `IMG-M16-01/02/03/04`, `IMG-M18-01`, `IMG-M19-02`, `IMG-INTRO-02/05`.
- Âm thanh (trang `capcut/P03_sfx_review.html`, v4 OK): `AMB-P03-MACHINE`, `SFX-P03-ALARM`, `SFX-P03-REDNOTE`. Bỏ STAMP/VALVE/ACID/CORRUPT/ERROR/SUBHIT, **ARC (v2)**. Thêm v2: `AMB-P03-M22-BED` (trang `P03_bed_review.html`, C14), `SFX-P03-OVERKILL-HIT` (#788) và nhạc `MUS-INTRO` (trang `P03_overkill_review.html`).

## Quyết định dựng

**Chữ đỏ (H01–H05; cách này áp cho cả 13 chữ đỏ của tập, user OK v4 2026-12-04):**
- H01–H04: giọng câu trước giữ tới hết "rage" rồi **bị cắt** ("rage—", cắt kiểu B), fade 0,04 s. Điểm cắt đo theo năng lượng trên audio mới (sha d2aee2d0e728), ghi thành độ lệch so với cuối câu trước và gắn take; H03 đo trên M22-009 t02 (mốc cũ v1 không còn đúng). Phần giọng bị bỏ ("state", "state event") không đặt vào timeline.
- `SFX-P03-REDNOTE` vào 0,03 s trước điểm cắt, khoảng −23 LUFS, tắt hẳn sau ~0,37 s. Chữ đỏ đọc vào +0,30 s sau điểm cắt.
- H05 "Mutual.": không cắt (đứng sau "It must be destroyed."), sting vào 0,30 s trước chữ; không SUBHIT, không thêm lặng.
- Hình: lớp chữ RAGE-STATE đỏ `#C72E33` hiện khi giọng tới "rage", `Color Glitch 2` 0,4 s tại điểm cắt, chữ biến thành chữ ghi chú (đỏ, chữ thường). Chữ ghi chú giữ tới hết câu chữ đỏ + 0,3 s.
- **Hiệu ứng giọng chữ đỏ: user chọn (b) voice effect CapCut.** Builder đặt chữ đỏ thành clip riêng trên track `rednote` (giọng sạch); user tự áp effect trong CapCut theo mốc builder báo, nghe thử, báo tên + tham số → ghi vào `character_voice_fx.json`, lấy template (§5 skill dựng) và dựng lại để builder tự áp. **Đã chốt (r16, user 2026-12-04): CapCut Voice filters → Glitchy, strength 100** (`capcut-glitchy-100`, context `red_note`), cả 5 chữ trên track `P03 Chữ đỏ (Glitchy)`; clip gain đưa mỗi chữ về −13,5 LUFS trước filter (user đặt tay H01 +3,0 dB, H03 +1,05 dB).

**Dịch thời gian trong part (builder ghi thành dữ liệu SHIFTS như P01; SRT theo cùng):**
- H01–H04: bỏ đoạn từ điểm cắt tới đầu chữ đỏ, rồi chèn 0,30 s → mọi thứ sau đó sớm hơn khoảng 0,4–1,0 s mỗi chỗ.
- Sau "OVERKILL." (P03-M21-003, trước P03-M21-011) chèn **1,8 s lặng**: tiêu đề + footage + nhạc chạy một mình.
- ~~Sau "Witness." chèn 2,5 s lặng~~ — bỏ ở v2 (user: nghe kỳ).
- Mọi điểm đặt hình/tiếng theo line ID (`timeline_times`), không theo mốc giây.

**Mức âm (v3/v4 đã nghe):** narrator −14 LUFS sạch (không filter). `SFX-P03-ALARM` khoảng −38 LUFS, fade vào 0,6 s, ra 1 s. `AMB-P03-M22-BED` khoảng −30 LUFS dưới footage M22 (P03-M22-009 → hết chữ đỏ H03), fade vào/ra 1 s. **Cú OVERKILL (X2, mức so với narrator, như bản nghe thử):** `MUS-INTRO` từ ~27,2 s, nhịp nện rơi đúng chữ "OVERKILL.", fade vào 1,2 s trước đó; nhạc ≈ narrator +1,8 LU trong khoảng lặng (r16: nhỏ hơn 15 %, −1,4 dB, user), **lùi 6 dB trong chữ OVERKILL** rồi lên lại 0,35 s, hạ −11 dB khi P03-M21-011 vào, fade ra 1,2 s ở cuối M21-011. `SFX-P03-OVERKILL-HIT` ≈ narrator −12 LU (tích hợp cả file), impact đúng chữ. Trong chữ OVERKILL nền nhỏ hơn giọng ~7,5 dB (đã đo). `AMB-P03-MACHINE` khoảng −42 LUFS (lặp), vào ở P03-M21-001, **cắt hẳn** ở P03-M24-013.

**Hình:** L1 chuyển động trên mọi ảnh tĩnh (Zoom In/Out/Pan, đổi hướng giữa hai ảnh liền nhau); L2 lớp nhìn cả tập như V01. Thẻ chữ nền `#060001`, viền `#941618`, sans; **monospace chỉ ở trang bị xâm nhập M24-013…016**. Clip wiki 960×540 upscale lên 1080p, grade về tông tập; CLIP-M22-01 (4,8 s) làm chậm 70% + lặp để phủ nhịp.

**Nhạc:** P03 không nhạc (user) **trừ cú lộ OVERKILL** (v2, user chọn M1 = `MUS-INTRO`). Cột Music = `None: không nhạc (user)` ở các nhịp khác.

## Placement table

| Beat | From | To | Visual | Voice | SFX / Ambience | Music | VFX | Purpose |
|---|---|---|---|---|---|---|---|---|
| M20-001 | START | P03-M20-001@It opens the way | main:P03-file2.jpg | audio:part03.NARRATOR.-14.st.wav | None: mở File 2 trong lặng | None: không nhạc (user) | None: Zoom In chậm | IMG-M20-01; hồ sơ File 2 bìa đen, không ngày, không tác giả |
| M20-001b | P03-M20-001@It opens the way | P03-M20-002 | main:P03-card-class-old.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ, lặng | None: không nhạc (user) | None: Fade 0,35 s | Thẻ thanh phân loại cũ (CLEARANCE 4 · THAUMIEL · DRYGIONI · EKHI · CAUTION) như File 1 |
| M20-002 | P03-M20-002 | P03-M20-003 | main:P03-card-level.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | None: đổi số bằng cắt | Thẻ `LEVEL 4 → LEVEL 6` |
| M20-003 | P03-M20-003 | P03-M20-004@Drygioni | main:P03-card-class-thaumiel.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | None: nhãn THAUMIEL sáng, còn lại mờ | Nhãn duy nhất không đổi |
| M20-004 | P03-M20-004@Drygioni | P03-M20-004@In its place stands Apollyon | main:P03-card-class-drygioni.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | None: nhãn DRYGIONI sáng | Nhãn sắp bị thay |
| M20-004b | P03-M20-004@In its place stands Apollyon | P03-M20-005 | main:P03-card-class-apollyon.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | fx:Color Glitch 2 | Drygioni glitch đổi thành APOLLYON (đỏ), 0,4 s đầu beat |
| M20-005 | P03-M20-005 | P03-M20-006 | main:P03-card-class-amida.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | fx:Color Glitch 2 | EKHI → AMIDA (đỏ) |
| M20-006 | P03-M20-006 | P03-M20-007 | main:P03-card-class-critical.png | audio:part03.NARRATOR.-14.st.wav | None: thẻ chữ | None: không nhạc (user) | fx:Color Glitch 2 | CAUTION → CRITICAL (đỏ); đủ thanh mới |
| M20-007 | P03-M20-007 | P03-M21-001 | main:P03-shaft.jpg | audio:part03.NARRATOR.-14.st.wav | None: nền máy vào ở beat sau | None: không nhạc (user) | None: Zoom In chậm | IMG-M04-01; "something no one can hold" |
| M21-001 | P03-M21-001 | P03-M21-002@Nothing the Foundation has | main:P03-core.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-M04-03 toàn lõi; nền máy fade vào 2 s |
| M21-002 | P03-M21-002@Nothing the Foundation has | P03-M21-003 | main:P03-shell.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Right | IMG-M16-04; không tắt được, chỉ làm hỏng tạm |
| M21-003 | P03-M21-003 | P03-M21-003@OVERKILL | main:P03-card-antikill.png; over:P03-stamp-deprecated.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user); MUS-INTRO fade vào 1,2 s trước chữ OVERKILL | None: thẻ fade vào 0,6 s; dấu hiện bằng cắt, không SFX; thẻ tối dần 0,45 s sau "a new name" | Thẻ `PROJECT ANTIKILL` trên nền `IMG-M04-03` cỗ máy cầu bình thường (tối + lạnh). Dấu đỏ `DEPRECATED` nền tối **đè lên tên** (tên mờ 50%, user v2) hiện đúng chữ "deprecated" = đầu câu +2,53 s (đo trên take t02, như điểm cắt chữ đỏ; subtitle cue không tách được tới từ) |
| M21-003c | P03-M21-003@OVERKILL | P03-M21-011 | main:P03-card-antikill.png; main:P03-ragestate.mp4; over:P03-overkill-title.png | audio:part03.NARRATOR.-14.st.wav | audio:SFX-P03-OVERKILL-HIT.wav; audio:AMB-P03-MACHINE.wav | audio:MUS-INTRO-overkill.wav | None: chớp trắng 0,12 s (lớp trắng mờ dần); tiêu đề punch-in nhẹ (keyframe scale 1,06 → 1) | Thẻ ANTIKILL (đã tối) giữ tới chữ; cắt đúng chữ "OVERKILL." = cue +0,23 s (đo trên t02): footage RAGE-STATE `CLIP-M22-01` tối 60% + `PROJECT OVERKILL` trắng glow; sau chữ **chèn 1,8 s lặng** (insert). Nhạc `MUS-INTRO` từ ~27,2 s, lùi 6 dB trong chữ |
| M21-011 | P03-M21-011 | P03-M21-004 | main:P03-ragestate.mp4 | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | audio:MUS-INTRO-overkill.wav | None: tiêu đề + lớp tối fade ra 0,8 s, bắt đầu 0,8 s sau khi câu vào; Fade Out clip 0,5 s cuối | Đội ANTIKILL chuyển sang OVERKILL, tài nguyên gần như vô hạn; footage chạy tiếp; nhạc hạ −11 dB, fade ra 1,2 s cuối câu |
| M21-004 | P03-M21-004 | P03-M21-005 | main:P03-vault.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M18-01; chỉ người cần biết |
| M21-005 | P03-M21-005 | P03-M21-006 | main:P03-sinks.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out chậm | IMG-M21-01; dãy 13 sink |
| M21-006 | P03-M21-006 | P03-M21-006@The file shows one of them | main:P03-sink.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-INTRO-05; Section B là "bàn tay" |
| M21-006b | P03-M21-006@The file shows one of them | P03-M21-007 | main:P03-phgos-mk2.mp4; over:P03-cap-mk2.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: clip tự chuyển động | CLIP-M21-01 (syuzhet, CC BY-SA); chú thích "PH-GOS Mk. II" |
| M21-007 | P03-M21-007 | P03-M21-008 | main:P03-repair.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Left | IMG-M21-02; đội OVERKILL sửa tại chỗ |
| M21-008 | P03-M21-008 | P03-M21-009 | main:P03-datahall.jpg; over:P03-cap-delta.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-INTRO-02; chữ "EXTRA-UNIVERSAL BACKUP MECHANISM DELTA" từ @Extra-Universal Backup |
| M21-009 | P03-M21-009 | P03-M21-010 | main:P03-logs.jpg; over:P03-cap-further.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: cắt cứng, không glitch (glitch dành cho vạch ẩn và chữ đỏ) | IMG-M16-03; chữ "Further." |
| M21-010 | P03-M21-010 | P03-M22-001 | main:P03-sink-wide.jpg; over:P03-cap-18weeks.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-INTRO-05 crop khác; chữ "≤ 18 WEEKS" từ @The limit it gives |
| M22-001 | P03-M22-001 | P03-M22-002 | main:P03-sinks-dim.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: keyframe tối dần 2 s | IMG-M21-01 tối hơn; nếu các Sink hỏng |
| M22-002 | P03-M22-002 | P03-M22-002@They must not provoke | main:P03-abandon.jpg | audio:part03.NARRATOR.-14.st.wav | audio:SFX-P03-ALARM.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M22-01; báo động xa −38 LUFS (user v3) |
| M22-H01 | P03-M22-002@They must not provoke | P03-M22-004 | main:P03-abandon-dark.jpg; text:RAGE STATE; text:suffer | audio:part03.NARRATOR.-14.st.wav; audio:P03-H01-suffer.wav | audio:SFX-P03-REDNOTE.wav; audio:SFX-P03-ALARM.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Color Glitch 2 | Zoom In ảnh nền (r16); chữ CapCut "RAGE STATE" (Typewriter) từ "rage" tới điểm cắt (r16). Chữ đỏ H01: cắt "rage—" 03:08,12, sting, "Suffer." +0,30 s; báo động fade ra trước điểm cắt |
| M22-004 | P03-M22-004 | P03-M22-004@and the node is flooded | main:P03-valve.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M22-02; không SFX van (user bỏ) |
| M22-004b | P03-M22-004@and the node is flooded | P03-M22-005 | main:P03-acid.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In chậm | IMG-M22-03; không SFX axit (user bỏ) |
| M22-005 | P03-M22-005 | P03-M22-006 | main:P03-repair-close.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Right | IMG-M21-02 crop; dựng lại Sink trong khoảng ngập |
| M22-006 | P03-M22-006 | P03-M22-006@before the next RAGE-STATE | main:P03-acid-close.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-M22-03 crop; dùng thưa |
| M22-H02 | P03-M22-006@before the next RAGE-STATE | P03-M22-008 | main:P03-acid-dark.jpg; text:RAGE STATE; text:anguish | audio:part03.NARRATOR.-14.st.wav; audio:P03-H02-anguish.wav | audio:SFX-P03-REDNOTE.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Color Glitch 2 | Zoom In ảnh nền (r16); chữ CapCut "RAGE STATE" (Typewriter) (r16). Chữ đỏ H02: cắt "rage—" 03:38,76, "Anguish." (take 3) |
| M22-008 | P03-M22-008 | P03-M22-009 | main:P03-core-seams.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M04-03 cận khe đỏ; máy giữ điều nó học |
| M22-009 | P03-M22-009 | P03-M22-009@Its caption reads | main:P03-ragestate.mp4 | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: clip làm chậm 70% | CLIP-M22-01 (syuzhet, CC BY-SA); nền trầm C14 fade vào 1 s (thay ARC) |
| M22-H03 | P03-M22-009@Its caption reads | P03-M22-012 | main:P03-ragestate.mp4; over:P03-cap-caption.png; over:P03-note-witness.png | audio:part03.NARRATOR.-14.st.wav; audio:P03-H03-witness.wav | audio:SFX-P03-REDNOTE.wav; audio:AMB-P03-M22-BED.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Color Glitch 2 | Fade Out clip 0,5 s cuối. Chú thích "Section A, in RAGE-STATE." (RAGE-STATE đỏ, r17); cắt "rage—" (đo lại trên t02), "Witness."; **không còn lặng 2,5 s**; nền trầm fade ra 1 s |
| M22-012 | P03-M22-012 | P03-M23-001 | main:P03-card-recap.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: ba dòng hiện lần lượt theo lời | Thẻ: ba chữ RAGE STATE (không gạch nối, user r17), mỗi chữ có ghi chú đỏ suffer / anguish / witness; dòng cuối "Nothing here says who put them there." để trống |
| M23-001 | P03-M23-001 | P03-M23-002 | main:P03-grate.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M19-02; thứ đang sống dưới Site-01 |
| M23-002 | P03-M23-002 | P03-M23-003 | main:P03-auto.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out chậm | IMG-M23-01; cơ sở tự vận hành |
| M23-003 | P03-M23-003 | P03-M23-004 | main:P03-sink-b.jpg; over:P03-cap-class9.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Left | IMG-INTRO-05; chữ "CLASS 9 REALITY-BENDER" từ @and that alone ranks |
| M23-004 | P03-M23-004 | P03-M23-005 | main:P03-sectionD.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-INTRO-02 crop (Khu D, mô phỏng sáng tạo) |
| M23-005 | P03-M23-005 | P03-M23-006 | main:P03-noosphere.jpg; over:P03-dark-mass.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-M04-02 + khối tối mép khung như S20 P01; ngoài trí quyển |
| M23-006 | P03-M23-006 | P03-M23-007 | main:P03-noosphere-red.jpg; over:P03-dark-mass.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Vision Glitch | IMG-M04-02 vài hạt đỏ; glitch 0,4 s ở @By SCP-6820-A |
| M23-007 | P03-M23-007 | P03-M23-007@Her answer was careful | main:P03-meeting.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In; giảm bão hoà (hồi tưởng 2006) | IMG-M05-01 |
| M23-007b | P03-M23-007@Her answer was careful | P03-M23-008 | main:P03-genevieve.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M05-02; "As far as we understand it." |
| M23-008 | P03-M23-008 | P03-M23-009 | main:P03-card-question.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Fade 0,35 s | Thẻ "What was SCP-6820-A?" như câu hỏi File 1 |
| M23-009 | P03-M23-009 | P03-M23-010 | main:P03-memeplex.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In chậm | IMG-M23-02 thay ảnh memeplex của bài (không qua license) |
| M23-010 | P03-M23-010 | P03-M23-011 | main:P03-memeplex-slice.jpg; over:P03-quote-dense.png; over:P03-quote-lifedeath.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M23-02 crop; trích "an extremely dense thought", rồi "the difference between life and death" từ @it can be described |
| M23-011 | P03-M23-011 | P03-M23-012 | main:P03-noosphere-split.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Right | IMG-M04-02, nửa khung tối (sống / chết) |
| M23-012 | P03-M23-012 | P03-M23-013 | main:P03-card-list-0.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Thẻ danh sách trống + dòng "list not complete" |
| M23-013 | P03-M23-013 | P03-M23-014 | main:P03-card-list-1.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Mục 1 reversing entropy |
| M23-014 | P03-M23-014 | P03-M23-015 | main:P03-card-list-2.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Mục 2 physical properties of hatred |
| M23-015 | P03-M23-015 | P03-M23-015@The same acid | main:P03-card-list-3.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Mục 3 molecular structure of HCl |
| M23-015b | P03-M23-015@The same acid | P03-M23-016 | main:P03-acid-flash.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: cắt nhanh | IMG-M22-03; hồi gọi axit của quy trình |
| M23-016 | P03-M23-016 | P03-M23-017 | main:P03-card-list-4.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Mục 4 "adaptiveness" |
| M23-017 | P03-M23-017 | P03-M23-018 | main:P03-card-list-5.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: thẻ chữ | Mục 5 "vaguely-reptilian" + dòng "…" |
| M23-018 | P03-M23-018 | P03-M23-019 | main:P03-scan.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M16-01; mẫu giống bò sát (chỉ dữ liệu, không vẽ con vật) |
| M23-019 | P03-M23-019 | P03-M23-019@Here, hatred is one | main:P03-gears.jpg; over:P03-cap-inconclusive.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M16-02; chữ "INCONCLUSIVE" như P02 |
| M23-019b | P03-M23-019@Here, hatred is one | P03-M24-001 | main:P03-memeplex-dark.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-M23-02 tối; thù hận là chất liệu của nó |
| M24-001 | P03-M24-001 | P03-M24-002 | main:P03-archive.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M11-02; suốt lịch sử có một thân xác (không hình sinh vật) |
| M24-002 | P03-M24-002 | P03-M24-003 | main:P03-noosphere-split.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Pan Left | IMG-M04-02 nửa tối; ranh giới sống/chết |
| M24-003 | P03-M24-003 | P03-M24-004 | main:P03-noosphere-tear.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Vision Glitch | IMG-M04-02 bị xé một khoảng trống; glitch 0,5 s ở @tore it out |
| M24-004 | P03-M24-004 | P03-M24-005 | main:P03-core-bright.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M04-03 khe sáng hơn; thành con mồi |
| M24-005 | P03-M24-005 | P03-M24-006 | main:P03-noosphere-edge.jpg; over:P03-quote-predators.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom Out | IMG-M04-02 mép tối; trích "foreign ideatic predators" |
| M24-006 | P03-M24-006 | P03-M24-008 | main:P03-cables.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In chậm qua hai câu | IMG-M24-01; tải tính toán, khoảnh khắc yếu |
| M24-008 | P03-M24-008 | P03-M24-008@The file gives its name | main:P03-core-seams2.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In | IMG-M04-03 cận; nút trung tâm báo lỗi (không SFX lỗi, user) |
| M24-H04 | P03-M24-008@The file gives its name | P03-M24-010 | main:P03-core-seams2-dark.jpg; text:RAGE STATE EVENT; text:despair | audio:part03.NARRATOR.-14.st.wav; audio:P03-H04-despair.wav | audio:SFX-P03-REDNOTE.wav; audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:Color Glitch 2 | Zoom In ảnh nền (r16); chữ CapCut "RAGE STATE EVENT" (Typewriter) trên màn hình (r16); cắt "rage—" 07:53,62; "Despair." (take 3) |
| M24-010 | P03-M24-010 | P03-M24-011 | main:P03-warp.jpg; over:P03-quote-prejudicial.png | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: Zoom In chậm | IMG-M24-02; trích "directly prejudicial to life" từ @they are |
| M24-011 | P03-M24-011 | P03-M24-012 | main:P03-datahall-dead.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | fx:System Error | IMG-INTRO-02 đèn tắt dần (keyframe); System Error 0,6 s ở @Site One's secure database; không SFX (user bỏ) |
| M24-012 | P03-M24-012 | P03-M24-012@That is what the acid | main:P03-sinks.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: cắt nhanh | IMG-M21-01 |
| M24-012b | P03-M24-012@That is what the acid | P03-M24-013 | main:P03-acid.jpg | audio:part03.NARRATOR.-14.st.wav | audio:AMB-P03-MACHINE.wav | None: không nhạc (user) | None: cắt nhanh | IMG-M22-03; nền máy fade ra 1 s cuối beat |
| M24-013 | P03-M24-013 | P03-M24-014 | main:P03-page-1.png | audio:part03.NARRATOR.-14.st.wav | None: cắt hết nền từ đây | None: im lặng | None: khoảng cách chữ vỡ dần (2 lớp) | Thẻ trang hồ sơ: đoạn văn nguồn, một số từ chuyển monospace |
| M24-014 | P03-M24-014 | P03-M24-015 | main:P03-page-2.png | audio:part03.NARRATOR.-14.st.wav | None: lặng | None: im lặng | fx:Misaligned Glitch | Dòng monospace giãn chữ "When perceived at the correct angle…"; glitch 0,3 s đầu beat |
| M24-015 | P03-M24-015 | P03-M24-016 | main:P03-page-3.png | audio:part03.NARRATOR.-14.st.wav | None: lặng | None: im lặng | None: tĩnh | Trang, chừa lề phải |
| M24-016 | P03-M24-016 | P03-M24-017 | main:P03-page-4.png | audio:part03.NARRATOR.-14.st.wav | None: lặng | None: im lặng | None: tĩnh | "It must be destroyed." sát lề phải, monospace |
| M24-H05 | P03-M24-017 | P03-M24-018 | main:P03-black.png; text:mutual | audio:P03-H05-mutual.wav | audio:SFX-P03-REDNOTE.wav | None: im lặng | fx:Color Glitch 2 | Chữ đỏ H05 "mutual" ~0,8 s rồi đen; sting chung, không SUBHIT (user) |
| M24-018 | P03-M24-018 | END | main:P03-core-out.jpg | audio:part03.NARRATOR.-14.st.wav | None: lặng | None: im lặng | fx:Fade Out | IMG-M04-03 toàn lõi tối, Zoom Out; Fade Out 0,8 s cuối part |

## Quyết định đã chốt (2026-12-04)

1. Giọng chữ đỏ: (b) effect CapCut do user chọn sau khi thử trên bản dựng.
2. Nhạc P03: (a) không nhạc.

## Ghi chú sau duyệt

- 2026-12-13, ghi chú kỹ thuật (user xem V01-r30: "các text màu đỏ nơi 6820-A chèn vào cũng dùng chung font/size" của khổ thơ P06): chữ đỏ của SCP-6820-A giờ là lớp chữ CapCut, font JetBrainsMonoNL Bold II, cỡ 9, đậm, `#C72E33` (lấy từ draft r30). Ô Visual đổi `over:PXX-note-<chữ>.png` thành `text:<chữ>`. Chữ đỏ nằm trong ảnh chú thích (H03 "witness", chú thích footage, danh sách nhắc lại) vẽ cùng font đó trong ảnh.
