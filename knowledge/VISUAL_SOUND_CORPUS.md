# Hình ảnh, hiệu ứng và nhạc của thân bài kênh cũ — số đo

Đo ngày 2026-11-30. Chỉ đọc, không sửa project. Bổ sung cho
`.agents/skills/scp-teaser-director/references/intro-dna.md` (chỉ đo INTRO);
file này đo **toàn bộ thân bài**.

## Phạm vi đã đọc

- Draft CapCut (JSON, đọc toàn timeline, gồm cả compound clip): SCP-6747,
  SCP-6488, Wild Light (`~/Movies/CapCut/User Data/Projects/com.lveditor.draft/`);
  Department of Deletions, Fresh Hell, SCP-5555 Part 2, SCP-6659,
  Your Last First Day (`/Volumes/PLExt/Capcut/CapCut Drafts/`).
  Ojai: draft bị mã hoá, chỉ xem video xuất.
- Video xuất (Google Drive `.../NotThatThing/SCP/*/Out`): 16 frame ngẫu nhiên
  rải đều (seed 6820) cho 6747, 6659, DoD, 3125, Fresh Hell, Ojai, 5555 P2,
  CCG; frame dày 10 s cho 6659 27:55–31:10.
- Không nghe lời (video đọc tiếng Việt, whisper chỉ có model tiếng Anh).
- Draft có thể mới hơn video xuất. Tên hiệu ứng lấy từ draft của user, nhưng
  chưa kiểm tra Free/Pro, và chưa biết bản CapCut hiện tại còn giữ tên đó không.

## 1. Nhịp hình: ảnh tĩnh giữ lâu, chuyển động bằng preset

| Tập | Thời lượng | Đoạn hình | Ảnh tĩnh: trung vị giữ | File khác nhau | Có animation |
|---|---|---|---|---|---|
| Wild Light | 49,0′ | 85 (84 ảnh) | 30,8 s | 18 | 99% |
| Fresh Hell | 22,2′ | 25 ảnh | 52,5 s | 13 | 100% |
| SCP-5555 P2 | 35,3′ | 81 | 29,5 s | 48 | 79% |
| Your Last First Day | 20,4′ | 31 ảnh | 36,4 s | 31 | 97% |
| DoD | 17,3′ | 49 (27 gif) | 26,3 s | 35 | 67% |
| SCP-6659 | 42,3′ | 100 (26 clip) | 32,7 s | 50 | 30% + keyframe 25% |
| SCP-6747 | 43,2′ | 151 (28 clip) | 34,8 s | 51 | 53% |
| SCP-6488 | 58,5′ | 184 (82 clip, 24 gif) | 26,0 s | 52 | 5% (thay bằng clip/gif) |

- Thường **một hình cho một file voice/đoạn văn**, khoảng 26–52 s.
- Chuyển động gần như luôn là animation **kéo dài 100% độ dài clip**: Zoom Out,
  Zoom 1, Zoom 2, Fade In (in) / Zoom In (out), Spooky Zoom, Pan Left/Right.
  Tức là Ken Burns chậm bằng preset, không dùng keyframe. Keyframe chỉ đáng kể
  ở 6659 (25%, scale/position).
- Tập càng mới thì dùng càng nhiều clip/gif động (6488: 45% đoạn là clip).
- Lặp ảnh: 13/18 file của Wild Light được dùng lại. Ojai gần như chỉ xoay vòng
  khoảng 5 ảnh trong 28′, cùng một khung TV. Ảnh `dead-body.png`,
  `pharmacity.png`, `brain.png`, `basement.png`, `group-people.png` và
  `6b7bf…image` còn bị dùng lại **giữa nhiều tập**.

## 2. Hiệu ứng: một "lớp nhìn" cho cả tập, điểm nhấn hiếm

Hiệu ứng phủ cả tập (track effect phủ gần hết timeline):

| Tập | Hiệu ứng phủ | Độ phủ |
|---|---|---|
| SCP-6747 | Vintage Poster 1 | 84,7% |
| SCP-6488 | Noise; Green Pulse gắn 121 clip | 100% |
| Wild Light | Spooky Camera | 100% |
| Ojai | khung TV CRT (thấy trên mọi frame) | ~100% |

Hiệu ứng điểm nhấn: phần lớn tập chỉ gắn cho 0–30% số đoạn. Tên hiệu ứng thấy
trong draft:

- 6747: Color Flicker, Scan Jitter, Convex TV, Spiral Collage, Antique Cinema.
- 6659: Snow Glitch, Red Alert, Angel, Dark Night, 1998, Chromatic,
  Screen Crack, Glitch Censor, Bad TV 3.
- DoD: các biến thể glitch/zoom khác nhau, mỗi loại 1–3 lần (Static Morph,
  Pixelate, Wave Glitch, TV Off…), vì tập này nói về xoá bỏ.
- 5555, YLFD: Old TV / Old TV 2, Chromatic, Weird Disruption.

Chuyển cảnh: chủ yếu **Black Fade** (6488: 107; 6659: 35; Fresh Hell: 20).
Glitch chỉ dùng lẻ tẻ.

## 3. Loại hình và nguồn

- Ảnh không gian tối, đơn sắc hoặc ít màu; cận tay, mắt, bóng người
  (người không rõ mặt); hành lang, cơ sở.
- Biểu tượng SCP/GOC trên nền đen làm vạch chia mục (6659).
- Sơ đồ vẽ nét / blueprint (6747); sơ đồ tự làm có nhãn tiếng Việt và vòng đỏ (DoD).
- Ảnh nhân vật AI đặt trong khung TV (6747). Sóng âm phủ lên ảnh tối cho
  đoạn ghi âm/thoại (3125).
- Chữ trên màn hình rất ít: 0–16 đoạn text mỗi tập.
- Nguồn suy từ tên file: phần lớn bị đổi tên, **không còn dấu vết nguồn**.
  Có file hash Pinterest, Flickr, imgur/wiki, `Gemini_Generated_Image_*` và
  `ChatGPT Image *` (2–8 file mỗi tập), cùng video AI "Tạo video từ ảnh".
  Không có hồ sơ license.

### SCP-6488 Full (58:32): khung cố định cho cả tập

Xem thêm 16 frame ngẫu nhiên của `SCP-6488/Out/SCP-6488-Full.mov`, khớp với draft
58,5′. Đây là hình thức trưởng thành nhất trong corpus:

- Một ảnh AI (track 1, `Gemini_Generated_Image_ge1gsp…`, phủ 98,6%): bàn làm
  việc tối, màn hình, tai nghe, khối lập phương xanh và biển tên
  "notThatThing". Toàn bộ nội dung tập hiện **bên trong màn hình đó**. Đây là
  lý do 80% đoạn hình bị scale.
- Cả tập một tông xanh lá (Green Pulse gắn 121 clip, Noise phủ 100%).
- Nội dung trong màn hình phần lớn là clip/gif động hợp chủ đề AI: mã, hex,
  bảng IP, hạt dữ liệu, blueprint vẽ nét. Có thêm thẻ tài liệu tự dựng
  (header phân loại tiếng Việt: Thaumiel / Cyber-Amida / Notice; thẻ ngày
  giờ 21/04/2036 06:34) và logo SCP ở cuối.
- Chuyển cảnh: Black Fade 107 lần, Glitch 13.
- Có `SCP-6488-Part1.mov` riêng (20/05) trước bản Full (23/05). Kênh từng
  phát hành theo part rồi ghép bản đầy đủ (5555 cũng có Part 1/Part 2).

## 4. Nhạc: hai thời kỳ

| Thời kỳ | Tập | Kiểu | Độ phủ thân bài | Âm lượng clip |
|---|---|---|---|---|
| Cũ | Wild Light, Fresh Hell, SCP-5555 | Nền nhạc liên tục, lặp | 86–98% | 0,13–0,25 (voice 1,8–3,2) |
| Mới | 6747, 6488, 6659, DoD, YLFD | Không nền liên tục; nhạc ở INTRO và vài cụm | ≤24% | 0,08–0,8 |

- Nhạc của thời kỳ cũ là cùng vài bài lặp qua ít nhất 4 tập: Measured Paces và
  Mermaid (Kevin MacLeod), Heartbeat of the Hood (Doug Maxwell).
- 6659: ambience căng thẳng (TiếngĐộng) theo từng đoạn, âm lượng 0,08. Lake
  Jupiter xuất hiện thành hai cụm: 10:22–14:30 và 27:58–31:05. Cụm sau âm lượng
  tăng 0,44 → 0,78, và hình ở đó là cao trào vũ trụ (người dưới trời sao,
  tranh tạo thế, tháp nứt đỏ).
- 6488: thân bài gần như không có nhạc, chỉ có voice và logo sting.
- DoD: Heartbeat of the Hood chỉ ở 2:20 và đoạn kết 16:09.

## Bài học (cần người dùng xác nhận trước khi thành quy tắc)

1. Ảnh tĩnh + Ken Burns chậm bằng preset là nền khả thi, đúng tay nghề người dựng.
2. Bản sắc mỗi tập đến từ **một lớp nhìn phủ cả tập** và một bộ motif, không
   đến từ việc rải glitch.
3. Hai lỗ hổng cũ không được lặp lại: mất nguồn/license, và lặp ảnh trong tập
   lẫn giữa các tập.
4. Nhạc chuyển từ nền liên tục sang **đặt có chủ đích ở cao trào**.
