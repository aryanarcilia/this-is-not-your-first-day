# SCP-6820 V01: credit và license

Ngày lập: 2026-12-02. Cập nhật cho draft `SCP-6820-V01-r9` (phần mở ADMONITION + P00 +
INTRO + P01 + P02). Khi thêm part mới, bổ sung asset của part đó vào cả hai mục dưới.
Nguồn dữ liệu: `data/assets.json` (chỉ asset không bị loại).

## 1. Khối dán vào description YouTube (tiếng Anh)

```text
This video is an English narrative adaptation of SCP-6820, part of the ADMONITION series on the SCP Wiki.

SOURCE
"SCP-6820" by Placeholder McD, Liryn and syuzhet — https://scp-wiki.wikidot.com/scp-6820
Licensed under CC BY-SA 3.0 — https://creativecommons.org/licenses/by-sa/3.0/
This video and its narration script are released under CC BY-SA 3.0 (third-party music and sound effects remain under their own licenses).

IMAGES
SCP-6820 machine image by syuzhet (SCP Wiki, CC BY-SA 3.0), cropped and colour-graded.
PH-GOS Mk. II animation and RAGE-STATE footage by syuzhet (SCP Wiki, CC BY-SA 3.0), upscaled, slowed and colour-graded.
AKF-A diagram by EstrellaYoshte and HarryBlank (SCP Wiki, CC BY-SA 3.0), cropped, recoloured, partly obscured and labelled.
Diagram from SCP-5382 (SCP Wiki, CC BY-SA 3.0) — https://scp-wiki.wikidot.com/scp-5382
Anomaly Classification bar icons (Ekhi, Caution, Amida, Critical) by Woedenaz et al. (SCP Wiki, CC BY-SA 3.0), recoloured — https://scp-wiki.wikidot.com/component:anomaly-class-bar
Thaumiel icon (SCP-5382) and Apollyon icon (SCP-5618) from the SCP Wiki (CC BY-SA 3.0) — https://scp-wiki.wikidot.com/scp-5618
SCP Foundation logo (SCP Wiki, CC BY-SA 3.0; Wikimedia Commons) — https://commons.wikimedia.org/wiki/File:SCP_Foundation_(emblem).svg
Photos from Pexels: Mathias Reding, Tima Miroshnichenko, cottonbro studio.
Some illustrations are AI-generated and are not part of the original article.

MUSIC
"Final Boss" by Myuu — YouTube Audio Library.

SOUND EFFECTS
Mixkit (mixkit.co) — Mixkit Sound Effects Free License.
"Digital glitch break" by Mixkit (#2951), excerpted for the Section C scene.
Mixkit sound effects used in P03: "Glitch roar" (#1033), "Industrial machine hum" (#2504), "Drone terror ambience" (#2749), "Big cinematic impact" (#788). In P01: "Cinematic impact echo" (#780).
TiengDong.com.

Narration: synthetic (AI) voice.
```

Dòng "This video and its narration script are released under CC BY-SA 3.0" là điều
kiện share-alike của bài gốc: một bản chuyển thể từ nội dung CC BY-SA phải dùng
cùng license. Giữ dòng này.

## 2. Kiểm license từng nguồn (cho user)

Ứng viên M19 chưa chọn, chưa đưa vào khối description: *Elegy* (Wayne Jones) và *Impending Doom Film Trailer* (Doug Maxwell/Media Right Productions). Người dùng cung cấp tệp và xác nhận nhạc YouTube không cần ghi công cho cả hai; ghi nhận tại `assets/license-evidence/MUS-P02-M19-user.md`.

| Nguồn | Asset trong V01 | Kết quả kiểm | Việc còn lại |
|---|---|---|---|
| **SCP Wiki (bài, ảnh, sơ đồ, logo)** | Toàn bộ nội dung truyện; `IMG-M04-03` (ảnh cầu, cũng là hero INTRO), `CLIP-M21-01` + `CLIP-M22-01` (clip File 2, box ghi đúng tên, user clear 2026-12-04; dự kiến dùng ở P03), `IMG-M02-02…08` (icon phân loại; 06 Apollyon/07 Amida/08 Critical thêm 2026-12-04 cho thẻ P03), logo `IMG-P00-SCP-LOGO` | CC BY-SA 3.0: dùng được cả video kiếm tiền, **bắt buộc ghi tác giả + link + license**, và **bản chuyển thể phải theo CC BY-SA 3.0**. Logo: Commons ghi public domain, SCP Wiki ghi CC BY-SA 3.0; credit theo CC BY-SA cho an toàn | **Ảnh cầu:** license box của bài ghi `admo-6820-ball.png`, còn bài nhúng `admo-6820-ballnew.jpg`. Cùng tác giả và cùng thư mục, nhiều khả năng là bản cập nhật, **chưa xác minh**. User đã chọn dùng |
| **Pexels** | `IMG-M02-01` (Mathias Reding), `IMG-M03-01` (Tima Miroshnichenko), `IMG-M04-02`, `IMG-M06-01` (cottonbro studio) | Pexels License: dùng miễn phí cả thương mại, không bắt buộc ghi công (ghi để lịch sự), không bán lại ảnh nguyên bản | Không |
| **YouTube Audio Library** | `MUS-INTRO` *Final Boss*, Myuu (INTRO; dùng lại ở P03 cho cú lộ OVERKILL, user 2026-12-04) | Ảnh giấy phép user chụp (`license-evidence/MUS-INTRO-ytal-*.png`): **không cần ghi công**, dùng được cả video kiếm tiền, không được phân phối riêng tệp nhạc | Không. Ghi credit vẫn được, không bắt buộc |
| **Mixkit** | `SFX-INTRO-IDENT` (#488), `SFX-INTRO-HB-A` (#2775), `SFX-INTRO-WHOOSH` (#1492), `SFX-INTRO-TITLE-RISE2` (#561), `SFX-INTRO-TITLE-ROAR` (#1737), `SFX-REDACTION-C10` (#2548) và các bản dẫn xuất | **User đọc nguyên văn Sound Effects Free License trên mixkit.co/license (2026-12-02, ảnh chụp trong chat):** dùng được trong YouTube videos, dự án thương mại, filmmaking…; được tải, sửa, phân phối trong sản phẩm cuối lớn hơn item. Không yêu cầu ghi công. Cấm: phân phối lại item riêng lẻ/làm stock/template, nhận là của mình, **đăng ký item vào dịch vụ quản lý bản quyền** (vd Content ID). Có giới hạn thêm trong User Terms (chưa đọc) | **Đã xác nhận.** Không ghi công bắt buộc (ghi để lịch sự). Nếu kênh bật Content ID/đăng ký nhạc nền: không đăng ký phần âm Mixkit |
| **Mixkit (P03)** | `SFX-P03-REDNOTE` (#1033), `AMB-P03-MACHINE` (#2504), `AMB-P03-M22-BED` (#2749, nền trầm dưới footage M22, user chọn 2026-12-04); `SFX-P03-ARC` (#2599) đã bỏ; `SFX-P03-OVERKILL-HIT` (#788 Big cinematic impact, cú lộ OVERKILL; WAV bị 403 nên tải bản preview MP3 user đã nghe) và `SFX-P01-ANTIKILL-HIT` (#780 Cinematic impact echo, thẻ ANTIKILL P01), user chọn 2026-12-04 | Cùng Sound Effects Free License đã xác nhận | Chờ user nghe bản đầy đủ trong bản dựng |
| **Mixkit (P02)** | `SFX-P02-M17-RUPTURE` (#2951, *Digital glitch break*) | Cùng Sound Effects Free License đã được user xác nhận ở trên; WAV gốc đã nghe duyệt | Dùng đoạn 0,38 giây trong V01-r9 |
| **TiếngĐộng.com** | `SFX-REC-BEEP` (beep bản ghi), `SFX-INTRO-HB-B-C02` (tiếng kim loại trong nhịp tim), `SFX-P03-ALARM` (còi báo động hạt nhân, P03 M22-002) | **Không có license rõ ràng**. Trang chỉ đề nghị ghi nguồn | Rủi ro thấp nhưng có thật. Khi upload, xem kết quả kiểm tra bản quyền của YouTube. Nếu có khiếu nại: beep thay bằng Mixkit, nhịp tim làm lại với tiếng kim loại khác |
| **Ảnh AI** (gateway nội bộ) | `IMG-M04-01`, `IMG-M05-01…03`, `IMG-M07-01`, `IMG-M10-01`, `IMG-INTRO-01…05` (5 khu INTRO, giữ 2026-12-02); `IMG-M16-01` (ảnh quét minh họa trong V01-r9); lô P02 giữ 2026-12-03, **dùng trong V01-r10**: `IMG-M11-01`, `IMG-M11-02`, `IMG-M15-01`, `IMG-M15-02`, `IMG-M16-02`, `IMG-M16-03`, `IMG-M16-04`, `IMG-M17-01`, `IMG-M18-01`, `IMG-M19-01`, `IMG-M19-02`; lô P03 giữ 2026-12-04 (dự kiến dùng ở P03): `IMG-M20-01`, `IMG-M21-01`, `IMG-M21-02`, `IMG-M22-01…03`, `IMG-M23-01`, `IMG-M23-02`, `IMG-M24-01`, `IMG-M24-02` | Minh hoạ, không phải bằng chứng canon. Chưa xác minh điều khoản nhà cung cấp | Giữ dòng "Some illustrations are AI-generated" trong description |
| **Giọng đọc AI** | Narrator và các vai (voice-gateway, giọng ổn định) | Giọng tổng hợp, không bắt chước người thật | Khi upload, YouTube có mục "Altered or synthetic content". Giọng AI đọc truyện hư cấu thường không bắt buộc đánh dấu; user tự quyết |
| **Hiệu ứng CapCut** | Lo-Fi, David, Noise, Red Alarm Flash, các hiệu ứng glitch/fade | Thuộc ứng dụng CapCut, dùng trong video export | Nếu export bằng CapCut bản miễn phí, xem có dính watermark hay hiệu ứng Pro không |

## 3. Các bản đã bị loại (không dùng, không cần credit)

`SFX-INTRO-HB-B` (Mixkit #201), `SFX-INTRO-TITLE-HIT` (Mixkit #1306),
`SFX-INTRO-TITLE-HIT2` (Mixkit #498), `SFX-INTRO-TITLE-RISE` (Mixkit #790, thay bằng #561 từ V01-r4), `SFX-P03-ARC` (Mixkit #2599, thay bằng nền trầm AMB-P03-M22-BED 2026-12-04).
