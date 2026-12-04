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
