# SCP-6820 — P01-TEST: chọn lớp nhìn L2

Mục đích: chọn **một** lớp nhìn (L2) phủ cả tập (Visual Bible §2), bằng cách
dựng cùng một đoạn với 4 ứng viên rồi so trên điện thoại.

Trạng thái: **BỎ QUA (user, 2026-12-01).** L2 được chọn ngay khi dựng P01; xem
`P01_CAPCUT_EDIT.md` mục A5. File này giữ lại làm lịch sử.

## 1. Đoạn thử

Đoạn P01 04:11.5–05:28.1 (76,6 s) gồm S10–S13. Đoạn này có đủ ba thứ L2 phải
xử lý được:
- thẻ chữ;
- ảnh sáng, ngả xanh (ảnh lõi wiki);
- ảnh tối, có đỏ (buồng ngầm AI).

| Slot | Trong đoạn thử | Line | File | L1 (kéo hết clip) |
|---|---|---|---|---|
| S10 | 0:00.0–0:13.7 | M04-003 | CARD chữ `1968 ——— 05.08.2021`, trắng-xám `#C9CED1` trên nền `#060001` | Black Fade vào/ra |
| S11 | 0:13.7–0:33.9 | M04-004 | [IMG-M04-03.jpg](assets/visuals/found/IMG-M04-03.jpg) | Zoom In chậm |
| S12 | 0:33.9–0:55.7 | M04-005 | [IMG-M04-02.jpg](assets/visuals/found/IMG-M04-02.jpg) | Zoom Out |
| S13 | 0:55.7–1:16.6 | M04-006 | [IMG-M04-01-a01.jpg](assets/visuals/generated/IMG-M04-01-a01.jpg) | Pan Left |

**Voice:** dùng `voice/assembled/part01.wav` cắt 04:11.5–05:28.1. Bản cắt sẵn
(file tạm, có thể tạo lại) nằm ở scratchpad của phiên 2026-12-01.

**Không gắn L3** trong phép thử (Chromatic ở "erased", glitch), để chỉ so L2.

### Khung cắt

- **S11:** cắt cận nửa trên lõi và vòng treo. Scale khoảng 165%, tâm khung ở
  khoảng 40% ngang, 30% dọc. Đáy ảnh (bình khí, lan can sáng) phải ra ngoài
  khung. Không lộ toàn thân lõi (để dành tới M16).
- **S13:** góc cắt khác S08, ví dụ nửa dưới có khe đỏ. Thêm một lớp màu đặc
  `#941618`, blend Multiply hoặc Overlay, opacity khoảng 30%. Lớp này là trạng
  thái "vẫn chạy", không thuộc L2.

## 2. Cách dựng (một project, 4 lần xuất)

1. Dựng nền **một lần**: voice, 4 slot và L1 như bảng trên. Chưa có effect phủ.
2. Thêm **grain nhẹ** cho mọi biến thể (Bible: L2 = hiệu ứng + grain nhẹ). Dùng
   Adjust → Grain khoảng 10, gắn cho cả 3 ảnh.
3. Thêm một track effect phủ toàn đoạn 0:00–1:16.6 bằng ứng viên A. Xuất bản
   1080p. Thay effect bằng B, xuất tiếp; làm tương tự với C và D.
   - Để mức mặc định trước. Nếu effect có thanh cường độ và mặc định quá
     nặng, xuất thêm bản khoảng 50% và ghi lại giá trị.

| Mã | Ứng viên | Nguồn (SEEN IN USER DRAFT) | Ghi chú |
|---|---|---|---|
| A | Noise | 6488, phủ 100% | Grain/nhiễu, giữ màu gốc |
| B | Antique Cinema | 6747 (điểm nhấn) | Phim cũ, có thể ngả vàng: xem có làm hỏng đỏ không |
| C | Dark Night | 6659 (điểm nhấn) | Tối, lạnh: hợp M01–M04 nhất trên lý thuyết |
| D | Adjust tay | dự phòng | Gắn Adjust lên cả đoạn: Saturation −30, Contrast +15, Brightness −10, Vignette +20 (Grain đã có ở bước 2) |

Tên file xuất: `P01-TEST-A-noise.mp4`, `-B-antique.mp4`, `-C-darknight.mp4`,
`-D-adjust.mp4`.

Chưa kiểm effect nào là Free hay Pro trong bản CapCut hiện tại. Nếu một
ứng viên bị khoá Pro, ghi lại và bỏ qua.

## 3. Cách xem

- Xem cả 4 bản **trên điện thoại**, độ sáng màn hình khoảng 50%, xem cả màn
  hình. Có thể xem thêm trên máy tính, nhưng điện thoại là thước đo chính.
- Xem liền 4 bản, cùng một chỗ, cùng ánh sáng phòng.

## 4. Tiêu chí

| # | Câu hỏi | Đạt khi |
|---|---|---|
| 1 | Ảnh lõi S11 có bị kéo về tối, lạnh không? | Không còn cảm giác xanh sáng của render gốc |
| 2 | Chi tiết trong tối (catwalk S13, mặt lõi S11) còn thấy không? | Thấy được hình khối, không bết đen |
| 3 | Đỏ ở khe sáng S13 còn đúng đỏ không? | Không ngả cam, nâu hay hồng |
| 4 | Chữ ở thẻ S10 có đọc rõ trên điện thoại không? | Đọc ngay, không bị nhiễu ăn nét |
| 5 | Hạt sáng S12 có bị nhiễu làm rối không? | Vẫn phân biệt hạt với nhiễu |
| 6 | Xem 76 s có mệt mắt, nhấp nháy không? | Không; nghĩ tới việc xem 40+ phút |
| 7 | Ba ảnh khác nguồn (wiki, stock, AI) có trông cùng một tập không? | Có |

Tiêu chí 6 và 7 quyết định nhiều nhất, vì L2 phủ cả tập.

## 5. Kết quả

Chưa dựng. Sau khi có 4 file xuất, gửi đường dẫn để agent cắt frame và đo
độ sáng/màu từng slot, làm bằng chứng bổ sung cho mắt người xem. Quyết định
cuối là của user.

| Mã | Cường độ đã dùng | Tiêu chí đạt | Ghi chú |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |
| D | | | |

Chốt: — (cập nhật vào VISUAL_BIBLE §2 và CURRENT_STATE khi chọn)
