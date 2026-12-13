# SCP-6820 — Visual Bible v1

Trạng thái: **v1 đã duyệt** (user, 2026-11-30): D1 = A, D2 = ảnh wiki,
D3 = không lộ mặt, D4 = có; duyệt cả việc dùng bản vẽ nét cho M11–M14.
Chưa gọi gateway ảnh. Áp cho INTRO và toàn bộ thân bài (M01–M45).

Dựa trên:
- `EPISODE_BRIEF.md` (palette, spoiler ceiling, reveal plan, manh mối);
- `scripts-en/SCP-6820/outline.md`;
- bài gốc `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`
  (L710, L754, L865–906, L1153–1306, L1350–1394);
- ảnh wiki `admo-6820-ballnew.jpg` (đã xem trực tiếp);
- `knowledge/VISUAL_SOUND_CORPUS.md` (cách kênh cũ dùng hình và hiệu ứng);
- `production/VISUAL_AND_SOUND_PREPARATION.md` (3 lớp hiệu ứng, đã duyệt).

Đã khoá:
- phát hành một video FULL;
- không dùng khung hình cố định;
- hiệu ứng 3 lớp;
- ảnh AI chỉ lấp chỗ trống sau khi đã tìm ảnh có nguồn.

---

## 0. Quyết định (đã chốt 2026-11-30)

| # | Câu hỏi | Đã chọn |
|---|---|---|
| D1 | Phong cách ảnh: **A** ảnh điện ảnh thật hay **B** ảnh lưu trữ + bản vẽ kỹ thuật (mục 1) | **A** |
| D2 | Hình lõi máy: dùng **ảnh wiki** làm hình chính thức, hay AI thiết kế lõi riêng (mục 3, H2) | **Ảnh wiki** nếu qua kiểm quyền; AI không vẽ toàn thân lõi |
| D3 | Nhân vật: **không lộ mặt** (bóng, tay, lưng, ghế) hay vẽ mặt nhất quán | **Không lộ mặt** |
| D4 | Tên vai trên màn hình khi nhân vật nói lần đầu trong cảnh | **Có**, chữ nhỏ góc dưới-trái, dựng trong CapCut |

---

## 1. Phong cách: hai phương án

### Phương án A — ảnh điện ảnh thật, tối, đỏ có chủ đích (ĐÃ CHỌN)

- Ảnh như cảnh quay phim: tối, ánh đèn công nghiệp lạnh, đỏ chỉ ở nguồn sáng,
  khe máy, đèn báo.
- **Vì sao hợp:**
  - INTRO_v1 đã dựa vào ảnh stock công nghiệp thật (Pexels/Pixabay), nên ảnh
    AI cùng kiểu cắt vào liền mạch.
  - Ảnh wiki của lõi là ảnh render 3D sương mù lạnh; chỉnh màu nhẹ là khớp.
  - Brief muốn "cỗ máy khổng lồ, có nhịp sống": ảnh thật cho cảm giác quy mô
    tốt nhất.
- **Rủi ro:** ảnh AI kiểu ảnh thật dễ lộ lỗi (hình méo, chữ giả). Khi đăng
  phải cân nhắc khai báo nội dung tổng hợp của YouTube; user tự quyết.
- **Mix với found:** stock và ảnh wiki chỉnh về cùng lớp nhìn (mục 2). Thẻ tài
  liệu và sơ đồ vẫn dựng trong CapCut theo mục 5.

### Phương án B — ảnh lưu trữ + bản vẽ kỹ thuật, đỏ-đen hai tông (không chọn; chỉ mượn bản vẽ nét)

- Mọi hình trông như ảnh giám sát/lưu trữ cũ và bản vẽ nét kỹ thuật, quy về hai
  tông đỏ-đen.
- **Vì sao hợp:** tập này là chồng hồ sơ gửi từ dòng thời gian khác. Hai tông
  che lỗi AI và gom nguồn lẫn lộn thành một khối. 6747 cũ từng dùng bản vẽ nét
  rất hiệu quả.
- **Rủi ro:** gần 50 phút một tông dễ đơn điệu; cỗ máy kém "sống". Xa INTRO
  hiện tại.
- **Mix với found:** mọi ảnh found phải qua cùng filter hai tông; ảnh wiki mất
  màu gốc (là thay đổi cần ghi credit).

**Đề xuất A**, mượn của B một thứ: các hồ sơ đề xuất 2006 (M11–M14) hiển thị
cỗ máy dưới dạng **bản vẽ nét**, vì lúc đó máy chưa được xây. Đây là bước kể
chuyện qua hình: bản vẽ (2006) → máy thật đang chạy (2021).

---

## 2. Lớp nhìn của tập (L2) và cung màu

Màu khoá theo brief (CSS cuối có hiệu lực của bài):

| Vai trò | Hex |
|---|---|
| Đỏ chủ đạo | `#C72E33` |
| Đỏ thứ cấp | `#941618` |
| Nền | `#180204` / `#060001` |
| Sáng làm việc (đề xuất, không phải màu bài) | trắng-xám lạnh, gần `#C9CED1` |

Cung màu theo tiến trình. Đỏ tăng dần cùng sự xâm nhập, không đỏ đều từ đầu:

| Đoạn | Cảm giác | Đỏ chiếm |
|---|---|---|
| M01–M04 hồ sơ, NOTICE | Lạnh, xám, hành chính | Chỉ nhãn và điểm nhỏ |
| M05–M15 họp 2006, đề xuất | Ấm-tối văn phòng; bản vẽ | Rất ít |
| M16–M24 điều tra, File 2 | Lạnh lại; máy thật lần đầu rõ | Khe sáng, đèn báo |
| M25–M30 sáu thử nghiệm | Bất ổn | Mạnh dần, có lúc phủ khung |
| M31–M40 bunker, thử cuối | Tối nhất | Đỏ chủ đạo |
| M41–M45 tài liệu cuối | Trống, lặng | Rút đỏ; để màu trắng-xám lạnh lấn lại |

L2 trong CapCut: một hiệu ứng hoặc filter phủ cả timeline, cộng grain nhẹ.
**Chọn bằng cách thử** 2–3 ứng viên trên 30 giây P01 (M04, có ảnh máy và thẻ
chữ). Ứng viên lấy từ draft cũ của user (SEEN IN USER DRAFT; chưa kiểm
Free/Pro trong bản hiện tại):
- Noise (6488);
- Antique Cinema (6747);
- Dark Night (6659);
- dự phòng: chỉnh tay Adjust (giảm bão hoà, tăng tương phản tối).

**Red Alert chỉ là L3**, dùng ở cao trào; không phủ cả tập.

---

## 3. Hero anchors

Mô tả cố định bằng tiếng Anh. **Dán nguyên văn** vào mọi prompt có chủ thể đó.
Đổi anchor nghĩa là tạo phiên bản mới (v2…), ghi lại lý do. Sau khi ảnh
establishing đầu tiên được giữ, viết lại anchor theo đúng ảnh đã ra
(prompt-anatomy: "consistency without seeds").

Bám nguồn:
- nút trung tâm là một khối **spheroid**, có cực, xích đạo và tấm vỏ (L1216,
  L1225, L1290);
- buồng ngầm khổng lồ dưới Site-01, hơn 50 triệu m³ đất đào (L865);
- các khu A–H (L878–906), 13 sink PH-GOS bên ngoài AKF-A (L1155);
- bàn đen ở văn phòng hành chính Site-19 (L754);
- thang máy xuống bunker (L1350).

### H1 — ANTIKILL Facility A, buồng ngầm (môi trường) — v2

**v2 (2026-11-30)**, viết theo ảnh đã giữ `IMG-M04-01`
(`assets/visuals/generated/IMG-M04-01-a01.jpg`). Dùng v2 cho mọi prompt từ nay:

> A colossal vertical cylindrical shaft excavated in dark raw rock, lined with
> tall curved concrete ribs, encircled by many stacked ring catwalks with steel
> grating and pipe handrails, vertical service ladders between levels, thick
> cable bundles running down along the ribs, small rectangular white wall
> lamps on each ring, the bottom lost in haze with a faint deep red glow.

v1 (đã thay, giữ để tra lại):


> A colossal man-made cylindrical cavern excavated deep underground, walls of
> raw dark rock reinforced with grey concrete ribs and steel bracing, tiers of
> narrow metal catwalks and service ladders circling the walls, thick bundles
> of cables and pipes running down into darkness, cold grey-white work lights
> in sparse rows, the far side lost in haze.

Dùng cho: INTRO, M04, M16–M17, M21, M28, M30. Ảnh rộng luôn có
**catwalk/lan can cỡ người** để thấy quy mô.

### H2 — Nút tính toán trung tâm (Section A) — D2 = ảnh wiki

**Ảnh wiki là hình lõi chính thức:**
- `admo-6820-ballnew.jpg` là hình lõi chính thức, chỉ sau khi qua kiểm quyền
  (notes: chưa khớp ballnew.jpg với ball.png trong license box; CC BY-SA 3.0,
  syuzhet).
- Chỉnh màu về L2 là thay đổi cần ghi trong credit.
- Có thể cắt thành 3 góc: toàn cảnh, nửa trên có vòng treo, tấm vỏ cận. Ảnh
  gốc 1920×1080 nên cắt sâu sẽ vỡ; kiểm ở kích thước xuất.
- AI **không vẽ toàn thân lõi**, để không sinh ra hai cỗ máy khác nhau. AI chỉ
  vẽ những gì quanh lõi (H1, H3–H6) hoặc mặt tấm vỏ cận cảnh theo anchor dưới.
- Nếu ảnh wiki không qua kiểm quyền: dùng anchor H2-AI và bỏ hẳn ảnh wiki.

**H2-AI (dự phòng; cố ý khác ảnh wiki):**
- Tấm chữ nhật thay tam giác.
- Đỡ từ dưới thay treo vòng.
- Không chảo ăng-ten, không cần cẩu.

> A gigantic dark metal spheroid, several storeys tall, its surface built from
> overlapping rectangular armour plates with narrow seams between them, a
> thick equatorial band of maintenance hatches, heavy cable trunks entering
> at its upper and lower poles, resting in a massive steel cradle on the
> chamber floor; a railed catwalk beside it for scale.

Trạng thái theo thứ tự lộ (mỗi trạng thái là một biến thể, chỉ dùng từ cảnh
được ghi):

| Trạng thái | Từ cảnh | Thêm vào prompt |
|---|---|---|
| S1 đang chạy, yên | M04, M16 | seams glowing faint red (#C72E33) |
| S2 vỏ rung, nắp dưới hé | M25 | lower panel slightly open, darkness inside; **không người** |
| S3 bị lộn trong ra ngoài | M27 | chưa viết; thiết kế khi tới part đó |
| S4 vỏ hợp kim, không ánh sáng màu | M28 | chưa viết |
| S5 vòng răng cưa ở xích đạo, hai bán cầu xoay | M29 | chưa viết |

### H3 — Sink PH-GOS (Section B và dãy 13 trạm) — v1

> A tall industrial reality-anchor column, about four storeys high, a
> cylindrical steel core wrapped in stacked copper coil rings, braced by four
> angled support legs bolted to a concrete pad, a single large round
> observation lens set in its upper housing, cable trunks connecting it to
> the chamber wall, small red status lamps along its base.

Lens chỉ là ống kính quan sát (L1216), không vẽ thành mắt sinh vật.

Dùng cho: M13–M14 (bản vẽ), M21 (dãy 13 trạm), M31–M33 (hỏng, bị đấu lại).

### H4 — Lò phản ứng đôi (Section E) và tháp hiệu chuẩn (Section F) — v1

> Two squat cylindrical reactor vessels side by side inside a shielded bay,
> thick concrete housings ringed with steel bands, pipes looping between them,
> a narrow inspection gantry above; beyond them, slender steel calibration
> towers with enclosed observation cabins and dark glass windows.

Chỉ cần nếu stock không có ảnh lò/tháp phù hợp. Đây là ảnh phụ, ưu tiên found.

### H5 — Văn phòng họp Site-19, bàn đen — v2

**v2 (2026-11-30)**, viết theo ảnh đã giữ `IMG-M05-01`
(`assets/visuals/generated/IMG-M05-01-a07.jpg`, góc từ trên cao). Dùng cho mọi
ảnh phòng họp từ nay:

> An executive meeting room seen from high above: a long rectangular desk with
> a solid glossy black lacquer top reflecting a round black pendant lamp
> shade, dark wood-panelled walls, black leather swivel chairs, manila folders
> of blank white pages, a glass carafe and water glasses on the desk, cold
> white light pooled on the desk, edges of the room in shadow.

Chỗ ngồi theo ảnh gốc (giữ nguyên cho các ảnh cận):
- Genevieve: cạnh gần, bên trái;
- Gears: cạnh gần, bên phải;
- PHMD: cạnh xa, đầu bị chao đèn che;
- O5-8: đầu bàn bên trái, bị khung cắt.

Bài học khi tạo (7 lần thử):
- model hay đổi bàn sang gỗ: luôn ghi "solid glossy black lacquer, not wood";
- người ở cạnh xa dễ lộ mặt: che bằng chao đèn hoặc cạnh khung;
- người ở cạnh gần dễ quay nghiêng: ghi "head facing straight ahead, no profile".
- ảnh cận hay để lộ **ghế trống** phía sau (IMG-M05-02 a01, IMG-M05-03 a03),
  làm cuộc họp trông thiếu người. Ảnh cận sau ghi rõ: "background chairs are
  occupied or outside the frame; no empty chairs visible".

v1 (đã thay):


> A windowless executive meeting room in a secure administrative building, a
> long rectangular desk with a glossy black surface, four heavy black leather
> chairs, dark wood-panelled walls, a single low hanging lamp casting a pool of
> cold white light on the desk, closed folders and a carafe of water on the
> table, edges of the room falling into shadow.

Dùng cho: M05–M10. Có thể dùng lại cho các cuộc họp khác nếu nguồn đặt cùng
nơi. Bunker M35 là nơi khác, cần anchor riêng.

Các góc từ cùng anchor, chỉ đổi một biến mỗi lần:
- toàn cảnh ghế trống trước họp;
- cận mặt bàn với hồ sơ;
- tay đặt trên bàn;
- ghế đầu bàn trong bóng tối;
- carafe và ly.

### H7 — Bản vẽ AKF-A năm 2006: dùng file wiki, không tạo bằng AI

- Bài có sơ đồ chính thức `AKF-A.svg`, chú thích "Proposed layout for AKF-A"
  (L874). Nội dung: mặt cắt đứng và mặt bằng, khu A–H, thước 400 m, nét trắng
  trên nền trong suốt.
- License box: EstrellaYoshte/HarryBlank, CC BY-SA 3.0; tên file khớp; chưa
  kiểm hết chuỗi nguồn (notes A02).
- Đã tải về `research/SCP-6820/sources/scp-wiki/svg/AKF-A.svg` (2026-11-30)
  và xem bản render trên nền đen.
- Đây là "bản vẽ" của M11–M14: đúng tài liệu đề xuất trong truyện, lõi chỉ là
  vòng tròn A. Bước "bản vẽ (2006) → máy thật (2021)" dùng sơ đồ này, sau đó
  mới tới ảnh lõi wiki ở M16.
- Trong CapCut: giữ nét trắng-xám; tô đỏ `#C72E33` khu đang được kể bằng một
  lớp phủ; zoom chậm từ toàn sơ đồ vào từng khu.
- **Cẩn thận spoiler khu C:** sơ đồ vẽ C như một đường nối xuống. Brief cấm
  giải C là lối vào trước báo cáo M17. Ở M11–M15, che vùng C bằng lớp đen hoặc
  vạch ẩn khi phóng to. Đổi file CC BY-SA là thay đổi cần ghi credit.
- Payoff M17: cùng sơ đồ, khu C bị xoá hẳn (bản derived ghi `parent_id`), vì
  C biến mất khỏi thực tại và hồ sơ.
- Không cần anchor AI cho bản vẽ. Nếu part sau cần bản vẽ chi tiết một bộ phận
  (ví dụ sink), viết anchor riêng theo kiểu nét trắng trên đen của sơ đồ này.

### H6 — Thang máy xuống bunker — v1 (dùng ở part sau)

> A large industrial freight elevator carriage descending through a concrete
> shaft, steel mesh walls, a single caged ceiling lamp, dark shaft walls
> sliding past outside the mesh, a heavy floor plate scuffed with use.

Dùng cho: M31–M36. Không vẽ tua, người biến mất, hay máu.

**H6 v2 (2026-12-10)**, viết theo ảnh đã giữ `IMG-INTRO-01` (a02). Dùng v2 cho mọi prompt P05:

> A large industrial freight elevator carriage: a cage of dark weathered steel
> frames with riveted horizontal rails and square wire-mesh panels on three
> sides, a double mesh gate at the front, a single caged glass bulkhead lamp at
> the centre of the ceiling, a small red caged indicator lamp above a grey
> control box on the right front post, a diamond-plate steel floor with oil
> stains, dark concrete shaft walls beyond the mesh.

Ảnh P05 không có thanh đen điện ảnh như INTRO-01 (thêm "No black bars").

### H8 — Buồng trung tâm bunker chỉ huy — v1 (2026-12-10)

> A windowless underground command bunker chamber: a low reinforced-concrete
> ceiling crossed by heavy beams, one row of cold white caged ceiling lamps, a
> long command table with a glossy black top at the centre, banks of dark steel
> consoles with switched-off monitors along the side walls, a few small red
> status lamps on the consoles, a heavy round-cornered steel blast door in the
> far wall.

Dùng cho: M34-017, M35–M36. Bàn mặt đen gọi lại bàn họp H5 (motif mục 6). Nguồn chỉ ghi "omni-secure command bunker", "central chamber" (L1350, L1394); kiến trúc là minh hoạ dựng.

**Người trong P05 (2026-12-10):** O5-7, O5-10, O5-12 mặc áo khoác dài tối giống nhau, đầu và vai chìm trong bóng tối, không lộ tóc, dáng hay tay (nguồn không nói giới tính, cùng cách với O5-8). O5-3 nữ (L1414 "her worktablet"): tóc tối búi thấp, áo khoác dạ màu than (hình đầu tiên, không có nguồn ngoại hình).

### H9 — Buồng giam trong log Addendum ███-B — v1 (2026-12-12)

> A small windowless containment cell of stained steel panels and bare
> concrete, a wet floor sloping to a round central drain grate, walls streaked
> with old corrosion stains, one dim caged lamp high on the near wall, the far
> end of the cell lost in total darkness.

Dùng cho: IMG-M44-01, IMG-M44-02 (P06 M44). Nguồn chỉ ghi "her chamber" ngập axit HCl, micro, ba điểm sáng trong bóng tối (L1650–1656); kiến trúc là minh hoạ dựng. Không vẽ thực thể, mắt hay điểm sáng: ba chấm sáng do CapCut vẽ.

### Nhân vật (theo D3 = không lộ mặt) — v2, 2026-11-30

Dữ kiện từ nguồn (đại từ trong transcript):

| Vai | Giới | Bằng chứng |
|---|---|---|
| Dir. Genevieve | Nữ | "she wouldn't have called a meeting" (L788); "her" (L1652) |
| Dir. Gears | Nam | "his worktablet" (L1354) |
| PHMD | Nam | "Does he need to be here?" (L766) |
| O5-8 | **Không rõ**: nguồn dùng "they" | "They motion for Dir. Genevieve to continue" |

Hình mẫu theo quy tắc tham chiếu trước (skill §1b): xem `knowledge/CHARACTER_VISUALS.md`.

Cách giấu mặt (user, 2026-11-30): dùng **góc máy, khung hình hoặc vật che**.
**Không dùng đầu bóng đen hay mặt bị mờ**: model làm thành vệt nhoè, trông như
lỗi. Các cách được dùng:
- góc từ trên cao nhìn xuống: thấy đỉnh đầu, vai, tay, không thấy mặt;
- khung hình cắt ngang vai hoặc cổ;
- quay lưng về máy, qua vai;
- vật ở tiền cảnh che mặt (chao đèn, carafe, lưng ghế).

Quy tắc khác:
- Mỗi người phải đúng giới theo bảng. **O5-8 không có dấu hiệu giới tính nào**
  (không thấy tóc hay dáng người; chỉ cẳng tay trong tay áo tối) và luôn nằm
  một phần ngoài khung.
- Gears là nhân vật canon có hình minh hoạ cộng đồng: **không bắt chước**.
- Ánh sáng quanh O5-8 **giống hệt** những người khác: không đỏ, không màn hình,
  không chi tiết máy móc. Brief cấm gợi sớm việc máy luôn là O5-8 (trả ở M25).
- Đồ nhận diện (đề xuất, không có trong nguồn; để người xem phân biệt, lặp lại
  ở ảnh cận):
  - Genevieve: theo hình kênh đã dựng ở SCP-6183
    (`knowledge/CHARACTER_VISUALS.md`): nữ khoảng 40–50 tuổi, tóc nâu sáng
    gợn sóng ngang vai, blazer màu be ngoài áo sáng; đồ nhận diện là tập hồ sơ
    mở và bút. Bản cũ "tóc tối búi thấp, blazer xám than" bị thay vì mâu
    thuẫn hình 6183;
  - Gears (nam, tóc ngắn muối tiêu, vest tối): hai tay đặt phẳng trên bàn;
  - PHMD (nam, tóc ngắn tối, sơ mi xắn tay, không vest): ly nước;
  - O5-8: cẳng tay trong tay áo tối ở đầu bàn, bàn tay gõ nhẹ cạnh bàn.
- Tên vai (D4) đặt gần đúng người hoặc đồ nhận diện của họ trong khung.
## 4. Ngôn ngữ ống kính, ánh sáng, chất liệu

- **Cỡ cảnh:**
  - môi trường: rộng/cực rộng, ống kính góc rộng khoảng 24 mm, máy ngang tầm mắt
    hoặc hơi thấp;
  - chi tiết: cận khoảng 85 mm, nền xoá.
- **Bố cục:** chủ thể lệch giữa. Chừa **1/4 dưới khung** cho phụ đề, và góc
  dưới-trái cho tên vai (D4).
- **Ánh sáng:** đèn làm việc trắng-xám lạnh, chiếu từ trên hoặc cạnh; đỏ chỉ
  phát ra từ nguồn trong cảnh (khe máy, đèn báo). Không dùng đèn đỏ phủ đều cả
  cảnh, trừ L3 ở cao trào.
- **Chất liệu:** bê tông thô, thép sơn cũ, cáp, hơi nước, bụi trong không khí,
  sương nhẹ, grain phim mịn.
- **Thời đại:** công nghệ cơ quan hiện đại 2006–2021. Không neon tương lai,
  không hologram, không giao diện nổi.
- **Chuyển động (L1):** mọi ảnh tĩnh có Zoom Out / Zoom 1 / Zoom 2 / Pan kéo
  hết clip, đổi hướng giữa các ảnh liền nhau. Ảnh AI ra khoảng 1376×768: chỉ
  zoom nhẹ, không cắt sâu.

---

## 5. Thẻ tài liệu và sơ đồ: dựng trong CapCut, không tạo bằng AI

Phần lớn M01–M03 và một phần M11–M15 là nhãn, hồ sơ, danh sách. Những phần đó
là **thẻ chữ**, không phải ảnh.

- **Nền:** `#060001`, viền mảnh `#941618`.
- **Chữ:**
  - tiêu đề và nhãn: đỏ `#C72E33`;
  - nội dung: trắng-xám;
  - hai font: một sans gọn và một monospace. Kiểm font có sẵn trong CapCut
    trước khi chốt.
- **Monospace dành riêng cho tiếng nói xâm nhập** (thẻ `<tt>` của bài) ở part
  sau. Không dùng monospace sớm cho thứ khác, để giữ tín hiệu.
- **Vạch ẩn ███:**
  - mọi lần: thanh đen đặc trong phụ đề/thẻ, cùng tiếng nhiễu cố định đã có;
  - **Misaligned Glitch 0,6 s ở MỌI vạch ẩn, cả tập SCP-6820** (user,
    2026-12-01). Thay quy tắc cũ "chỉ vạch ẩn đầu tiên mỗi cảnh" (Glitch Censor
    ≤0,3 s). Mốc lấy tự động từ stem REDACTION nên luôn khớp tiếng nhiễu.
- **Thẻ thời gian** khi nhảy mốc (1968, 6/6/2006, 02/08/2006, 2021…): chữ lớn
  trên đen, Black Fade vào/ra. Giúp người xem theo dòng thời gian, đúng yêu cầu
  AGENTS.md.
- **Sơ đồ** (khu A–H, quan hệ máy–sink–trí quyển): nét trắng-xám, điểm nhấn
  đỏ, xây dần từng mục theo lời kể.
- **Logo SCP:** dùng file logo của wiki có license (CC BY-SA), không để AI vẽ.
- **Biểu tượng phân loại trong bài** (ứng viên cho thẻ M02): thanh phân loại
  dùng icon `thaumiel-icon-2.svg`, `drygioni-icon-2.svg`, `ekhi-icon.svg`,
  `caution-icon.svg`…, cùng huy hiệu dự án `Antikill.svg` (Calibold,
  CC BY-SA 3.0). Phần lớn icon nằm ở trang component khác; **chưa kiểm quyền
  từng file**. Nếu không qua, dựng thẻ chữ không có icon.

---

## 6. Motif hình theo tập

| Motif | Bám nguồn | Gieo | Trả |
|---|---|---|---|
| Khe sáng đỏ trên vỏ máy = "nhịp sống" | Brief: ẩn dụ thiết kế | INTRO, M04 | Mạnh dần tới rage-state; tắt ở M41–M45 |
| Bản vẽ → máy thật | L865 đề xuất / L1172 mô tả | M11–M14 bản vẽ | M16 máy thật lần đầu |
| Trí quyển = mây hạt sáng rời rạc | L1172 "human thought-space" | M04, M08–M09 | M27 Anti-Noösphere (đảo ngược: tối trên sáng) |
| Ghế, bàn họp | L754 | M05 | Bunker M35 (cấu trúc tương tự, nơi khác) |
| Thẻ tài liệu đỏ-đen | Bài là chồng hồ sơ | M01 | M41–M45 khung hồ sơ khác |

**Trí quyển vẽ thành hạt rời, không nối dây.** Mạng dây dễ thành mạng nhện,
mà nhện là spoiler phần VI (L1505).

---

## 7. Danh sách cấm

Áp cho mọi prompt AI và mọi lựa chọn ảnh found. Dòng nào có "từ M…" thì bị cấm
cho tới cảnh đó.

**Mọi nơi:**
- chữ, số, logo, biển hiệu, watermark;
- tên nghệ sĩ hay tác phẩm; bắt chước ảnh minh hoạ của wiki;
- ảnh của SCP-096, -173, -217 (brief);
- cảnh thế giới tận diệt (XK/CK) dựng thêm;
- máu hay bạo lực chi tiết;
- mặt nhân vật (D3).

**Bị chặn cho tới cảnh được ghi:**

| Hình bị cấm | Mở từ |
|---|---|
| Bò sát, vảy, nanh, mắt bò sát | M16 (III01 nhắc Reptilia trong mẫu sinh học); chỉ gợi bằng dữ liệu/sơ đồ, chưa vẽ con vật |
| Ảnh hay hình dạng SCP-682 | Tài liệu cuối (E00–E03, M41–M44) theo brief |
| Acid, chất lỏng ăn mòn | M22 |
| Tua đen, khói đen quanh lõi | M26 |
| Người cao nhợt mặc áo cam; huy hiệu cổ tự | M25 |
| Lõi lộn trong ra ngoài; "Inside" | M27 |
| Vỏ hợp kim; buồng không màu | M28 |
| Bánh răng, đồng hồ quanh lõi | M29 |
| Đất lấp buồng | M30 |
| Kỹ thuật viên thiếu ngón; hành lang đỏ | M32–M33 |
| Tua đỏ ngũ giác | M34 |
| Nhện, mạng nhện | VI (sau M37) |
| Bức ảnh trống, phong cảnh `Erasure.jpg` | M41 |

Prompt luôn có ít nhất: *No text, no letters, no numbers, no logos, no
signage, no watermark, no faces, no creatures.* Thêm các dòng cấm riêng của
cảnh đó.

---

## 8. Style tail (dán nguyên văn cuối mọi prompt, phương án A)

> Photoreal cinematic film still, low-key lighting, cold grey-white work
> lights with deep red (#C72E33) light only from in-scene sources, near-black
> (#180204) shadows, light haze, fine film grain, muted contrast, contemporary
> institutional technology, no people unless specified, no faces, no text, no
> letters, no numbers, no logos, no signage, no watermark.

Phương án B (nếu chọn) sẽ thay bằng tail hai tông lưu trữ/bản vẽ; chưa viết.

---

## 9. Ưu tiên nguồn cho mỗi cảnh

Thứ tự ưu tiên:
1. Thẻ chữ hoặc sơ đồ CapCut (khi việc cần làm là thông tin).
2. Ảnh wiki đã qua kiểm quyền.
3. Stock có license từng file (Pexels, Pixabay, Mixkit Free).
4. AI theo anchor ở trên.

Mỗi cảnh ghi `search_note` trước khi đề xuất tạo ảnh. Mọi file ghi vào
`data/assets.json`: URL, tác giả, license, ngày, bằng chứng, credit, thay đổi.

**Không tạo trước toàn bộ anchor.** Mỗi part chỉ tạo những gì part đó dùng.
Ảnh establishing của hero tạo và duyệt trước, sau đó mới tạo các góc phụ.
