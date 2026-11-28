# SCP-6820: prompt làm lại từ đầu (sau reset 2026-11-28)

Mọi output SCP-6820 cũ đã bị xoá. Chỉ còn:
- Bài gốc: `research/SCP-6820/sources/scp-wiki/` (`scp-6820-2026-11-28.txt`, `.html`,
  `RETRIEVAL.md`, `admo-6820-ballnew.jpg`).
- Reddit declass (nguồn thứ cấp): `research/SCP-6820/inbox/01-reddit-18uc3h4.md`,
  `research/SCP-6820/sources/reddit/18uc3h4-retrieval-log.md`, `research/SCP-6820/sources/reddit/R1-notes.md`.

Bản đã ghép sẵn để copy nguyên file (gửi MỘT lần, không gửi khối quyết định riêng):
`production/SCP-6820/prompts/phien1-research.txt`, `production/SCP-6820/prompts/phien2-intro.txt`, `.../phien3-kich-ban.txt`.

Chạy **ba phiên riêng**, mỗi phiên một cửa sổ mới, theo thứ tự. Phiên 1 là phiên duy nhất được
đọc Reddit và **không viết câu lời kể nào**. Phiên 2 và 3 không mở Reddit.
Không phiên nào được mở `~/Projects/SCP-6820-outputs-backup-2026-11-28.zip`.

---

## Quyết định của user (dán kèm vào cả ba phiên)

```
QUYẾT ĐỊNH ĐÃ CÓ CHO SCP-6820 (áp dụng, không hỏi lại):
Sản phẩm
- Kể lại chi tiết theo production/EDITORIAL_CONTRACT.md (không phải video essay, không giới hạn thời lượng).
- Lời kể/thoại tiếng Anh gốc; bản review có bản dịch nghĩa tiếng Việt NGAY DƯỚI mỗi đoạn tiếng Anh.
- Người dựng làm một mình bằng CapCut, không chuyên: dùng tài sản có sẵn (stock, ảnh của bài),
  cắt theo âm, preset; không mask bám chuyển động, không tự thu âm.
Mở đầu video
- Trước INTRO: một đoạn lời dẫn ngắn trên nền đen giới thiệu series ADMONITION (6820 là tập I),
  giọng kênh cũ (knowledge/NARRATOR_MOVES_EN.md, mục B8), rồi đen và im khoảng 2 s.
- INTRO không có lời dẫn. Hướng hình: cỗ máy khổng lồ, ánh đỏ (lấy màu từ CSS của trang, giá trị
  cuối cùng có hiệu lực). Cỗ máy phải có cảm giác là MỘT SINH VẬT SỐNG: mỗi lần âm thanh dồn tới
  là một nhịp tim của cỗ máy (không tiếng gầm, không tiếng người).
- User từng thích cấu trúc "đi xuống qua các khu được đánh chữ của cơ sở" hơn một bản chỉ 2 clip;
  được dùng lại hoặc đề xuất hướng tốt hơn, nhưng phải dựng được bằng tài sản có sẵn.
- Thẻ mở trong INTRO được dùng thông báo đầu bài (NOTICE) bản rút gọn: KHÔNG có "irreparable
  XK-Class Event", KHÔNG có mã "AU-6820". INTRO dừng trước kết quả kích hoạt.
- Không gợi danh tính thực của SCP-6820-A trong INTRO; các chú thích ẩn màu đỏ của bài để dành cho thân bài.
Thân bài
- Câu NOTICE có "irreparable XK-Class Event" là câu đầu tiên của thân bài, đọc phẳng và lạnh; gọi lại
  ở cuối tập. (XK = kịch bản tận thế; CK = tái cấu trúc thực tại, tức lúc kích hoạt.)
- Không đọc mã "AU-6820" (phá nhập tâm); nói "một dòng thời gian khác".
- Không đọc các số hiệu thử nghiệm "-096, -173, -217" ở Addendum II; không gợi danh tính 6820-A sớm hơn bài gốc.
- Vạch đen ███ trong thoại: thay bằng MỘT tiếng nhiễu ngắn cố định, giống nhau ở mọi Addendum.
- Các cảnh hội thoại: DIỄN TỪNG VAI (dùng ID vai cho đến khi chọn giọng).
- Theo thứ tự trình bày của bài; báo rõ mỗi lần nhảy thời gian.
Tài sản
- Mixkit nhãn "Restricted License" KHÔNG dùng cho YouTube. Pexels, Pixabay, Mixkit "Free": kiểm từng file.
- Ảnh khối cầu của bài: tác giả syuzhet, CC BY-SA 3.0; hàng license box ghi `admo-6820-ball.png`
  khác tên file hiển thị `admo-6820-ballnew.jpg`: ghi "chưa xác minh" cho tới khi khớp.
```

---

## Phiên 1: research và kế hoạch (được đọc Reddit, KHÔNG viết lời kể)

```
Bắt đầu lại SCP-6820 từ đầu. Mọi output cũ đã bị xoá; đừng tìm chúng.
[dán khối QUYẾT ĐỊNH ĐÃ CÓ ở trên]

Đọc theo AGENTS.md: production/EDITORIAL_CONTRACT.md, production/WORKFLOW.md, knowledge/README.md,
knowledge/STYLE_SYNTHESIS.md, knowledge/episodes/ADMONITION.md, research/RESEARCH_SOURCE_WORKFLOW.md.
Đọc TRỌN bài gốc research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt (và .html để xem CSS,
ảnh, license box). Sau đó mới đọc Reddit (research/SCP-6820/inbox/01-reddit-18uc3h4.md và
research/SCP-6820/sources/reddit/) để kiểm tra mình hiểu đúng chưa. Kiểm thuật ngữ trên trang hướng dẫn của wiki.

Đầu ra (chỉ ghi chú và kế hoạch, KHÔNG có câu lời kể hay chữ trên màn hình viết sẵn):
1. research/SCP-6820/notes.md: nguồn và phạm vi đã đọc; bản đồ từng đơn vị nguồn (NOTICE, File 1, Add. I–VI,
   File 2, tài liệu cuối, chú thích ẩn, ảnh/video, license box) với ngày trong truyện, thứ tự trình bày,
   nhân vật, hành động, kết quả, độ chắc chắn; điểm Reddit nêu và đối chiếu với bài gốc ghi dưới dạng
   "nhận định cần kiểm/đã kiểm", KHÔNG chép câu chữ, ví dụ, biệt danh hay thứ tự đi bài của Reddit.
2. production/SCP-6820/EPISODE_BRIEF.md: khối quyết định trên + spoiler ceiling cho INTRO + kế hoạch
   tiết lộ (reveal plan) cho thân bài + danh sách manh mối cần gieo và nơi trả.
3. scripts-en/SCP-6820/outline.md: chia phần/cảnh theo nguồn, chỗ dừng tự nhiên mỗi phần, chế độ thoại
   (vai nào ở cảnh nào), chưa có câu thoại/lời kể.
Ghi rõ những gì chưa đọc được. Trả lời user bằng tiếng Việt.
```

---

## Phiên 2: đoạn giới thiệu ADMONITION + INTRO (KHÔNG mở Reddit)

```
Thiết kế đoạn giới thiệu ADMONITION trước INTRO và INTRO cho SCP-6820 bằng skill
.agents/skills/scp-teaser-director (đi đúng từng bước của SKILL.md).
[dán khối QUYẾT ĐỊNH ĐÃ CÓ ở trên]

Được đọc: bài gốc research/SCP-6820/sources/scp-wiki/ (txt, html, ảnh), research/SCP-6820/notes.md,
production/SCP-6820/EPISODE_BRIEF.md, scripts-en/SCP-6820/outline.md, knowledge/ (đặc biệt
NARRATOR_MOVES_EN.md và các đoạn kịch bản cũ mà skill chỉ định), analysis/INTRO_REFERENCE_REVIEW.md.
CẤM mở: research/SCP-6820/inbox/, research/SCP-6820/sources/reddit/ (mọi file). Nếu file được phép nhắc tới
chúng, vẫn không mở. Được tìm stock/âm thanh trên web (Pexels, Pixabay, Mixkit) và xem file thật.

Đầu ra: production/SCP-6820/INTRO_v1.md theo output contract của skill: đoạn giới thiệu series (tiếng Anh
+ dịch Việt dưới từng đoạn, ghi số P kịch bản cũ đã tham khảo), hai phương án INTRO, đề xuất một, bàn giao
kỹ thuật (lịch âm thanh trước, nhịp tim cỗ máy, shotlist, cue sheet có số, CapCut, tài sản với trạng thái
inspected-file / search-brief / fallback, bản ít công, bản ngắn), QA chia 3 nhóm.
Sau khi viết: chạy python3 tools/originality/check_overlap.py production/SCP-6820/INTRO_v1.md
research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt research/SCP-6820/inbox/01-reddit-18uc3h4.md
(công cụ đọc file Reddit thay bạn; bạn không mở). Ghi kết quả vào cuối file. Trả lời user bằng tiếng Việt.
```

---

## Phiên 3: kịch bản thân bài, phần 1 (KHÔNG mở Reddit)

```
Viết bản review lời kể phần 1 của SCP-6820 (từ câu đầu thân bài sau INTRO), theo đúng
templates/NARRATIVE_RETELLING.md (cả mục "Gates before and after drafting").
[dán khối QUYẾT ĐỊNH ĐÃ CÓ ở trên]

Trước khi viết: AGENTS.md → EDITORIAL_CONTRACT → knowledge/README → STYLE_SYNTHESIS →
NARRATOR_MOVES_EN.md → CORPUS_REGISTER → episodes/ADMONITION.md; đọc TRỌN bài gốc; đọc
research/SCP-6820/notes.md, EPISODE_BRIEF.md, scripts-en/SCP-6820/outline.md; đọc các đoạn kịch bản cũ cùng
chức năng và ghi số P trong header.
CẤM mở: research/SCP-6820/inbox/, research/SCP-6820/sources/reddit/ (mọi file); không tìm declass trên web.

Phạm vi: từ đầu thân bài đến chỗ dừng tự nhiên của phần 1 trong outline (nếu outline chưa có, dừng ở
ranh giới nguồn gần nhất sau khoảng 10 phút ở 150 từ/phút; không cắt chi tiết để vừa giờ).
Đầu ra: scripts-en/SCP-6820/part01-review.md: mỗi cảnh có giải thích tiếng Việt; lời kể và
thoại tiếng Anh (diễn từng vai; vạch đen = ghi chú [REDACTION SFX], không đọc); bản dịch Việt dạng >
ngay dưới mỗi đoạn tiếng Anh; điểm cần review; ghi chú production; bảng phủ nguồn; bảng phút cộng dồn.
Sau khi viết: chạy python3 tools/originality/check_overlap.py scripts-en/SCP-6820/part01-review.md research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt research/SCP-6820/inbox/01-reddit-18uc3h4.md và lưu kết quả vào scripts-en/SCP-6820/part01-overlap-report.txt. File Reddit PHẢI được đưa vào lệnh: công cụ đọc nó thay bạn, bạn vẫn không mở file đó; lệnh cấm chỉ áp dụng cho việc bạn đọc.; ghi ngắn trong header
những động tác người dẫn (B1–B13) đã dùng ở từng cảnh. Trả lời user bằng tiếng Việt.
```
