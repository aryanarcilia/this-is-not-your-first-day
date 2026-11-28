# Nơi bạn đặt nội dung research

Bạn chỉ cần copy nội dung từ Reddit, website hoặc nguồn khác vào đây.
Không cần dùng tool Reddit, chạy lệnh, dịch hay tự tóm tắt trước.

## Làm ngay với SCP-6820

1. Mở thư mục `research/SCP-6820/inbox/`.
2. Mở file đã chuẩn bị: `01-reddit-18uc3h4.md`.
3. Dán bài viết vào dưới mục `## NOI DUNG GOC`, thay dòng hướng dẫn.
4. Lưu file rồi nhắn: "Tôi đã thêm research cho SCP-6820, hãy đọc inbox."

Link nguồn đã điền sẵn. Tác giả, ngày và ghi chú có thể để trống.
File hiện chỉ là chỗ chờ dán, chưa chứa bài phân tích.

## Khi có nhiều nguồn

Mỗi nguồn một file, đặt cùng thư mục của SCP đó:

```text
research/
  SCP-6820/
    inbox/
      01-reddit-18uc3h4.md
      02-reddit-bai-khac.txt
      03-website-giai-thich.md
  SCP-6659/
    inbox/
      01-reddit-phan-tich.md
```

Các file 02, 03 và thư mục SCP-6659 ở trên chỉ là ví dụ, chưa tạo sẵn.
Với nguồn tiếp theo, nhân bản `templates/RESEARCH_SOURCE_PASTE_TEMPLATE.md`, đổi tên và điền link/nội dung.
Số 01, 02, 03 chỉ để dễ tìm; bạn không phải duy trì bảng danh sách nguồn.
Với SCP khác, tạo thư mục mang số SCP tương ứng.
Nếu một nguồn liên quan nhiều SCP, giữ một bản và ghi các SCP liên quan.

## Dán những gì?

- Giữ nguyên ngôn ngữ, thứ tự đoạn, tiêu đề và link có trong bài nếu copy được.
  Không cần sửa câu chữ, dịch hoặc làm đẹp.
- Ít nhất nên có link nguồn và phần nội dung. Không biết tác giả/ngày thì
  để trống, không cần đoán. Nếu không còn link, ghi nơi bạn lấy được.
- Nếu chỉ copy một phần, ghi "trích đoạn"; nếu không chắc đủ chưa, ghi
  "chưa rõ". Không cần cam kết toàn bài.
- Bình luận nên để file riêng, ghi link bình luận và câu/bài nó đang trả lời
  nếu có. Đừng trộn nhiều tác giả thành một bài.
- Nếu bài rất dài, cứ để một file. Chỉ khi cần chia, dùng
  `01a-reddit-18uc3h4.md`, `01b-reddit-18uc3h4.md` và ghi "phần 1/2",
  "phần 2/2" cùng link nguồn trong mỗi file.
- Nhận xét hoặc câu hỏi của bạn đặt dưới `## GHI CHU CUA TOI`, không chèn
  lẫn vào nguyên văn nguồn. Phần này không bắt buộc.

## Định dạng và cách xử lý

`.md` hoặc `.txt` đều được; dùng văn bản thuần UTF-8, không phải file rich text
được đổi đuôi. Bạn không cần biết Markdown: các dòng bắt đầu bằng `#` chỉ là
tiêu đề. Nếu khó tạo file, gửi trực tiếp nội dung trong chat kèm link; assistant
sẽ giúp lưu vào đúng thư mục và ghi rõ đó là bản bạn cung cấp.

Đây là hộp nhận bản gốc. Assistant đọc khi bạn yêu cầu, không tự theo dõi
thư mục nền. Assistant sẽ giữ nguyên file bạn đưa, lập danh sách nguồn và
ghi phân tích riêng trong `research/SCP-XXXX/notes.md`.

Có file chưa có nghĩa là đã đọc hoặc đã kiểm chứng. Nội dung cộng đồng sẽ
được đối chiếu với bài SCP gốc trước khi dùng làm luận điểm cho kịch bản.
