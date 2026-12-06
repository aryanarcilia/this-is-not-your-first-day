# SCP-6820 P01 — Hướng dẫn dựng CapCut

Bảng làm việc cho user dựng P01 (M01–M10, 09:58.8) trong CapCut. Đi từ trên
xuống dưới: mục A dựng khung một lần, mục B đặt từng hình theo thứ tự, mục C là
các thẻ chữ, mục D là danh sách kiểm tra trước khi xuất.

- **Nguồn thời gian:** `subtitles/part01.map.md` và `part01.en.srt` (build
  timeline mới nhất). Nếu voice P01 bị render lại thì thời gian đổi; hỏi lại
  agent trước khi dựng tiếp.
- **Nguồn quyết định:** `SCENE_ASSET_MAP.md` (P01 v1), `VISUAL_BIBLE.md` v1.
- Tạo: 2026-12-01. User bỏ P01-TEST; chọn L2 ngay khi dựng.

Đường dẫn file trong bảng tính từ `production/SCP-6820/`.

---

## A. Dựng khung (làm một lần)

1. **Project:** 16:9, 1920×1080, 30 fps.
2. **Âm thanh:** kéo `voice/assembled/part01.wav` vào track audio, đặt ở
   **00:00.0**. File này đã có đủ mọi giọng và tiếng nhiễu vạch ẩn. Không thêm
   tiếng nhiễu nào khác. **Ngoại lệ (v2, user 2026-12-04):** một tiếng dội trầm
   nhẹ `assets/sfx/found/SFX-P01-ANTIKILL-HIT.wav` (Mixkit #780) ở **04:02.9**,
   đúng chữ "ANTIKILL" (xem S09 / C6).
3. **Phụ đề (đổi 2026-12-02, user):** **không dựng phụ đề vào hình.** Phụ đề là file
   SRT riêng cho cả video, upload lên YouTube (Subtitles → Add language → Upload file),
   để sau này thêm nhiều ngôn ngữ. File: `subtitles/V01.en.srt`, xuất bởi
   `tools/capcut/scp6820_v01.py` với đúng độ lệch của draft gộp `SCP-6820-V01`
   (P00 +8,7 s; P01 sau INTRO, cộng 2 chỗ nới beep). Không upload `part01.en.srt` thô.
   - Phụ đề vẫn có tên người nói ("O5-8: …") và `█████` ở chỗ vạch ẩn: giữ nguyên.
   - Vẫn chừa 1/4 dưới khung cho phụ đề YouTube.
4. **Nhạc:** P01 không có nhạc trong kế hoạch. Không thêm.
5. **Lớp nhìn L2:** chọn khi dựng (user, 2026-12-01).
   - Cách làm: dựng xong vài slot đầu (đến S13), thêm **một** track Effects
     kéo phủ cả part.
   - Thử lần lượt Noise, Antique Cinema, Dark Night, hoặc chỉnh tay bằng
     Adjust (Saturation −30, Contrast +15, Brightness −10, Vignette +20).
   - Thêm grain nhẹ: Adjust → Grain khoảng 10.
   - Xem trên điện thoại, nhất là ảnh lõi S11: nó sáng và ngả xanh, phải bị
     kéo về tối, lạnh.
   - Chọn xong, **báo tên hiệu ứng và cường độ cho agent** để ghi vào Visual
     Bible và dùng lại cho P02 trở đi.
6. **Quy tắc chuyển động L1** cho mọi ảnh (không áp cho thẻ chữ):
   - Animation → Combo, chọn hiệu ứng ghi trong bảng (Zoom In, Zoom Out, Pan
     Left, Pan Right). Kéo thanh thời lượng animation **bằng hết clip**.
   - Hai ảnh liền nhau đổi hướng; bảng đã xếp sẵn.
   - Nếu CapCut không có đúng tên đó, dùng hiệu ứng gần nhất (Zoom 1, Zoom 2)
     và giữ đúng hướng phóng to hay thu nhỏ.
7. **Chuyển cảnh:** mặc định **cắt thẳng** (không transition). Chỉ dùng Black
   Fade ở chỗ bảng ghi.

---

## B. Thứ tự hình, thời gian, hiệu ứng

Cột "Hình" là track video chính. Cột "Lớp trên" là text, icon hay lớp phủ đặt
trên track riêng. Thời gian dạng phút:giây.

| # | Từ – đến | Hình | Chuyển động L1 | Lớp trên | Hiệu ứng / chuyển cảnh |
|---|---|---|---|---|---|
| S01 | 00:00.0 – 00:43.1 | Nền đen `#060001` | — | **THẺ C1 NOTICE** | Black Fade vào ở đầu (sau INTRO). Chữ hiện dần theo mốc C1 |
| S02 | 00:43.1 – 01:34.2 | Nền đen | — | **THẺ C2 phân loại** + 4 icon | Mỗi nhãn sáng lên đúng lúc được đọc (mốc C2) |
| S03 | 01:34.2 – 01:45.3 | Nền đen | — | **THẺ C3** hai cột Ekhi / Caution | Cắt thẳng từ S02 |
| S04 | 01:45.3 – 02:11.3 | `assets/visuals/found/IMG-M02-01.jpg` (toà nhà đêm) | Zoom In | **THẺ C4** site / người dẫn / phòng ban | Làm tối ảnh: Adjust Brightness khoảng −20 để chữ nổi |
| S05 | 02:11.3 – 02:26.1 | `assets/visuals/found/IMG-M03-01.jpg` (ngăn kéo hồ sơ) | Pan Right | — | Ảnh sáng: Brightness khoảng −35, Saturation −40 |
| S06 | 02:26.1 – 03:29.7 | Giữ IMG-M03-01, **kéo dài clip S05** | (tiếp Pan, rất chậm) | **THẺ C5** năm câu hỏi; lớp đen 60% + Blur nhẹ trên ảnh | 03:23.6 ("Hatred."): chữ câu 5 đổi đỏ `#C72E33`. Không glitch |
| S07 | 03:29.7 – 03:37.5 | Giữ như S06 | — | Giữ C5 | Black Fade ra, kết thúc ở 03:37.5 |
| S08 | 03:37.5 – 03:54.2 | `assets/visuals/generated/IMG-M04-01-a01.jpg` (buồng ngầm), **khung rộng** | Zoom Out | — | Black Fade vào |
| S09 | 03:54.2 – 04:02.9 | Nền đen | — | **THẺ C6** sơ đồ **2 ô** (SCP-6820 → SCP-6820-A) | Cắt thẳng |
| S09b | 04:02.9 – 04:11.8 | `assets/visuals/found/IMG-M04-03.jpg` (cỗ máy cầu lúc bình thường), tối + lạnh | — (đứng yên, như thẻ) | **THẺ C6b** `PROJECT ANTIKILL` toàn màn hình | Cắt thẳng đúng chữ "ANTIKILL" + `SFX-P01-ANTIKILL-HIT` (lọc trầm ~700 Hz, nhỏ: ≈ narrator −6,5 LU tích hợp cả file, như bản nghe thử B). Không nhạc |
| S10 | 04:11.8 – 04:25.2 | Nền đen | — | **THẺ C7** `1968 ——— 05.08.2021` | Black Fade vào/ra |
| S11 | 04:25.2 – 04:45.4 | `assets/visuals/found/IMG-M04-03.jpg` (lõi máy) | Zoom In | — | **Cắt cận:** scale khoảng 165%, tâm ở 40% ngang, 30% dọc. Chỉ thấy nửa trên lõi và vòng treo; đáy ảnh (bình khí, lan can sáng) ra ngoài khung. Brightness −30. **Chromatic ≤0,3 s ở 04:42.6** (chữ "erased") |
| S12 | 04:45.4 – 05:07.2 | `assets/visuals/found/IMG-M04-02.jpg` (hạt bụi) | Zoom Out | — | Cắt thẳng |
| S13 | 05:07.2 – 05:28.1 | IMG-M04-01-a01.jpg, **khung khác S08**: scale khoảng 140%, lấy nửa dưới có khe đỏ | Pan Left | Lớp màu đặc `#941618`, blend Multiply (hoặc Overlay), opacity khoảng 30% | Lớp đỏ = "vũ khí vẫn chạy" |
| S14 | 05:28.1 – 05:42.1 | Nền đen | — | **THẺ C8** `06.06.2006` | Black Fade vào/ra. Thẻ hiện từ 05:35 |
| S15 | 05:42.1 – 06:16.1 | `assets/visuals/generated/IMG-M05-01-a07.jpg` (phòng họp, từ trên cao) | Zoom In rất chậm | **Tên vai C9** khi tên được đọc | Black Fade vào |
| S16a | 06:16.1 – 06:23.1 | `assets/visuals/generated/IMG-M05-03-a03.png` (bàn tay O5-8) | Zoom In | — | Cắt thẳng. Khi dựng zoom về phía bàn tay |
| S16b | 06:23.1 – 06:31.2 | IMG-M05-01-a07 | Pan Right | — | Genevieve, Gears nói |
| S16c | 06:31.2 – 06:37.4 | IMG-M05-03 | Zoom Out | — | O5-8 nói |
| S16d | 06:37.4 – 06:39.6 | IMG-M05-01-a07, scale khoảng 130% về phía PHMD | Zoom In | — | PHMD nói |
| S16e | 06:39.6 – 06:43.4 | IMG-M05-03 | Pan Left | — | "Eight gestures…", "Does he need to be here?" |
| S16f | 06:43.4 – 06:45.7 | IMG-M05-01-a07 | Zoom Out | — | Genevieve |
| S17 | 06:45.7 – 07:02.5 | `assets/visuals/generated/IMG-M05-02-a02.png` (hồ sơ và bút = Genevieve) | Zoom In | — | **Glitch ≤0,3 s ở 06:53.7** (vạch ẩn đầu tiên của M05) |
| S18a | 07:02.5 – 07:33.3 | `assets/visuals/found/IMG-M06-01.jpg` (mực đỏ trong nước) | Zoom Out | — | Cắt thẳng |
| S18b | 07:33.3 – 07:49.2 | IMG-M05-02 | Pan Left | — | Quay lại phòng họp |
| S19a | 07:49.2 – 08:04.1 | IMG-M05-02, scale khoảng 120% | Zoom Out | — | Genevieve nói |
| S19b | 08:04.1 – 08:10.6 | IMG-M05-01-a07 | Zoom In | — | **Glitch ≤0,3 s ở 08:08.2** (vạch ẩn đầu tiên của M07) |
| S19c | 08:10.6 – 08:19.4 | IMG-M05-03 | Pan Right | — | O5-8 nói |
| S19d | 08:19.4 – 08:22.4 | `assets/visuals/generated/IMG-M07-01-a02.png` (ly nước = PHMD) | Zoom In | — | PHMD nói |
| S19e | 08:22.4 – 08:27.7 | IMG-M05-03 | Zoom Out | — | "Eight opens their mouth…" |
| S20 | 08:27.7 – 08:53.4 | IMG-M04-02 (hạt bụi) dùng lại, **đổi bố cục**: lật ngang hoặc scale khoảng 130% | Zoom In | **Khối tối:** Solid color đen, Mask Circle phóng to, Feather khoảng 40%. Đặt che 2/3 khung, mép chỉ chạm rìa đám hạt | **Glitch ≤0,3 s ở 08:27.7** (ngay đầu clip). Khối tối không được có hình con vật |
| S21 | 08:53.4 – 09:25.3 | IMG-M05-01-a07, **khung khác**: scale khoảng 140% về phía Genevieve và PHMD | Pan Left | — | **Glitch ≤0,3 s ở 08:56.1** (vạch ẩn đầu tiên của M09) |
| S22 | 09:25.3 – 09:28.5 | **Đen tuyệt đối** | — | Chỉ phụ đề | Cắt thẳng sang đen, không hiệu ứng |
| S23 | 09:28.5 – 09:58.8 | `assets/visuals/generated/IMG-M10-01-a01.png` (hồ sơ đã đóng, bàn trống) | Zoom Out chậm | — | Black Fade ra ở cuối part. Làm tối nhẹ (Brightness khoảng −10) để dịu vệt phản chiếu đèn dưới hồ sơ |

Ghi chú:
- Ảnh ghi tắt (IMG-M05-01-a07, IMG-M05-02, IMG-M05-03) là cùng file đã ghi
  đường dẫn đầy đủ ở lần đầu xuất hiện trong bảng.
- **S16 và S19** chia nhỏ theo người nói, khác bản đồ hình v1 (bản đồ chỉ ghi
  "xen"). Mỗi người có một đồ nhận diện:
  - bàn tay = O5-8;
  - hồ sơ và bút = Genevieve;
  - ly nước = PHMD;
  - phòng họp toàn cảnh = Gears hoặc cả nhóm.
  Đoạn ngắn 2–3 s là cố ý theo nhịp đối thoại. Nếu thấy quá nhanh, gộp S16d–S16f
  vào một clip IMG-M05-01.
- **S23:** ảnh riêng IMG-M10-01 (tạo và user giữ 2026-12-01).
- **Glitch:** Misaligned Glitch 0,6 s ở **mọi** vạch ẩn (9 chỗ ở P01; user,
  2026-12-01, áp cho cả SCP-6820; thay quy tắc 4 chỗ bên dưới) trên track Effects,
  bắt đầu đúng mốc. Các ███ khác chỉ có tiếng nhiễu và phụ đề, **không** glitch.
  Mốc vạch ẩn do tool đặt, chưa chắc tuyệt đối: nghe lại và dời glitch khớp
  tiếng nhiễu.

---

## C. Thẻ chữ

Quy cách chung (Visual Bible §5):
- nền `#060001`, viền mảnh `#941618`;
- tiêu đề và nhãn: đỏ `#C72E33`; nội dung: trắng-xám `#C9CED1`;
- font sans gọn, cùng một font cho mọi thẻ. **Không dùng monospace** (dành cho
  part sau);
- chữ hiện bằng Text animation In: Fade In, khoảng 0,5 s;
- chừa 1/4 dưới khung cho phụ đề.

### C1 — NOTICE (S01)

| Hiện lúc | Chữ |
|---|---|
| 00:00.5 | `NOTICE` (đỏ, lớn) |
| 00:03.0 | `Received from another timeline` |
| 00:08.0 | `Multi-Foundation Coalition Agreement (1981) · Statement 3.1` |
| 00:19.6 | `XK-CLASS EVENT` |
| 00:23.1 | `IRREPARABLE` (đỏ). Đây là chữ quan trọng nhất của thẻ |
| 00:39.5 | `File 1 — SCP-6820` |

### C2 — Thanh phân loại (S02)

Năm hàng, mỗi hàng: icon bên trái, nhãn đỏ, giá trị trắng. Hàng chưa đọc để mờ
(opacity 25%); tới mốc thì sáng 100%.

| Sáng lúc | Hàng | Icon |
|---|---|---|
| 00:43.2 | `CLEARANCE` — `LEVEL 4` | — |
| 00:50.1 | `CONTAINMENT` — `THAUMIEL` | `assets/visuals/derived/IMG-M02-02-PNG.png` |
| 01:01.7 | `UNDER COUNCIL INVESTIGATION` — `DRYGIONI` | `assets/visuals/derived/IMG-M02-03-LIGHT.png` |
| 01:16.9 | `DISRUPTION` — `EKHI` | `assets/visuals/derived/IMG-M02-04-LIGHT.png` |
| 01:26.7 | `RISK` — `CAUTION` | `assets/visuals/derived/IMG-M02-05-LIGHT.png` |

### C3 — Hai thước đo (S03)

Hai cột tách đôi bằng một vạch dọc `#941618`, hiện cùng lúc ở 01:34.3:
- trái: `EKHI` / `disruption` / `city → country → world`;
- phải: `CAUTION` / `risk` / `one person · mild to moderate`.

Dùng lại icon Ekhi và Caution của C2 trên đầu mỗi cột.

### C4 — Site và phòng ban (S04, đè lên ảnh toà nhà)

| Hiện lúc | Chữ |
|---|---|
| 01:45.4 | `SITES 01 · 02 · 19` |
| 01:49.1 | `LEADS: O5-8 · DIR. GEARS` |
| 01:57.4 | `Artificial Intelligence · Essophysics · Mathematics · Metaphysics · Noosphere · Reality Manipulation · Temporal Anomalies · Xenobiology`, thêm dòng `+ specialist sections, Site-43` |

Danh sách phòng ban chia 2–3 dòng, chữ nhỏ hơn.

### C5 — Năm câu hỏi (S06–S07)

Dòng đầu `FIVE QUESTIONS` (đỏ) hiện ở 02:26.1. Sau đó:

| Hiện lúc | Chữ |
|---|---|
| 02:29.3 | `1. What was SCP-6820-A?` |
| 02:39.0 | `2. Why decommission it irreversibly?` |
| 02:54.3 | `3. Why spend so much to neutralize it?` |
| 02:59.3 | `4. Why create ANTIKILL — and run it for decades?` |
| 03:15.5 | `5. Why was hatred of it universal?` |
| 03:23.6 | Chữ **hatred** trong câu 5 đổi sang đỏ `#C72E33` (tách "hatred" thành text riêng để đổi màu) |

### C6 — Sơ đồ 2 ô (S09) và thẻ ANTIKILL (S09b) — v2, user duyệt 2026-12-04 ("1. OK")

Nét trắng-xám, mũi tên mảnh.

| Hiện lúc | Thành phần |
|---|---|
| 03:54.2 | Ô `SCP-6820` / `the weapon` |
| 03:58.5 | Mũi tên `neutralizes →` tới ô `SCP-6820-A`. Ô này **để trống bên trong**, viền mảnh, không hình gì |
| 04:02.9 | **Tắt sơ đồ**, cắt sang thẻ toàn màn hình: nền `IMG-M04-03` (cỗ máy cầu bình thường — đối xứng với footage RAGE-STATE khi lộ OVERKILL ở P03), Saturation −55, Brightness −58, vignette; chữ `PROJECT` nhỏ giãn chữ trên `ANTIKILL` lớn giãn chữ, giữa khung (cùng kiểu tên OVERKILL; mẫu `capcut/P03_overkill_preview/P01-antikill-v2-B.mp4`, trang `P03_overkill_review.html` v2). Hiện đúng chữ "ANTIKILL" (sau khoảng ngắt sau "Project"), không trước. Ô ANTIKILL và mũi tên `built →` trong sơ đồ **bỏ** |
| 04:06.7 | Trên thẻ ANTIKILL, dòng dưới: `irreversible · universal` (đỏ), fade vào 0,4 s |

### C7 — Mốc thời gian (S10)

Chữ lớn giữa khung:
- 04:11.8: `1968`;
- 04:14.6: vạch `———` kéo dài sang phải (animation Wipe/Typewriter hoặc kéo
  scale ngang);
- 04:18.0: `05.08.2021` ở cuối vạch;
- 04:22.0: thêm dòng nhỏ `ACTIVATED` (đỏ).

### C8 — Mốc thời gian (S14)

`06.06.2006`, chữ lớn giữa khung, hiện ở 05:35.0. Black Fade vào S15.

### C9 — Tên vai (D4, trong S15)

Chữ nhỏ trắng-xám, góc dưới-trái phía trên phụ đề, hoặc cạnh người hay đồ nhận
diện của họ. Mỗi nhãn hiện khoảng 3 s rồi mờ:

| Hiện lúc | Chữ |
|---|---|
| 06:03.3 | `O5-8 · Special Projects Advisor` |
| 06:04.8 | `Dir. Gears` |
| 06:06.2 | `PHMD · Place H., M.D., Ph.D.` |
| 06:10.4 | `Dir. Genevieve · Essophysics` |

Tên vai chỉ hiện ở S15. Khi họ nói, phụ đề đã ghi tên.

---

## D. Kiểm trước khi xuất

- [ ] Voice bắt đầu ở 00:00.0; cuối part 09:58.8 khớp clip hình cuối.
- [ ] Mọi ảnh có chuyển động L1, kéo hết clip. Hai ảnh liền nhau không cùng
      hướng.
- [ ] L2 phủ từ 00:00 tới hết part. Đã ghi tên và cường độ để báo agent.
- [ ] 9 glitch (mọi vạch ẩn; user 2026-12-01) khớp tiếng nhiễu; 1
      Chromatic ở 04:42.6. Không có glitch nào khác.
- [ ] S11 không lộ toàn thân lõi. Không cảnh nào có mặt người rõ.
- [ ] Không có chữ trong thẻ bị phụ đề che.
- [ ] S22 là đen tuyệt đối, không hiệu ứng.
- [ ] Xem lại toàn part trên điện thoại một lần.
- [ ] Xuất: 1080p, 30 fps. Đặt tên `SCP-6820-P01.mp4`.

Credit khi đăng (mô tả video), lấy từ `assets/license-evidence/`:
- ảnh lõi (syuzhet) và icon wiki: CC BY-SA 3.0, ghi rõ đã cắt và chỉnh màu;
- ảnh Pexels: không bắt buộc ghi, nhưng đã có sẵn dòng credit.
