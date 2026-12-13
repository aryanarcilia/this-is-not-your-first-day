# ElevenLabs audio tags (eleven_v4) — bảng trạng thái

Tạo 2026-12-06. `tools/voice/delivery.py` đọc bảng này khi lint
`production/SCP-XXXX/voice/delivery/partNN.md`:
- tag **không có trong bảng** → cảnh báo "tag mới — audition trước";
- `tài liệu` / `đề xuất` → cảnh báo "chưa nghe đạt trên giọng của mình";
- `nghe đạt` → không cảnh báo;
- `không đạt...` → **lỗi**, không compile.

Quy tắc cứng (user 2026-12-06): **tag chỉ dành cho vai ElevenLabs.** Aryice
không diễn được tag (sẽ đọc thành chữ), nên khối delivery cho vai Aryice là
lỗi, và đường Aryice từ chối mọi chữ trong ngoặc vuông. Kịch bản Markdown và
phụ đề không bao giờ chứa tag. Bỏ tag đi thì lời phải trùng nguyên văn câu
(thoại type 1 không bị sửa).

Ghi nhận từ repo khác (interactive-video, tiếng Việt, eleven_v4): tag xếp chồng
được (`[warm, smiling, sweet]`), không bảo đảm được tuân thủ; `[whisper]` làm
giọng nhỏ hẳn; request chỉ có tag bị từ chối (HTTP 400 `input_text_empty`); kết
clip bằng `...` làm chữ cuối kéo dài. v4 không hỗ trợ SSML `<break>`: ngắt bằng
dấu câu. Những điều này là gợi ý, chưa kiểm trên giọng tiếng Anh của kênh.

Chỉ đổi trạng thái thành `nghe đạt` / `không đạt` từ lời user sau khi nghe
(ghi ngày, vai, câu). Không bịa kết quả nghe.

| Tag | Trạng thái | Dùng cho | Ghi chú |
|---|---|---|---|
| `[whispers]` | nghe đạt | lời thì thầm, nói nhỏ trong phòng kín | làm giọng nhỏ hẳn (repo khác); timeline có chuẩn hoá theo clip; user chọn Branok trên bản này 2026-12-12 ("Branok, log thêm khàn khi dựng"; SCP-6820 P06-M44-015, audition v12) |
| `[sighs]` | tài liệu | thở dài trước câu mệt mỏi/bất lực | đặt trong câu có chữ |
| `[exhales]` | tài liệu | thở ra, chuẩn bị nói điều nặng nề | |
| `[laughs]` | tài liệu | cười | hiếm trong SCP; chỉ khi nguồn có |
| `[chuckles]` | tài liệu | cười khẽ, mỉa | |
| `[crying]` | tài liệu | nói trong nước mắt | |
| `[sarcastic]` | tài liệu | châm biếm | |
| `[curious]` | tài liệu | tò mò, dò hỏi | |
| `[excited]` | tài liệu | hào hứng | |
| `[nervous]` | nghe đạt | lo lắng, chưa hoảng | user nghe đạt 2026-12-08 (O5-10 Rob, P05-M34-005, audition eleven_v4) |
| `[panicked]` | nghe đạt | hoảng loạn (vd. O5 phản ứng tablet) | thử trên câu ngắn trước; user nghe đạt 2026-12-08 (O5-12 Clara, P05-M33-007, audition eleven_v4) |
| `[fearful]` | đề xuất | sợ hãi | |
| `[angry]` | đề xuất | giận | |
| `[frustrated]` | nghe đạt | bực, mất kiên nhẫn | user nghe đạt 2026-12-08 (O5-3 Cate, P05-M33-001, audition eleven_v4) |
| `[calm]` | đề xuất | điềm tĩnh có chủ ý | |
| `[cold]` | đề xuất | lạnh lùng, hành chính | |
| `[firm]` | nghe đạt | dứt khoát, ra lệnh | repo khác: làm mất sắc thái yếu, cẩn thận; user nghe đạt 2026-12-08 (O5-3 Cate, P05-M35-002, audition eleven_v4) |
| `[hesitant]` | đề xuất | ngập ngừng | |
| `[serious]` | nghe đạt | nghiêm | user nghe đạt 2026-12-08 (O5-7 Oliver, P05-M32-002, audition eleven_v4) |
| `[shouting]` | đề xuất | hét | |
| `[sad]` | đề xuất | buồn | |
| `[urgent]` | đề xuất | gấp | |
| `[slowly]` | nghe đạt | nói chậm | user chọn Branok trên bản này 2026-12-12 ("Branok, log thêm khàn khi dựng"; SCP-6820 P06-M39-002/014, audition v9/v11) |
