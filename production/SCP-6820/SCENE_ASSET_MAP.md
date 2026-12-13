# SCP-6820 — Scene / asset map

Theo `VISUAL_BIBLE.md` v1 (đã duyệt 2026-11-30) và
`production/VISUAL_AND_SOUND_PREPARATION.md`.
Thời gian lấy từ `subtitles/part01.map.md` (timeline chính thức P01, 09:58.76).

Trạng thái: **P01 v1 đã duyệt** (2026-11-30). Tài sản đã có: xem cuối file.
Cột "Nguồn" là kế hoạch, không phải tài sản đã có.

## Ký hiệu

| Loại | Nghĩa |
|---|---|
| **CARD** | Thẻ chữ hoặc sơ đồ dựng trong CapCut (Bible §5). Không phải file media |
| **WIKI** | File của bài, phải qua kiểm quyền từng file trước khi dùng |
| **STOCK** | Search-brief cho Pexels/Pixabay/Mixkit Free, kiểm license từng file |
| **AI** | Request cho `scp-image-prompter`, theo hero anchor của Bible |

Lớp hiệu ứng:
- L1 = chuyển động trên mọi ảnh tĩnh (Zoom Out / Zoom 1 / Zoom 2 / Pan kéo hết
  clip, đổi hướng giữa hai ảnh liền nhau).
- L2 = lớp nhìn cả tập (chọn bằng thử ở mục P01-TEST).
- L3 = điểm nhấn, ghi rõ trong bảng.

Quy tắc vạch ẩn (đề xuất cho P01):
- Mọi câu có ███ đều có tiếng nhiễu cố định đã có, và phụ đề hiện ███.
- Glitch trên hình chỉ ở **vạch ẩn đầu tiên của mỗi cảnh** (M05, M07, M08,
  M09 = 4 lần), Glitch Censor hoặc Glitch ≤0,3 s.
- Nếu glitch mọi lần sẽ là khoảng 10 lần trong 3 phút: quá dày, mất tác dụng.

---

## P01 (M01–M10)

| Slot | Thời gian | Line | Việc của hình | Nguồn | Hiệu ứng / ghi chú |
|---|---|---|---|---|---|
| S01 | 00:00–00:42 | M01-001…003 | NOTICE: tài liệu tới từ dòng thời gian khác, điều kiện "không thể cứu vãn" | CARD: khung NOTICE đỏ-đen, chữ hiện dần theo lời | Vào từ đen sau INTRO (Black Fade). L1 rất chậm. Không cảnh tận thế (brief) |
| S02 | 00:43–01:33 | M02-001…003 | Bốn nhãn: Level 4, Thaumiel, Drygioni, Ekhi, Caution | CARD: thanh phân loại; ứng viên icon WIKI (`thaumiel-icon-2`, `drygioni-icon-2`, `ekhi-icon`, `caution-icon`) nếu qua kiểm quyền | Mỗi nhãn sáng lên đúng lúc được đọc |
| S03 | 01:34–01:45 | M02-004 | "Đây là các thước đo khác nhau" | CARD: tách Ekhi và Caution ra hai cột | Hard cut từ S02 |
| S04 | 01:45–02:10 | M02-005 | Các site, người dẫn dự án, các phòng ban | STOCK: toà nhà hành chính kín về đêm (không biển hiệu) + CARD danh sách phòng ban | Tên O5-8 / Gears chỉ là chữ, chưa có hình người |
| S05 | 02:11–02:26 | M03-001 | Thủ tục bắt đầu bằng giấy tờ | STOCK: phòng lưu trữ, tủ hồ sơ trong tối | L1 Pan |
| S06 | 02:26–03:29 | M03-002…005 | Năm câu hỏi | CARD: danh sách 1–5, thêm từng câu đúng lúc đọc; phủ mờ lên S05 | Câu 5 "Hatred": chữ đổi đỏ `#C72E33`. Đây là điểm nhấn L3 duy nhất của M03, không glitch |
| S07 | 03:29–03:36 | M03-006 | "Đây là nơi ta bắt đầu" | Giữ S06 → Black Fade | — |
| S08 | 03:37–03:54 | M04-001 | Vũ khí trong AKF-A, dưới Site-01 | **AI IMG-M04-01** (H1 buồng ngầm, establishing; lõi chìm trong sương, không thấy rõ) | Ảnh rộng có catwalk cho quy mô. Dùng lại được cho INTRO |
| S09 | 03:54–04:11 | M04-002 | Phân biệt SCP-6820 / 6820-A / ANTIKILL | CARD: sơ đồ 3 ô (vũ khí → mục tiêu; dự án tạo ra vũ khí) | Không có hình cho -A: ô của nó để trống, viền mảnh |
| S10 | 04:12–04:25 | M04-003 | 1968 → 05/08/2021 | CARD: thẻ thời gian `1968 ——— 05.08.2021` | Black Fade vào/ra (Bible §5) |
| S11 | 04:25–04:45 | M04-004 | Kích hoạt, sự kiện CK, xoá hồi tố | WIKI `admo-6820-ballnew.jpg`, **chỉ cắt cận nửa trên/vòng treo, trong bóng**; L2 tối thêm | L3: một Chromatic rất ngắn ở chữ "erased" (thực tại bị sửa). Toàn thân lõi để dành tới M16 |
| S12 | 04:45–05:07 | M04-005 | Trí quyển = không gian ý nghĩ của con người | STOCK: mây hạt sáng rời trên nền đen (**không nối dây**: tránh mạng nhện, Bible §6) | L1 Zoom Out chậm |
| S13 | 05:07–05:28 | M04-006 | Hiện tại: vũ khí vẫn chạy, không cách tắt | AI IMG-M04-01 dùng lại, góc cắt khác + đèn đỏ khe sáng (lớp phủ đỏ trong CapCut) | Cùng buồng, trạng thái đổi: lần trước im, lần này "vẫn chạy" |
| S14 | 05:28–05:41 | M04-007 | Quay về một cuộc họp trước đề xuất | CARD: thẻ thời gian `06.06.2006` | Black Fade |
| S15 | 05:42–06:16 | M05-001…002 | Hội nghị không chính thức ở Site-19; bốn người quanh bàn đen | **AI IMG-M05-01** (H5 phòng họp establishing, bốn bóng người ngồi trong tối, không thấy mặt) | Giới thiệu bốn vai bằng D4 khi tên được đọc |
| S16 | 06:16–06:45 | M05-003…010 | O5-8 phản đối lịch họp; Gears; PHMD châm chọc | AI IMG-M05-03 (ghế đầu bàn trong bóng, bàn tay gõ cạnh bàn = O5-8) xen IMG-M05-01 | D4: tên vai lần đầu mỗi người nói. Ánh sáng O5-8 giống mọi người, không đỏ (Bible) |
| S17 | 06:45–07:02 | M05-011…013 | Im lặng; Genevieve: hãy nghe tôi | AI IMG-M05-02 (cận mặt bàn: tập hồ sơ mở, bút = Genevieve) | L3: Glitch ≤0,3 s ở vạch ẩn đầu tiên (M05-012) |
| S18 | 07:02–07:48 | M06-001…004 | Essophysics: hiện thân của khái niệm; ví dụ "đỏ" | STOCK: một giọt mực đỏ loang trong nước trên nền tối → quay về IMG-M05-02 ở M06-003 | Ví dụ "đỏ" là của bài (notes I02). Không biến thành gợi ý danh tính -A |
| S19 | 07:49–08:27 | M07-007…006 | Tương quan nghĩa là nhân quả; Gears hỏi; O5-8 nghi; PHMD bênh | AI IMG-M07-01 (ly nước và bàn tay cạnh carafe = PHMD) xen IMG-M05-03 | L3: Glitch ở vạch ẩn đầu tiên (M07-008) |
| S20 | 08:27–08:52 | M08-001…004 | Khái niệm quá lớn, chỉ giao một phần với trí quyển | STOCK S12 dùng lại, **đổi bố cục**: một khối tối lớn chỉ chạm mép đám hạt sáng (dựng 2 lớp trong CapCut) | L3: Glitch ở vạch ẩn đầu tiên (M08-001). Khối tối không có hình dạng sinh vật |
| S21 | 08:53–09:24 | M09-006…008 | PHMD: quên thì được gì? Genevieve: đẩy khái niệm ra khỏi trí quyển | IMG-M05-01 góc cắt khác | L3: Glitch ở vạch ẩn đầu tiên (M09-006) |
| S22 | 09:24–09:27 | M09-004…005 | "Ánh nhìn nhận ra" → "chúng có thể bị giết" | Hard cut sang đen; câu M09-005 trên nền đen | Không hiệu ứng: im và đen là điểm nhấn |
| S23 | 09:28–09:58 | M10-001…002 | Đề xuất phụ đang được soạn; tài liệu kế là bản đề xuất | AI IMG-M05-02 biến thể: tập hồ sơ đã đóng giữa bàn trống | Black Fade cuối part. Cầu nối sang P02 (sơ đồ `AKF-A.svg`, Bible H7) |

### Tổng P01 (ước lượng, chưa đo)

- **23 slot** hình trong 10 phút; trung vị khoảng 25 s mỗi slot, gần nhịp kênh cũ.
- **CARD: 8** (S01, S02, S03, S06, S09, S10, S14 và phần chữ của S04).
- **WIKI: 1–2 file** (ảnh lõi cắt cận; bộ icon nếu qua kiểm quyền).
- **STOCK: 4 search-brief**:
  - toà nhà hành chính về đêm;
  - phòng lưu trữ hồ sơ;
  - mây hạt sáng rời;
  - mực đỏ loang trong nước.
- **AI: 5 request**, chia hai đợt theo skill (establishing trước):
  - **Đợt 1** (2 lần gọi gateway): IMG-M04-01 (H1 buồng ngầm), IMG-M05-01
    (H5 phòng họp). Sau khi giữ ảnh, viết lại anchor theo ảnh thật (v2).
  - **Đợt 2** (3 lần gọi): IMG-M05-02 (hồ sơ và bút), IMG-M05-03 (ghế đầu
    bàn, bàn tay gõ), IMG-M07-01 (ly nước). Viết theo anchor v2 của H5.
- **L3: 12 điểm nhấn** (1 chữ đỏ, 1 Chromatic, 9 Glitch, 1 hard cut sang đen).
  Glitch ở mọi vạch ẩn (user, 2026-12-01), thay quy tắc 4 lần ở trên.

### P01-TEST: chọn lớp nhìn L2

Dựng thử 30 giây S11–S13 (ảnh lõi, mây hạt, buồng ngầm) với 3 ứng viên từ draft
cũ: Noise, Antique Cinema, Dark Night; dự phòng là chỉnh tay Adjust. Xem ở cỡ
điện thoại, rồi chốt một ứng viên cho cả tập. Công thức chi tiết (đoạn S10–S13, 4 ứng viên):
`P01_TEST.md` (2026-12-01). **Đã bỏ qua** (user, 2026-12-01): chọn L2 khi dựng.
Hướng dẫn dựng P01 đầy đủ: `P01_CAPCUT_EDIT.md`.

### Quyền và quyết định (user, 2026-11-30)

1. Ảnh lõi `admo-6820-ballnew.jpg`: user chấp nhận là ảnh thuộc license của
   bài (CC BY-SA 3.0, syuzhet). Chưa ai đối chiếu filename với
   `admo-6820-ball.png` trong license box; quyết định dựa trên đánh giá của
   user. Khi đăng vẫn phải ghi credit và ghi rõ đã chỉnh màu/cắt.
2. Bộ icon phân loại: user xác nhận OK (đã dùng trong công việc trước đây).
   Ghi credit theo license box khi đăng.
3. Font CARD: user OK; chọn trong CapCut khi dựng.
4. `office.jpg` (Dan Debold, CC BY 2.0) đã xem: toàn cảnh bảo tàng máy tính,
   1023×241, không dùng cho phòng họp. Vì vậy IMG-M05-01 được tạo bằng AI.

Bản đồ hình P01 v1: user duyệt.

### Tài sản đã có (2026-12-01)

- AI 6/6 đã giữ (thêm IMG-M10-01 cho S23, 2026-12-01); stock 4/4 (Pexels).
- Wiki:
  - IMG-M04-03: ảnh lõi, dùng ở S11;
  - IMG-M02-02…05: icon Thaumiel, Drygioni, Ekhi, Caution, dùng ở S02.
    Trên thẻ tối dùng bản `derived/IMG-M02-0N-LIGHT.png`; Thaumiel dùng
    `-PNG`.
- Còn thiếu: dựng trong CapCut theo `P01_CAPCUT_EDIT.md` (thẻ chữ C1–C9 có
  sẵn chữ và mốc thời gian).

## P02 — Chuẩn bị hình và âm thanh

**Bản dựng V01-r9, 03/12/2026:** M12–M14 dùng các thẻ chức năng
theo thứ tự lời kể, không dùng SVG gốc hay hình học Khu C. M16 dùng ảnh AI
đã duyệt; M17 dùng C06 và nhịp nghỉ đã duyệt. Xem mốc chính xác theo line ID
trong `tools/capcut/scp6820_p02.py`; bảng mốc phút:giây dưới đây là bản chuẩn bị.

Voice đã duyệt đủ 73 câu. Các mốc dưới đây lấy từ timeline voice P02
14:36.10, làm tròn đến giây, chưa tính khoảng lặng hoặc chuyển cảnh lúc dựng.
Hình có sẵn chỉ là đề xuất dùng lại; chưa gắn asset mới vào registry hay CapCut.

| Cảnh | Mốc P02 | Hình / VFX | Âm thanh |
|---|---|---|---|
| M11 | 00:00–01:13 | Nối từ tập hồ sơ `IMG-M10-01` sang thẻ đề xuất 02/08/2006, `#13225`; không minh họa ba mã thử nghiệm. | Cue che đã có trong bản voice tại 00:21.67. |
| M12 | 01:14–02:16 | Chuyển từ hồ sơ sang sơ đồ dưới Site-01. SVG `AKF-A.svg` đã có trong nguồn nhưng chưa kiểm bản render để dùng; không suy ra chiều sâu từ sơ đồ. | Nền trầm nhẹ; không cần giả âm công trường. |
| M13 | 02:17–05:02 | Dùng bản vẽ nét cho A → D → B. `IMG-INTRO-02` và `IMG-INTRO-05` là tham chiếu D và B, không thay bằng cảnh máy thật đang chạy. | Tách hai nhịp nhận dạng và xóa bằng nhịp dựng; không cần tiếng kích hoạt. |
| M14 | 05:03–06:30 | Bản vẽ nét E/F/G/H dùng `IMG-INTRO-03/04/02/01` làm tham chiếu. Khu C chỉ là một vùng đen và chữ “Self-explanatory”; không vẽ lối vào. | Cue che đã có tại 06:01.98; không chèn trùng. |
| M15 | 06:31–07:20 | Thẻ cập nhật 04/08/2021, rồi mốc kích hoạt 05/08. Không dựng nút bấm hay đếm ngược. | Thử khoảng lặng sau “All systems are operational.” |
| M16 | Theo line ID (câu tỷ lệ bắt đầu khoảng 09:03,65) | Thẻ Drygioni 12/08/2021; hai bộ đếm 177 và 22.406. Từ bản vẽ chuyển sang ảnh lõi `IMG-M04-03`; tới `P02-M16-011` cắt sang ảnh minh họa lưới chấm `IMG-M16-01` đã duyệt, với `1/32,768` trên lớp chữ riêng. Không dùng ảnh trình tự gốc. | Chừa khoảng trống trước “Reptiles.” Take sửa tỷ lệ đã duyệt. |
| M17 | Theo line ID | Cho tên Khu C biến mất khỏi sơ đồ; chỉ nhắc lối vào dưới dạng giả thuyết. | User chọn B: tiếng ngắt C06 (`SFX-P02-M17-RUPTURE`), đoạn thử 0,38 giây tại lúc tên Khu C biến mất. Giữ nhịp nghỉ thêm 0,72 giây trước `P02-M17-002`; không dùng tiếng gầm. |
| M18 | 10:00–11:31 | Cho từng mục báo cáo xuất hiện theo lời; giữ “INCONCLUSIVE” đứng riêng. | Hạ nền ở kết luận, để câu đọc rõ. |
| M19 | 11:32–14:36 | Giữ bố cục hồ sơ khi Gears đọc phần ghi chú; không lộ mặt. Tách dòng kiến nghị cuối bằng thẻ chữ; chưa hiện File 2/2. | Giữ lời Gears ở trước nền; nghe thử khoảng lặng sau kiến nghị. |

### Kiểm nguồn và shortlist ngày 03/12/2026

- Sơ đồ `AKF-A.svg` đã render và xem trên nền tối. Có hai hình chiếu, và đường nét khu C gợi lối nối ngay trên cả hai. Nếu dùng cho M12–M14, che toàn bộ hình dạng của C ở cả hai hình chiếu, không chỉ che chữ C. Snapshot HTML dòng 6420 ghi credit EstrellaYoshte và HarryBlank, CC BY-SA 3.0; chưa đăng ký bản render vào registry.
- Đã xem ảnh trình tự dạng lưới chấm; đó không phải `Erasure.jpg` của hồ sơ cuối. Chú thích ở snapshot HTML dòng 5935 ghi `1/2<sup>15</sup>th`: bằng 1/32.768, không phải 1/215 như bản TXT bị mất định dạng. Chưa thấy credit riêng cho ảnh trình tự trong bảng credit đã đối chiếu; chưa dùng. Lời sửa đề xuất cho `P02-M16-011`: “The report shows just one part in thirty-two thousand seven hundred and sixty-eight of SCP-6820-A’s genetic sequence.” Chờ chốt lời rồi mới render; timeline hiện tại vẫn giữ bản cũ.
- Cue M17 `P02-M17-RUPTURE` đã lưu trong Studio → Assets → Cue âm thanh; shortlist C06, C07 (Mixkit) và C01 (TiếngĐộng, quyền chưa xác minh). Điểm thử khoảng 09:17.47, giữa `P02-M17-001` và `P02-M17-002`; không lấn lời. Chờ người dùng nghe và chọn; chưa tải SFX.

**Bản thử M17:** `capcut/P02_M17_C06_AB.preview.mp4` là đoạn duyệt A/B, không phải
CapCut draft hay bản phát hành. Cùng giọng và thẻ hồ sơ; A không SFX, B dùng
0,38 giây từ preview C06 giữa hai câu (timeline mới: khoảng 09:19.60).
Không có nhạc/nền hoặc SFX khác. Cập nhật 03/12/2026: user chọn B ở vòng v2;
WAV gốc đã tải, chưa áp vào CapCut.

## P03 — Chuẩn bị hình và âm thanh (đề xuất 2026-12-04, chờ duyệt)

Mốc từ timeline P03 08:54,17 (`subtitles/part03.map.md`), mốc trong part.
Cung màu M16–M24 (Bible §2): lạnh, máy hiện rõ, đỏ ở khe và đèn báo; đỏ
phủ khung chỉ ở chữ đỏ H01–H05 và clip RAGE-STATE. Cấm: tua đen (M26), bánh
răng (M29), mọi hình/tên SCP-682, sinh vật. Axit mở từ M22.
**Kế hoạch user duyệt 2026-12-04.** 10 ảnh AI P03 đã tạo và user giữ hết (assets.json, CREDITS).

Wiki đã kiểm (2026-12-04): `CLIP-M21-01` (PH-GOS Mk II, nét trắng, 12,4 s,
không tiếng) và `CLIP-M22-01` (lõi trong RAGE-STATE, 4,8 s, không tiếng) có
đúng tên trong license box (syuzhet, CC BY-SA 3.0) → đã đăng ký, user clear 2026-12-04. Ảnh "visualization of memeplex" của bài **không có
hàng trong license box** → không dùng; thay bằng AI `IMG-M23-02`.

| Nhịp | Line (mốc) | Hình | Lớp chữ / VFX | Âm thanh (cue) |
|---|---|---|---|---|
| M20a | M20-001–002 (00:00–00:13) | `IMG-M10-01` (File 1 đóng) → cắt `IMG-M20-01` (File 2) | Thẻ nhỏ "LEVEL 4 → LEVEL 6" | Nền máy trầm vào nhẹ |
| M20b | M20-003–006 (00:13–00:51) | **Thẻ thanh phân loại**: Thaumiel giữ; Drygioni → Apollyon; Ekhi → Amida; Caution → Critical (nhãn cũ glitch đổi sang nhãn mới đỏ, theo lời) | Icon cũ `IMG-M02-0x` nếu khớp; nhãn mới chỉ chữ | Tick chuyển nhãn nhỏ (dùng chung) |
| M20c | M20-007 (00:51–00:56) | `IMG-M04-01` buồng H1, Zoom In chậm | — | — |
| M21a | M21-001–002 (00:57–01:16) | `IMG-M04-03` lõi wiki (lần đầu thấy rõ ở P03) → `IMG-M16-04` cận vỏ | — | — |
| M21b | M21-003 (01:16–01:29) | Thẻ: ANTIKILL "DEPRECATED" → OVERKILL | Stamp đỏ | Tiếng dấu đóng/thump |
| M21c | M21-004 (01:29–01:38) | `IMG-M18-01` cửa hầm đóng (giữ bí mật) | — | — |
| M21d | M21-005 (01:38–01:53) | **`IMG-M21-01`** dãy 13 sink | — | Nền rung điện từ của sink |
| M21e | M21-006 (01:54–02:05) | `IMG-INTRO-05` sink cận → **`CLIP-M21-01`** đúng "The file shows one of them" | Chú thích nhỏ "PH-GOS Mk. II" | — |
| M21f | M21-007 (02:05–02:19) | **`IMG-M21-02`** kỹ thuật viên sửa sink | — | Dụng cụ kim loại, nhẹ |
| M21g | M21-008 (02:19–02:33) | `IMG-INTRO-02` sảnh dữ liệu | Chữ "EXTRA-UNIVERSAL BACKUP MECHANISM DELTA" | Tiếng tải lên/data tick |
| M21h | M21-009 (02:33–02:36) | `IMG-M16-03` nhật ký cháy | L3: chữ "Further." đè, cắt cứng | Khoảng lặng ngắn |
| M21i | M21-010 (02:36–02:50) | `IMG-INTRO-05` crop khác | Chữ "≤ 18 WEEKS" | — |
| M22a | M22-001 (02:51–02:55) | `IMG-M21-01` dùng lại, đèn sink tắt dần (keyframe tối) | — | Nền tụt |
| M22b | M22-002 (02:55–03:08) | **`IMG-M22-01`** catwalk bị bỏ, đèn xoay đỏ | — | Còi báo động xa |
| H01 | M22-003 (03:08,8) | Đỏ + chữ "suffer" (xem bảng chữ đỏ dưới) | Glitch đỏ + chữ RAGE-STATE → suffer | Sting chữ đỏ (một SFX cho mọi ghi chú) |
| M22c | M22-004 (03:09–03:22) | **`IMG-M22-02`** xoay van → **`IMG-M22-03`** axit ngập | — | Van rít, nước dồn, axit sôi xèo |
| M22d | M22-005 (03:22–03:29) | `IMG-M21-02` crop khác | — | — |
| M22e | M22-006 (03:29–03:39) | `IMG-M22-03` crop khác | — | — |
| H02 | M22-007 (03:39,4) | Chữ đỏ "anguish" | như H01 | như H01 |
| M22f | M22-008 (03:40–03:43) | `IMG-M04-03` cận khe đỏ | — | — |
| M22g | M22-009–011 (03:43–03:52) | **`CLIP-M22-01`** (làm chậm/lặp tới 8–9 s, upscale) | Chú thích "Section A, in RAGE-STATE." / "Recent footage." | Tiếng điện phóng tách lách (clip không có tiếng) |
| H03 | M22-010 (03:49,8) | Chữ đỏ "witness" đè lên clip | như H01 | như H01 |
| M22h | M22-012 (03:52–04:06) | **Thẻ tóm tắt**: ba chữ RAGE-STATE, mỗi chữ có ghi chú đỏ bên cạnh (suffer / anguish / witness) hiện lần lượt | — | — |
| M23a | M23-001 (04:07–04:10) | `IMG-M19-02` hành lang hành chính, đỏ dưới lưới | — | — |
| M23b | M23-002 (04:10–04:21) | **`IMG-M23-01`** buồng tự vận hành | — | Nền máy, tiếng servo xa |
| M23c | M23-003–004 (04:22–04:43) | `IMG-INTRO-05` → `IMG-INTRO-02` (Khu D) | Chữ "CLASS 9" | — |
| M23d | M23-005–006 (04:43–04:57) | `IMG-M04-02` (hạt trí quyển) + khối tối ở mép như S20 P01; tới "corrupted" thì vài hạt đỏ | L3 glitch nhẹ ở "By SCP-6820-A." | — |
| M23e | M23-007 (04:58–05:12) | Hồi tưởng: `IMG-M05-01` (đen trắng hơn) → `IMG-M05-02` Genevieve | Fade lùi thời gian | Nền phòng họp như P01 |
| M23f | M23-008 (05:13–05:20) | Thẻ câu hỏi File 1 "What was SCP-6820-A?" | — | — |
| M23g | M23-009–011 (05:20–05:56) | **`IMG-M23-02`** mặt cắt memeplex | Hai trích: "an extremely dense thought" / "the difference between life and death" | — |
| M23h | M23-012–017 (05:56–06:23) | Thẻ danh sách 5 ý xây dần + dòng "…" (không đủ); ở M23-015 chèn nhanh `IMG-M22-03` | — | Tick nhỏ mỗi mục |
| M23i | M23-018 (06:24–06:32) | `IMG-M16-01` lưới chấm (hồi gọi P02) | — | — |
| M23j | M23-019 (06:33–06:49) | `IMG-M16-02` Gears + chữ "INCONCLUSIVE" (như P02) | — | — |
| M24a | M24-001–002 (06:50–07:06) | `IMG-M11-02` lối đi hồ sơ (cả lịch sử không giết được nó) → `IMG-M04-02` | — | — |
| M24b | M24-003 (07:06–07:10) | `IMG-M04-02`: đám hạt xé ra một khoảng trống (CapCut split/shatter) | L3 ngắn | Tiếng xé trầm |
| M24c | M24-004–005 (07:10–07:27) | `IMG-M04-03` lõi, khe sáng hơn → `IMG-M04-02` mép tối | Trích "foreign ideatic predators" | — |
| M24d | M24-006–007 (07:28–07:48) | **`IMG-M24-01`** bó cáp quá tải | — | Điện rít, quạt gầm lên |
| M24e | M24-008 (07:48–07:54) | `IMG-M04-03` + thẻ lỗi "RAGE-STATE EVENT" (sans, đỏ; **không** monospace) | — | Tiếng báo lỗi |
| H04 | M24-009 (07:54,8) | Chữ đỏ "despair" | như H01 | như H01 |
| M24f | M24-010 (07:55–08:08) | **`IMG-M24-02`** thực tại bị viết lại | Trích "directly prejudicial to life" | Kim loại uốn rên |
| M24g | M24-011 (08:09–08:18) | `IMG-INTRO-02` (Khu G) đèn chết dần + glitch | — | Dữ liệu hỏng, digital stutter |
| M24h | M24-012 (08:18–08:22) | Cắt nhanh `IMG-M21-01` → `IMG-M22-03` | — | — |
| M24i | M24-013–016 (08:22–08:44) | **Thẻ trang hồ sơ**: đoạn văn đang bình thường thì khoảng cách vỡ, các từ chuyển sang monospace (lần đầu dùng font dành cho tiếng xâm nhập); câu "When perceived at the correct angle…" giãn chữ; "It must be destroyed." đẩy sát lề phải | Glitch nhẹ khi đổi font | **Cắt hết nền** từ M24-013 |
| H05 | M24-017 (08:44,9) | Chữ đỏ "mutual", giữ ~0,8 s rồi đen (v4) | glitch, không đè | Sting chung (SUBHIT đã bỏ) |
| M24j | M24-018 (08:45–08:54) | Từ đen mở `IMG-M04-03` toàn lõi, Zoom Out chậm, Fade Out | — | Nền quay lại rất nhỏ |

Đếm: 10 ảnh AI mới, 2 clip wiki, 14 ảnh dùng lại (chủ yếu ảnh P02 và hero
P01), 6 thẻ toàn màn (M20b, M21b, M22h, M23f, M23h, M24i) cùng chữ đè ngắn.

**Cue âm thanh** (đã đăng ký và shortlist trong `data/sounds.json` ngày 2026-12-04, ID cue `P03-REDNOTE`… — chờ user chọn, chưa tải; tên asset dự kiến bên dưới):
`SFX-P03-REDNOTE` (sting glitch cho mọi ghi chú đỏ, dùng lại tới hết tập),
`SFX-P03-ALARM` (còi xa, M22b), `SFX-P03-VALVE` (van rít + nước dồn),
`SFX-P03-ACID` (sôi xèo/hơi), `SFX-P03-ARC` (điện phóng dưới CLIP-M22-01),
`SFX-P03-STAMP` (M21b), `SFX-P03-ERROR` (M24e), `SFX-P03-CORRUPT` (M24g),
`SFX-P03-SUBHIT` (H05), `AMB-P03-MACHINE` (nền máy trầm cho M21–M24).
Không gầm ở P03 (để M26). Nhạc: thủ công; brief: drone lạnh tăng dần ở M24,
cắt hẳn ở M24-013.

### P03 — Âm thanh: user chọn 2026-12-04 (trang `capcut/P03_sfx_review.html` v2)

Giữ: `AMB-P03-MACHINE` (Mixkit #2504), `SFX-P03-ALARM` (TiếngĐộng, phải nhỏ dưới giọng), `SFX-P03-REDNOTE` (Mixkit #1033, mọi chữ đỏ), `SFX-P03-ARC` (Mixkit #2599), `SFX-P03-SUBHIT` (Mixkit #2902). Đã tải, chờ nghe trong bản dựng. Bỏ: STAMP, VALVE, ACID, CORRUPT, ERROR (H04 "RAGE-STATE EVENT" có chú thích đỏ Despair nên làm như mọi chữ đỏ).

**Đổi cách chữ đỏ (thay cách A bên dưới, chờ user chọn A/B ở v3):** giọng câu trước bị CẮT tại chữ RAGE-STATE (A: ngay trước "rage"; B: sau "rage—"), sting REDNOTE vào tại điểm cắt, chữ ghi chú theo sau ~0,12 s; chữ RAGE-STATE chỉ còn trên màn hình, glitch thành chữ đỏ. Điểm "rage" đo theo năng lượng (part, chưa cộng offset V01): H01 03:07,84; H02 03:38,49; H03 03:48,75; H04 07:53,30 ("RAGE-STATE EVENT"). Cắt làm thời gian sau đó ngắn lại; builder phải nối theo line ID, không theo mốc cũ.
ARC: narrator dừng ~2,5 s sau "Witness." để CLIP-M22-01 + `SFX-P03-ARC` chạy một mình (tiếng điện nhỏ cho tới hết "Witness."), rồi "Recent footage…". ALARM khoảng −38 LUFS (user giữ, v3).

**v3 → v4 (2026-12-04):** user chọn **cắt B** (giữ "rage—"). Sting chung: khoảng −23 LUFS, vào 0,03 s trước điểm cắt, tắt hẳn sau ~0,37 s; chữ đỏ vào +0,30 s sau điểm cắt (không chồng sting). **Bỏ `SFX-P03-SUBHIT`** (user: chỗ Mutual không cần nhấn, SFX không mang ẩn dụ): H05 chỉ dùng sting chung, không thêm lặng; vì khoảng nghỉ trước M24-018 chỉ 0,3 s, chữ "mutual" giữ ~0,8 s rồi cắt sang đen/ảnh lõi ở M24-018 (thay "giữ 1,5 s"). v4 chờ user nghe.

## P03 — Chữ đỏ đè lên RAGE-STATE (user chọn A, 2026-12-04)

Mục này giữ quyết định dựng cho chữ đỏ và danh sách **phải kiểm lại khi đã có CapCut** (có hiệu ứng giọng, glitch đỏ và chữ). Voice không đổi: narrator vẫn đọc trọn "rage state", chữ đỏ là clip riêng.

**Cách dựng (A):** clip chữ đỏ (narrator orbit + hiệu ứng giọng xâm nhập, một preset cố định cho cả 13 ghi chú) **bắt đầu sớm 0,2–0,4 s**, đè lên âm cuối của "rage state" ở câu trước; cắt/giảm nhanh đuôi câu trước tại điểm đè để nghe như bị cướp lời ("rage st—SUFFER"). Hình: chữ RAGE-STATE trên màn hình glitch đỏ rồi biến thành chữ ghi chú (đỏ `#C72E33`, font máy). H05 *mutual* không đè (đứng sau "It must be destroyed."), chỉ glitch + chữ.

Mốc theo timeline P03 (build 2026-12-04, 08:54,17; mốc trong part, chưa cộng offset V01). "rage state" nằm ở **cuối** câu trước, khoảng 0,6 s trước điểm hết lời.

| Ghi chú | Câu trước (hết lời) | Clip chữ đỏ (take) | Điểm đè dự kiến | Kiểm trong CapCut |
|---|---|---|---|---|
| H01 suffer | P03-M22-002, 02:55,64–03:08,40 | P03-M22-003 t01, 03:08,82–03:09,22 | ~03:08,1 | Còn nghe ra "rage…" không; "suffer" vọng lần hai có rõ |
| H02 anguish | P03-M22-006, 03:29,55–03:39,01 | P03-M22-007 t03, 03:39,43–03:40,07 | ~03:38,7 | Đuôi "..." của take 3 sau hiệu ứng có kéo dài quá không |
| H03 witness | P03-M22-009, 03:43,87–03:49,39 | P03-M22-010 t01, 03:49,81–03:50,37 | ~03:49,1 | Sau đè, câu "Recent footage, the caption ends." (M22-011) còn nối được |
| H04 despair | P03-M24-008, 07:48,72–07:54,42 | P03-M24-009 t03, 07:54,84–07:55,43 | ~07:54,1 | Đè "rage state **event**": chữ "event" có bị mất hết không (chấp nhận được nếu vẫn nghe "rage state") |
| H05 mutual | P03-M24-016 "It must be destroyed.", 08:43,39–08:44,45 | P03-M24-017 t01, 08:44,87–08:45,39 | không đè | Giữ chữ ~1,5 s rồi đen |

Khi kiểm: nếu cú đè làm mất hẳn từ RAGE-STATE ở cả bốn chỗ, lùi điểm đè (bớt 0,1–0,2 s) trước khi nghĩ tới sửa kịch bản (phương án B cũ). Khi P03 được nối vào V01, thêm cột mốc V01 vào bảng này.

**r17 (2026-12-04):** mốc chữ đỏ như r15 dưới đây; track đổi tên `P03 Chữ đỏ (Glitchy)`, mỗi chữ có voice filter CapCut Glitchy 100.

**Mốc V01 (draft `SCP-6820-V01-r15`, 2026-12-04; thay mốc r13):** clip chữ đỏ trên track `P03 Chữ đỏ (giọng sạch, chờ effect)`: H01 *Suffer.* 29:39,935 (0,51 s) · H02 *Anguish.* 30:10,175 (0,64 s) · H03 *Witness.* 30:20,773 (0,56 s) · H04 *Despair.* 34:22,721 (0,60 s) · H05 *Mutual.* 35:12,759 (0,51 s). Sting vào 0,33 s trước mỗi chữ. Cú lộ OVERKILL: chữ "OVERKILL." 27:49,44, lặng 1,8 s, M21-011 vào 27:52,25.

**(Cũ) Mốc V01 (draft `SCP-6820-V01-r13`, 2026-12-04; cách B đã thay cách A ở trên):** clip chữ đỏ trên track `P03 Chữ đỏ (giọng sạch, chờ effect)`: H01 *Suffer.* 29:34,445 (0,51 s) · H02 *Anguish.* 30:04,685 (0,64 s) · H03 *Witness.* 30:14,633 (0,56 s) · H04 *Despair.* 34:20,941 (0,60 s) · H05 *Mutual.* 35:10,979 (0,51 s). Sting vào 0,33 s trước mỗi chữ.


---

## P04 — Chuẩn bị hình và âm thanh (user duyệt bản đủ 12 ảnh, 2026-12-06)

Mốc từ timeline P04 12:21,89 (`subtitles/part04.map.md`, build 2026-12-05, 78/78 take duyệt), mốc trong part.
Cung màu M25–M30 (Bible §2): **bất ổn, đỏ mạnh dần, có lúc phủ khung** (chữ đỏ H06–H11, mây đen M26, HATEFUL M28).
Mở khoá theo danh sách cấm Bible §7: người cao nhợt áo cam + huy hiệu cổ tự (M25), tua đen/khói đen (M26), lõi lộn trái (M27), vỏ hợp kim/buồng không màu (M28), bánh răng (M29), đất lấp buồng (M30). **Vẫn cấm:** hình/tên SCP-682 (kể cả dòng 682 trong log 2719), ảnh SCP-217 (brief), nhện, mặt người, tên/hình Nakayama.
Hình lõi (Bible H2): AI **không vẽ toàn thân lõi**. Các trạng thái S2–S5 của lõi chỉ vẽ **một phần** (cận nắp, cận xích đạo, bị mây che) hoặc dựng bằng ảnh wiki `IMG-M04-03` + lớp phủ CapCut.

**Nguồn mới đề xuất (search trước, đã kiểm license box 2026-12-05):**
- `IMG-M25-W1` = SCP-2140 `Glyph3PetrogradFixed.png` (Petrograd, CC BY-SA 3.0; ghi chú box: dùng logo SCP của far2 CC BY-SA và font Necrofonticon của Juan Carlos Porcel — **font chưa rõ license, cần user quyết**). Đã tải xem ở `research/SCP-6820/sources/linked/scp-2140-img/` (2005×1721, đen trên trắng). Dùng ở M25-003 (đảo màu sang trắng-đỏ trên đen). Bản "chưa ai thấy" M25-009: **không** dùng nguyên hình, chỉ crop mờ + nhiễu (production note M25).
- `IMG-M26-W1` / `-W2` = hình trang SCP-2521 `documents4.png`, `test_a3.png` (LurkD, CC BY-SA 3.0, đúng tên trong box). Dùng ở M26-003 ("drawn in pictures"). Thay ý cũ "vẽ lại": dùng file có license tốt hơn vẽ lại (Bible §9 ưu tiên 2).
- Stock (Pexels/Pixabay, kiểm từng file): `CLIP-M29-01` bánh răng đồng hồ cận, chuyển động chậm (video) cho M29-002/004.

| Nhịp | Line (mốc) | Hình | Lớp chữ / VFX | Âm thanh (cue) |
|---|---|---|---|---|
| M25a | M25-001–002 (00:00–00:15) | `IMG-M04-03` lõi, khe đỏ → thẻ **"ADDENDUM 6820.IV: Termination Attempts"** | Thẻ nhỏ góc INTENTION / INTERACTION / RESULT cho từng lần thử (cả part, không đọc) | Nền máy `AMB-P03-MACHINE` vào nhỏ |
| M25b | M25-003 (00:15–00:29) | **`IMG-M25-W1`** huy hiệu 2140 (đảo màu) | Chú thích "SCP-2140" | — |
| M25c | M25-004–005 (00:29–00:52) | `IMG-M25-W1` crop + glitch đỏ ("one version… altered") → **`IMG-M25-01`** tường buồng có ánh chiếu, ống kính sink nhìn | Chữ "D-CLASS?" nhỏ | Tiếng máy chiếu bật (nhỏ) |
| M25d | M25-006 (00:52–01:00) | **`IMG-M25-02`** cận vỏ lõi: tấm rung, nắp dưới hé, tối bên trong (S2, không người) | Shake nhẹ L3 (một lần) | Kim loại rung lạch cạch |
| M25e | M25-007–008 (01:00–01:23) | **`IMG-M25-03`** đội hình người cao nhợt áo cam bước ra từ nắp, thấy lưng/bóng, không mặt → **`IMG-M25-04`** hàn huy hiệu lên vỏ, tia hàn | — | Bước chân đều + tiếng hàn |
| M25f | M25-009–010 (01:23–01:43) | `IMG-M25-04` + `IMG-M25-W1` mờ, nhiễu, bị che ("chưa ai thấy") | Chữ "Archaic Daevite" | — |
| H06 | M25-011 (01:43,2) | Chữ đỏ "invariable" | Như P03: glitch đỏ, chữ máy | Sting `SFX-P03-REDNOTE` |
| M25g | M25-012–013 (01:44–02:09) | Thẻ metadata (sans) → **thẻ "O5-8"** + `IMG-M05-03` (tay O5-8, P01) → `IMG-M05-01` bàn đen | Gọi lại P01 | Nền phòng họp như P01 (nhỏ) |
| M25h | M25-014–015 (02:09–02:34) | Thẻ thẻ ID trống "E-CLASS · CLEARANCE 0" → `IMG-M10-01` ghế trống | — | Nền cắt dần |
| M26a | M26-001 (02:35–02:44) | `IMG-INTRO-02` sảnh dữ liệu | Thẻ góc INTENTION | Tick dữ liệu nhỏ |
| M26b ⚑ | M26-002, M26-014 (02:44–02:53) | **Thẻ ký hiệu** ●●\|●●●●●\|●●\|● (CapCut), từng nhóm sáng theo "Two/Five/Two/One" → thẻ "SCP-2521" | — | Tick mỗi nhóm |
| M26c | M26-003–004 (02:53–03:19) | **`IMG-M26-W1`** (documents4) → **`IMG-M26-W2`** (test_a3) | Zoom chậm vào bóng đen | — |
| M26d | M26-005 (03:20–03:26) | `IMG-INTRO-02` crop khác | Chữ "60+ HOURS" | Tiếng tải lên |
| M26e | M26-006–007 (03:27–03:39) | **`IMG-M26-01`** mây đen tuôn từ hai cực, che gần hết quả cầu | — | **`SFX-INTRO-TITLE-ROAR`** (gầm INTRO quay lại, user duyệt 2026-12-04) ở "vaguely-reptilian" |
| M26f | M26-008 (03:39–03:46) | `IMG-M04-03` + thẻ lỗi "RAGE-STATE EVENT" (như P03 M24e) | Cắt kiểu B như P03 | — |
| H07 | M26-009 (03:47,2) | Chữ đỏ "vain" | như H06 | như H06 |
| M26g | M26-010 (03:48–04:00) | **`IMG-M26-02`** tua đen quấn sink PH-GOS kéo xuống đất | Shake nhẹ | Đất/kim loại bị kéo, rên |
| M26h | M26-011 (04:01–04:11) | `IMG-M26-01` mờ dần → `IMG-M04-03` (mây tan) | Fade | Nền về |
| M26i | M26-012–013 (04:11–04:31) | **Thẻ trang hồ sơ**: một câu bình thường mọc chú thích đỏ số nhỏ¹ và tô sáng (trả cơ chế chữ đỏ) | — | Sting nhỏ khi chú thích hiện |
| M27a | M27-001–002 (04:32–04:48) | `IMG-M04-03` → **thẻ "SCP-2719 · POINTER"** | — | — |
| M27b | M27-003–006 (04:49–05:22) | **Sơ đồ luật** (CapCut): nhãn **INSIDE** như vương miện; "becomes" = nhãn nhảy sang vật mới; "goes" = vật trượt vào vật đang giữ nhãn. Ba dòng log 2719 crop riêng (D-5802 / 2719-A / Chronology) | Không lộ dòng 682 | Tick khi nhãn nhảy |
| M27c | M27-007 (05:22–05:38) | `IMG-M04-02` (trí quyển) **đảo màu** = Anti-Noosphere (Bible §6: tối trên sáng) | Chữ "Anti-Noösphere" | — |
| M27d | M27-008–010 (05:39–06:07) | **Bảng POINTER / OUTCOME** 7 dòng hiện dần; ở dòng 3 nhãn INSIDE nhảy từ "SCP-6820" sang "Anti-Noösphere" (chỗ cần rõ nhất) | — | Tick |
| M27e | M27-011–018 (06:07–06:24) | Bảng dòng 4–6; "Inside" viết hoa trong ngoặc phóng to | — | Nền tụt sâu |
| M27f | M27-012 (06:25–06:33) | Chữ lớn **OUTSIDE** (class `bt st`) | — | — |
| H08 | M27-013 (06:33,4) | Chữ đỏ "unwelcome" | như H06 | như H06 |
| M27g | M27-014–015 (06:34–06:53) | **`IMG-M27-01`** lõi lộn trái: méo, bị che, không thành căn phòng dễ hiểu (S3) | Chromatic L3 (sửa thực tại) | Kim loại uốn rên |
| M28a | M28-001 (06:55–07:09) | `IMG-M16-03` nhật ký cháy (hồ sơ hỏng) | — | — |
| M28b | M28-002–004 (07:09–07:45) | **`IMG-M28-01`** máy vi tính cũ 1978 màn CRT đen trắng, không chữ; ổ cứng ngoài cạnh đó | Chú thích "SCP-079" | Tiếng quạt/CRT ù |
| M28c | M28-005 (07:46–08:00) | `IMG-INTRO-02` + `IMG-M21-01` (chạy theo lịch, từng khu) | — | — |
| M28d | M28-006 (08:01–08:13) | Thẻ "16 MIN" → **cắt đen** (mất điện) | — | Tiếng sập nguồn, rồi im |
| M28e | M28-007–008 (08:13–08:36) | **`IMG-M28-02`** buồng dựng lại: vỏ hợp kim liền, ánh trắng chói, không màu (S4) → trắng chói + chữ **HATEFUL** đỏ | — | Nền trắng mỏng, không máy |
| H09 | M28-009 (08:37,0) | Chữ đỏ "reunion" | như H06 | như H06 |
| M28f | M28-010 (08:37–08:41) | `IMG-M28-01` tối | — | — |
| M29a | M29-001–002 (08:42–09:01) | **`CLIP-M29-01`** bánh răng (stock), không hình SCP-217 | Chú thích "SCP-217" | Tiếng đồng hồ nhỏ |
| M29b | M29-003 (09:01–09:13) | `IMG-M22-03` axit (P03) | — | Axit sôi (nhỏ) |
| M29c | M29-004 (09:13–09:22) | `CLIP-M29-01` crop khác, tối đỏ | — | — |
| M29d | M29-005–006 (09:22–09:45) | **`IMG-M29-01`** cận xích đạo: vòng răng cưa lớn, hạt phản quang trôi từ cực (S5); hai bán cầu xoay = keyframe xoay nhẹ hai lớp | — | **Tiếng máy đồng hồ** (âm của nguồn, lần đầu dùng) |
| M29e | M29-007–009 (09:46–10:26) | Thẻ "GoI-004 · Church of the Broken God" → **thẻ năm nhánh** hiện theo lời → chữ "WAN" font máy chữ | — | — |
| H10 | M29-010 (10:27,1) | Chữ đỏ "unbroken" | như H06 | như H06 |
| M30a | M30-001–003 (10:29–11:03) | Thẻ "SCP-001 · KATE" → khung giấy trống | — | — |
| M30b | M30-004–005 (11:03–11:21) | **Thẻ tệp KATE**: chữ gõ dần (font máy chữ, khối `papernote`); "The file was then saved." | — | Gõ phím; **click lưu**, im một nhịp |
| M30c | M30-006 (11:22–11:42) | **`IMG-M30-01`** buồng ngầm bị đất lấp, dầm lộ ra | Shake L3 | **Đất sụp lớn** |
| M30d | M30-007 (11:43–11:52) | **`IMG-M30-02`** máy xúc đào vào, vỏ lõi tối nguyên vẹn (một phần) | — | Máy xúc xa |
| M30e | M30-008 (11:53–11:59) | `IMG-M30-01` crop đất cận | Chữ "minerals · organic compounds" | — |
| M30f | M30-009 (12:00–12:10) | `IMG-INTRO-02` tắt đèn (DEEPWELL) | Glitch nhẹ | Dữ liệu hỏng |
| H11 | M30-010 (12:10,7) | Chữ đỏ "abhorrent" | như H06 | như H06 |
| M30g | M30-011 (12:11–12:21) | `IMG-M04-03` lõi còn nguyên → thẻ ngày **07/01/2022** (Black Fade) | — | Nền tắt |

**Đếm (đủ):** 12 ảnh AI mới (M25 ×4, M26 ×2, M27 ×1, M28 ×2, M29 ×1, M30 ×2), 3 file wiki mới, 1 clip stock, khoảng 10 ảnh dùng lại, khoảng 12 thẻ/sơ đồ CapCut.
**Phương án gọn (đề xuất):** bỏ `IMG-M25-01` (dùng `IMG-M04-01` + chữ chiếu đỏ CapCut) và `IMG-M30-02` (crop `IMG-M30-01`) → **10 ảnh AI**.

**Cue âm thanh** (dùng lại: `SFX-P03-REDNOTE` cho 6 chữ đỏ, `AMB-P03-MACHINE`, `SFX-INTRO-TITLE-ROAR`). Mới cần tìm (scp-sound-finder, user chọn trước khi tải):
`SFX-P04-RATTLE` (vỏ rung, M25d), `SFX-P04-MARCH-WELD` (bước đều + hàn, M25e), `SFX-P04-DRAG` (tua kéo sink xuống đất, M26g), `SFX-P04-POWERDOWN` (mất điện toàn Site, M28d), `SFX-P04-CLOCKWORK` (máy đồng hồ, M29d), `SFX-P04-TYPE-SAVE` (gõ phím + click lưu, M30b), `SFX-P04-EARTH` (đất sụp, M30c). Tùy chọn: `SFX-P04-TICK` (tick nhỏ cho sơ đồ/thẻ). Nhạc: thủ công; brief: drone bất ổn lên dần qua sáu lần thử, im ở "The file was then saved.", nổi lại nhỏ ở cảnh đất.

**Tiến độ 2026-12-06:** user duyệt "Kế hoạch P04: duyệt (đủ 12)". 12 prompt `IMG-M25-01…IMG-M30-02` đã ghi vào `data/images.json` (status draft, chờ user duyệt lô; chưa gọi gateway). Glyph 2140 (`IMG-M25-W1`): **chưa có quyết định** về font Necrofonticon. SFX: 8 cue `P04-*` có shortlist (32 ứng viên) trên trang `capcut/P04_sfx_review.html` v1; chưa tải. Clip bánh răng `CLIP-M29-01`, ứng viên Pexels (chưa kiểm license từng file, chưa tải): [9966041](https://www.pexels.com/video/close-up-on-working-gears-9966041/) (cơ cấu đồng hồ, 8 s, 1080p), [4824781](https://www.pexels.com/video/close-up-view-of-rotating-cogwheels-4824781/) (bánh răng đồng, 10 s, 4K), [31802320](https://www.pexels.com/video/mesmerizing-close-up-of-industrial-gears-in-motion-31802320/) (bánh răng công nghiệp, 28 s).

**SFX P04, user chọn v1 (2026-12-06), đã tải:** `SFX-P04-RATTLE` (Mixkit #783, M25d), `SFX-P04-WELD` (TiếngĐộng, M25e; **bỏ bước chân**), `SFX-P04-DRAG` (Mixkit #2297, M26g), `SFX-P04-POWERDOWN` (Mixkit #2599, M28d — cùng file với ARC đã bỏ ở P03, nay dùng cho mất điện), `SFX-P04-EARTH` (TiếngĐộng "Sập nhà", M30c; user chấp nhận rủi ro license), `SFX-P04-TICK` (Mixkit #900, M26b/M27b/M27d). Mức đề xuất (dB áp lên file gốc; giọng P04 −24,2 LUFS), đang chờ user xác nhận ở trang v2: RATTLE −18 (user: nhỏ ~½), WELD −24 (≈⅓ giọng, nền), DRAG −18 (nhỏ ~½), EARTH −16 (nhỏ lại), POWERDOWN −8, TICK −20. `P04-TYPE-SAVE` bỏ → cue `P04-KATE-DREAD` (nền drone trầm dưới M30-003–004, cắt im ở M30-005). `P04-CLOCKWORK` tìm lại (bánh răng khổng lồ, nặng, trầm). Cả hai ở trang v2.

**SFX P04 chốt mức (user v2, 2026-12-06)** — dB áp lên file gốc, giọng P04 −24,2 LUFS; "nhỏ X%" hiểu theo độ to cảm nhận như vòng trước (user đã OK cách này ở RATTLE/DRAG):
| Asset | Nhịp | Mức |
|---|---|---|
| `SFX-P04-RATTLE` | M25d | −18 dB (ok) |
| `SFX-P04-WELD` | M25e (nền) | −29 dB (−24 rồi nhỏ thêm 30% ≈ −5 dB) |
| `SFX-P04-DRAG` | M26g | −18 dB (ok) |
| `SFX-P04-POWERDOWN` | M28d | −8 dB (giữ mức v1, user không đổi) |
| `SFX-P04-CLOCKWORK` (C69, cối xay gỗ Commons CC0) | M29d (+ nhỏ ở M29a) | −19 dB (mức nghe thử −14,3 rồi "nhỏ lại" ≈ −5 dB) |
| `AMB-P04-KATE-DREAD` (C41, Commons CC BY 4.0) | M30a–b, fade in 2 s, cắt im ở đầu M30-005 | −23,6 dB trong file + clip CapCut −4,0 dB (user chỉnh tay trong V01-r21, 2026-12-06) |
| `SFX-P04-EARTH` | M30c | −19 dB (−16 rồi nhỏ thêm 20% ≈ −3 dB) |
| `SFX-P04-TICK` | M26b, M27b, M27d | −20 dB (ok) |

## P05 — Bản ghi camera M32–M33 (chuẩn bị hình, 2026-12-10)

Gears chiếu hình lên vách thang máy ở P05-M32-003. Khung camera hành lang chỉ bắt đầu ở câu tiếp theo. Trở về góc thang máy để thấy O5-7 rời khung ở M32-014, rồi quay lại hình chiếu khi O5-3 hỏi đội kỹ thuật đang làm gì. Hành động của O5-7 xảy ra trong thang máy.

| Câu trên timeline P05 | Hình và điểm chuyển | Tư liệu |
|---|---|---|
| M32-004 | Mở bằng hành lang trống nhuốm đỏ. Người dẫn kể về tiếng hét ngoài khung. Bỏ hiệu ứng tiếng hét. | Ảnh Pexels 14251843 đã loại (ghi chú bên dưới). Đề xuất lấy nửa phải hành lang trống trong IMG-M32-01 a03, đặt trong ô hình chiếu ở kích thước vừa với vùng ảnh gốc. |
| M32-005–006 | Dùng `SFX-P05-CAMERA-LAUGH` (C34), vào ở giây 78,100 tính từ đầu P05. Trích từ giây 0,045 của file gốc trong 2,25 giây, dùng cùng bộ lọc loa camera như vòng 2. Mức C đã chốt (user 2026-12-10, vòng v5): giảm riêng tiếng cười 8 dB so với mẫu vòng 2. Sau tiếng cười, kỹ thuật viên bước vào vùng sáng. Cho thấy tay vẫy từ xa khi lời dẫn nhắc tới bàn tay. | Đã giữ `IMG-M32-01` a03. Có thể dùng mặt nạ trong CapCut để lộ cánh tay đúng câu. |
| M33-002 | Qua ô cửa bên phải thấy các kỹ thuật viên đang di chuyển dây hở ở chân một trụ PH-GOS. Giữ góc máy cao, cửa bên trái và hướng sáng như M32. | Đã giữ `IMG-M33-01` a01, dùng mô tả trụ H3 của tập. |
| M33-003–004 | Vai áo và cánh tay che dần trụ. Khép khe sáng cuối cùng rồi cắt sang đen ngay ở “The feed cuts out.” Gears lên tiếng sau đó. | Đã giữ `IMG-M33-02` a02. Nhiễu và điểm cắt dựng trong CapCut. |

**Kiểm tra các ảnh a01 sau khi tạo, 2026-12-10.** Ba prompt trong bảng đã được duyệt, ba hình đang chờ người dùng chọn. M32-01 có bóng kỹ thuật viên dưới đèn đỏ nhưng tay giơ lên còn các chỗ nhô giống ngón tay. M33-01 thấy rõ ba người ở chân trụ, cuộn đồng và chân chống khớp hình đã dùng ở INTRO. M33-02 dùng được cho nhịp đám đông che thiết bị, nhưng còn thấy cả mảng tường phía trên và thiếu cánh tay với vào ống kính ở M33-004. Đèn đỏ bên trái nối được qua ba ảnh; khoảng cách đến cửa và bố trí thiết bị thay đổi. Ảnh hành lang của Luis Moya có lối đi vòm lưới, lan can và một người ở mép phải. Bỏ ứng viên này cho nhịp hành lang trống của cùng camera.


**Vòng 2, 2026-12-10.** Người dùng giữ IMG-M33-01 a01 cho M33-002. IMG-M32-01 a02 làm rõ viền bàn tay, còn khá tròn. IMG-M33-02 a02 có tay áo chạm kính, còn khe chéo giữa khung cho nhịp cắt đen. Hai bản a02 đang chờ duyệt tại [trang so ảnh](capcut/P05_camera_review.html).

**Vòng 3, 2026-12-10.** Giữ IMG-M33-02 a02 cho M33-003–004. IMG-M32-01 a02 bị loại vì bàn tay quá tròn. Bản a03 giữ góc toàn, mép cụt sẫm ngang gốc ngón; phía ngón cái còn một mẩu nhô. Chờ người dùng duyệt a03 cho M32-005–006.

**Chốt vòng 3, 2026-12-10.** Người dùng giữ IMG-M32-01 a03. Ba hình nhân vật trên camera đã chốt. Theo timeline P05, M32-004 giữ lời kể về tiếng hét ngoài khung, đã chốt bỏ hiệu ứng tiếng hét. M32-005 bắt đầu bằng tiếng cười méo trước khi lộ người; M32-006 lộ tay. M33-002 chuyển về chân trụ; M33-003–004 đám đông che thiết bị rồi che ống kính.

## P05 — Đề xuất hình và âm cho các cảnh còn lại M31–M36 (2026-12-10, user duyệt "Kế hoạch P05: duyệt (đủ 7)")

Dựa trên `scripts-en/SCP-6820/part05-review.md` (đã duyệt), timeline `data/timeline/part05.json` (mốc tính từ đầu P05), Visual Bible (H6 thang máy; bunker M35 cần anchor riêng; cấm hình: tua đỏ ngũ giác mở từ M34) và kho asset của tập. Không nhạc (như P04). Thẻ chữ, danh sách người dự, chữ đỏ dựng trong CapCut, không dùng AI.

**Đã tìm trước khi đề xuất tạo ảnh:**
- Wiki: trang SCP-6820 Addendum V, SCP-055, SCP-3125, Antimemetics Division Hub đều không có ảnh nội dung (chỉ ảnh giao diện). Không có hình chính thức của 3125 hay 055. Brief cấm tả hình dạng 055 và 3125.
- Pexels (2026-12-10): "freight elevator", "elevator inside", "elevator shaft" chỉ ra thang chở khách hoặc giếng thang trống, không có buồng thang công nghiệp chở sáu người; "bunker control room", "underground room" ra hầm trú bom cổ hoặc phòng giám sát có người lộ mặt. Đèn đỏ: Pexels 5523892 (LED đỏ nhấp nháy, vòng lặp) dùng được nhưng ảnh `IMG-M22-01` của chính cơ sở hợp hơn.
- Kho tập: dùng lại 11 ảnh đã giữ (bảng dưới) thay vì tạo mới.

### Hình theo câu

| Câu (mốc P05) | Hình | Nguồn |
|---|---|---|
| M31-001 (0,0) | Thẻ "ADDENDUM 6820.V: Emergency Conference" + "VIDEO TRANSCRIPT OVERKILL/13 — 2022/01/07", rồi chữ "RAGE STATE EVENT" kiểu Typewriter như H07 P04, nền `IMG-M04-03` tối | Dùng lại |
| M31-002 (2,3) | Chữ đỏ H12 *epiphany*, làm y như H05–H11 (REDNOTE, Glitchy 100, Color Glitch 2) | Dùng lại cách dựng |
| M31-003 (3,2) | `IMG-M21-01` dãy 13 Sink: chín trụ tắt dần bằng lớp mặt nạ tối trong CapCut | Dùng lại |
| M31-004–005 (6,3–19,6) | `IMG-M20-01` hồ sơ File 2 → `IMG-M22-02` tay xoay van → `IMG-M22-03` axit, giảm màu như hồi tưởng. Tại "this record does not say" cắt về đen 0,5 s | Dùng lại |
| M31-006 (19,6) | `IMG-M22-01` catwalk bỏ lại, đèn xoay đỏ | Dùng lại |
| M31-007 (26,8) | Hình hiện tại: thẻ "ACCESS SHAFT — SEALED". Ở "Back in August": `IMG-M17-01` catwalk cụt vào bê tông (gọi lại P02) | Dùng lại |
| M31-008 (35,8) | `IMG-M22-01` tối dần, nhiễu rồi đen ở "the line goes dead" | Dùng lại |
| M31-009 (40,2) | `IMG-INTRO-01` cửa thang hàng (1,5 s) → **IMG-M31-01** buồng thang đang xuống | Mới (AI, H6) |
| M31-010 (47,8) | IMG-M31-01 + thẻ danh sách người dự, ba dòng O5-7/10/12 để trống | Mới + CapCut |
| M32-001–002 (59,6) | IMG-M31-01 cắt gần, thẻ tên O5-7 mờ | Dùng lại ảnh mới |
| M32-003 (66,2) | **IMG-M32-02** tay Gears trên máy tính bảng, chùm chiếu lên vách lưới thang; ô chiếu để trống để ghép hình camera | Mới (AI) |
| M32-004–M33-004 | Hình camera đã chốt ghép vào ô chiếu (IMG-M32-01, M33-01, M33-02). Các câu thoại trong thang cắt về IMG-M32-02 hoặc IMG-M31-01 | Đã chốt |
| M32-014 (110,5) | **IMG-M32-03** góc buồng thang trống ở mép khung, đèn lồng sắt; thẻ tên O5-7 tắt, không âm | Mới (AI) |
| M33-005–007 (145,8) | Ô chiếu còn nhiễu tĩnh trên IMG-M32-02; O5-12 nói trên IMG-M31-01 (thẻ tên mờ) | Dùng lại |
| M34-001–004 (160,5) | **IMG-M34-01** nhìn từ trên xuống mấy chiếc máy tính bảng sáng trong tay, màn trống (chữ thông báo dựng CapCut) | Mới (AI) |
| M34-005 (178,1) | Chữ "rage-state" font máy bật riêng một dòng (như WAN ở P04), không đỏ | CapCut |
| M34-006–007 (183,1) | IMG-M31-01 cắt khác; ở "outside the Noösphere" dùng lại `IMG-M23-02` (đám hạt memeplex) mờ, tối | Dùng lại |
| M34-008–009 (214,1) | Thẻ hồ sơ "SCP-3125" trên nền đen-đỏ; hai dòng chữ "MEME — spreads" / "ANTIMEME — hides" hiện theo câu | CapCut |
| M34-010 (232,4) | `IMG-M33-02` (đám kỹ thuật viên) tối, chậm, gọi lại M33 | Dùng lại |
| M34-011–012 (241,1) | Thẻ chữ, ở "wiped from the world" chữ bị xoá dần khỏi thẻ | CapCut |
| M34-013 (255,7) | `IMG-M18-01` cửa hầm tròn đóng kín (phòng kín ở Site-41) | Dùng lại |
| M34-014–015 (260,8) | **IMG-M34-02** hai bóng người quay lưng trong buồng thang, khối đỏ hình ngũ giác lướt vào từ mép khung; không cảnh xuyên người, không máu. Ở "disappear" cắt sang IMG-M32-03 (chỗ trống), hai thẻ tên tắt cùng lúc | Mới (AI) |
| M34-016 (274,4) | Thẻ danh sách người dự: quét chọn làm lộ ba tên trong suốt | CapCut |
| M34-017 (284,8) | **IMG-M34-03** cửa thang mở vào buồng trung tâm bunker tối | Mới (AI, anchor bunker H8 mới) |
| M35-001–005 (290,8) | **IMG-M35-01** buồng trung tâm bunker, ba người đứng quay lưng (O5-3 nữ, Gears nam, Genevieve nữ), bàn điều khiển tắt. Giữ ~2 s im sau M35-005 | Mới (AI, H8) |
| M36-001–005 | IMG-M35-01 các góc cắt khác | Dùng lại ảnh mới |
| M36-006 (343,2) | IMG-M34-01 cắt gần một máy tính bảng, ngón tay bấm (dùng lại) | Dùng lại ảnh mới |
| M36-007–011 (349,1) | Thẻ "SCP-055" hiện rồi mờ đi ngay; M36-011 chữ "what it is not" giữ lại | CapCut |
| M36-012 (371,9) | Thẻ "Antimemetics Division" mờ | CapCut |
| M36-013–014 | IMG-M35-01 | Dùng lại |
| M36-015–016 (385,4) | Ở "not its own thought" / "a copy inside its memory": `IMG-M16-04` mặt vỏ lõi | Dùng lại |
| M36-017–018 | IMG-M35-01 cắt gần; ~1,5 s lặng sau "anti-idea" | Dùng lại |
| M36-019 (405,8) | Thẻ «END TRANSCRIPT» + "AFTERWORD: See ADDENDUM 6820.VI.", rồi đen, im | CapCut |

Mặt người: không lộ (D3). O5-7, O5-10, O5-12 không mang dấu hiệu giới tính trong ảnh (nguồn không nói; giọng là lựa chọn sáng tác), chỉ vai áo tối, một phần ngoài khung, giống O5-8. O5-3 nữ ("her worktablet"). Gears: tóc muối tiêu, vest tối; Genevieve: tóc nâu sáng gợn sóng ngang vai, blazer be (CHARACTER_VISUALS).

**Ảnh AI mới: 7.** IMG-M31-01, IMG-M32-02, IMG-M32-03, IMG-M34-01, IMG-M34-02, IMG-M34-03, IMG-M35-01. Bunker cần anchor mới H8 viết vào Visual Bible khi viết prompt. Phương án gọn 5: bỏ IMG-M32-03 (dùng IMG-M31-01 với mặt nạ che một người) và IMG-M34-03 (cắt thẳng từ thang sang IMG-M35-01).

### Âm

| Cue | Câu | Việc | Nguồn |
|---|---|---|---|
| `SFX-P03-REDNOTE` | M31-002 | Sting chữ đỏ chung | Dùng lại |
| `SFX-P03-ALARM` | M31-006 | Còi sơ tán xa, nhỏ dưới giọng | Dùng lại |
| `SFX-REC-BEEP` | Thẻ BEGIN/END TRANSCRIPT (M31-009, M36-019) | Beep đầu/cuối bản ghi như bản ghi 2006 | Dùng lại |
| `SFX-P05-CAMERA-LAUGH` | M32-005 | Mức C đã chốt (v5) | Đã tải |
| **AMB-P05-ELEVATOR** | M31-009 → M34-015 | Tiếng cáp và động cơ thang chạy đều, lặp được ~4 phút, rất nhỏ | Tìm mới |
| **SFX-P05-SIGNAL-LOSS** | M31-008, M33-004 | Nhiễu radio/video ngắn rồi tắt hẳn; một file cho mọi lần mất tín hiệu | Tìm mới |
| **SFX-P05-BLEEP** | M32-007 "fuck", M36-004 "shit" | Tiếng bleep kiểm duyệt, đặt vào khoảng trống đã chừa trong voice | Tìm mới |
| **SFX-P05-NOTIFY** | M34-003 | Thông báo máy tính bảng, vài tiếng chồng nhau | Tìm mới |
| **SFX-P05-ELEVATOR-STOP** | M34-017 | Kẽo kẹt, chậm lại, dừng, cửa mở | Tìm mới |
| **AMB-P05-BUNKER** | M34-017 → M36-019 | Nền phòng kín, quạt thông gió trầm | Tìm mới |

Chỗ im: M34-015 "without a sound": tắt hẳn nền thang đúng câu này (nguồn "silently"), không SFX cho chi đỏ; nền quay lại bằng tiếng kẽo kẹt ở M34-017. Cuối M35 và cuối M36 giữ lặng như ghi chú kịch bản.

**Tiến độ sau duyệt, 2026-12-10.** User: "C34 mức C ok; Kế hoạch P05: duyệt (đủ 7)". Bảy prompt `IMG-M31-01, IMG-M32-02, IMG-M32-03, IMG-M34-01, IMG-M34-02, IMG-M34-03, IMG-M35-01` ở trạng thái draft trong `data/images.json` (H6 v2 và H8 v1 trong Visual Bible), chờ duyệt lô, chưa gọi gateway. Sáu cue âm `P05-ELEVATOR, P05-SIGNAL-LOSS, P05-BLEEP, P05-NOTIFY, P05-ELEVATOR-STOP, P05-BUNKER` đã đăng ký và tìm; 19 mẫu nghe thử ghép voice ở vòng v6 trang `capcut/P05_sfx_review.html`, chưa tải bản chính. Khoảng bleep đo trên `part05.wav`: "fuck" 92,55–92,95 s; "shit" 332,32–332,84 s.

**Chọn âm v6, 2026-12-10.** User: "ELEVATOR C10; SIGNAL C08; BLEEP C07; NOTIFY C11 (nhỏ hơn); STOP C14 (nhỏ hơn); BUNKER C09". Đã tải: `AMB-P05-ELEVATOR` (Commons, PD, 75,4 s, cần lặp tới ~4 phút), `SFX-P05-SIGNAL-LOSS` (Mixkit #2563), `SFX-P05-BLEEP` (Mixkit #1082; tiếng bíp chỉ 0,26 s đầu file, lặp để lấp khoảng 0,40 s và 0,52 s), `SFX-P05-NOTIFY` (Mixkit #2574), `SFX-P05-ELEVATOR-STOP` (TiếngĐộng, chưa rõ license), `AMB-P05-BUNKER` (Mixkit #3080, 60 s, cần lặp). CREDITS cập nhật. Vòng v7: NOTIFY và STOP hạ 4 dB so với v6, chờ user nghe.

**Vòng ảnh 2 + âm v8, 2026-12-10.** User: "NOTIFY; STOP: nhỏ thêm; sửa M34-02 (theo đề xuất); IMG-M35-01: 3 người nên nhìn vào nhau". Giữ a01 của IMG-M31-01, M32-02, M32-03, M34-01, M34-03 (CREDITS cập nhật). IMG-M34-02: a02 bị bộ lọc an toàn của gateway chặn (violence), viết lại mềm hơn → a03 hai khối đỏ tiết diện ngũ giác vươn từ tiền cảnh về phía lưng hai O5, chưa chạm. IMG-M35-01: a02 (ba người quay vào nhau) lộ một phần mặt Genevieve, Gears cúi gập, bàn phản chiếu → sửa lỗi thành a03 nhìn từ trên xuống, bàn đen mờ. Hai ảnh a03 chờ user. Âm v8: NOTIFY, STOP hạ tổng 8 dB so với v6, chờ nghe.

---

## P06 — Đề xuất hình, âm và nhạc M37–M45 (2026-12-12, chờ user duyệt)

Dựa trên `scripts-en/SCP-6820/part06-review.md` (đã duyệt, bố cục PA-B: thơ làm kết), timeline `data/timeline/part06.json` (07:25.39; mốc tính từ đầu P06), Visual Bible (cấm hình: ảnh/hình dạng 682 mở từ M41–M44, nhện mở từ VI, `Erasure.jpg` mở từ M41; mọi nơi: không mặt, không máu) và kho asset của tập. Phần lớn P06 là **chữ trên nền tối**: thẻ tài liệu, chữ đỏ, bài thơ đều dựng trong CapCut, không AI.

**Đã kiểm trước khi đề xuất:**
- **`Erasure.jpg` (wiki, `https://scp-wiki.wdfiles.com/local--files/scp-6820/Erasure.jpg`): chuỗi giấy phép đã truy đủ** (2026-12-12). Box SCP-6820: Liryn, HarryBlank, Placeholder McD, CC BY-SA 3.0, "derivative of SCP-682's image". Box SCP-682 (đọc 2026-12-12): `monster8editub9-new.jpg`, OccultistMave, CC BY-SA 3.0, derivative of "Beached humpback whale at Kincaid Park. Anchorage, Alaska", Paxson Woelber, CC BY 2.0 (Flickr, qua web.archive). Cả ba lớp cho phép dùng lại có ghi công; CREDITS ghi đủ ba lớp. Đây là blocker cũ ở `research/SCP-6820/notes.md` mục cuối.
- Không có ảnh chính thức nào của 6820-A, của buồng log Addendum B, hay của SCP-055 (P05 đã kiểm).
- Kho tập: dùng lại 8 ảnh đã giữ (bảng dưới).

### Hình theo câu

| Câu (mốc P06) | Hình | Nguồn |
|---|---|---|
| M37-001 (0,0) | Thẻ "ADDENDUM 6820.VI: Final Termination Attempt" trên nền gần đen `rgb(10,0,0)`; nhãn "INTENTION" hiện góc thẻ | CapCut |
| M37-002 (2,8) | Thẻ "SCP-055" hiện rồi mờ ngay (như P05 M36); sau đó `IMG-M16-04` mặt vỏ lõi, tối | CapCut + dùng lại |
| M37-003–004 (15,7) | `IMG-M16-04` Zoom In chậm; dòng chữ "utility function" font máy + "+1 condition" gõ thêm vào cuối dòng | Dùng lại + CapCut |
| M37-005 (30,3) | Nhãn "INTERACTION:" một mình trên nền tối | CapCut |
| M38-001 (35,0) | Thẻ "INTERACTION: [DATA LOST]" (`<tt>`), nhiễu nhẹ 0,3 s | CapCut |
| M38-002 (39,7) | Chữ đỏ H13 *apotheosis*: làm y như H05–H12 (REDNOTE, Glitchy 100, Color Glitch 2) | Dùng lại cách dựng |
| M38 câu mới (40,7) | Nhãn "RESULT:" rồi bên dưới một khối dòng đỏ **mờ, không đọc được** (đã nhoè) trượt lên ra khỏi khung: người xem thấy có thứ ở đó nhưng chưa đọc | CapCut |
| M41-004–003 (51,2) | Trang trống cuộn xuống → dòng "ERR: Another file is available. Click to view." (đủ chữ trên hình) → con trỏ bấm → đổi thành "Repulsive."; glitch nhẹ | CapCut |
| M42-001 (62,3) | Khung tài liệu kiểu Foundation cũ (nền xám nhạt, chữ đen, khác hẳn giao diện ADMONITION): đổi giao diện là tín hiệu | CapCut |
| M42-002 (70,1) | **`Erasure.jpg`** trong khung tài liệu, caption nguyên văn của trang; Zoom In rất chậm vào bãi trống | WIKI (CC BY-SA 3.0) |
| M42-003 (83,1) | Dòng "Object Class: ~~Safe / Euclid / Keter~~" → "Perfect" (`<tt>`) | CapCut |
| M43-001–002 (88,5) | Dòng "███-███ must be destroyed as soon as possible." hiện cùng lời đọc | CapCut |
| M43 QĐ4 (~94) | 10 bản sao thêm, nhanh dần 0,6 → 0,15 s, xếp chồng lệch xuống; dòng 11 đứng yên 1 s; Misaligned Glitch theo SFX | CapCut |
| M43-003–011 (94,4–184) | Thẻ tài liệu cuộn theo câu, cụm trích nguyên văn nổi đậm (`conversation`, `know the truth`, `threat of disgust`, `tortured with acid`, `SCP-079` đỏ). Ở "tortured with acid": `IMG-M22-03` axit 2 s, giảm màu | CapCut + dùng lại |
| M43-012–013 (184,6) | Thẻ "SCP-682" chỉ chữ; ba cặp so sánh hiện song song: Keter ↔ Perfect, ×1 ↔ ×11, rage-state ↔ conversation | CapCut |
| M43-014 (212,4) | Trở lại `Erasure.jpg` tối dần | Dùng lại |
| M44-001–002 (219,4) | Thẻ "Addendum ███-B: Portion of recorded transcript of ________" (khoảng trống bôi đen thoáng hiện "nightmare" 0,4 s, không nói); thẻ "<Begin Log, skip to 00h-21m-52s>" | CapCut |
| M44-003–012 (233,6) | **IMG-M44-01** (mới): buồng giam tối, nhìn từ sau lưng một phụ nữ tóc nâu sáng gợn sóng ngang vai, blazer be, cầm micro cầm tay trong bóng tối; phía trước chỉ là đen. Thẻ log đè mờ phía dưới: tên người nói theo lượt | Mới (AI) |
| M44-019 (264,8) | IMG-M44-01 cắt gần tay cầm micro đưa ra; nhãn "Dr. ███" bôi đen đúng lúc tiếng REDACTION; ở "three points of light": ba chấm sáng nhỏ bật trong bóng tối (CapCut vẽ, không mắt bò sát) | Ảnh mới + CapCut |
| M44-015 (280,6) | Chữ "disgusting…" đỏ đậm trên thẻ log | CapCut |
| M44-016 (283,6) | **IMG-M44-02** (mới): sàn buồng ngập chất lỏng sủi bọt dâng lên, chiếc micro rơi nằm trong đó đang tan; không người, không máu. Cắt đen ở "screams" | Mới (AI) |
| M44-017–018 (291,5) | Thẻ hai cột: "682-B: the creature in the acid" ↔ "███-B: Genevieve"; ở câu cuối chỉ còn cột phải | CapCut |
| M44 cuối | Thẻ "<End Log>", đen ~2 s | CapCut |
| M45-001–002 (309,3) | Thẻ NOTICE của P01 chớp lại (cùng file thẻ P01) trên nền tối | Dùng lại |
| M45-003 (329,2) | `IMG-M31-01` buồng thang (gọi lại P05) → chớp `IMG-M34-04` 3125 0,6 s ở chữ "3125" → thẻ "SCP-055" hiện rồi mờ | Dùng lại |
| M39-015 (348,5) | Đen; khối "RESULT:" đỏ đã nhoè ở M38 trở lại, lần này rõ dần | CapCut |
| M39-002–013 (359,8–439) | Thơ: chữ thường đỏ, monospace đậm như `.lizard`, căn giữa, hiện theo từng dòng của khổ khi giọng đọc; "perfection" và "I am perfect" giữ lâu thêm ~0,5 s | CapCut |
| M39-014 (439,3) | Khổ cuối: các dòng trước tắt; "true" một mình to kín màn hình, rồi "hatred" thay chỗ, to hơn, giữ ~2 s, rung glitch nhẹ, cắt đen | CapCut |
| Kết | Đen 2,5 s → thẻ "TERMINATION ATTEMPT" ~3 s → đen. Không hiện "CHAOS THEORY" | CapCut |

Mặt người: không lộ (D3). Không vẽ 682, không mắt bò sát, không nhện; ba chấm sáng M44 là chấm sáng trừu tượng do CapCut vẽ.

**Ảnh AI mới: 2.** IMG-M44-01 (Genevieve cầm micro trong buồng tối; dùng anchor Genevieve trong CHARACTER_VISUALS), IMG-M44-02 (axit dâng, micro tan). **Phương án gọn 1:** bỏ IMG-M44-02, dùng lại `IMG-M22-03` axit của P03.

### Âm

| Cue | Câu | Việc | Nguồn |
|---|---|---|---|
| `SFX-P05-SIGNAL-LOSS` | M38-001 "data lost" | Nhiễu ngắn rồi tắt | Dùng lại |
| `SFX-P03-REDNOTE` | M38-002 H13 | Sting chữ đỏ chung | Dùng lại |
| **SFX-P06-CLICK** | M41 | Tiếng bấm chuột khô, rất nhỏ | Tìm mới |
| **SFX-P06-LOOP-ERROR** | M43 QĐ4 | Tiếng lỗi lặp (glitch/stutter số), ~3–4 s, có thể cắt theo nhịp 10 dòng; dừng hẳn ở dòng 11 | Tìm mới |
| `AMB-P03-M22-BED` | M42–M43 | Nền máy trầm rất nhỏ dưới phần đọc tệp 682 | Dùng lại |
| `SFX-REC-BEEP` | M44 Begin/End Log | Beep bản ghi | Dùng lại |
| **AMB-P06-CHAMBER** | M44-003 → tiếng thét | Phòng kín vang hẹp, ù thấp, đôi khi giọt nước | Tìm mới |
| **SFX-P06-MIC** | M44-019 | Tiếng micro bị cầm/đưa lại gần (sột soạt, thump nhẹ) | Tìm mới |
| **SFX-P06-ACID-FLOOD** | M44-016 | Nước tràn vào + sủi xèo | Tìm mới |
| **SFX-P06-SCREAM** | M44-016 "screams" | Tiếng thét nữ có giấy phép, bị nghẹt qua micro, cắt cụt ở đen | Tìm mới |
| `SFX-INTRO-HEARTBEAT` | M39 khoảng nghỉ → khổ 13 | Nhịp đập chậm dưới nhạc dâng (nối lại INTRO); tắt cùng nhạc trước "true" | Dùng lại |
| `SFX-P03-OVERKILL-HIT` (tuỳ chọn) | M39-014 "hatred" | Một cú trầm duy nhất khi "hatred" hiện; nếu bỏ thì im hoàn toàn | Dùng lại |

**Giọng log thêm khàn (user "Branok, log thêm khàn khi dựng"):** 6 dòng ROLE_ENTITY ở M44 qua hiệu ứng giọng CapCut (ứng viên: hạ cao độ nhẹ + lớp méo/khàn), chọn bằng nghe thử ở bước handoff dựng; thơ M39 giữ giọng sạch, chỉ vang nhẹ.

### Nhạc (thủ công, brief)

- **MUS-P06-FINALE**, dùng duy nhất ở cao trào cuối part. Vào dưới M39-015 ("So here, at last…") ở mức rất thấp; khoảng nghỉ 2–3 s gần im (chỉ một tiếng trầm); rồi dâng chậm dưới 13 khổ, nhịp đập chậm, dồn lên ở khổ 12–13; **cắt hẳn** ngay trước "true". Sau đó là im lặng, "true", "hatred", đen.
- Tính chất: drone tối, dây hoặc synth trầm, không giai điệu dễ nhớ, không trống dồn kiểu trailer, không lời. Dài ≥ 1:40 (M39-015 348,5 → "true" ~443). Cần có điểm cắt sạch hoặc chịu được cắt cứng.
- Nguồn do user chọn và tải (thư viện có giấy phép, ví dụ YouTube Audio Library hoặc Pixabay Music); tôi không tải nhạc. Ghi tên file vào `production/SCP-6820/assets/` và CREDITS khi có.
- Phần còn lại của P06 không nhạc (như P03–P05).
