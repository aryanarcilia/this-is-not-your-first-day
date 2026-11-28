# SCP-6820 — lời giới thiệu ADMONITION và INTRO v1

Ngày: 2026-11-28, Asia/Ho_Chi_Minh. Trạng thái: **đề xuất để review**, chưa duyệt.
Đầu ra là thiết kế bằng văn bản; chưa tạo giọng, mix âm, project CapCut hay render.
Scouting đã xem một số khung thật và trang quyền, nhưng **bước 3b còn một phần**:
chưa có bộ stock/SFX hợp lệ, phù hợp và đầy đủ để dựng. Không gọi đây là gói media sẵn dùng.

## Trải nghiệm đề xuất — đọc trước các bảng

Video bắt đầu bằng đen. Chỉ có người dẫn, nói với người xem như đang đưa họ
vào một loạt hồ sơ mới, không diễn giọng trailer. Anh giới thiệu ADMONITION:
một Foundation đủ tài năng và công nghệ để bắt đầu nghĩ rằng chính thế giới
cũng có thể được thiết kế lại. Rồi định vị tập đầu tiên. Giọng dứt; **đen và
không còn bất cứ âm nào trong hai giây**.

Trong INTRO, một thẻ thông báo ngắn hiện trên đen. Từ sâu bên dưới, một cú
trầm tới, theo sau là tiếng kim loại đáp lại: không phải hai vụ va chạm ngẫu
nhiên, mà là một nhịp tim. Nhịp ấy đưa ta qua đường vào, kho dữ liệu, dãy máy,
nguồn điện, những kết cấu cao và buồng thiết bị. Mỗi nơi đều nhận đúng cùng
một nhịp. Cảm giác dần thay đổi: đây không còn là các phòng riêng biệt chứa
máy móc. Toàn bộ cơ sở dường như cùng thuộc về một cơ thể.

Đỏ ăn dần vào hình, nhưng không có đèn chớp báo quái vật, tiếng người hay
tiếng gầm. Nhịp tới gần nhau hơn. Ngay trước toàn cảnh lớn nhất, cả hình và
âm bị rút sạch. Hai giây trống. Rồi một nhịp nặng, chậm hơn, mở ra quy mô
cỗ máy. Nó không bắn, không xóa gì, không báo thành công. Chỉ hiện diện.
Tên SCP tới muộn. Đuôi âm biến mất trước khi người dẫn đọc thông báo mở
thân bài bằng giọng phẳng, lạnh.

Tất cả hành trình và nhịp tim là **ILLUSTRATIVE STAGING / DRAMATIZATION**:
ẩn dụ dựng, không phải một log kích hoạt hay khẳng định canon rằng máy có tim sinh học.

## 0. Phạm vi đọc thực tế và thẩm quyền

### 0.1 Thứ tự đã thực hiện

1. Đọc `production/EDITORIAL_CONTRACT.md`, rồi skill project
   `.agents/skills/scp-teaser-director/SKILL.md` và đủ bảy reference:
   `intro-dna`, `intro-reference-library`, `capcut-recipes`, `director-playbook`,
   `shotlist-template`, `research-workflow`, `rights-gates`.
2. Đi theo `knowledge/README.md` → `knowledge/STYLE_SYNTHESIS.md` →
   `knowledge/CORPUS_REGISTER.md`; đọc `knowledge/NARRATOR_MOVES_EN.md`,
   dossier `knowledge/episodes/ADMONITION.md` và trực tiếp kiểm các đoạn corpus bên dưới.
3. Đọc nội dung truyện trong TXT sơ cấp, cả hai File, Addenda I–VI, bảng
   Inside, độc thoại kết quả, tài liệu mở thêm, log cuối và license box.
   Phạm vi dùng làm chứng cứ: TXT L530–1858. HTML kiểm có mục tiêu:
   CSS/ghi đè, thẻ ảnh/NOTICE/nhãn mở và license box; **không đọc trọn 6.653 dòng
   HTML như một bản truyện thứ hai**, không đo computed style trong trình duyệt.
4. Đọc `research/SCP-6820/notes.md`, `production/SCP-6820/EPISODE_BRIEF.md`,
   `scripts-en/SCP-6820/outline.md`, `analysis/INTRO_REFERENCE_REVIEW.md`;
   đọc workflow, visual/sound preparation, CapCut guide và phần trạng thái/
   danh mục hiệu ứng cần dùng. Những ghi chú nghiên cứu cũ có bàn về R1 là
   **lớp dẫn xuất**, không phải lần đọc R1 mới và không làm nguồn viết lời.
5. Kiểm ảnh khối cầu local trực tiếp; kiểm CSS và tên file với license box.
   Scout stock từ trang kho, trang từng clip, khung preview thật; bảng ở §8
   ghi chính xác cái gì đã thấy, bị loại và còn thiếu. Sau đó mới chốt hai treatment.
6. Soạn lời theo B8 sau khi đọc lại đoạn kênh cũ; lập hai phương án và handoff;
   kiểm giấy rồi chạy công cụ overlap ở cuối tài liệu.

Không mở `research/SCP-6820/inbox/` hoặc bất kỳ file nào trong
`research/SCP-6820/sources/reddit/`. Chỉ lệnh kiểm overlap cuối cùng được phép đọc file
inbox mà user chỉ định; không trích hay mở nội dung file đó để viết lại.
Không chạy quy trình truy xuất Reddit của skill vì bounded-source exception.
Không truy hồi những bản SCP-6820 đã xóa hoặc backup ngoài project.

### 0.2 Corpus thực sự tham khảo cho lời dẫn

| Đoạn trực tiếp kiểm | Điều lấy về craft | Điều không lấy |
|---|---|---|
| `knowledge/units/SRC-31111bf19e9f.md`, SCP-6488 P0002–0004 | Từ khả năng công nghệ tới khung series, rồi nói rõ hôm nay là tập nào; B8 ở P0003–0004 | Không lấy hook AI/singularity, câu chữ “đóng vai Chúa”, lời kết án diệt vong của tập cũ |
| `knowledge/units/SRC-b3dc3e058470.md`, SCP-6183 P0002–0005 | Giới thiệu một Foundation tài năng/tự tin; định vị người xem trước truyện; B8 + B7 | Không lấy yêu cầu xem Deletion trước, không gán 6820 là phụ truyện hoặc tiền truyện |
| `knowledge/units/SRC-167418878378.md`, SCP-6747 P0003–0005 | Ý khó được chia câu và diễn bằng nghĩa thường trước khi vào hồ sơ; B1/B2 | Không mượn ví dụ thời tiết, không thêm bài giảng hỗn mang vào 6820 |

Có xem thêm phần lân cận ở những trích xuất trên; **không tuyên bố đọc lại
trọn các script**. Phân tích bốn INTRO là đọc báo cáo đo đã có, không phải
lượt phát/nghe AV mới. Không tái sử dụng nhạc, footage, bản giọng hay branding
của kênh cũ. Tên kênh mới không được làm thành logo sting chen vào INTRO.

### 0.3 Phân loại tập, nguồn khóa, phạm vi công việc

- Hình thức: kể lại hồ sơ hai phiên bản, họp diễn vai, thử nghiệm, tiếng nói
  xâm nhập và tệp cuối; không video essay.
- Continuity: ADMONITION, **Episode I**, theo nhãn chính bài.
- Phiên bản: snapshot 2026-11-28, revision 148; timestamp sửa trang ghi
  26/11/2026 16:01, chưa gán múi giờ wiki. Không thay snapshot bằng live article.
- Nhiệm vụ này chỉ viết phần trước thân bài và câu bàn giao vào thân bài.
  Các cảnh M02–M45 vẫn theo outline; không bị rút gọn do INTRO có thời lượng riêng.
- Thứ tự hồ sơ và niên đại hư cấu không bị đảo bởi montage. Không biến
  H → G → D → E → F → B → A thành thứ tự đọc Addendum II hoặc bản đồ tầng canon.

## 1. Brief và ranh giới tiết lộ

Tên làm việc nội bộ: **Một trái tim dưới Site-01**. Không đưa tên Việt này lên video.
Tiền đề cảm giác: đi qua nhiều hệ thống mà chỉ nghe một cơ thể.
Định dạng dự kiến: 16:9, 1920×1080; dùng FPS thật của project chính.
Bảng kỹ thuật tạm tính **30 fps**, INTRO A = **40,0 s / 1.200 frame**.
Đây không phải giới hạn thời lượng tập hoặc FPS đã xác nhận của project.

Lời dẫn series đứng trước INTRO; thời lượng tính sau dry voice. Dự trù
khoảng 30–36 s, sau đó đúng 2 s đen/im. Không kéo giọng nhanh để khớp con số.
Nếu dry voice dài `P` giây, INTRO bắt đầu ở `P + 2`, thân bài ở `P + 42`.
Mọi mốc I bên dưới là local INTRO, không phải mốc toàn video.

| Vùng | Được đưa ra | Giữ lại |
|---|---|---|
| Series preamble | ADMONITION, Foundation tự tin vào khả năng tái thiết kế, Episode I, tên tập | Kết quả riêng của 6820; không hứa mọi tập có cùng kết cấu/kết cục |
| INTRO | Tài liệu từ một dòng thời gian khác để cảnh báo; cơ sở ngầm, nhãn khu, quy mô, sắc đỏ, nhịp máy sống như ẩn dụ | Điều khoản XK; mã AU; kích hoạt/CK; xoá mục tiêu; máy tiếp tục chạy sau xoá; danh tính -A; acid/bò sát/nhện; chú thích đỏ; RAGE-STATE; O5-8 bị đổi vai; 055; Perfect |
| Câu đầu thân bài | Điều khoản NOTICE có “irreparable XK-Class Event”; lời chuyển thể, không quote nguyên văn | Không dựng cảnh tận thế hay tự nhận đã chứng kiến XK |

**Phân biệt quan trọng**: đỏ INTRO lấy từ CSS, không phải minh họa sớm màu
HATEFUL của IV. Tiếng kim loại INTRO không có nhịp bánh răng/đồng hồ nhận
diện được của phép thử 217. “Sống” là cảm nhận, chưa phải lời giải về -A.
Không dùng typography `<tt>` hay những từ chú thích đỏ để lách ceiling.

## 2. Lời giới thiệu series trên nền đen — bản review

Lời mới bằng tiếng Anh, chuyển thể giọng dẫn B8, **không phải quote SCP hoặc
bản dịch kịch bản cũ**. Vai duy nhất: `NARRATOR`; chưa chọn voice ID.
Mỗi đoạn tiếng Việt ngay dưới là bản nghĩa để review, không đọc lên video.

### P00.1 — mở series

**NARRATOR**

Most of the time, the Foundation's job is to keep the impossible under control. ADMONITION follows a Foundation with the talent and technology to attempt something more: to decide what the impossible is allowed to do. Again and again, the people protecting the world begin to treat it as something they can redesign.

> Dịch nghĩa: Thông thường, công việc của Foundation là giữ những điều bất khả thi trong tầm kiểm soát. ADMONITION theo chân một Foundation có đủ tài năng và công nghệ để thử tiến xa hơn: quyết định những điều bất khả thi được phép làm gì. Hết lần này đến lần khác, những người bảo vệ thế giới bắt đầu xem thế giới như một thứ họ có thể thiết kế lại.

**Ghi chú diễn**: B8 theo 6183 P0002 và 6488 P0003. Người dẫn giải thích với
một người đang nghe, không đọc tuyên ngôn; “something more” chuyển nhẹ,
“redesign” hạ câu, không gằn giọng. Không thêm ví dụ sự kiện 6820.
Khung kiêu ngạo/bi kịch là framing series của người dẫn, không một kết luận
thực nghiệm từ hồ sơ. Không kể trước họ thất bại như thế nào.

### P00.2 — định vị tập

**NARRATOR**

Today, we're starting with the first of those stories. SCP-6820: Termination Attempt.

> Dịch nghĩa: Hôm nay, chúng ta bắt đầu với câu chuyện đầu tiên trong số đó. SCP-6820: Nỗ lực tiêu diệt.

**Ghi chú diễn**: B8 theo 6488 P0004, nhịp định hướng theo 6183 P0003–0005.
Nói gần gũi hơn câu đầu của thân bài. Không nhấn “Termination Attempt” như
đã biết kết quả. Dry take sạch, không reverb/double/giọng thực thể.
Số SCP và tên series phải kiểm phát âm trong Aryice; không khóa provider.

### P00.3 — ngắt trên timeline, không phải text TTS

Nền đen `#000000` từ đầu đến hết P00; không stock, không chữ bắt buộc,
không nhạc/drone. Ngắt giữa hai đoạn khoảng 0,35–0,50 s bằng timeline sau
khi kiểm dry take. Sau **âm tiết cuối và đuôi file đã được cắt sạch**:
thêm **2,00 s = 60 frame ở 30 fps**, mute mọi track. Không phải đặt gain 0 dB.
Không nhét `[pause]`, ID vai hoặc chỉ đạo diễn vào input Aryice.
Chỉ hai đoạn EN ở P00.1/P00.2 là lời ghi âm của preamble.

## 3. Kiểm kê nguồn trước khi chọn look — bước 2

Ký hiệu `T` = TXT snapshot; `H` = HTML snapshot trong thư mục nguồn đã cho.

| Trường | Chất liệu kiểm từ nguồn | Quyết định dùng/không dùng |
|---|---|---|
| Cơ chế | F1D T708–716: eigenweapon cho mục tiêu vô hiệu hóa; II T832–915: tính toán A, giao diện B, nguồn E | INTRO chỉ cho cảm giác một hệ thống phụ thuộc nhau; cơ chế xóa/chỗ sai để thân bài |
| Quy mô | II: đào hơn 50 triệu m³ dưới Site-01; ảnh caption late-stage construction | Không ghi kích thước tự bịa; dùng toàn cảnh và kết cấu nhỏ quanh máy để cảm quy mô |
| Cảm xúc lõi | Quy mô dự án/khả năng công nghệ trước kích hoạt | Choáng ngợp, nặng, có nhịp sống; không biến thành câu hỏi “tại sao nó vẫn chạy?” |
| Vật/nơi cụ thể | H elevator; G database; D secondary computing; E reactor; F calibration towers; B PH-GOS; A node | Chọn lộ trình minh họa bảy nhãn; không dựng C bị xóa hoặc đi qua acid |
| Quy ước chữ | Nhãn SECTION A–H trong II; EPISODE I / TERMINATION ATTEMPT ở đầu bài | Nhãn ngắn, title muộn; không bịa status “armed/online/target acquired” |
| Màu/font trang | H326–329 khai báo đỏ theme chung; H680–699 ghi đè cuối; `<tt>` ở lớp tài liệu biến đổi | Dùng màu cuối; không mang kiểu chữ xâm nhập vào INTRO |
| Thẻ mở | NOTICE T530 / H5662–5664 | Cắt thành thông báo chức năng tối thiểu; không điều khoản XK, không mã dòng thời gian |
| Corpus cùng chức năng | 6488 P0002–0004, 6183 P0002–0005 | B8 để giới thiệu series trước INTRO, không mượn nhạc/hình/câu |
| Ghi chú hình đã có | Brief ưu tiên đi sâu, nhịp tim; outline P00/I00 | Là kế hoạch, không bằng chứng AV đã dựng hoặc chuẩn địa lý |
| Câu mở thân bài | Quyết định user: NOTICE có XK, đọc phẳng | Viết riêng §7.4, chỉ bắt đầu sau I = 40,0 |
| Series/vị trí | Đầu bài ghi ADMONITION: Episode I | Preamble nói tập đầu; title có thể ghi Episode I |
| Payoff không tiêu | F1D kết quả kích hoạt; III điều tra; File 2/IV–VI và tệp cuối | Đã đọc để canh spoiler nhưng không dùng như montage mở |
| Ý đồ user | Máy khổng lồ, đỏ, máy sống; không giọng trong INTRO; dựng một mình | Nhịp âm + cut, không sinh vật hóa bằng mắt/da/gầm hoặc compositing |

Phạm vi chọn lọc này là **chọn chất liệu INTRO**, không một quyết định bỏ
sự kiện thân bài. Bao phủ toàn truyện vẫn ở outline/research map.

## 4. Hai phương án INTRO — bước 4–6

### A — Đi sâu: mỗi khu là một phần của cùng cơ thể

**Xem sẽ như thế nào.** Sau thẻ NOTICE, màn đen nhận một cú trầm kép rồi
cắt vào đường vào công nghiệp. Không cần quay cảnh thang máy thật đang
đi xuống: hành lang tối và nhãn H đủ đặt hướng. Góc thứ hai vẫn cùng đường
vào, nhưng gần hơn. Qua G rồi D, các hàng thiết bị chiếm hết hai bên khung;
nhịp trước đó nay vang gần hơn. Sang E, F và B, vật liệu chuyển từ hộp máy
nhỏ sang ống, kết cấu và khối thiết bị lớn. Không hiện mặt người.

Các shot đầu đủ dài để mắt ở trong không gian, không phải catalogue mã SCP.
Cùng cue “thùm—cạch” quay lại; khoảng giữa nhịp ngắn dần. Đỏ chỉ nằm trong
chi tiết ở đầu, rồi chiếm các mặt kim loại ở cuối. Hai góc rộng/hẹp đổi
đúng cú đầu/cú đáp của một nhịp, như áp lực đi qua thành cơ sở. Không cần
đèn trong footage bật đúng lúc, không giả có năng lực điều khiển stock.

Khi đường đi tưởng sắp chạm lõi, hình vào đen. Tim và nền bị rút hết trong
hai giây. Cú sau khoảng trống mở toàn cảnh A — lý tưởng là hình cỗ máy của
bài **nếu qua quyền**, hoặc toàn cảnh công nghiệp hợp lệ có một khối máy
lớn chiếm ưu thế. Lúc này nhịp chậm lại, không phải tim ngừng rồi sống lại:
ta đổi tỷ lệ cảm nhận từ các bộ phận sang vật thể khổng lồ. Tiêu đề tới
trên nền đỏ gần đen, không thêm cú nổ phóng vũ khí. Rồi nền đen sạch cho NOTICE.

**Giới thiệu**: cơ sở ngầm nhiều thành phần, quy mô, trật tự kỹ thuật,
cùng một nhịp xuyên hệ thống. **Gieo**: A/B/E sẽ có nghĩa khi II giải thích
tính toán–giao diện–nguồn phụ thuộc; thẻ cảnh báo được hiểu đầy đủ ở đầu và
cuối tập. **Giữ**: mục tiêu thật, việc xóa, kết quả, nguyên nhân máy “sống”.

**Kit A**: đen → đỏ trầm → đỏ chiếm vật liệu → đen; nhãn mono kỹ thuật,
title condensed; hard cut theo tim, không glitch; không voice. Dạng D biến
thành hành trình, thay vì sơ đồ nhấp nháy của 6488. 40 s; 6–7 nguồn hình
tái crop thành 12 shot footage/ảnh + 2 thẻ + 2 đoạn đen. 2–3 nguồn âm, không nhạc
giai điệu bắt buộc. Tier 1 là chính; một zoom hai điểm tùy chọn.

**Đánh đổi**: stock phải đồng chất; không thể lấy một tòa nhà ngoài trời
thay buồng ngầm rồi gọi đó là cùng cơ sở. Chưa có đủ file phù hợp/qua quyền.

### B — Khám máy: nghe nhịp trước, hiểu cơ thể sau

**Xem sẽ như thế nào.** Thẻ NOTICE vẫn ngắn và khô. Nhưng sau nó không có
lối vào và không có nhãn dẫn đường. Khung chỉ chứa kim loại: một mặt tủ,
một bó cáp, chân đỡ, đường ống. Ta không biết chúng lớn hay nhỏ. Cú trầm
đầu ở một góc, tiếng đáp ở một góc khác. Lần sau lặp đúng hai góc ấy;
thêm một kết cấu thứ ba, rồi một shot rộng hơn. Người xem bắt đầu nghe
chúng như cùng một nhịp thay vì các thiết bị chạy riêng.

Khác A, căng thẳng không đến từ cảm giác xuống sâu hoặc tăng nhịp tim.
**Chu kỳ giữ 2,4 s**, nhưng mỗi vòng mở thêm một phần hình và làm rõ hơn
đuôi rung kim loại: chi tiết → nhóm chi tiết → một phần gian máy. Các
shot vẫn là footage có sẵn, không vẽ xung sáng chạy dọc dây cáp, không
làm split-screen phải canh nhiều lớp. Sự đồng bộ do cut âm/hình tạo ra.
Đỏ ban đầu chỉ một cạnh sáng; cuối cùng các bộ phận có cùng tông đỏ trầm.

Một khoảng đen/im 2 s ngắt sự quan sát. Toàn cảnh lớn đầu tiên xuất hiện:
những phần đã nhìn hóa ra thuộc một hệ thống khổng lồ. Nếu dùng stock
không cùng vật thể, phải dùng cùng một clip gian máy cho các crop trước
và toàn cảnh này; không giả chúng là bằng chứng một cấu tạo canon. Title
nằm trên toàn cảnh đang giữ, rồi tách về đen để vào thân bài. Không kích hoạt.

**Giới thiệu**: trí tuệ/cấu trúc kỹ thuật được cảm như một chỉnh thể;
**gieo**: tính phụ thuộc A/B/E nhưng không gắn tên; **giữ**: như A, thêm
việc không cần hé sơ đồ khu. **Kit B**: cùng palette nguồn, chữ ít hơn,
không nhãn khu; cắt phản hồi giữa vật liệu, nhịp cố định 2,4 s, số lớp
rung tăng 1 → 2 → 3 thay vì tăng tốc. Không voice/gầm/hơi thở người.
Đây là dạng mới “chi tiết → toàn thể”, không lộ trình D đổi palette.

**Dự kiến 38 s**: thẻ 0–5; chi tiết đơn 5–14; nối các phần 14–24;
đen/mute 24–26; toàn thể 26–32; title/đuôi/đen 32–38. Cần một clip/ảnh
hero độ phân giải đủ cao để làm 3 crop cùng vật thể, cộng 2–3 chi tiết
phù hợp; 2–3 file âm. Không bắt buộc custom animation. Đánh đổi: tìm đúng
hero khó hơn; nếu chỉ có cận máy stock rời rạc, phương án này dễ thành
montage nhà máy chung chung. Những thông số này là sketch B, không handoff A.

### Khuyến nghị: A

A giữ sở thích đi qua các khu, nhiều điểm nhìn và quy mô tăng dần, trong
khi âm thanh là một chủ thể duy nhất. Nó không buộc stock phải chứa một
camera move đi xuống liên tục; các nhãn là mốc nhận biết, không mô hình 3D.
Quan trọng nhất, cú lộ lớn nhất là **sự hiện diện**, không kết quả thí nghiệm.
Phát triển kỹ thuật A không có nghĩa user đã duyệt A.

## 5. Bộ nhận diện A và động cơ căng thẳng — bước 3, 5

| Thành phần | Giá trị/ý nghĩa riêng cho 6820 |
|---|---|
| Palette | CSS cuối trong snapshot: bright RGB 199,46,51 = `#C72E33`; alt 148,22,24 = `#941618`; dim 24,2,4 = `#180204`; dark 6,0,1 = `#060001`. Không dùng theme chung RGB 231,29,29 |
| Cung màu | 0–5 gần đen; 5–11,4 đỏ chỉ 10–20% cảm nhận khung; 11,4–21 đỏ hiện ở vật liệu; 21–29 đỏ sâu chiếm ưu thế nhưng còn cấu trúc; 29–31 đen tuyệt đối; 31–35 rộng và rõ nhất; title về `#060001`. Tỷ lệ là hướng art, chưa đo pixel |
| Motif hình | H → G → D → E → F → B → A: những phần thật trong II, lộ trình là sáng tác. Máy sống được gieo bằng quan hệ hình–âm, không bộ phận sinh học |
| Manh mối → trả | Một nhịp cho nhiều bộ phận → II giải A/B/E và phụ thuộc hệ; quy mô → II đào cơ sở; thẻ nhận hồ sơ → M01 rồi M45. Không gieo bản sao ký ức hay danh tính |
| Motif âm/chất liệu | Một cặp low impact + metal body resonance, cùng “vật liệu” với máy/khung thép; không heartbeat người có sẵn. Đuôi air/ventilation không dùng sample thở |
| Nhạc | Một drone công nghiệp không lời, không trống/trailer rise riêng; nếu tiếng nền đủ giàu, bỏ nhạc. Không choir, không layer giọng 6659 |
| Chữ | Nhãn monospace uppercase, candidate `Menlo`; title candidate `DIN Condensed`. Chỉ là font cần đối chiếu trong app, không xác nhận đã cài/quyền nhúng. Fallback font mono/condensed sẵn có và được phép dùng trong CapCut |
| Kích thước | 1080p: NOTICE heading 56 px, nội dung 44–48 px; nhãn khu 64 px; title SCP 116 px, subtitle 54–60 px. Safe X 10%, Y 10%; title/copy trong 80% khung giữa |
| Chuyển động | Crop tĩnh xen clip chậm nếu file gốc phù hợp; chỉ hero tùy chọn scale 100 → 106% trong 4 s. Không zoom mọi shot |
| Chuyển cảnh | Hard cut = cùng xung tới nơi khác; fade ra đen = bỏ vị trí quan sát, không hệ thống chết; không glitch vì chưa kể lỗi/xâm nhập |
| Voice | Preamble dry narrator; INTRO tuyệt đối không lời/tiếng người/gầm; M01 trở lại chính narrator nhưng lạnh hơn |

**Tham số leo thang chính**: khoảng cách đầu nhịp 3,2 → 2,4 → 1,6 s.
Theo đó ta nghe các phần của cơ sở ngày càng như cùng chịu một sức ép.
Thang gain phụ 0,50 → 0,63 → 0,79 → 1,00 chỉ giúp tiến gần, không thay
cho nhịp và không phải tăng loudness vô hạn.

**Bản lề**: I29–31, đen `#000000`, voice/music/ambience/SFX đều mute, 60 frame.
Không reverb tail, không “im” ở 0 dB. Riêng P00 → INTRO có khoảng im 2 s khác.

**Payoff**: I31, toàn cảnh A cùng nhịp dày nhất nhưng không peak sốc;
I35 title. Khoảng nhịp I31 → I35 là 4 s, đổi từ nhịp chi tiết sang quy mô.
Không có status kích hoạt, beam, biến mất, đèn tắt rồi tự bật.

**Bridge**: I39–40 đen; hết đuôi âm trước I39,8; tại I40,0 bắt đầu M01.
Không đọc title thành tiếng, không phát preamble lần hai.

## 6. Lịch âm thanh trước — sound-first beat map A

### 6.1 Tạo đúng một nhịp tim của máy

Thiết kế dự kiến `HB-MACHINE-01`, **chưa có file mix**:

- A: low industrial impact dài khoảng 0,45–0,60 s, thân âm 60–120 Hz làm
  cảm giác trọng lượng; không cần sub quá sâu, không hướng tới SPL ngoài đời.
- B: tiếng kim loại rỗng đáp ở **+0,20 s / +6 frame**, dài 0,35–0,55 s,
  có phần nghe được khoảng 250–1.200 Hz để loa điện thoại còn nhận được.
- A+B = **một nhịp**, không đếm tiếng đáp thành nhịp tiếp theo. Đuôi tổng
  tối đa 1,0 s ở cụm nhanh; không kéo đuôi qua bản lề.
- Ghép từ sample có quyền. Mức B bắt đầu thấp hơn A khoảng 6 dB sau khi
  cân file; chỉnh bằng tai/meter. Không dùng sample tim người, miệng, thở,
  gầm, rên, hay ticking bánh răng để “làm sống”.
- Làm một compound lặp hoặc đặt cặp clip vào nhóm rồi duplicate. Không tự
  thu; không cần EQ/pitch/Reverb plug-in để phương án hoạt động. Các dải
  tần trên là tiêu chí chọn/nghe sample, không một menu CapCut đã xác minh.
- Tại I31, dùng cùng primitive nhưng để đuôi tới 1,4 s và thêm room resonance
  nếu đã có file hợp lệ; **không thêm cú explosion/weapon discharge**.

### 6.2 Beat map — mốc giây / frame tuyệt đối trong INTRO

`g` là hệ số clip **sau khi** đã cân nguồn cue, không giá trị áp thẳng lên
file tùy ý. Frame là boundary 0-based, khoảng `[in,out)`. Tiếng đáp mỗi HB ở +6f.

| I giây / frame | Sự kiện âm đặt trước | Hình khóa theo âm | Leo thang |
|---|---|---|---|
| 0–5 / 0–150 | Drone vào 0,8 s, thấp; không heartbeat trước I5 | NOTICE giữ tĩnh, không typing beep | Nền g 0,10 |
| 5,0 / 150 | HB01, đáp 5,2 / 156 | H đường vào | HB g 0,50 |
| 8,2 / 246 | HB02, đáp 8,4 / 252 | H góc gần hơn | Δ 3,2 s; g 0,50 |
| 11,4 / 342 | HB03, đáp 11,6 / 348 | G kho dữ liệu | Δ 3,2; g 0,63 |
| 13,8 / 414 | HB04, đáp 14,0 / 420 | D tính toán phụ | Δ 2,4; g 0,63 |
| 16,2 / 486 | HB05, đáp 16,4 / 492 | E nguồn/cơ cấu lớn | Δ 2,4; g 0,63 |
| 18,6 / 558 | HB06, đáp 18,8 / 564 | F kết cấu cao quan sát | Δ 2,4; g 0,79 |
| 21,0 / 630 | HB07, đáp 21,2 / 636 | B khối thiết bị | Δ 2,4; g 0,79 |
| 22,6 / 678 | HB08, đáp 22,8 / 684 | B crop chi tiết | Δ 1,6; g 0,79 |
| 24,2 / 726 | HB09, đáp 24,4 / 732 | Kết cấu quanh buồng lõi; không thấy toàn máy | Δ 1,6; g 1,00 |
| 25,8 / 774 | HB10, đáp 26,0 / 780 | Một góc thành/ống khác | Δ 1,6; g 1,00 |
| 27,4 / 822 | HB11, đáp 27,6 / 828; đuôi xong trước 28,8 | Cửa/đường tiếp cận tối, chưa toàn cảnh | Δ 1,6; g 1,00 |
| 28,8–29 / 864–870 | Fade mọi lớp còn lại về mute trong 0,2 s | Hình cuối ra đen; hết hình đúng 29 | Không crescendo giả kích hoạt |
| 29–31 / 870–930 | **Tất cả track mute** | Đen tuyệt đối | Bản lề 2,0 s |
| 31,0 / 930 | HB12; đáp 31,2 / 936, đuôi tối đa 1,4 s | Toàn cảnh hero A | g 1,00; dày hơn, không tự tăng peak |
| 35,0 / 1050 | HB13; đáp 35,2 / 1056, nền không rise | Title trên nền gần đen | Δ 4,0; g 0,79 |
| 38,5–39,8 / 1155–1194 | Fade đuôi/nền sạch; không HB14 | Title rút; I39 trở đi đen | Mute hoàn toàn từ 39,8 |
| 40,0 / 1200 | M01 bắt đầu, không SFX chồng phụ âm đầu | Thân bài, không còn INTRO | Giọng đọc phẳng |

Có **13 chu kỳ tim / 26 thành phần A+B**; drone không chạy xuyên I29–31.
Không gọi 26 hit là 26 nhịp. Có thể nhấn một cắt phụ ở tiếng đáp +6f, nhưng
bản chuẩn hiện không thêm cut đó: giữ người dựng ít công và tránh chớp nhanh.

## 7. Copy khán giả — tách khỏi shotlist và chỉ đạo

Các khối sau là chữ tiếng Anh trên màn hình, trừ M01 là lời đọc.
Dịch ngay dưới từng khối để review. Chỉ dùng nội dung ở đây; không tự thêm
readout “ready”, “activation”, mã timeline hoặc lời của -A vào footage.

### 7.1 C01 — thẻ mở, rút gọn NOTICE, I0–5

```text
NOTICE
Documents received from another timeline.
Distributed as a warning.
```

> Dịch nghĩa: THÔNG BÁO. Tài liệu nhận từ một dòng thời gian khác. Được phân phát để cảnh báo.

**Ghi chú**: biên tập rút nghĩa từ NOTICE, không nhãn quote nguyên văn.
Giữ đủ 5 s; không ép cả nguyên văn thỏa thuận vào INTRO. Nội dung off-white
`#E8DCDD`, heading đỏ `#C72E33`. Không đọc thẻ bằng giọng.

### 7.2 C02–C08 — nhãn trên hình

```text
SECTION H
SECTION G
SECTION D
SECTION E
SECTION F
SECTION B
SECTION A
```

> Dịch nghĩa, theo từng dòng: KHU H; KHU G; KHU D; KHU E; KHU F; KHU B; KHU A.

**Ghi chú**: đây là **bảy nhãn dùng từng cái**, không cùng hiện thành danh
sách. Không thêm chữ FLOOR, số độ sâu hay mũi tên xác nhận địa lý. C chỉ
không được chọn trong montage, **không có cảnh xóa C** và không ngụ ý C đã mất.
Nhãn A chỉ hiện lúc toàn cảnh I31; không cho tên thực thể vào màn hình máy.

### 7.3 C09 — title, I35–39

```text
SCP-6820
TERMINATION ATTEMPT
ADMONITION — EPISODE I
```

> Dịch nghĩa: SCP-6820. Nỗ lực tiêu diệt. ADMONITION — Tập I.

**Ghi chú**: SCP + subtitle giữ tĩnh; dòng series nhỏ hơn nhưng không quá
bé. Không thêm logo sting, không nháy title, không “6820-A”.

### 7.4 M01 — câu đầu thân bài, ngoài 40 s INTRO

**NARRATOR**

These documents reached us from another timeline under a provision of the 1981 Multi-Foundation Coalition Agreement: if an irreparable XK-Class Event, or a comparable event, occurs, the relevant records are to be sent automatically to every other signatory as a warning.

> Dịch nghĩa: Những tài liệu này đến với chúng ta từ một dòng thời gian khác theo một điều khoản của Thỏa thuận Liên minh Đa Foundation năm 1981: nếu xảy ra một Sự kiện Cấp XK không thể khắc phục, hoặc sự kiện tương đương, các hồ sơ liên quan phải tự động được gửi tới mọi bên ký kết khác để cảnh báo.

**Ghi chú**: chuyển thể NOTICE, không quote nguyên văn; giữ điều kiện và
cơ chế, không nói thêm rằng đã thấy nhân loại chết. Đây phải là **âm lời
đầu tiên sau INTRO**; không “Welcome back”, không giải XK trước câu này.
Đọc phẳng/lạnh, chậm vừa, không thì thầm ma quái. Tạm chừa khoảng 18–22 s
cho câu khi lập lịch, nhưng khóa bằng dry take, không kéo giọng khớp intro.
Phần thân bài sau đó giải XK là kịch bản tận thế; CK là tái cấu trúc thực tại
tại kích hoạt, không hai tên cho cùng một mốc. Khoản cụ thể 3.1 có thể được
nói ở đoạn giải thích tiếp trong full script; không bỏ khỏi coverage.
M45 phải gọi lại điều khoản cảnh báo này bằng lời mới sau log cuối; **chưa
viết lời kết ở nhiệm vụ INTRO**, không gọi câu bàn giao này là full body.

## 8. Scouting và sổ tài sản — bước 3b, 7

### 8.1 Kết quả xem file/khung và kiểm trang, ngày 2026-11-28

Trạng thái **inspection** và trạng thái **quyền** là hai cột độc lập:
`inspected-file` không tự thành `cleared`. Trong lượt này, “khung đã xem”
ở stock là ảnh thumbnail thật từ URL `og:image` của đúng trang clip,
**không phải đã phát full MP4 hoặc đã nghe audio**. HTML/preview nghiên cứu
tạm ở `/tmp/scp6820-intro-scout-20261128/`, không phải thư viện media sản xuất.
Nếu thư mục tạm mất, mở lại trang/file trước acquisition; chưa có bằng chứng
license bền vững trong `assets/license-evidence/`.

| ID | Nguồn cụ thể / tác giả | Nội dung thực sự đã thấy | License/proof và quyết định | Inspection / quyền |
|---|---|---|---|---|
| W01 | Local `research/SCP-6820/sources/scp-wiki/admo-6820-ballnew.jpg`; embedded từ trang ADMONITION; box ghi syuzhet | Xem trực tiếp 1920×1080: khối node nhiều mặt, treo trong buồng lớn, cột/ống/cần trục; màu gốc xanh xám | HTML H5776 dùng `ballnew.jpg`, H6441–6449 ghi `admo-6820-ball.png`, CC BY-SA 3.0. **Chưa xác minh** hai tên là cùng tác phẩm; chặn dùng phát hành. Không đổi nhãn thành cleared chỉ vì nhìn giống | inspected-file / candidate-unverified |
| W02 | `AKF-A.svg`, EstrellaYoshte / HarryBlank, URL trong H5878 | Đã kiểm thẻ và box, **chưa render SVG trong lượt này** | Basename khớp hàng box CC BY-SA 3.0; chưa đủ kiểm nội dung để vào INTRO. Không cần phụ thuộc sơ đồ | search-brief / candidate-unverified |
| X01 | Mixkit `long-hallway-in-data-center-23219`, FrameStock | Khung hành lang rack, sáng xanh lạnh | Trang clip ghi personal use only / **Restricted**; loại khỏi YouTube | inspected-file / rejected |
| X02 | Mixkit `large-servers-in-a-datacenter-20822`, Baldasaridstock | Khung rộng rack và ống/kết cấu phía trên | Restricted; loại | inspected-file / rejected |
| X03 | Mixkit `mechanical-machinery-working-close-up-17675`, CoolVideo | Cận cơ cấu máy kim loại | Restricted; loại, không lấy thumbnail làm cách lách quyền | inspected-file / rejected |
| X04 | Mixkit `electrical-workers-walking-on-the-hallway-23696`, FrameStock | Có hai người đi giữa tủ điện | Restricted; loại; ngoài ra không phù hợp chủ ý vắng người | inspected-file / rejected |
| X05 | Mixkit `red-neon-futuristic-tunnel-35333`, reques | Tunnel đồ họa neon đỏ, không cơ sở công nghiệp thật | Restricted; loại; không dùng vì chỉ “đúng màu” | inspected-file / rejected |
| X06 | Mixkit `large-factory-building-15596`, alphastock | Toàn cảnh **ngoài trời** xưởng, không buồng máy | Restricted và sai framing; loại | inspected-file / rejected |
| X07 | Mixkit `driving-in-a-dark-tunnel-2026` | Khung đường hầm có ô tô/lối ra ban ngày | Trang clip gắn videoFree; **vẫn loại về hình** vì giao thông/thoát ra ngoài, không đường vào máy ngầm. Không cần suy ai là tác giả để đưa vào pipeline | inspected-file / rejected-for-fit |
| X08 | Mixkit `aerial-view-of-a-factory-1947` | Nhà máy nhìn từ trên rừng | Trang clip gắn videoFree; sai framing ngoài trời, loại về hình | inspected-file / rejected-for-fit |

Những trang Mixkit X01–X06 có sự không nhất quán: trường JSON-LD `license`
có chỗ trỏ `#videoFree` nhưng phần hướng dẫn download ghi
`data-license="videoRestricted"` / personal use only. **Áp dụng nhãn hạn
chế ở phần cấp phép tải, không lấy JSON-LD để tự cấp quyền.**
Các ID 7870, 7887, 7863, 7892, 14631 cũng đã kiểm trang, đều Restricted;
không xem riêng khung của chúng, không gọi inspected-file.

Địa chỉ trang bằng mẫu đúng slug: `https://mixkit.co/free-stock-video/<slug>/`.
Đây là định danh tra lại, không phải giấy phép cho mọi file trong thư mục.
Pexels đã thử trang ứng viên máy chủ và trang license nhưng trả HTTP 403
trong lượt này; **không có file Pexels được kiểm quyền**. Các lần thử tìm
bằng web không cung cấp thân trang dùng làm chứng cứ; việc đọc Mixkit thành
công ở trên qua HTTP trực tiếp. Không biến kết quả tìm kiếm thành đã xem file.

### 8.2 Danh sách acquisition thực tế cho A

Không “mượn tạm” X01–X06 để render bản sẽ đăng. Các brief dưới là yêu cầu
tìm file hợp lệ sau này; không có Tier 3 nào làm điều kiện.

| Asset ID | Nội dung cần / vai trò | Brief tìm, kho và thay thế | License + proof/date | Credit/thay đổi | Commercial / redistribution | State |
|---|---|---|---|---|---|---|
| V-H | Lối vào không người, góc sâu; I5–11,4 và I27,4–29 | Pexels/Pixabay: `empty industrial service corridor`, `industrial elevator doors`; ảnh ngang/clip ổn định, không xe, không exit ra trời. Có thể dùng ảnh tĩnh hai crop | Chưa chọn file, chưa tác giả; cần trang file và license | Dự kiến crop, giảm sáng, tông đỏ | Chưa kiểm; không được phân phối raw asset | search-brief / needed |
| V-GD | Rack/cáp, không người/logo; G/D | Pexels/Pixabay: `server racks empty data center`, hoặc Mixkit **Free** được kiểm từng file. Một ảnh/clip đủ cho wide/detail | Chưa có file hợp lệ; X01/X02 không thay được | Ghi tác giả khi chọn; crop/red grade | Chưa kiểm quyền dùng video thương mại và đưa vào bản chuyển thể | search-brief / needed |
| V-E | Ống lớn/generator/khối máy, không công nhân; E | Pexels/Pixabay: `industrial generator interior`, `power plant pipes close up`; không cần “reactor sci-fi” | Chưa chọn file | Crop/red grade; không ghi stock là reactor thật | Chưa kiểm; không tải lại raw trong gói công khai | search-brief / needed |
| V-FB | Kết cấu cao, gantry/tủ thiết bị quy mô lớn; F/B | `industrial hall steel columns`, `large machinery interior` — Pexels/Pixabay; một wide, một crop. Không đòi calibration tower canon có sẵn | Chưa chọn file | Là minh họa, không sơ đồ PH-GOS | Chưa kiểm | search-brief / needed |
| V-A | Hero, toàn cảnh một khối máy áp đảo trong gian kín; I31–35 | Ưu tiên W01 **chỉ sau khi khớp quyền**; thay bằng stock `large generator hall interior wide shot` / ảnh nhà máy trong nhà có license riêng. Không dùng xưởng ngoài trời X06/X08 | W01 candidate-unverified; stock thay thế chưa chọn | Nếu W01: syuzhet, CC BY-SA 3.0 sau xác minh, ghi cropped/color-graded red; không nhận là ảnh tự làm | Chặn W01; với stock kiểm giới hạn license/share-alike gói cuối, không relicensing raw stock | search-brief / needed; W01 inspected-file nhưng blocked |
| F-BLACK | Đen, NOTICE, nhãn, title và blank holding frame | Nền đen + text editor, không phụ thuộc stock/font tải thêm | Text chuyển thể từ P1, không một asset ảnh ngoài | Credit P1 chung; font quyền cần kiểm trước xuất bản | Có thể dựng placeholder ngay, nhưng **không thay được cảm giác quy mô của hero** | fallback / available-as-edit-operation |
| S-A | Low industrial impact của HB | Pixabay: `low mechanical impact`, `industrial thud no voice`; chọn một hit không blast/growl, đuôi <1 s | Chưa file/tác giả/license; kiểm từng file, Content ID/điều kiện nếu nhạc | Trim, gain, ghép với S-B; lưu raw riêng | Chưa kiểm; không công khai sample riêng | search-brief / needed |
| S-B | Tiếng đáp kim loại rỗng | Mixkit industrial list, ứng viên **Industrial ambience hits ID 2982**; preview được trang trỏ nhưng chưa nghe. Hoặc Pixabay `hollow metal resonance` | `https://mixkit.co/free-sound-effects/industrial/` nhận diện tên/ID; chưa kiểm đầy đủ điều khoản/file âm | Trim một tiếng; không giả đã ghép cue | Chưa cleared dù trang listing nói free SFX | search-brief / candidate-unverified |
| S-D | Drone máy/không khí, không giọng, không beat tranh tim | Cùng listing: **Industrial machine hum ID 2504**, hoặc **Industrial machine engine hum loop ID 3178**; preview tồn tại trong HTML, chưa audition | Trang license index có mục SFX Free, chưa mở đủ nội dung modal; không suy clearance từ index | Trim/loop/fade; ưu tiên đoạn sạch không seam | Chưa kiểm file, quyền và tương thích phát hành | search-brief / candidate-unverified |
| VO-P00/M01 | Dry voice narrator qua Aryice Voice | Chỉ sau duyệt lời; vai NARRATOR, chưa voice ID | Backend/model/quyền giọng chưa xác định; không lấy nhãn sản phẩm làm phép | Lưu take/version, không voice conversion ngầm | Chưa kiểm quyền voice | search-brief / needed |

Đối với S-B/S-D: trang listing và đường dẫn preview là scout về **tồn tại**,
không chứng minh âm đúng texture. Không nói đã nghe thấy nhịp tim trong sample.
Các preview nghiên cứu không phải master âm đã tải cho sản xuất.

### 8.3 Rights gate và credit

- Trước stage 5: lưu URL từng file, creator, title, license/version, ngày,
  ảnh/chụp trang quyền, file gốc và hash; không dùng tên kho thay chứng cứ.
- Mixkit Restricted: không dùng YouTube, kể cả bản ít công. Pexels/Pixabay/
  Mixkit Free vẫn qua kiểm từng file, hạn chế sửa/redistribution và khiếu nại.
- Bản chuyển thể SCP cần attribution/share-alike đúng điều kiện nguồn.
  Không cấp lại stock bên thứ ba như CC BY-SA chỉ vì video có chất liệu SCP;
  kiểm tương thích các thành phần trước phát hành, giữ nhận diện phần loại trừ.
- Credit P1 phải giữ Placeholder McD, Liryn, syuzhet, SCP Wiki, URL bài
  `https://scp-wiki.wikidot.com/scp-6820`, CC BY-SA 3.0 và URL license
  `https://creativecommons.org/licenses/by-sa/3.0/`; ghi đây là English
  narrative adaptation. Không claim đã hoàn tất bảng credit phát hành.
- Chỉ nếu W01 qua xác minh: credit hình riêng syuzhet + đúng tên/URL file,
  license và thay đổi crop/red grade. Chưa khớp filename thì không đưa
  credit đó ra như giấy phép đã hoàn tất.
- Không chép nhạc/SFX cũ. Không khóa một track nhạc chưa audition.
  Hiện **không có dòng media production nào được đánh cleared**.

## 9. Shotlist A — hình bám lịch âm, không ngược lại

Khoảng `[in,out)` liền nhau. `Cxx` trỏ đúng copy §7, không thêm voice.
Nếu V-A là W01 đã được xác minh, các crop chi tiết chỉ lấy kiến trúc ngoài
rìa trước I31, không cố cho người xem nhận toàn lõi sớm.

| ID | I in–out s / frame | Mục đích | Hình/asset + brief | Cut/chuyển động | Tier | Voice/copy | Cue | Nguồn / minh họa |
|---|---|---|---|---|---|---|---|---|
| I01 | 0–5 / 0–150 | Khung tài liệu cảnh báo, chưa hậu quả | F-BLACK | Giữ tĩnh, không gõ chữ | 1 | Không VO; C01 | D01 | NOTICE rút nghĩa |
| I02 | 5–8,2 / 150–246 | Đường vào | V-H wide, empty service corridor | Hard cut đầu HB01 | 1 | C02 H | HB01 | Staging, không chứng minh tầng |
| I03 | 8,2–11,4 / 246–342 | Đi sâu, giữ tính liền mạch | V-H detail/crop cửa hoặc đầu kia hành lang | Đổi crop tĩnh, không mirror làm địa lý giả | 1 | Không nhãn mới | HB02 | Staging |
| I04 | 11,4–13,8 / 342–414 | Bộ nhớ cơ sở | V-GD wide, server racks | Hard cut | 1 | C03 G | HB03 | II-G, hình stock minh họa |
| I05 | 13,8–16,2 / 414–486 | Bộ tính toán phụ | V-GD cáp/rack detail | Crop khác, không chữ màn hình giả | 1 | C04 D | HB04 | II-D, stock minh họa |
| I06 | 16,2–18,6 / 486–558 | Năng lượng như áp lực | V-E ống/generator | Hard cut, speed 1x; chỉ giảm 0,85x nếu footage đủ mượt | 1 | C05 E | HB05 | II-E, không reactor documentary |
| I07 | 18,6–21 / 558–630 | Mở chiều cao/quy mô | V-FB cột/gantry | Hard cut; không người | 1 | C06 F | HB06 | II-F, công năng chưa giải |
| I08 | 21–22,6 / 630–678 | Tiến vào khối hệ thống | V-FB thiết bị lớn/wide | Hard cut | 1 | C07 B | HB07 | II-B, không PH-GOS thật |
| I09 | 22,6–24,2 / 678–726 | Cùng nhịp ở chi tiết | V-FB detail tủ/đường dẫn | Crop tĩnh, cùng grade | 1 | Không chữ mới | HB08 | Staging |
| I10 | 24,2–25,8 / 726–774 | Quy mô còn chưa thấy hết | V-E hoặc V-A kiến trúc rìa | Hard cut | 1 | Không | HB09 | Staging, không silhouette sinh vật |
| I11 | 25,8–27,4 / 774–822 | Cảm áp lực dồn qua không gian | V-FB góc khác, không tạo sự kiện mới | Hard cut | 1 | Không | HB10 | Staging |
| I12 | 27,4–29 / 822–870 | Ngưỡng trước toàn cảnh | V-H cửa/đường tối; không mở cửa diễn bằng mask | Hard cut; 28,8–29 fade out 0,2 s | 1 | Không | HB11, D02 | Không cảnh bấm/kích hoạt |
| I13 | 29–31 / 870–930 | Bản lề trước payoff thị giác | F-BLACK đen thật | Không hình/hiệu ứng | 1 | Không | Q01 mute tất cả | Khoảng dựng, không “máy chết” |
| I14 | 31–35 / 930–1050 | Lộ toàn quy mô máy | V-A, W01 chỉ nếu qua quyền | Giữ tĩnh; tùy chọn 100 → 106% hai keyframe | 1; tùy chọn 2 | C08 A | HB12 | II-A/construction nếu W01; stock là minh họa |
| I15 | 35–39 / 1050–1170 | Title sau quy mô | F-BLACK `#060001` | Cut, giữ; fade out 38,7–39 = 0,3 s | 1 | C09 | HB13, D03 | Title bài; thiết kế mới |
| I16 | 39–40 / 1170–1200 | Giao về hồ sơ | F-BLACK `#000000` | Giữ đen; không transition sang M01 | 1 | Không | D03 hết 39,8; rồi mute | M01 bắt đầu đúng 40 |

Tổng: **5 + 3,2 + 3,2 + 2,4 + 2,4 + 2,4 + 2,4 + 1,6 + 1,6 +
1,6 + 1,6 + 1,6 + 2 + 4 + 4 + 1 = 40 s**.
Nhãn B tồn tại 1,6 s nhưng chỉ hai từ dễ đọc, không kèm định nghĩa.
Các nhãn F/E không biến thành đoạn giảng, giữ giải thích ở II.

## 10. Cue sheet có số và recipe CapCut

Các hệ số là gain tương đối sau cân nguồn. `20 log10(g)` là dB thay đổi,
**không dBFS peak, LUFS hoặc phần trăm thanh UI đã xác minh**.
Thang 0,50/0,63/0,79/1,00 xấp xỉ −6/−4/−2/0 dB; giá trị 0 là mute.
Không áp hệ số 10 của mẫu 6488/6747 sang source hiện tại.

| Cue | I in–out | Vai trò/texture | Thông số bắt đầu | Quyền |
|---|---|---|---|---|
| P-VO | Trước INTRO, dài theo take | NARRATOR dry P00 | Gốc 1x; cân giọng trước; không xử lý layer; gap hai đoạn 0,35–0,50 s | Voice chưa kiểm/chưa tạo |
| P-Q | Sau P-VO, 2,00 s | Đen/im trước INTRO | Mọi track mute, không duck giả im | Không asset âm |
| D01 | 0–28,8 | S-D, máy xa không giai điệu | Fade in 0,8 s; chia clip g 0,10 ở 0–11,4; 0,13 ở 11,4–21; 0,16 ở 21–28,8; nếu nguồn lấn HB giảm thêm | Chưa chọn/audition |
| HB01–02 | 5,0; 8,2, mỗi cue ≤1,0 s | S-A + S-B tại +0,20 s | Compound g 0,50; đáp B −6 dB so với A sau cân; không effect voice | Chưa chọn/ghép |
| HB03–05 | 11,4; 13,8; 16,2 | Cùng cue | g 0,63, đáp không đổi lệch thời gian | Chưa cleared |
| HB06–08 | 18,6; 21,0; 22,6 | Cùng cue, nghe gần hơn | g 0,79, không cộng thêm layer mỗi cut | Chưa cleared |
| HB09–11 | 24,2; 25,8; 27,4 | Cùng cue, khoảng tới gần | g 1,00, tổng đuôi ≤1,0 s; HB11 hết trước 28,8 | Chưa cleared |
| D02 | 28,8–29 | Rút sạch nền | Fade out 0,20 s, từ g hiện tại về mute; không drop bass đơn độc để sót hiss | Chưa mix |
| Q01 | 29–31 | Hinge tuyệt đối | Tất cả audio cắt/mute, cả đuôi reverb | Không SFX “silence” |
| HB12 | 31–32,4 tối đa | Cùng tim, cảm kích thước lớn hơn | g 1,00, đuôi tối đa 1,4 s; optional resonance file cùng mức tổng, không +gain vô hạn | Chưa mix/clear |
| D03 | 31–39,8 | S-D trở lại, thưa | g 0,13; fade in 0,4 s; fade out 38,5–39,8 = 1,3 s | Chưa chọn/audition |
| HB13 | 35–36 tối đa | Nhịp title, không “launch boom” | g 0,79, không cue 14 | Chưa mix/clear |
| M-VO | Từ 40 | Câu NOTICE đầu thân bài | Giọng dry, 1x; đoạn đầu không nền/impact; giữ phụ âm đầu | Chưa tạo |

### Cân âm, trước khi dùng thang gain

Chọn âm đủ thân ở loa nhỏ, trim transient không click đầu/cuối, để cue đơn
còn headroom. Điểm thử: cue HB ở g 1,00 có peak khoảng −8 đến −6 dBFS,
drone thấp hơn rõ rệt; **phải đo lại tổng khi chồng**. Không đặt normalization
toàn file để tự kéo khoảng im lên. Với bản mix speech-led toàn tập, dùng
−16 đến −14 LUFS integrated và true peak ≤ −1 dBTP làm điểm thử của
playbook, không tiêu chuẩn bắt buộc hoặc kết quả đã đạt. Không ép riêng
INTRO lên cùng loudness mọi đoạn kể; kiểm bước chuyển M01 có chủ ý mà
không làm người nghe phải vặn volume. Nghe mono/điện thoại lẫn tai nghe.

### Hiệu ứng hình — tên và độ xác minh

| VFX | Clip/khoảng | Thao tác/điểm bắt đầu | Ý nghĩa và fallback | Xác minh |
|---|---|---|---|---|
| FX01 | Các stock I02–I12, I14 | Grade đỏ trầm theo cụm, giảm saturation màu đối lập; không khóa một LUT lạ. Có thể tint đỏ overlay tĩnh opacity thử 8 → 12 → 18% cho ba cụm, không pulse toàn màn | Cùng vật liệu/cơ sở; nếu overlay làm bệt, bỏ overlay và dùng adjustment có sẵn. Không bịa slider hue chung cho mọi file | MANUAL OPERATION; overlay 1 lớp, tùy chọn Tier 2; UI chưa kiểm |
| FX02 | I12 28,8–29; I15 38,7–39 | Built-in fade out 0,2 / 0,3 s | Rời góc quan sát/về hồ sơ, không mất điện diegetic | Fade là thao tác; tên `Fade To Black` / `Black Fade` có trong draft cũ, **chưa VERIFIED IN APP hiện tại** |
| FX03 | I14 31–35 | Tùy chọn hai keyframe scale 100 → 106%, tâm giữ nguyên | Nhận quy mô, không fake dolly/phối cảnh; bỏ nếu crop làm mất cấu trúc nhỏ quanh máy | MANUAL OPERATION Tier 2 |
| FX04 | Text C01/C02–C09 | Giữ tĩnh; không animation bắt buộc | Đọc được, không “máy lỗi”. Nếu muốn text in, thử fade 0,15 s nhưng không bớt thời gian đọc | MANUAL OPERATION; `Retro Typer` có ở draft cũ nhưng **không dùng** ở A |

Không dùng Flicker, Color Strobe, Glitch Censor, CRT/TV Off, Black Hole,
Infinity Vortex hoặc voice takeover chỉ vì intro cũ có chúng. `Pulse`,
`Throb`, `Vignette` trong catalog là search candidates, không effect cần
cài. Không có bước tracking, mask di động hay animation nhiều điểm.

## 11. Ráp CapCut và quy mô công

1. Sau duyệt lời, xuất clean EN từ P00.1/P00.2 và M01, tách khỏi dịch/note;
   tạo/check dry voice trong **Aryice Voice**, không đổi tool. Chưa cần
   tạo vai thoại khác cho INTRO. Không xuất cả Markdown vào TTS.
2. Stage 5 mới chuẩn bị bộ hình/VFX/SFX **cả tập**, không chỉ INTRO.
   V-H/V-GD/V-E/V-FB/V-A gắn I01–I16 trong `SCENE_ASSET_MAP.md`;
   ghi nguồn/quyền vào `ASSET_MANIFEST.csv` và `production/ASSET_LIBRARY.csv`
   khi thực sự acquisition. Bảng này là input, chưa phải các file ấy đã tạo.
3. Đặt FPS theo project chính. Nếu không 30 fps, đổi frame = round(s × FPS)
   và kiểm lại độ dài/offset +0,2 s; không nhập số frame 30 fps vào 25 fps.
4. Giữ track riêng: V1 hình; V2 optional tint/grade; T chữ;
   A1 VO dry; A2 drone; A3 low impact; A4 metal response. Không audio
   của stock để lẫn tiếng người. Không cần thêm track nhạc nếu drone đủ tốt.
5. Đặt P00, hai giây trống; tạo marker local INTRO; đặt 13 marker đầu HB
   trước hình, rồi tiếng đáp +0,2 s. Dựng compound tim, duplicate theo §6.
6. Đặt drone thành hai vùng, để hở 29–31. Khóa mutes rồi mới đặt hình bám
   marker. Cắt cứng trên transient đầu; không chọn transition dài làm trôi cut.
7. Thả hình đã kiểm quyền; chọn crop trước, rồi đặt grade theo cụm. Nếu
   hero chưa hợp lệ, dùng blank holding frame ghi chú trong project **không
   xuất bản**; không đem W01/X01–X06 vào bản sẽ đăng.
8. Thêm copy §7, safe margins, giữ editable. M01 nằm sau mốc cuối, không
   làm voice layer của INTRO. Check riêng đoạn cuối P00→im→NOTICE và
   hinge→hero→title→M01 bằng audio-only, rồi picture+audio.
9. Chỉ sau QA thực tế mới export preview. Các tên preset ở §10 cần tìm
   lại trong app; nếu không có thì dùng cut/fade/giữ tĩnh. Không invent menu path.

**Quy mô A dự kiến**: 6–7 nguồn hình tạo 12 đoạn footage/ảnh, 2 thẻ
(NOTICE/title) và 2 đoạn đen = 16 clip V1; 9 đối tượng text (NOTICE + 7 nhãn + title);
13 compound tim chứa 26 clip thành phần; 2 vùng drone; 2 clip VO ở
hai vị trí preamble/body. Không nhạc riêng bắt buộc. 0 preset stylized
bắt buộc; 2 fade hình; 0 keyframe bắt buộc, 2 keyframe scale nếu chọn.
Tint theo ba cụm là optional adjustment, không 13 effect pulse.

Ước lượng, **chưa đo**: sau khi có media hợp lệ và voice dry, ráp A khoảng
3–5 giờ; tìm/kiểm quyền 2–4 giờ hoặc lâu hơn nếu thiếu hero; QA/sửa 1–2
giờ. Chỉ phần ráp có thể vừa một buổi tối. Không hứa xong toàn bộ trong
một tối khi quyền và file còn thiếu. Không lấy thời gian này để cắt thân bài.

## 12. Bản ít công và bản ngắn

### A-lite — 40 s, ảnh tĩnh, không phụ thuộc W01

Giữ lịch âm/mốc §6 và cùng preamble/NOTICE. Chọn **5 ảnh stock hợp lệ**:
(1) hành lang/cửa, (2) rack, (3) ống/generator, (4) gian máy/kết cấu cao,
(5) toàn cảnh thiết bị lớn trong nhà. Hai crop của cùng ảnh làm hai shot
khác; không kéo zoom liên tục. Ảnh 5 thay W01, không phải hàng rào né quyền.
Không mask/parallax, không 3D, không tự thu. Mỗi nhịp chỉ đổi crop/ảnh.
Hero giữ tĩnh; 0 keyframe. 16 slot timeline/9 text như A, nhưng 5 nguồn
hình, 0 effect stylized; cùng 13 cue tim. Ráp dự kiến 1,5–3 giờ sau đủ file,
chưa gồm acquisition/voice/QA.

**Fallback chắc chắn tồn tại** là đen + chữ; đủ chặn slot trống khi ráp
nháp, **không đủ thay thế một hero quy mô lớn để gọi creative brief đạt**.
Nếu chưa có ảnh 5, tiếp tục tìm `large industrial generator interior wide`
trên Pexels/Pixabay hoặc tìm giấy phép khớp W01. Không render bản thiếu
hero rồi đánh dấu đã giao đủ trải nghiệm.

### A-short — 32 s / 960 frame ở 30 fps, không phải phương án B

Rút **số góc INTRO**, không cắt một chi tiết truyện/trao đổi/thử nghiệm.
Giữ NOTICE 5 s, bớt lần nhìn lại H/B và các góc quanh lõi.

| Khoảng I short / frame | Hình | Nhịp đầu |
|---|---|---|
| 0–5 / 0–150 | C01 | Không tim |
| 5–8,2 / 150–246 | H | 5,0 |
| 8,2–10,6 / 246–318 | G | 8,2 |
| 10,6–13 / 318–390 | D | 10,6 |
| 13–15,4 / 390–462 | E | 13,0 |
| 15,4–17 / 462–510 | F | 15,4 |
| 17–18,6 / 510–558 | B | 17,0 |
| 18,6–20 / 558–600 | Đường tối chưa hero, không chữ mới | 18,6, đuôi hết ≤19,6 |
| 20–22 / 600–660 | Đen/mute | Không |
| 22–26 / 660–780 | Hero A | 22,0 |
| 26–31 / 780–930 | Title | 26,0 |
| 31–32 / 930–960 | Đen, đuôi hết trước 31,8 | Không |

Tổng 32 s; 9 chu kỳ tim. Thang gain theo cụm 0,50 → 0,63 → 0,79 → 1,00,
title 0,79; đáp +0,2 s; mute 20–22. Đây là bản dựng riêng, **không scale
toàn timeline A còn 80%** vì sẽ làm sai nhịp, độ dài NOTICE và khoảng im.
Giữ 5–7 nguồn hình, 12 slot V1, cùng 9 text; không bớt rights gate.

## 13. Liên kết workflow toàn tập và các quyết định không mở lại

- P00/I01–I16/M01 nhập vào kế hoạch toàn tập theo
  `production/VISUAL_AND_SOUND_PREPARATION.md`; cue audio/VFX cuối cùng
  phải bám dry voice và toàn tập trước CapCut. Handoff này là kế hoạch
  trước sản xuất, không bỏ qua stage 4→5.
- M02 trở đi định hướng ANTIKILL/vũ khí/mục tiêu theo thứ tự hồ sơ;
  báo nhảy về 06/06/2006, sang 02/08/2006, nhảy khoảng 15 năm tới
  04/08/2021 rồi báo cáo 12/08/2021; File 2/IV không tự gán ngày;
  V ghi 07/01/2022; VI/tệp cuối không bịa niên đại.
- Không đọc mã timeline; không đọc ba mã test tham chiếu trong abstract II.
  Không lách bằng hình các dị thể đó, không gợi danh tính -A sớm.
- Mỗi nhóm vạch đen trong thoại ở các Addendum dùng **cùng một sample
  nhiễu ngắn cố định**; dự kiến 0,15–0,20 s, chốt một độ dài duy nhất
  sau audition. ID `REDACT-01` là nhu cầu thân bài, **không dùng làm
  tiếng tim hoặc “bí mật” trong INTRO**, không tạo sample mới mỗi cảnh.
- Các hội thoại vẫn diễn từng vai theo ID trong brief/outline, chưa chọn
  giọng. P00/M01 cùng NARRATOR; không đẻ giọng “machine voice” ở INTRO.
- Không có omission thân bài được đề xuất/duyệt tại đây. Những gì tạm giữ
  khỏi INTRO là chủ ý reveal, không phải bỏ nội dung khỏi tập.

## 14. QA theo đúng ba nhóm — bước 8

### A. Đã kiểm trên giấy

- [x] Hai treatment khác động cơ: A hành trình + khoảng nhịp ngắn dần;
  B quan sát chi tiết + chu kỳ cố định/lộ toàn thể. Không dùng bản ngắn làm B.
- [x] B8 có P số corpus trực tiếp, lời EN mới và dịch VI sát từng đoạn;
  không lấy lớp explain của 6183/6488 làm lời kênh.
- [x] Inventory đủ mechanism/scale/nouns/text/CSS/body first line/series/
  spoiler; mỗi motif có căn cứ hoặc nhãn staging. “Máy sống” không thành
  khẳng định sinh học/cơ chế nhiễm.
- [x] CSS kiểm ghi đè cuối; không dùng đỏ theme chung. Không nhận đã đo
  computed style hoặc xem live article render.
- [x] Sound-first trước shotlist, 13 chu kỳ A, offset đáp +6f; các khoảng
  shotlist liền nhau 40 s/1.200f. A-short 32 s/960f, 9 chu kỳ.
- [x] Hai khoảng im 2 s phân biệt, mức mọi lớp = mute; title tới sau hero;
  M01 ngoài INTRO và giữ điều khoản XK; không lẫn XK với CK.
- [x] Không activation/result/status giả, acid, bò sát, nhện, chú thích đỏ,
  danh tính -A hoặc câu hỏi “máy vẫn chạy” trong copy/hình INTRO.
- [x] Từng shot có asset ID/brief/site; chỉ Tier 1 bắt buộc, Tier 2 tùy chọn,
  không Tier 3; count công việc và hai bản giảm công có giới hạn thực tế.
- [x] Quyền tách khỏi inspection; W01 vẫn chưa xác minh; Restricted loại;
  asset/audio còn thiếu được ghi, step 3b không giả hoàn tất.
- [x] Thiết kế không cần strobe/white flashes; không cut phụ ở mỗi tiếng đáp.
- [x] Copy đọc thử bằng kiểm văn bản: câu P00 ngắn vừa, không nhiều mã lạ;
  C01 ít chữ/giữ 5 s. Đây **không phải** nghe TTS hoặc test điện thoại thật.
- [x] So ý/structure bằng tay với nguồn mở được phép: preamble đi từ
  công việc thường → khả năng/tự tin → định vị tập, dựa B8; INTRO đi theo
  hệ thống A–H của bài và ý đồ user. Không lấy framing/biệt danh/ví dụ từ R1.
  Do không mở R1, **chưa thể chứng nhận đã đối chiếu ngữ nghĩa trực tiếp
  với toàn Reddit**; nếu cần audit độc lập, làm lượt riêng không sửa lời
  trong lúc mở nguồn bị giới hạn. Overlap máy ở phụ lục chỉ là lexical gate.

### B. Chờ tài sản / audio thật

- [ ] Chọn đủ stock phù hợp, lưu file gốc và chứng cứ quyền; giải W01
  hoặc chọn hero khác. Không có cleared production kit hiện tại.
- [ ] Nghe S-A/S-B/S-D; xác nhận không chứa người/gầm, không loop seam,
  không nhịp clockwork spoil IV; ghép và nghe cue HB thực.
- [ ] Kiểm Aryice backend/voice rights, phát âm ADMONITION/SCP/XK/1981,
  giọng dry và khác register P00↔M01; đo độ dài thật.
- [ ] Meter cue/mix, tổng peak/LUFS/độ dày; mono, tai nghe và loa điện
  thoại. Midrange phải giữ được hai tiếng trong một nhịp.
- [ ] Kiểm safe/readability bằng preview thu nhỏ; font thực, sắc đỏ không
  làm clip bệt, không nhận lầm stock thành hình máy canon.

### C. Chờ render

- [ ] Đo cut so transient, offset đáp, 2 s mute sau P00 và I29–31;
  không tail rò qua hinge, không một frame crop/footage spoiler.
- [ ] Kiểm title/C01 trên điện thoại thật, transition về M01, không mất
  phụ âm đầu và không peak gây giật mình.
- [ ] Dùng `tools/intro_analysis/analyze_intro.py` theo README để so cut/
  âm, mức nền/bass/độ sáng; `phrases.py` cho P00/M01 và khoảng ngắt;
  `tempo.py` kiểm cụm nhịp; `capcut_dump.py` đối chiếu lớp/mute/keyframe
  trong draft. Đọc CLI trước khi chạy, không giả công cụ đã đo bản chưa có.
- [ ] Kiểm lại palette theo giây và flicker/comfort thực tế; cảnh báo
  không cần strobe trong thiết kế không thay cho QA export.
- [ ] Đối chiếu bản render với kế hoạch, ghi mọi thay đổi nhịp/shot/asset;
  plan là bộ khung, không ép dựng lại một lỗi chỉ để khớp bảng.

**Đã tạo**: tài liệu thiết kế này và kiểm văn bản. **Chưa tạo**: clean
voice inputs riêng để thu, giọng Aryice, cue heartbeat đã mix, asset/VFX/
SFX kit toàn tập, CapCut project, preview hoặc render; chưa duyệt narrative
hay cả tập. Không đánh dấu QA bằng một chữ “passed”.

## 15. Kiểm tra trùng lặp — kết quả công cụ

Lệnh theo yêu cầu user, chạy sau khi viết bản này:
`python3 tools/originality/check_overlap.py production/SCP-6820/INTRO_v1.md research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt research/SCP-6820/inbox/01-reddit-18uc3h4.md`

Kết quả thực chạy ngày 2026-11-28, exit code **0**:

> extracted English words: 140 (~0.9 min at 150 wpm)
>
> P00.1: 53 words; P00.2: 12 words.
>
> C01: 10 words; C02–C08: 14 words; C09: 7 words; M01: 41 words.
>
> research/SCP-6820/inbox/01-reddit-18uc3h4.md: 0 secondary-only 5-grams
>
> NOTE: lexical check only; ideas/structure need a separate review.

Con số đầu dùng tokenizer của tool; count từng section dùng split khoảng
trắng nên tổng hai cách có thể lệch. Tool trích cả **chữ màn hình và câu
M01**, không riêng preamble: 0,9 phút máy ước lượng **không phải runtime
INTRO** hoặc runtime lời dẫn. Lượt cuối đã kiểm phần trích chỉ gồm P00.1,
P00.2, C01, bảy nhãn, title và M01; không lẫn label ghi chú Việt vào vai đọc.

Công cụ đọc file inbox; assistant không mở file đó. Chỉ số là 5-gram có ở
secondary nhưng không ở primary; không chứng minh độc lập ý tưởng, không
cho phép claim đọc hoặc so ngữ nghĩa toàn Reddit. Kiểm ý/structure trong
ranh giới nguồn được phép và giới hạn audit đã ghi ở QA nhóm A.

Kiểm timeline bằng Python riêng trên các dòng bảng thực của tài liệu:
A có 16 khoảng liên tục, tổng 40,0 s/1.200 frame; A-short có 12 khoảng
liên tục, tổng 32,0 s/960 frame; mọi boundary khớp 30 fps. Kiểm audience
copy trích ra không có AU-6820, ba mã test bị cấm, RAGE-STATE, HATEFUL hoặc
SCP-6820-A; cụm “irreparable XK-Class Event” chỉ xuất hiện trong M01.
Đây là kiểm giấy/text, không đo một render.
