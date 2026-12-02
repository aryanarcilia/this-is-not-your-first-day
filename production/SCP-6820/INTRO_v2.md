# SCP-6820 — mở video, lời dẫn series và INTRO v2

Ngày: 2026-12-02. Trạng thái: **đề xuất để review**, chưa duyệt. Chưa có
file âm, nhạc, giọng P00, hình mới hay draft CapCut nào cho phần này.

Đây là bản sửa của `INTRO_v1.md`, theo quyết định của user ngày 2026-12-02:

1. Dùng phương án **A-lite**: ảnh tĩnh, đổi ảnh hoặc crop đúng nhịp tim máy.
2. Làm **lời dẫn series P00** ngay. Video phải **mở bằng tên series
   ADMONITION**, kèm âm thanh kiểu giới thiệu series của phim điện ảnh.
3. Hero là **ảnh trên trang ADMONITION** (`admo-6820-ballnew.jpg`).
4. INTRO **có nhạc**, và **có hiệu ứng âm thanh khi tên SCP-6820 hiện ra**.
5. Phần này được dựng tự động thành draft `SCP-6820-INTRO`, giống P01, nên
   lịch dưới đây là dữ liệu chính xác để công cụ đọc.

Các mục của v1 không nhắc lại ở đây vẫn giữ nguyên: phạm vi đọc nguồn (§0),
giới hạn spoiler (§1), kiểm kê nguồn (§3), bộ nhận diện (§5), copy C01–C09
(§7) và quy tắc quyền (§8.3).

## 1. Xem sẽ như thế nào

Màn đen. Một tiếng gió trầm dâng lên từ xa, như cả một gian hầm hít vào.
Đúng lúc nó chạm đỉnh, một cú nện nặng và tên **ADMONITION** hiện lên giữa
khung, đỏ sẫm trên nền gần đen, chữ thưa, không chuyển động. Đuôi âm rung
kim loại ngân dài rồi tắt dần; chữ mờ đi. Ngắn, nặng, giống logo hãng phim
trước một bộ phim: người xem biết đây là một loạt truyện, không phải một video lẻ.

Đen. Người dẫn bắt đầu nói, giọng gần gũi, không nhạc: ADMONITION là gì,
và hôm nay là câu chuyện đầu tiên. Rồi hai giây đen và im tuyệt đối.

INTRO bắt đầu. Thẻ NOTICE hiện tĩnh, nhạc vào thật thấp, chưa có giai điệu
rõ. Rồi nhịp tim máy: hình cắt qua thang máy, kho dữ liệu, lò phản ứng, tháp
cao, dãy trạm. Mỗi nơi nhận đúng cùng một nhịp. Nhạc dày dần theo, đỏ ăn dần
vào hình, nhịp tới gần nhau hơn.

Ngay trước toàn cảnh, mọi thứ bị rút sạch, cả nhạc: hai giây đen. Nhịp nặng
nhất mở ra cỗ máy hình cầu khổng lồ của bài, và nhạc trở lại ở phần lớn nhất.
Một tiếng vút ngắn hút vào, rồi **một cú nện điện ảnh có đuôi kim loại** đóng
tên **SCP-6820 / TERMINATION ATTEMPT** xuống màn hình. Nhạc ngân rồi tắt hẳn.
Đen. Người dẫn đọc câu NOTICE đầu tiên của P01 bằng giọng phẳng và lạnh.

Nhịp tim và hành trình qua các khu là **dàn dựng minh họa**, không phải log
canon. Không có cảnh kích hoạt hay xoá, không có tiếng người trong INTRO.

## 2. Thay đổi so với v1

| Mục | v1 | v2 |
|---|---|---|
| Mở video | P00 trên nền đen | **Thẻ ADMONITION có sting điện ảnh**, rồi mới đến P00 |
| Nhạc INTRO | Chỉ có drone, nhạc không bắt buộc | **Có nhạc** (user tự tìm, xem §6); drone bỏ, chỉ dùng nếu nhạc quá thưa |
| Title I35 | Nhịp tim HB13 | **Vút → title + riser ngắt đột ngột → nghỉ → hit tắt chữ** (user); INTRO dài 41 s |
| Hình | Stock video hoặc ảnh | A-lite: 7 ảnh tĩnh (5 ảnh mới, 1 ảnh của P01, 1 ảnh wiki) |
| Hero | Ảnh wiki chỉ dùng nếu qua kiểm quyền | **Ảnh wiki theo quyết định của user**, credit syuzhet. Rủi ro còn lại ở §7 |
| Dựng | Tay trong CapCut | **Công cụ dựng tự động** `tools/capcut/scp6820_intro.py` (sẽ viết) |

## 3. Lịch toàn bộ phần mở (mốc giây toàn video)

`P` = độ dài thật của giọng P00 (P00.1 + khoảng ngắt 0,45 s + P00.2), đo
sau khi render. Bản 2 dự kiến khoảng 80–85 s. Không kéo giọng cho khớp số.

| Vùng | Từ → đến | Hình | Âm |
|---|---|---|---|
| S00 IDENT | 0,0 → 8,2 | Đen; thẻ **ADMONITION** hiện đúng cú nện **0,75** (fade 0,15 s), giữ, fade out 6,8 → 7,8 | `SFX-INTRO-IDENT` (Mixkit 488, 8,1 s): swoosh dâng 0 → 0,75, cú nện ở **0,75**, sau đó 6 nhịp tim trầm (≈ 2,4 · 3,25 · 4,0 · 4,85 · 5,7 · 6,5), tắt hết ở 7,8 |
| Nghỉ | 8,2 → 8,7 | Đen | Im |
| P00 | 8,7 → 8,7 + P | Đen | NARRATOR khô, không nhạc |
| Bản lề trước INTRO | 8,7 + P → 10,7 + P | Đen | **Im tuyệt đối 2,0 s** (mẫu kênh, 6488) |
| INTRO | `T0` = 10,7 + P → `T0` + 41 | §4 | §4 |
| P01 | `T0` + 41 | Draft P01 | Câu NOTICE đầu P01 |

Thẻ ADMONITION: chữ `ADMONITION` in hoa, spacing rộng, màu `#C72E33` trên
`#060001`, cao chữ khoảng 120 px, nằm giữa khung. Một vạch mảnh `#941618`
dài 520 px ở dưới chữ 70 px. Không thêm chữ nào khác, không logo kênh.

## 4. Beat map INTRO (mốc local, `I` = giây tính từ `T0`)

Âm đặt trước, hình khóa theo âm. Nhịp tim = HB-A (va trầm) + HB-B (đáp kim
loại) ở **+0,20 s**. Các hệ số `g` của v1 (0,50 / 0,63 / 0,79 / 1,00) đổi
thành volume clip −6 / −4 / −2 / 0 dB, sau khi đã cân từng file nguồn.

| I | Âm | Hình (slot) | Chữ |
|---|---|---|---|
| 0,0 → 5,0 | MUS vào, fade in 1,5 s, mức thấp | I01 thẻ NOTICE trên đen | C01 NOTICE |
| 5,0 | HB01 −6 dB | I02 khu H, toàn | SECTION H |
| 8,2 | HB02 −6 dB | I03 khu H, crop gần | |
| 11,4 | HB03 −4 dB | I04 khu G, toàn | SECTION G |
| 13,8 | HB04 −4 dB | I05 crop chi tiết của ảnh G | SECTION D |
| 16,2 | HB05 −4 dB | I06 khu E | SECTION E |
| 18,6 | HB06 −2 dB | I07 khu F | SECTION F |
| 21,0 | HB07 −2 dB | I08 khu B, toàn | SECTION B |
| 22,6 | HB08 −2 dB | I09 crop chi tiết khu B | |
| 24,2 | HB09 0 dB | I10 crop rìa buồng ngầm (ảnh P01) | |
| 25,8 | HB10 0 dB | I11 crop khác của ảnh E hoặc F | |
| 27,4 | HB11 0 dB, đuôi hết trước 28,8 | I12 crop tối của ảnh H (cửa) | |
| 28,8 → 29,0 | MUS fade về câm trong 0,2 s | I12 fade ra đen | |
| 29,0 → 31,0 | **Mọi track câm** | I13 đen tuyệt đối | |
| 31,0 | HB12 0 dB, đuôi đến 1,4 s; **MUS vào lại ở đoạn cao trào** | I14 hero ảnh wiki, scale 100 → 106% đến 35,0 | SECTION A |
| 33,85 → 35,05 | `SFX-INTRO-WHOOSH` (Mixkit 1492), đỉnh vút rơi đúng 35,0 | I14 | |
| **35,0** | Title hiện; `SFX-INTRO-TITLE-RISE` (Mixkit 790, bỏ 0,6 s im đầu file) dâng 35,0 → **36,97 rồi ngắt đột ngột**; MUS cắt cứng cùng lúc 36,97 | I15 thẻ title trên `#060001` | C09 title |
| 36,97 → 37,6 | **Câm hoàn toàn**, title vẫn đứng yên | I15 | |
| **37,6** | `SFX-INTRO-TITLE-HIT` (Mixkit 1306) bồi vào: **title tắt ngay** (cắt về đen) | I16 đen | |
| 37,6 → 40,8 | Đuôi hit kim loại, fade out 40,0 → 40,8 | I16 đen | |
| 41,0 | P01 bắt đầu | | |

Cộng các slot: 5 + 3,2 + 3,2 + 2,4 + 2,4 + 2,4 + 2,4 + 1,6 + 1,6 + 1,6 + 1,6
+ 1,6 + 2 + 4 (hero) + 2,6 (title 35,0 → 37,6) + 3,4 (đen + đuôi hit) = **41,0 s**.

Đoạn title theo ý user 2026-12-02: riser ngắt đột ngột, nghỉ một khoảng, rồi
cú hit bồi vào để tắt chữ và chuyển cảnh. Khoảng nghỉ 0,63 s là điểm bắt đầu,
chỉnh bằng tai.

Tông đỏ tăng theo ba cụm: I02–I05 nhẹ, I06–I09 vừa, I10–I12 đậm. Hero giữ
màu gần gốc với lớp đỏ nhẹ, để quy mô đọc rõ. Cắt cứng đúng đầu HB-A,
không transition, không glitch (INTRO chưa kể lỗi hay xâm nhập).

## 5. Copy khán giả

Copy C01–C09 giữ nguyên như v1 §7. Thêm thẻ mở và lời dẫn:

### S00 — thẻ series

```text
ADMONITION
```

### P00 — lời dẫn series, bản 3 ngắn (2026-12-02, **user duyệt**; thay bản 2)

User: bản 2 (67 s) dài, sợ người xem chán. Giữ đủ các ý (nghĩa tên, series là gì,
khuôn mẫu, lời hứa "nghĩa đen", tên tập), rút còn 108 từ, khoảng 35–40 s.
Bỏ: "old word, heavy one", "several authors on the SCP Wiki", "redesign the world",
"Today, we start at the beginning". Overlap: 0 cụm 5 từ chỉ có ở nguồn phụ.

**NARRATOR** (P00.1)

Admonition. It means a warning. The firm kind, given before a mistake, or after one.

> Dịch nghĩa: Admonition. Nó nghĩa là lời cảnh báo. Loại nghiêm khắc, nói trước một sai lầm, hoặc sau khi nó đã xảy ra.

**NARRATOR** (P00.2)

It's also the name of a series of SCP files. Its Foundation is the one we know: talented, confident, able to contain almost anything. But here, containing the impossible is no longer enough. It wants to decide what the impossible is allowed to do.

> Dịch nghĩa: Nó cũng là tên một series hồ sơ SCP. Tổ Chức trong đó là Tổ Chức ta vẫn biết: tài năng, tự tin, quản thúc được gần như mọi thứ. Nhưng ở đây, quản thúc điều bất khả thi không còn là đủ. Nó muốn quyết định điều bất khả thi được phép làm gì.

**NARRATOR** (P00.3)

Each file tells its own story, and each begins the same way. The Foundation meets a problem it cannot contain. And instead of stepping back, it builds something more powerful.

> Dịch nghĩa: Mỗi hồ sơ kể một câu chuyện riêng, và mỗi câu chuyện bắt đầu giống nhau. Tổ Chức gặp một vấn đề nó không thể quản thúc. Và thay vì lùi lại, nó xây một thứ mạnh hơn.

**NARRATOR** (P00.4)

Keep the name in mind. In this first story, it's meant literally.

> Dịch nghĩa: Hãy nhớ cái tên này. Trong câu chuyện đầu tiên, nó mang nghĩa đen.

**NARRATOR** (P00.5)

ADMONITION, Episode One. SCP-6820: Termination Attempt.

> Dịch nghĩa: ADMONITION, Tập Một. SCP-6820: Nỗ lực tiêu diệt.

### P00 — lời dẫn series, bản 2 (2026-12-02, chờ user duyệt)

User yêu cầu dài hơn: nói nghĩa của tên ADMONITION và series là gì. Viết mới
bằng tiếng Anh theo các move của kênh: **B2** (thuật ngữ → nghĩa thường) cho cái
tên; **B8** (khung series) theo SCP-6183 P0002–0003 (tuyển tập nhiều tác giả;
Tổ Chức tài năng, tự tin, quản thúc thứ không thể quản thúc; mạch chính và
phụ truyện) và SCP-6488 P0003–0004 (bi kịch lặp lại của kiêu ngạo; "hôm nay là
Lời Răn thứ…"); **B5** (hứa quay lại) ở câu "nghĩa đen", trả ở câu NOTICE đầu
P01 (tài liệu gửi đi *as a warning*). Không chép câu của kênh cũ, không dùng
cụm "đóng vai Chúa". Không nói trước kết cục của 6820, không hứa mọi tập cùng
kết cục. Không đọc lại nội dung NOTICE trước khi nó hiện (không "step on the tape").

Khoảng 206 từ, khoảng 1 phút 20 đến 1 phút 25 với narrator. Mỗi đoạn dưới là
một clip; khoảng ngắt giữa các đoạn 0,45–0,6 s đặt trên timeline.

**NARRATOR** (P00.1)

Admonition. It's an old word, and a heavy one. It means a warning. The firm kind: the kind you give someone who is about to make a mistake. Or the kind you give after they already have.

> Dịch nghĩa: Admonition. Một từ cũ, và nặng. Nó nghĩa là lời cảnh báo. Loại nghiêm khắc: loại bạn nói với ai đó sắp phạm sai lầm. Hoặc loại bạn nói khi họ đã phạm rồi.

**NARRATOR** (P00.2)

ADMONITION is also the name of a series of SCP files, written by several authors on the SCP Wiki. Its Foundation is the one we know. Talented. Confident. Very good at containing things that should not be containable.

> Dịch nghĩa: ADMONITION cũng là tên một series hồ sơ SCP, do nhiều tác giả cùng viết trên SCP Wiki. Tổ Chức trong series là Tổ Chức ta vẫn biết. Tài năng. Tự tin. Rất giỏi quản thúc những thứ lẽ ra không thể quản thúc.

**NARRATOR** (P00.3)

But in this series, containing the impossible stops being enough. The Foundation has the talent, the technology and the resources to go further. So it starts to decide what the impossible is allowed to do. And bit by bit, the people who protect the world begin to treat it as something they can redesign.

> Dịch nghĩa: Nhưng trong series này, quản thúc điều bất khả thi không còn là đủ. Tổ Chức có tài năng, công nghệ và nguồn lực để tiến xa hơn. Nên nó bắt đầu quyết định điều bất khả thi được phép làm gì. Và từng chút một, những người bảo vệ thế giới bắt đầu xem thế giới như một thứ họ có thể thiết kế lại.

**NARRATOR** (P00.4) — user 2026-12-02: bản đầu mơ hồ; **user chọn B**

*P00.4-A (không chọn)*

Each file in the series is its own story, and each one ends in its own way. What links them is a pattern. The Foundation faces something it cannot contain. So it builds something bigger to deal with it. A machine. A project. A new kind of weapon. And every time, it is a little more certain that it knows what it is doing.

> Dịch nghĩa: Mỗi hồ sơ trong series là một câu chuyện riêng, và mỗi câu chuyện kết thúc theo cách riêng. Thứ nối chúng lại là một khuôn mẫu. Tổ Chức đối mặt với một thứ nó không thể quản thúc. Thế là nó xây một thứ lớn hơn để xử lý. Một cỗ máy. Một dự án. Một loại vũ khí mới. Và mỗi lần như thế, nó lại chắc chắn hơn một chút rằng mình biết mình đang làm gì.

*P00.4-B (ngắn hơn) — CHỌN*

Each file in the series tells its own story. What they have in common is how they begin. The Foundation meets a problem it cannot contain. And instead of stepping back, it builds something more powerful to solve it.

> Dịch nghĩa: Mỗi hồ sơ trong series kể một câu chuyện riêng. Điểm chung của chúng là cách chúng bắt đầu. Tổ Chức gặp một vấn đề nó không thể quản thúc. Và thay vì lùi lại, nó xây một thứ mạnh hơn để giải quyết.

Bản đầu (bỏ): "Some of these files form the main line… gets a little quieter every time."
Overlap hai phương án: 0 cụm 5 từ chỉ có ở nguồn phụ.

**NARRATOR** (P00.5)

So keep the name in mind. In this first story, it's meant quite literally.

> Dịch nghĩa: Vậy hãy nhớ cái tên này. Trong câu chuyện đầu tiên, nó mang nghĩa đen.

**NARRATOR** (P00.6)

Today, we start at the beginning. ADMONITION, Episode One. SCP-6820: Termination Attempt.

> Dịch nghĩa: Hôm nay, chúng ta bắt đầu từ điểm khởi đầu. ADMONITION, Tập Một. SCP-6820: Nỗ lực tiêu diệt.

Ghi chú diễn: giọng gần gũi, như đang giải thích cho người đang nghe, không đọc
tuyên ngôn. Câu đầu "Admonition." nói chậm, ngắt rõ sau từ. "Talented. Confident."
là hai câu một từ, mỗi câu một nhịp. Câu cuối của P00.4 hạ giọng, không nhấn.
P00.5 nói nhỏ hơn một chút, như nhắc riêng. P00.6 rõ ràng, không nhấn
"Termination Attempt" như đã biết kết quả.

Bản cũ (v1 §2, 2 đoạn) giữ lại để so, không dùng nữa nếu user duyệt bản 2.

Kiểm overlap (2026-12-02): `check_overlap.py` với snapshot bài và
`inbox/01-reddit-18uc3h4.md`: 207 từ, **0 cụm 5 từ chỉ có ở nguồn phụ**. Đây
chỉ là kiểm từ ngữ; ý và cấu trúc lấy từ corpus của kênh như ghi ở trên.

Giọng: NARRATOR `orbit` như P01, khô, không hiệu ứng. Render qua voice-gateway
theo skill `scp-voice-producer` sau khi user duyệt câu chữ.

## 6. Âm thanh

Lựa chọn của user 2026-12-02: IDENT = Mixkit 488 *Cinematic transition swoosh
heartbeat trailer*; HB-A = Mixkit 2775 *Hitting metal armor*; HB-B đang thử
TiếngĐộng *Kim loại nặng va chạm kêu* và Mixkit 201 *Prison metal door close*;
WHOOSH = Mixkit 1492; title = riser Mixkit 790 + hit Mixkit 1306. File ở
`assets/sfx/found/SFX-INTRO-*.wav` (bản C02 của HB-B chỉ là file nghe thử ở
scratchpad, chưa tải chính thức). Bảng dưới là brief ban đầu.

| Cue | Vai trò | Cần nghe được gì | Độ dài | Nguồn |
|---|---|---|---|---|
| SFX-IDENT | Sting series | Tiếng dâng trầm (riser/whoosh) → cú nện nặng → đuôi rung kim loại hoặc reverb lớn. Kiểu logo hãng phim; không giọng, không giai điệu dài | 4–7 s | tìm (sound-finder) |
| SFX-HB-A | Va trầm của nhịp tim | Va công nghiệp trầm, có thân âm, không nổ | ≤ 0,6 s | tìm |
| SFX-HB-B | Đáp kim loại | Tiếng kim loại rỗng ngân, nghe được trên loa điện thoại | ≤ 0,6 s | tìm |
| SFX-WHOOSH | Hút vào title | Vút ngược (reverse whoosh), không chói | 0,6–1,0 s | tìm |
| SFX-TITLE-HIT | Đóng title SCP-6820 | Cú nện điện ảnh trầm + đuôi kim loại cùng chất với nhịp tim; mạnh hơn HB nhưng không phải tiếng nổ vũ khí | 2–4 s | tìm |
| MUS-INTRO | Nhạc INTRO | Xem brief dưới | ≥ 45 s | **user tự tìm** |

Có thể dùng chính SFX-TITLE-HIT cho cú nện của SFX-IDENT, nếu không tìm được
sting đủ tốt. Hai lần cùng một tiếng nện còn giúp nối thẻ series với title.

### Brief nhạc MUS-INTRO (manual, theo quy tắc dự án)

- **Chức năng:** nền cho hành trình qua các khu, dày dần, rồi đoạn lớn nhất
  mở cỗ máy và giữ title. Nhịp tim máy là nhịp chính, **nhạc không được có
  trống hoặc beat rõ** để khỏi đánh nhau với HB.
- **Chất liệu nên có:** pad/strings trầm, low brass, drone công nghiệp, có
  thể có tiếng kim loại kéo. Tối, nặng, quy mô lớn. Không choir, không giọng,
  không giai điệu piano dễ thương, không trailer "braaam" lặp liên tục.
- **Cấu trúc cần:** một đoạn **build thấp ít nhất 30 s**, và một đoạn
  **cao trào** (hợp âm lớn, sustained) dài ít nhất 9 s. Công cụ sẽ cắt hai
  đoạn này từ cùng file: build cho I0–29, cao trào từ I31. Ghi lại mốc giây
  bắt đầu cao trào khi bạn chọn bài.
- **Từ khóa tìm:** `dark cinematic build`, `industrial tension`,
  `epic dark ambient`, `sci-fi suspense no drums`, `cinematic drone rise`.
- **Nơi tìm:** YouTube Audio Library (lọc Cinematic, Dark), Pixabay Music,
  Mixkit Music. Lưu ảnh/trang license của bài; bài nào cần credit thì ghi lại.
- **Nơi đặt file:** `production/SCP-6820/assets/music/found/MUS-INTRO.<ext>`.
  Tôi sẽ đăng ký asset, đo mức và đặt volume.

### Mức âm (điểm bắt đầu, chỉnh bằng tai)

- Toàn phần mở hướng tới cùng mức với P01 (khoảng −14 LUFS khi nghe),
  peak ≤ −1,5 dBTP. P00 chuẩn hoá như narrator P01 (−14 LUFS).
- MUS: dưới NOTICE khoảng −26 LUFS, cuối build khoảng −20, cao trào khoảng −17.
- HB ở 0 dB: peak khoảng −8 đến −6 dBFS. TITLE-HIT và cú nện IDENT: peak
  khoảng −3 dBFS, cao hơn HB nhưng không gắt.
- 29–31 và khoảng 2 s trước INTRO: **câm thật**, không phải nhạc bị kéo nhỏ.

## 7. Hình (A-lite)

| Nguồn | Dùng cho slot | Trạng thái |
|---|---|---|
| W01 `research/SCP-6820/sources/scp-wiki/admo-6820-ballnew.jpg` (1920×1080) | I14 hero | **Dùng theo quyết định user 2026-12-02.** Credit syuzhet, CC BY-SA 3.0, ghi "cropped, colour-graded" |
| `IMG-M04-01-a01.jpg` (buồng ngầm, giữ ở P01) | I10 crop rìa | Có sẵn |
| Khu H: thang máy hoặc hành lang vào (anchor H6) | I02, I03, I12 | Cần làm |
| Khu G: kho dữ liệu, dãy rack | I04, I05 | Cần làm |
| Khu E: lò phản ứng đôi (anchor H4) | I06, I11 | Cần làm |
| Khu F: tháp hiệu chuẩn (anchor H4) | I07 | Cần làm |
| Khu B: dãy trạm PH-GOS (anchor H3) | I08, I09 | Cần làm |

Rủi ro quyền của W01: license box của bài ghi `admo-6820-ball.png` (syuzhet,
CC BY-SA 3.0), còn ảnh nhúng trong bài là `admo-6820-ballnew.jpg`, cùng thư
mục file của trang ADMONITION. Rất có thể đây là bản cập nhật của cùng ảnh,
nhưng tên chưa khớp, nên **chưa xác minh**. User đã chọn dùng. Trước khi
đăng, nên kiểm trang file của wiki hoặc hỏi tác giả; nếu có khiếu nại thì
thay bằng anchor H2-AI của Visual Bible.

Năm ảnh khu: theo Visual Bible, tìm hình có sẵn trước. Các khu này mang tên
và cấu tạo riêng của bài (PH-GOS, tháp hiệu chuẩn), stock khó khớp và khó
đồng chất với ảnh P01. Đề xuất **tạo bằng AI theo các anchor H3, H4, H6 và
style tail**, cùng phong cách với `IMG-M04-01`. Prompt sẽ được đưa user
duyệt thành một batch trước khi gọi gateway (skill `scp-image-prompter`).

## 8. Dựng tự động

Công cụ mới `tools/capcut/scp6820_intro.py`, dùng lại `capcut_draft.py` và
`cards.py` như P01:

- Đọc lịch §3–§4 thành dữ liệu; mốc INTRO tính theo `P` đo từ file P00.
- Thẻ ADMONITION, NOTICE, bảy nhãn khu và title vẽ thành PNG chính xác.
- Ảnh: crop theo slot, tông đỏ theo cụm, scale 100 → 106% ở hero.
- Âm: SFX-IDENT, 11 nhịp tim (HB-A + HB-B +0,20 s), HB12, whoosh, title hit,
  hai đoạn nhạc; các khoảng câm nằm đúng chỗ. Volume theo §6.
- Fade: thẻ ident, I12, title, theo §3–§4.
- Draft mới `SCP-6820-INTRO`. Về sau có thể gộp vào đầu P01 nếu user muốn.

Quy mô: 16 slot hình, 10 thẻ chữ (1 ident, 1 NOTICE, 7 nhãn, 1 title),
khoảng 28 clip âm, 2 đoạn nhạc, 1 keyframe scale.

## 9. Cần làm, theo thứ tự

1. User duyệt v2: thứ tự mở, lời P00, thẻ ADMONITION.
2. Âm thanh: đăng ký cue, tìm, user nghe và chọn. Tôi ghép thử một nhịp tim
   cho user nghe.
3. User tìm nhạc theo brief §6 và đặt file.
4. Hình: user duyệt batch prompt 5 ảnh khu, rồi tạo ảnh, user duyệt ảnh.
5. Render giọng P00 (orbit), user duyệt take.
6. Dựng `SCP-6820-INTRO`; user xem trong CapCut và góp ý.

## 10. QA

**Đã kiểm trên giấy:** tổng slot INTRO = 40,0 s; khoảng câm 2 s trước INTRO
và 2 s ở I29–31; copy không vượt giới hạn spoiler của v1 §1; thẻ ident chỉ
có tên series. Lời P00 giữ nguyên v1, chưa sửa câu chữ, nên kết quả overlap
của v1 §15 vẫn áp dụng.

**Chờ asset và âm:** mọi file SFX, nhạc, giọng P00, năm ảnh khu; mức âm thật;
nghe trên điện thoại.

**Chờ dựng:** cut đúng nhịp, mức câm thật, chữ đọc được ở cỡ điện thoại, bước
chuyển INTRO → P01.

## 11. Cập nhật khi gộp V01 (2026-12-02, user)

- INTRO + P01 dựng chung một draft `SCP-6820-V01` (`tools/capcut/scp6820_v01.py`). P01 bắt
  đầu ở 1:32,53. Phụ đề không dựng vào hình; xuất `subtitles/V01.en.srt` (205 câu).
- Title: `SCP-6820` 168 px, `TERMINATION ATTEMPT` 74 px; **bỏ dòng "ADMONITION — EPISODE I"**.
- Cú hit tắt title: đổi sang `SFX-INTRO-TITLE-HIT2` = Mixkit 498 *Deep heartbeat impact*
  (user: C08 không hợp khi đặt vào). Bản C08 đánh dấu rejected.
- Ảnh cỗ máy (INTRO 31 → 35 s): hiệu ứng CapCut **Red Alarm Flash** phủ cả hình (user chọn,
  mã 7705421235093540104, lấy từ TEST10).
- Đỏ là màu chủ đạo của series: tăng nhuộm đỏ của lớp màu INTRO (vùng tối 0,60/0,80/1,00 theo
  cụm, hero 0,45; phủ đỏ toàn ảnh ×0,6).
- Cú tắt title (2026-12-02, user): thay bằng **tiếng rống quái vật** làm easter egg cho người
  đã biết SCP (mục tiêu là 682). Ngoại lệ ghi trong EPISODE_BRIEF; chờ user chọn ID ở
  `roar-audition` (shortlist cue INTRO-TITLE-HIT).
