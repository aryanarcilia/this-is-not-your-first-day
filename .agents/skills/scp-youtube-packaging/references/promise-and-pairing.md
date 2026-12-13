# Lời hứa và cặp title + thumbnail (kênh SCP tiếng Anh)

Phỏng theo `youtube-philosophy-ai/skills/youtube-packaging/references/promise-and-pairing.md`,
chỉnh cho truyện SCP kể lại.

## Gu của kênh (user, 2026-12-13, SCP-6820 V01)

- **Title mặc định: `SCP-XXXX: <Tên chính thức>`**; SCP thuộc một series (canon/hub) thì
  mở đầu bằng tên series trong ngoặc vuông: `[ADMONITION] SCP-6820: Termination Attempt`.
  Title kiểu kể chuyện/câu hỏi ("A File Sent from a Timeline That Didn't Survive")
  bị bác: làm hồ sơ xa lạ, rời giọng giả tài liệu và sự đen tối của hồ sơ.
  Chỉ đề xuất hướng khác khi user hỏi.
- **Thumbnail mặc định:** ảnh gốc của hồ sơ (ảnh wiki của chính SCP, đã kiểm quyền)
  chỉnh màu theo trạng thái đáng sợ nhất trong hồ sơ, chồng **bóng mờ (double
  exposure)** của các thực thể liên quan trong tập, chữ `SCP-XXXX` lớn + nhãn tên
  chính thức. Không có ảnh gốc thì mới dùng nền AI. Ảnh ghép từ ảnh CC BY-SA là
  phái sinh CC BY-SA: ghi nguồn các lớp trong credit.
- Đưa thực thể của cú lật cuối lên thumbnail là quyết định spoiler của user; nêu rõ khi đề xuất.
- **Đặc tính series** (user, 2026-12-13): title và thumbnail mang dấu riêng của series theo
  `production/SERIES_IDENTITY.md` (tiền tố `[ADMONITION]`, `[DELETED]`, chữ giãn kiểu
  `B L A C K B O X`, con dấu/logo của series). SCP độc lập: chỉ `SCP-XXXX: <Tên>`.
- Tên gọi của kiểu thumbnail này: **key art** (ảnh chủ đạo kiểu poster phim) dùng kỹ thuật
  **double exposure / ghost overlay** (bóng mờ chồng lớp).

## Kiểm tra lời hứa

Mỗi cặp phải trả lời được:

1. Người xem đọc title + nhìn thumbnail sẽ mong gì?
2. Video trả điều đó ở đâu? Ghi mốc: phút đầu (cold open, NOTICE), part, cảnh.
3. Có từ nào mạnh hơn hồ sơ không ("true", "banned", "most dangerous",
   số liệu không có trong bài)? Có thì hạ xuống hoặc bỏ.
4. Có tiết lộ điều brief giữ kín không (danh tính thực thể, kết cục)? Có thì
   chỉ dùng khi user chọn, và ghi vào `creator_decisions_vi`.

## Title và thumbnail làm hai việc khác nhau

- Title: tên hồ sơ theo dạng của series (xem trên). Chỉ khi user hỏi hướng khác mới đề
  xuất title có tiền đề/câu hỏi.
- Thumbnail: một chủ thể (chính SCP đó), một cảm giác (mối đe doạ), chữ `SCP-XXXX` lớn +
  nhãn tên chính thức + dấu series; tối đa 2 dòng chữ chính.
- Ảnh là minh hoạ của tập, theo Visual Bible; không tạo hình nhân vật/thực thể
  mà tập cấm (D3 không lộ mặt; thực thể bị giấu danh tính).
- Đọc được ở 320×180: chữ lớn, tương phản, chừa vùng tối cho chữ.

## Tránh

- Gắn tên SCP nổi tiếng khác vào title/thumbnail để câu view khi video chỉ nhắc qua.
- "Explained" khi video là kể lại, không phải phân tích.
- Ảnh AI trông như "ảnh rò rỉ thật"; mọi ảnh là minh hoạ.
- Chửi thề, máu me trong title/thumbnail (giới hạn quảng cáo).

## Chương

Chỉ lấy mốc từ `exports/spans.json` (offset thật của bản dựng) hoặc mốc user
đã kiểm (`at:`). Nhãn nói đúng phần đó kể gì, không SEO, không spoil.
