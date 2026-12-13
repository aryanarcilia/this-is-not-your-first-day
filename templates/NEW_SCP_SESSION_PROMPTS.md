# Prompt mẫu cho một SCP mới (3 phiên)

Tạo 2026-11-28 từ quy trình đã chạy cho SCP-6820. Thay `SCP-XXXX` bằng số SCP, điền khối
"QUYẾT ĐỊNH" rồi dán **một lần** vào mỗi phiên mới. Chạy theo thứ tự 1 → 2 → 3, mỗi phiên một
cửa sổ mới. Chỉ phiên 1 được đọc nguồn thứ cấp (declass Reddit…), và phiên 1 không viết lời kể.

Chuẩn bị trước:
- Bài gốc: lưu bản chụp vào `research/SCP-XXXX/sources/scp-wiki/` (txt + html), hoặc để phiên 1 tải.
- Nguồn cộng đồng: dán vào `research/SCP-XXXX/inbox/` theo `research/INBOX_GUIDE.md`.

## Khối quyết định (điền cho từng tập)

```
QUYẾT ĐỊNH ĐÃ CÓ CHO SCP-XXXX (áp dụng, không hỏi lại):
Mặc định của kênh
- Kể lại chi tiết theo production/EDITORIAL_CONTRACT.md; nội dung đọc bằng tiếng Anh, lời kể viết
  mới theo giọng kênh; bản review có bản dịch nghĩa tiếng Việt NGAY DƯỚI mỗi đoạn tiếng Anh.
- Người dựng làm một mình bằng CapCut, không chuyên: tài sản có sẵn, cắt theo âm, preset.
- Thoại theo mục "Source dialogue: two types" của EDITORIAL_CONTRACT:
  loại 1 (manh mối đáng kể, mâu thuẫn, hoặc giới thiệu bối cảnh) giữ NGUYÊN VĂN bài gốc, giữ thái độ
  và cách xưng hô, diễn từng vai (ID vai cho tới khi chọn giọng); loại 2 (hội thoại chỉ là hình thức
  đưa thông tin) được narrator kể lại, đủ thông tin. Không chắc thì loại 1. Đoạn lẫn hai loại được
  tách nhưng kịch bản vẫn phải mạch lạc. Vạch đen ███ trong thoại: một tiếng nhiễu cố định.
  (Đổi nếu tập này khác.)
- File theo quy ước AGENTS.md: research/SCP-XXXX/notes.md, production/SCP-XXXX/, scripts-en/SCP-XXXX/.
- Dữ liệu có cấu trúc: production/SCP-XXXX/data/ theo .agents/skills/scp-studio-data/SKILL.md.
  Phiên 1 chạy `python3 tools/studio/studio.py init --episode SCP-XXXX`. Phiên 3, sau mỗi part:
  `studio.py sync-script scripts-en/SCP-XXXX/partNN-review.md --episode SCP-XXXX` rồi `studio.py validate`.
- Định dạng kịch bản review (bắt buộc để trích xuất): cảnh `## M05 — tiêu đề`; ghi chú
  `**Giải thích cảnh:**` / `**Coverage:**`; mỗi câu đọc `**NARRATOR:**` hoặc `**ROLE_TEN:**` trên
  một dòng; bản dịch `> ...` ngay dưới; cue không đọc trong ngoặc vuông (`[REDACTION SFX]`,
  `[AUDIO_SCENE ID: ...]` đứng riêng một dòng).
Riêng tập này
- [Series / vị trí trong series, có cần đoạn giới thiệu series trước INTRO không]
- [BỘ NHẬN DIỆN SERIES (production/SERIES_IDENTITY.md), hỏi ở bước 0, trước research: SCP độc lập
  hay thuộc series? Nếu thuộc series: tiền tố title (vd [ADMONITION], [DELETED]), dạng tên
  (vd chữ giãn B L A C K B O X), câu/thẻ mở đầu mọi video (vd "THIS DOCUMENT HAS BEEN MARKED
  FOR DELETION"), logo, dấu trên thumbnail, âm ident. Series đã có trong registry thì chỉ xác nhận.]
- [Hướng hình, màu, cảm giác âm thanh user muốn cho INTRO]
- [Những gì INTRO không được lộ]
- [Quyết định riêng về tiết lộ trong thân bài]
- [Phát hành: một video FULL, hay đăng từng part rồi ghép Full? Quyết từ đầu, theo kịch bản;
  nếu đăng từng part thì mỗi part cần hook kết, thumbnail và mạch nhạc riêng]
- [Khung hình cố định cho cả tập (như bàn máy tính của SCP-6488)? Chỉ dùng khi hợp concept
  của SCP; mặc định là không]
```

## Phiên 1: research và kế hoạch (được đọc nguồn thứ cấp, KHÔNG viết lời kể)

```
Bắt đầu SCP-XXXX.
[dán khối QUYẾT ĐỊNH]

Đọc theo AGENTS.md: production/EDITORIAL_CONTRACT.md, production/WORKFLOW.md, knowledge/README.md,
knowledge/STYLE_SYNTHESIS.md, dossier liên quan trong knowledge/episodes/, research/RESEARCH_SOURCE_WORKFLOW.md.
Đọc TRỌN bài gốc (research/SCP-XXXX/sources/scp-wiki/ hoặc tải về đó, ghi nguồn và ngày). Sau đó mới đọc
nguồn cộng đồng trong research/SCP-XXXX/inbox/ để kiểm tra mình hiểu đúng. Kiểm thuật ngữ trên trang
hướng dẫn của wiki.

Đầu ra (chỉ ghi chú và kế hoạch, KHÔNG có câu lời kể hay chữ trên màn hình viết sẵn):
1. research/SCP-XXXX/notes.md: phạm vi đã đọc; bản đồ từng đơn vị nguồn (ngày trong truyện, thứ tự trình bày,
   nhân vật, hành động, kết quả, độ chắc chắn); nhận định của nguồn cộng đồng ghi dạng "cần kiểm/đã kiểm",
   không chép câu chữ, ví dụ, biệt danh hay thứ tự đi bài của họ.
1b. research/SCP-XXXX/SOURCE_DIGEST.md theo templates/SOURCE_DIGEST_TEMPLATE.md: bản đủ ý của hồ sơ,
   CHỈ từ bài gốc (không lẫn nội dung nguồn cộng đồng), có số dòng, hai trục thời gian, bảng gieo/trả.
   Mọi phiên viết sau dựa vào file này để nắm trọn SCP.
2. production/SCP-XXXX/EPISODE_BRIEF.md: khối quyết định + spoiler ceiling cho INTRO + reveal plan +
   danh sách manh mối cần gieo và nơi trả.
3. scripts-en/SCP-XXXX/outline.md: phần/cảnh, bố cục chọn theo production/STRUCTURE_DESIGN.md (không mặc
   định theo thứ tự hồ sơ; có bảng điểm và bản đồ thứ tự trình bày), chỗ dừng tự nhiên, BẢNG PHÂN LOẠI THOẠI
   (mọi đoạn hội thoại: vị trí nguồn, loại 1/2, lý do, ranh giới nếu tách); chưa có lời kể.
   Thêm cột "cảm xúc" (thấp/vừa/cao/đỉnh) cho từng đoạn thoại loại 1, để lúc chọn giọng biết vai nào
   có cao trào trong cả tập → dùng ElevenLabs từ đầu (scp-voice-caster §2b).
   Trình bảng này cho user duyệt; chưa duyệt thì chưa sang phiên 3.
Trả lời user bằng tiếng Việt.
```

## Phiên 2: INTRO (và đoạn mở trước INTRO nếu có), KHÔNG mở nguồn thứ cấp

```
Thiết kế INTRO cho SCP-XXXX bằng skill .agents/skills/scp-teaser-director (đi đúng từng bước của SKILL.md).
[dán khối QUYẾT ĐỊNH]

Được đọc: bài gốc research/SCP-XXXX/sources/scp-wiki/, research/SCP-XXXX/notes.md,
production/SCP-XXXX/EPISODE_BRIEF.md, scripts-en/SCP-XXXX/outline.md, knowledge/ (NARRATOR_MOVES_EN.md
và các đoạn kịch bản cũ skill chỉ định), analysis/INTRO_REFERENCE_REVIEW.md. Được tìm stock/âm thanh
trên web và xem file thật.
CẤM mở: research/SCP-XXXX/inbox/, mọi declass/giải thích cộng đồng (kể cả trên web).

Đầu ra: production/SCP-XXXX/INTRO_v1.md theo output contract của skill (đoạn mở nếu có, hai phương án,
đề xuất một, bàn giao kỹ thuật, tài sản có trạng thái, bản ít công, bản ngắn, QA 3 nhóm).
Sau khi viết: chạy python3 tools/originality/check_overlap.py production/SCP-XXXX/INTRO_v1.md
<bài gốc .txt> <từng file trong research/SCP-XXXX/inbox/> (công cụ đọc thay bạn; các file này PHẢI có trong
lệnh, lệnh cấm chỉ áp dụng cho việc bạn đọc), ghi kết quả cuối file.
Trả lời user bằng tiếng Việt.
```

## Phiên 3: kịch bản phần NN, KHÔNG mở nguồn thứ cấp

```
Viết kịch bản review phần NN của SCP-XXXX bằng skill scp-script-writer
(.agents/skills/scp-script-writer/SKILL.md), đi đúng từng bước.
[dán khối QUYẾT ĐỊNH]

Bắt buộc trước khi viết (bước 1 của skill): đọc TRỌN bài gốc, hoặc đọc TRỌN
research/SCP-XXXX/SOURCE_DIGEST.md rồi đọc nguồn gốc của đoạn part này và mọi chỗ gieo/trả liên quan;
ghi đường đọc và phần tự tóm "SCP này là gì" vào header. Sau đó thiết kế bố cục part (bước 2) và
phân loại thoại (bước 3), trình user duyệt rồi mới viết.
CẤM mở: research/SCP-XXXX/inbox/, mọi declass/giải thích cộng đồng. Trả lời user bằng tiếng Việt.
```
