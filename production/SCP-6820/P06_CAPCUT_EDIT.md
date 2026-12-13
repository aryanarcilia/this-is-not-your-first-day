# CapCut edit plan: SCP-6820 / P06 (M37–M45, Addendum VI + tệp ẩn + log Addendum B; thơ làm kết) / v1

Build approval: user-approved / chat 2026-12-12 "Kế hoạch P06: duyệt" (Q1 nền M45, điểm vào nhạc: chờ bản nghe; tiếng gầm: bỏ cả hai câu thở còn tiếng người)

## Đầu vào đã duyệt

- Kịch bản: `scripts-en/SCP-6820/part06-review.md`. User "P06 duyệt" 2026-12-12, rồi "PA-B duyệt" (thơ làm kết). Thứ tự cảnh: M37 → M38 → M41 → M42 → M43 → M44 → M45 → M39. 62 câu (NARRATOR 38, ROLE_ENTITY 19, ROLE_GENEVIEVE 5), spine `data/script/part06.json`.
- Voice: 62/62 take duyệt (2026-12-12, câu cuối "duyệt M41-004"), `data/voice/part06.json`. ROLE_ENTITY = ElevenLabs Branok. Timeline `data/timeline/part06.json`, `voice/assembled/part06.wav` 07:25,39, phụ đề `subtitles/part06.en.srt` (135 cue).
- Kế hoạch hình, âm, nhạc: `SCENE_ASSET_MAP.md` mục "P06", user duyệt "Kế hoạch P06: duyệt (đủ 2), hatred: có hit" (2026-12-12).
- Ảnh AI giữ (2026-12-12): `IMG-M44-01` a02, `IMG-M44-02` a01. Ảnh wiki: `IMG-M42-W1` (Erasure.jpg, 500×333, chuỗi giấy phép ghi ở CREDITS).
- Dùng lại: `IMG-M16-04` (vỏ lõi), `IMG-M22-03` (axit), `IMG-M31-01` (buồng thang), `IMG-M34-04` (SCP-3125).
- Âm (trang `capcut/P06_sfx_review.html`, user chọn 2026-12-12):
  - `SFX-P06-CLICK` (TiếngĐộng C05);
  - `SFX-P06-LOOP-ERROR` (Mixkit #2951);
  - `SFX-P06-MIC` (Mixkit #2129);
  - `SFX-P06-SCREAM` (TiếngĐộng C05; hiệu ứng mic rè, giảm âm lượng);
  - nền buồng log = `AMB-P05-BUNKER` dùng lại;
  - SFX axit: user bỏ.
- Dùng lại: `SFX-P05-SIGNAL-LOSS`, `SFX-P03-REDNOTE`, `AMB-P03-M22-BED`, `SFX-REC-BEEP`, `SFX-INTRO-HEARTBEAT`, `SFX-P03-OVERKILL-HIT` (hit ở "hatred", user "có hit").
- **Tiếng gầm thay "(Incomprehensible)"** (user "roar A, bỏ tiếng người, chỉ giữ gầm; khi dựng thêm glitch"): ba file dẫn xuất từ `SFX-INTRO-TITLE-ROAR`, ở mức −8 dB so với file gốc:
  - `SFX-INTRO-TITLE-ROAR-P06-M44-006.wav`: chỉ gầm;
  - `SFX-INTRO-TITLE-ROAR-P06-M44-008.wav`: chỉ gầm;
  - `SFX-INTRO-TITLE-ROAR-P06-M44-012.wav`: "You are…" của Branok, rồi gầm.

  User nghe v3: "OK", nhưng còn tiếng người ở hai câu thở → thêm `SFX-INTRO-TITLE-ROAR-P06-M44-004.wav` và `-010.wav` (đuôi tiếng gầm), round v4 chờ nghe. Năm file này **thay** take ROLE_ENTITY của đúng năm câu đó; giọng Branok ở log chỉ còn "You are…" (M44-012) và "You are… disgusting…" (M44-015).
- Nhạc: `MUS-P02-IMPENDING` (*Impending Doom Film Trailer*, Doug Maxwell/Media Right Productions, YouTube Audio Library, không cần ghi công), cue P06-FINALE.

## Quyết định dựng (đề xuất, theo EDIT_LESSONS)

**Giọng.**
- **Narrator:** sạch, −14 LUFS như P01–P05.
- **H13 "Apotheosis.":** đọc như mọi chữ đỏ, Glitchy 100 trên clip narrator đó.
- **Log M44** (Genevieve 5 câu, thực thể 6 câu): bản ghi nên dùng **Lo-Fi 40**, theo luật EDIT_LESSONS §3.
  - Thực thể ở log được **thêm khàn** (user "log thêm khàn khi dựng"): Lo-Fi 40 cộng hiệu ứng giọng CapCut có độ méo/khàn (ứng viên: *Distorted*, *Megaphone* nhẹ, *Low battery*). Tôi sẽ thử và đưa 2 bản cho user nghe trước khi chốt.
  - Ba câu tiếng gầm: Lo-Fi 40 + **glitch âm thanh** (hiệu ứng giọng CapCut *Glitch* hoặc *Robot* nhẹ). Đồng thời trên hình, Misaligned Glitch 0,3 s đúng lúc gầm.
- **Thơ M39:** giọng Branok **sạch**, không Lo-Fi (không phải bản ghi), chỉ vang nhẹ (*Hall* hoặc *Room* thấp), −13,5 LUFS như các vai.

**Hình.**
- L1 chuyển động trên mọi ảnh tĩnh, L2 lớp nhìn cả tập.
- P06 chủ yếu là **chữ trên nền gần đen** `rgb(10,0,0)`. Thẻ nền `#060001`, viền `#941618`.
- Chữ font máy `<tt>` dùng monospace. Chữ đỏ và thơ dùng `#C72E33` monospace đậm.
- Mọi chữ người dùng có thể chỉnh là lớp chữ CapCut (`text:`).
- **Tệp 682 (M42–M43)** dùng giao diện khác hẳn: nền xám nhạt `#d9d6d0`, chữ đen, như "hồ sơ Foundation cũ". Sự đổi giao diện chính là tín hiệu "một tệp khác".
- **Ba chấm sáng (M44-019)** vẽ bằng 3 chấm trắng ngà nhỏ, mờ dần vào rồi nháy, đặt trong vùng tối của `IMG-M44-01`. Không mắt bò sát.
- Tên người nói (D4, 52 px) ở log: "Dr. Genevieve", "███-███" (đỏ, chữ méo như tên tàng hình P05).
- Tên SCP (76 px): "SCP-055", "SCP-079", "SCP-682", "SCP-3125".

**Âm (mức ghi ở ô Volume của clip; file chỉ cắt/lặp/fade; con số theo bản nghe đã chọn):**
- **Nền:**
  - M37–M43: `AMB-P03-M22-BED` khoảng −40 LUFS (dưới lời nói dài ⇒ thấp, theo luật §3). Tắt ở thẻ "Addendum B".
  - M44: `AMB-P05-BUNKER` khoảng −42 LUFS, từ thẻ Begin Log tới tiếng thét, tắt cụt cùng hình đen.
  - M45: im gần như hoàn toàn sau tiếng thét. **Đề xuất** `AMB-P03-M22-BED` −44 LUFS vào lại từ câu NOTICE (luật "khoảng lặng vẫn cần nền"), tắt ở khoảng nghỉ cao trào M39. **Cần user xác nhận (Q1).**
- **SFX ngắn:**
  - `SFX-P05-SIGNAL-LOSS`: nhiễu 0,6 s rồi tắt ở "data lost" (P06-M38-001), mức P05.
  - `SFX-P03-REDNOTE`: vào 0,30 s trước "Apotheosis.".
  - `SFX-P06-CLICK`: 0,6 s đầu file, ngay trước "Repulsive." (P06-M41-003), mức như bản nghe v1.
- **`SFX-P06-LOOP-ERROR`** (QĐ4): đặt trong khoảng chèn G1 sau "It must be destroyed as soon as possible." File 1,07 s, lặp 3–4 lần cho đủ 3,5 s, mỗi lần cắt ngắn dần theo nhịp 10 dòng chữ hiện nhanh dần. Dừng hẳn khi dòng 11 đứng yên.
- **SFX trong log:**
  - `SFX-P06-MIC` ở @"move it closer" (P06-M44-019).
  - `SFX-REDACTION-C10` ở chỗ "Doctor ███", đã có trong stem REDACTION.
  - `SFX-REC-BEEP` ở thẻ Begin Log và End Log.
- **`SFX-P06-SCREAM`:** một đoạn ~2 s của file tổng hợp ở @"Her screams fill the chamber" (P06-M44-016). Hiệu ứng mic rè (Lo-Fi 40 + *Distorted*/*Megaphone*). **Thấp hơn mức bản nghe 6 dB** (user: "giảm âm lượng để người nghe không giật mình"). Cắt cụt cùng hình đen.
- **Cao trào (M39):**
  - `MUS-P02-IMPENDING` vào từ **giây ~28 của bài** dưới "So here, at last…" (P06-M39-015), rất thấp (≈ −12 dB dưới giọng).
  - Khoảng nghỉ G2 gần im: nhạc giữ một tiếng trầm.
  - Nhạc dâng dưới 13 khổ, thấp hơn giọng khoảng 6 dB khi có lời (luật §3); dồn lên ở khổ 12–13 (phần 2:05–2:12 của bài).
  - **Cắt hẳn ngay trước "true".**
  - `SFX-INTRO-HEARTBEAT`: nhịp chậm từ G2 tới hết khổ 13, tắt cùng nhạc.
  - `SFX-P03-OVERKILL-HIT`: một cú duy nhất khi "hatred" hiện, để tự tắt (không cắt cụt, luật §3), thấp hơn đỉnh giọng 3 dB.

**Khoảng chèn (SHIFTS; builder dời các câu sau và SRT theo):**
- G1. Sau P06-M43-002 "It must be destroyed as soon as possible.": **+3,5 s** (11 dòng chữ + tiếng lỗi), rồi +1,0 s dòng 11 đứng yên. Tổng **+4,5 s**.
- G2. Sau P06-M39-015 "So here, at last…": **+2,5 s** gần im (user: "khoảng nghỉ trước đoạn thơ").
- G3. Trong P06-M39-014 (khổ cuối), cắt take tại các khoảng lặng có sẵn: **+0,5 s** trước "true", **+0,8 s** trước "hatred" (hai nhịp như ý user). Chữ trên hình theo đúng nhịp.
- G4. Sau P06-M44-006 và P06-M44-012: **+0,4 s** mỗi chỗ, vì tiếng gầm dài hơn take cũ 0,4–0,7 s. Không để gầm đè câu kế tiếp.
- G5. Sau "hatred": đen **2,5 s** (hit tự tắt), rồi thẻ "TERMINATION ATTEMPT" **3 s**, rồi **1,5 s** đuôi đen (Dark Fade).
- Tổng P06 ≈ 07:25 + ~16 s ≈ **07:41**.

**Mốc trên video đầy đủ (ước tính, P06 nối sau P05 ở 54:39,6 của V01-r28; chốt lại khi dựng):**

| Cảnh | Mốc |
|---|---|
| M37 | 54:39 |
| M38 | 55:15 |
| M41 | 55:31 |
| M42 | 55:42 |
| M43 | 56:08 |
| M44 | 58:24 |
| M45 | 59:54 |
| M39 (thơ) | ~1:00:34 |
| Hết video | ~1:02:21 |

## Placement table

| Beat | From | To | Visual | Voice | SFX / Ambience | Music | VFX | Purpose |
|---|---|---|---|---|---|---|---|---|
| M37-001 | START | P06-M37-002 | main:P06-card-addendum6.png; text:INTENTION: | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ fade vào 0,6 s, ~1,2 s trước giọng | Thẻ "ADDENDUM 6820.VI: Final Termination Attempt" trên nền `rgb(10,0,0)`; nhãn "INTENTION:" góc thẻ (E1.9, không đọc) |
| M37-002 | P06-M37-002 | P06-M37-003 | main:P06-black.png; text:SCP-055; main:P06-core-shell.jpg | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: chữ SCP-055 hiện rồi mờ ngay (như P05 M36); vỏ lõi Zoom In chậm | Tên SCP-055 76 px rồi tan; IMG-M16-04 tối từ @SCP-6820-A |
| M37-003 | P06-M37-003 | P06-M37-005 | main:P06-core-shell.jpg; text:utility function; text:+ 1 condition | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: Typewriter cho "+ 1 condition" ở @add a single condition | IMG-M16-04; dòng font máy "utility function" rồi gõ thêm điều kiện; M37-004 giữ hình |
| M37-005 | P06-M37-005 | P06-M38-001 | main:P06-black.png; text:INTERACTION: | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: nhãn fade vào | Nhãn "INTERACTION:" một mình; dựng kỳ vọng |
| M38-001 | P06-M38-001 | P06-M38-002 | main:P06-black.png; text:INTERACTION: [DATA LOST] | audio:part06.NARRATOR.-14.st.wav | audio:SFX-P05-SIGNAL-LOSS.wav; audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | "[DATA LOST]" font máy hiện ở @data lost cùng nhiễu 0,6 s; glitch 0,3 s |
| M38-H13 | P06-M38-002 | P06-M39-001 | main:P06-black.png; text:apotheosis | audio:part06.NARRATOR.-14.st.wav | audio:SFX-P03-REDNOTE.wav; audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | fx:Color Glitch 2 | Chữ đỏ H13 "apotheosis" như H05–H12; giọng Glitchy 100 trên clip này |
| M38-002 | P06-M39-001 | P06-M41-004 | main:P06-black.png; text:RESULT:; over:P06-result-blur.png | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: khối dòng đỏ nhoè trượt lên ra khỏi khung | Nhãn "RESULT:" và một khối chữ đỏ không đọc được (hứa quay lại ở cuối) |
| M41-004 | P06-M41-004 | P06-M41-003 | main:P06-black.png; text:ERR: Another file is available.; text:Click to view.; over:P06-cursor.png | audio:part06.NARRATOR.-14.st.wav | audio:SFX-P06-CLICK.wav; audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: trang trống cuộn xuống rồi dòng lỗi; con trỏ di tới | Dòng lỗi đủ chữ trên hình (giọng không đọc "click to view"); tiếng bấm ngay trước "Repulsive." |
| M41-003 | P06-M41-003 | P06-M42-001 | main:P06-black.png; text:Repulsive. | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | Dòng lỗi đổi thành "Repulsive." (không class lizard: chỉ glitch nhẹ, không đỏ) |
| M42-001 | P06-M42-001 | P06-M42-002 | main:P06-oldfile-frame.png | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: cắt cứng sang giao diện sáng | Khung tài liệu Foundation cũ (nền xám nhạt, chữ đen); "Item #: ███-███" (chữ trong suốt) |
| M42-002 | P06-M42-002 | P06-M42-003 | main:P06-oldfile-frame.png; over:P06-erasure.png; text:███-███ shortly after escaping from containment,; text:still recovering from acid immersion. | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: Zoom In rất chậm vào ảnh | IMG-M42-W1 (Erasure, 500×333) trong khung; caption nguyên văn của trang (HTML H6309: tên là "███-███", chữ trong suốt) |
| M42-003 | P06-M42-003 | P06-M43-001 | main:P06-oldfile-frame.png; text:Object Class: Perfect | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: "Safe / Euclid / Keter" gạch đi lần lượt, "Perfect" font máy ở @Perfect | Object Class đảo |
| M43-001 | P06-M43-001 | P06-M43-002 | main:P06-oldfile-frame.png | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: dòng hiện cùng lời đọc ở P06-M43-002 | QĐ4: câu đọc một lần, chữ trên hình cùng lúc |
| M43-LOOP | P06-M43-002 | P06-M43-003 | main:P06-oldfile-frame.png; text:███-███ must be destroyed as soon as possible. | audio:part06.NARRATOR.-14.st.wav | audio:SFX-P06-LOOP-ERROR.wav; audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | G1 +4,5 s sau P06-M43-002: 10 bản sao hiện nhanh dần (0,6 → 0,15 s) xếp lệch xuống, tiếng lỗi lặp theo nhịp; dòng 11 đứng yên 1 s |
| M43-003 | P06-M43-003 | P06-M43-004 | main:P06-oldfile-frame.png; text:conversation; text:know the truth | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ cuộn lên, cụm trích nổi đậm ở chữ đọc | Cụm nguyên văn font máy |
| M43-004 | P06-M43-004 | P06-M43-005 | main:P06-oldfile-frame.png; text:threat of disgust; main:P06-acid.jpg | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: IMG-M22-03 giảm màu 2 s ở @tortured with acid | Gọi lại axit File 2 |
| M43-005 | P06-M43-005 | P06-M43-006 | main:P06-oldfile-frame.png; text:the putrid | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ cuộn | "the putrid" font máy |
| M43-006 | P06-M43-006 | P06-M43-008 | main:P06-oldfile-frame.png; text:SCP-079 | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ cuộn | "SCP-079" đỏ `#b01` như trang; M43-007 cùng thẻ |
| M43-008 | P06-M43-008 | P06-M43-012 | main:P06-oldfile-frame.png | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ cuộn chậm theo bốn câu | Mô tả bị lật (sức mạnh, năng lượng, 87 %, MTF bảy người, 17/6) |
| M43-012 | P06-M43-012 | P06-M43-014 | main:P06-black.png; text:SCP-682; text:Keter ↔ Perfect; text:×1 ↔ ×11; text:rage-state ↔ conversation | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: tên SCP-682 ở @SCP-682; ba cặp hiện theo M43-013 | Nhận diện 682 một lần (QĐ2 A); chỉ chữ, không ảnh 682 |
| M43-014 | P06-M43-014 | P06-M44-001 | main:P06-erasure-dark.png | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: tối dần | IMG-M42-W1 trở lại, tối dần: "như thể chính nó viết" |
| M44-001 | P06-M44-001 | P06-M44-003 | main:P06-black.png; text:Addendum ███-B:; text:Portion of recorded transcript of ________; text:nightmare; text:<Begin Log, skip to 00h-21m-52s> | audio:part06.NARRATOR.-14.st.wav | audio:SFX-REC-BEEP.wav | None: không nhạc trước cao trào | None: chữ trong suốt "nightmare" thoáng 0,4 s khi bôi đen, không nói | Nền M22-BED tắt ở thẻ; beep ở thẻ Begin Log (P06-M44-002) |
| M44-003 | P06-M44-003 | P06-M44-006 | main:P06-cell-genevieve.png | audio:part06.ROLE_GENEVIEVE.-13.5.st.wav; audio:SFX-INTRO-TITLE-ROAR-P06-M44-004.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: Zoom In rất chậm | IMG-M44-01; Lo-Fi 40 cho Genevieve; M44-004 "(No verbal communication)" = đuôi tiếng gầm (thay take thở, user 2026-12-12) + glitch; nhãn tên D4 |
| M44-006 | P06-M44-006 | P06-M44-007 | main:P06-cell-genevieve.png | audio:SFX-INTRO-TITLE-ROAR-P06-M44-006.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | Tiếng gầm thay take; Lo-Fi 40 + glitch âm; glitch hình 0,3 s; G4 +0,4 s sau |
| M44-007 | P06-M44-007 | P06-M44-008 | main:P06-cell-genevieve.png | audio:part06.ROLE_GENEVIEVE.-13.5.st.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: giữ hình | Lo-Fi 40 |
| M44-008 | P06-M44-008 | P06-M44-009 | main:P06-cell-genevieve.png | audio:SFX-INTRO-TITLE-ROAR-P06-M44-008.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | Tiếng gầm thay take; Lo-Fi 40 + glitch âm; glitch hình 0,3 s |
| M44-009 | P06-M44-009 | P06-M44-012 | main:P06-cell-genevieve.png | audio:part06.ROLE_GENEVIEVE.-13.5.st.wav; audio:SFX-INTRO-TITLE-ROAR-P06-M44-010.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: Zoom In rất chậm | Lo-Fi 40 cho Genevieve; M44-010 = đuôi tiếng gầm (thay take thở) + glitch |
| M44-012 | P06-M44-012 | P06-M44-019 | main:P06-cell-genevieve.png | audio:SFX-INTRO-TITLE-ROAR-P06-M44-012.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | fx:Misaligned Glitch | "You are…" Branok rồi tiếng gầm (file dẫn xuất thay take); Lo-Fi 40 + khàn; glitch âm/hình ở phần gầm; G4 +0,4 s sau |
| M44-019 | P06-M44-019 | P06-M44-015 | main:P06-cell-genevieve-close.png; text:Dr. ███; over:P06-three-lights.png | audio:part06.NARRATOR.-14.st.wav; audio:part06.REDACTION.wav | audio:SFX-P06-MIC.wav; audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: ba chấm sáng mờ vào rồi nháy ở @three points of light | IMG-M44-01 cắt gần tay cầm micro; nhãn "Dr. ███" bôi đen đúng tiếng REDACTION; tiếng micro ở @move it closer |
| M44-015 | P06-M44-015 | P06-M44-016 | main:P06-cell-genevieve-close.png; over:P06-three-lights.png; text:disgusting… | audio:part06.ROLE_ENTITY.-13.5.st.wav | audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: chữ "disgusting…" đỏ đậm | Gần micro: Lo-Fi 40 + khàn, to hơn các câu thực thể trước 2 dB |
| M44-016 | P06-M44-016 | P06-M44-017 | main:P06-cell-acid.png; main:P06-black.png | audio:part06.NARRATOR.-14.st.wav | audio:SFX-P06-SCREAM.wav; audio:AMB-P05-BUNKER.wav | None: không nhạc trước cao trào | None: cắt đen ở cuối tiếng thét | IMG-M44-02 Zoom In; tiếng thét ~2 s ở @Her screams, mic rè, −6 dB so với bản nghe; nền và thét tắt cụt cùng hình đen |
| M44-017 | P06-M44-017 | P06-M44-018 | main:P06-black.png; text:682-B: the creature in the acid; text:███-B: Genevieve | audio:part06.NARRATOR.-14.st.wav | None: im sau tiếng thét | None: không nhạc trước cao trào | None: hai cột hiện theo câu | Thẻ hai cột đối chiếu 682-B |
| M44-018 | P06-M44-018 | P06-M45-001 | main:P06-black.png; text:███-B: Genevieve; text:<End Log> | audio:part06.NARRATOR.-14.st.wav | audio:SFX-REC-BEEP.wav | None: không nhạc trước cao trào | None: cột trái tắt, còn cột phải; rồi thẻ End Log + beep | Cú lật "the one in the acid is Genevieve"; đen ~2 s |
| M45-001 | P06-M45-001 | P06-M45-003 | main:P06-black.png; text:NOTICE | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: thẻ NOTICE của P01 (cùng chữ, cùng kiểu) chớp lại | Gọi lại NOTICE; nền −44 LUFS (Q1, chờ user) |
| M45-003 | P06-M45-003 | P06-M39-015 | main:P06-carriage.png; main:P06-scp3125.jpg; text:SCP-055 | audio:part06.NARRATOR.-14.st.wav | audio:AMB-P03-M22-BED.wav | None: không nhạc trước cao trào | None: IMG-M31-01 Zoom In → chớp IMG-M34-04 0,6 s ở @3125 → thẻ SCP-055 hiện rồi mờ | Câu dựng cho thơ (PA-B); nền tắt cuối câu |
| M39-015 | P06-M39-015 | P06-M39-002 | main:P06-black.png; over:P06-result-blur.png | audio:part06.NARRATOR.-14.st.wav | None: bỏ nhịp tim (user v4); nền M45 tắt ở đầu câu | audio:MUS-P02-IMPENDING.wav | None: khối đỏ nhoè trở lại, rõ dần | Nhạc vào từ ~0:28 của bài, ≈ −12 dB dưới giọng; G2 +2,5 s gần im sau câu (một tiếng trầm + nhịp tim) |
| M39-POEM | P06-M39-002 | P06-M39-014 | main:P06-black.png | audio:part06.ROLE_ENTITY.-13.5.st.wav | None: bỏ nhịp tim (user v4) | audio:MUS-P02-IMPENDING.wav | None: mỗi dòng của khổ hiện theo giọng, căn giữa, monospace đỏ đậm; khổ cũ tắt khi khổ mới vào | Thơ, giọng sạch + vang nhẹ; nhạc thấp hơn giọng ~6 dB, dồn ở khổ 12; "perfection" và "I am perfect" giữ thêm 0,5 s |
| M39-014 | P06-M39-014 | END | main:P06-black.png; text:finally; text:you have proven worthy of; text:true; text:hatred; main:P06-card-termination.png | audio:part06.ROLE_ENTITY.-13.5.st.wav | audio:SFX-P03-OVERKILL-HIT.wav | audio:MUS-P02-IMPENDING.wav | fx:Dark Fade | Nhạc + nhịp tim CẮT HẲN ngay trước "true" (G3 +0,5 s); "true" một mình kín màn hình; G3 +0,8 s; "hatred" thay chỗ, to hơn, rung glitch nhẹ + hit; đen 2,5 s; thẻ "TERMINATION ATTEMPT" 3 s; đuôi 1,5 s Dark Fade |

## Cần user quyết trước khi dựng

1. Kế hoạch: duyệt / sửa.
2. **Q1. Nền ở M45** (sau tiếng thét, trước cao trào): `AMB-P03-M22-BED` −44 LUFS (đề xuất), hoặc im hẳn.
3. **Khoảng chèn:** G1 +4,5 s · G2 +2,5 s · G3 +0,5/+0,8 s · G4 +0,4 s ×2 · G5 đen 2,5 s + thẻ 3 s + đuôi 1,5 s: ok / sửa.
4. **Điểm vào nhạc:** từ giây ~28 của bài (bỏ cú hit ở giây 15), cao trào của bài rơi vào khổ 12–13: ok / chọn điểm khác.
5. Tiếng gầm round v3: ok / chỉnh (đang chờ).

## Ghi chú sau duyệt

- 2026-12-12, round v4 (user "log ok; Q1 A > quá nhỏ…; nhạc A nhưng không thích tiếng gõ…"): log A3 chốt (năm câu thực thể ở M44 = tiếng gầm dẫn xuất). Nhạc vào từ 0:28 của bài (A). **Bỏ `SFX-INTRO-HEARTBEAT`** ở M39 (user: tiếng gõ ồn); cột SFX của M39-015/M39-POEM/M39-014 bỏ nhịp tim khi dựng. Nền M45 tăng mức: chờ chọn +8 hay +14 dB (round v5). Hit ở "hatred": chờ user nghe 3a/3b.
- 2026-12-12, round v5 (user "Q1 A3; cao trào 3b"): nền M45 `AMB-P03-M22-BED` ở mức +14 dB so với v4 (−21 dB trên file trong bản nghe); cao trào = nhạc A + thơ + hit ở "hatred", không nhịp tim.
- 2026-12-12, ghi chú kỹ thuật khi viết builder (không đổi nội dung đã duyệt):
  - Ô Visual dùng đúng chữ của lớp chữ CapCut để builder đối chiếu: "INTENTION:"; ba dòng kết tách thành `finally` / `you have proven worthy of` / `true` / `hatred`.
  - Thơ M39: 39 dòng (13 khổ × 3 dòng, nguyên văn TXT L1475–1551) là lớp chữ CapCut; builder tự đối chiếu với nguồn, nên ô Visual của M39-POEM chỉ ghi nền đen.
  - M43-001 kết thúc ở P06-M43-002 để các beat nối liền; câu "must be destroyed" và 10 bản sao nằm ở beat M43-LOOP (có giọng narrator đọc câu đó).
  - Nhạc được cắt sẵn từ 0:28 thành file wav (`MUS-P02-IMPENDING.wav`).
  - Bỏ `SFX-INTRO-HEARTBEAT` ở M39 theo round v4.
  - CapCut chỉ có font hệ thống cho lớp chữ, nên "font máy/monospace" chỉ có ở ảnh dựng sẵn (chữ đỏ, khối RESULT).
- 2026-12-13, sửa theo user xem V01-r30 (dựng r31):
  - khàn round v6: 0. "You are… disgusting…" và cả bài thơ dùng CapCut **Distorted** (pitch 60, timbre 40) như user tự áp trong r30; câu log đó bỏ Lo-Fi.
  - Thơ, "true", "hatred", "disgusting…" và mọi chữ đỏ SCP-6820-A chèn vào (H01–H13, P03–P06) dùng font JetBrainsMonoNL Bold II, cỡ 9 (true/hatred giữ to hơn, cỡ 28/34 để vừa khung).
  - "INTERACTION: [DATA LOST]" tắt khi "apotheosis" hiện (trước đó hai chữ đè nhau).
  - Chữ dài được xuống dòng thành hai lớp chữ: dòng ERR, chú thích ảnh tệp 682, thẻ Addendum B. Builder chặn mọi chữ rộng quá khung.
  - Hai cột 682-B / ███-B đổi thành hai dòng trên dưới (cột trái tràn trái).
  - Tiếng lỗi lặp G1 giảm 6 dB (~50 %).
  - Ba chấm sáng thành ba ánh mắt đỏ.
- 2026-12-13, sửa theo user xem V01-r31 (dựng r32): con trỏ dừng đúng ở "Click to view." (dòng 2); ảnh Erasure ở M42-002 không zoom; chữ đen trên tệp 682 tắt trong 2 s ảnh axit rồi hiện lại; ba chấm sáng thành điểm trắng có quầng sáng toả, bỏ viền đỏ. Còn lại user "OK".
- 2026-12-13, user xem r32 ("còn lại ok"): quầng sáng quanh ba điểm trắng đổi sang ánh đỏ, toả mềm, không viền cứng (dựng r33).
