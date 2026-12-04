# SCP-6820 — Bản review lời kể phần 2

Ngày: 02/12/2026, Asia/Ho_Chi_Minh. **Bản thảo để review nội dung; chưa duyệt, chưa phải đầu vào voice.** Sửa 02/12/2026 theo bố cục phương án 2 (user duyệt); bản trước ở `scripts-en/SCP-6820/archive/part02-review-before-structure-2026-12-02.md`. Sửa 02/12/2026: Placeholder thay Place H./PHMD ở M13-010 (quyết định user, bản trước `archive/part02-review-before-placeholder-2026-12-02.md`). Sửa tiếp 02/12/2026 theo đợt rà chất văn (`part02-style-pass.md`, 20 câu, user duyệt); bản trước ở `archive/part02-review-before-style-pass-2026-12-02.md`.

## Header — phạm vi, nguồn và craft

- Sản phẩm: retelling chi tiết theo `production/EDITORIAL_CONTRACT.md` và `templates/NARRATIVE_RETELLING.md`. Không video essay, không trần thời lượng.
- Phạm vi đã viết: **M11–M19** = Addendum II (đề xuất #13225 và UPDATE 2021) + Addendum III (báo cáo điều tra của Gears), phần C+D của `scripts-en/SCP-6820/outline.md`. Ranh phần do user duyệt 2026-12-02: dừng ở câu kiến nghị huỷ máy, **trước FILE 2/2**. Nối liền sau M10 của P01.
- Nguồn khóa P1: `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`, revision 148. Bài ghi credit Placeholder McD, Liryn, syuzhet; CC BY-SA 3.0. Lời người dẫn là chuyển thể tiếng Anh mới. Ghi chú NOTES của Gears ở M19 (TXT L999–1007, loại 1, user duyệt 2026-12-02) là **nguyên văn P1**.
- **Đường đọc (skill bước 1): A.** Bản nháp đầu chỉ đọc lại P1 TXT L806–1025. Trước khi sửa bố cục, phiên này đã đọc **trọn mọi dòng có chữ của TXT L1–1860** và lập `research/SCP-6820/SOURCE_DIGEST.md` (bản đủ ý, chỉ từ bài gốc).
- Đã đọc theo thứ tự skill: AGENTS → EDITORIAL_CONTRACT (toàn bộ) → DIALOGUE_HANDLING → templates/NARRATIVE_RETELLING → knowledge/README → STYLE_SYNTHESIS → NARRATOR_MOVES_EN → CORPUS_REGISTER → episodes/ADMONITION → outline (toàn bộ) → notes.md (bản đồ Addendum II/III và bảng thuật ngữ §7). **Chưa đọc lại EPISODE_BRIEF trong phiên này**; các quyết định liên quan (ba mã phép thử không đọc, một cue nhiễu cố định cho vạch ẩn) lấy từ outline/P01 đã duyệt.
- Đoạn corpus cùng chức năng đã đọc trực tiếp (bản trích text trong `knowledge/units/`, **không AV review**):
  - `SRC-31111bf19e9f` (SCP-6488 script) P0032–0058: hồ sơ cấp cao, đi qua cơ sở **theo từng khu A–E**, mỗi khu tên + một hai câu chức năng; P0140–0146: báo cáo mang cáo buộc.
  - `SRC-167418878378` (SCP-6747 main) P0032–0048: thuật ngữ rồi nghĩa thường ("Hiểu nôm na…", "có thể hiểu đơn giản là…"), khu C mất dữ liệu được đặt sẵn trong danh sách.
  - `SRC-b3dc3e058470` (SCP-6183 main) P0049–0053: checkpoint "Được rồi…" gom các câu hỏi còn treo, hẹn quay lại.
- Nguồn thứ cấp / quarantine: `notes.md` có một bảng kiểm chứng nhận định Reddit (§8). Phiên này đã lướt qua bảng đó khi tìm bảng thuật ngữ, **trước khi viết lời**; không dùng nó làm nguồn prose, ví von hay cấu trúc. Không mở `research/SCP-6820/inbox/`, `sources/reddit/` hoặc declass/explainer nào, kể cả bằng script.
- Độ chắc chắn: HS = hồ sơ ghi; NV = lập luận/suy đoán nhân vật (ở đây chủ yếu là Gears và chính bản đề xuất); ĐC = giải thích/so sánh của người dẫn bám nguồn; CX = chưa xác minh.
- Casting: `NARRATOR`, `ROLE_GEARS` (chỉ M19). Giọng đã duyệt ở P01, không đổi.
- Vạch ẩn: `[REDACTION SFX]` là cue, **không đọc thành lời**, cùng sample cố định của tập. Trong lời người dẫn, cue chỉ dùng khi đang trích một cụm của tài liệu; những chỗ khác người dẫn nói rõ "bị bôi đen". Không suy đoán chữ bị che.
- Lời EN là nội dung phát âm; bản dịch nghĩa `>` nằm ngay dưới. Nhãn vai, giải thích, bảng và chỉ dẫn không đọc.

### Hiểu toàn bộ SCP (skill bước 1)

Phần tự tóm đầy đủ ở `scripts-en/SCP-6820/part02-structure.md` mục "Tự tóm". Ngắn gọn: cỗ máy được chế ra để xoá khái niệm của -A khỏi tư duy con người; cú lật ở File 2 là AI thông minh hơn người nên vẫn mang -A trong chính nó và trở thành vật chủ; IV01 cho thấy nó luôn là O5-8. P02 phải gieo trung tính: 50 triệu m³ đất (→ IV06), bí mật với GoI (→ IV05), khu D sáng tạo (→ F2D), khu E phụ thuộc (→ IV04), khu G kho dữ liệu (→ F2D), khu H thang máy (→ V); gieo rõ: bò sát (→ F2D, tệp cuối); chỉ vào và hẹn: khu C (→ M17); giữ nguyên văn "disgusting" (→ E03); giữ là giả thuyết: Gears nghi máy tự tạo mình (→ IV01).

### Bố cục (skill bước 2, user duyệt 2026-12-02: phương án 2)

Giữ thứ tự giữa các tài liệu (đề xuất → cập nhật → báo cáo). Trong phần mô tả cỗ máy, kể theo chức năng: A → D → B → E → F → G/H → C (cuối) → danh sách đính kèm. Người dẫn nói rõ bản đề xuất xếp A–H. Phương án, bảng điểm và lý do: `part02-structure.md`.

| Đơn vị | TXT | Vị trí trong nguồn | Cảnh | Lý do |
|---|---|---|---|---|
| II-A | L878–880 | 1 | M13 | — |
| II-D | L890–892 | 4 | M13, sau A | Cùng là điện toán |
| II-B | L882–884 | 2 | M13, sau D | "Bộ óc" rồi "đôi tay" |
| II-E, II-F, II-GH | L894–906 | 5–8 | M14 | Thứ tự tương đối giữ nguyên |
| II-C | L886–888 | 3 | M14, cuối | Ô trống để cuối, nối tới M17 |
| II-L | L909 | sau H | M14, sau C | Dòng khép bản đề xuất |

### Phân loại thoại (user duyệt 2026-12-02)

| Đoạn nguồn | Cảnh | Loại | Ghi chú |
|---|---|---|---|
| Addendum II, TXT L832–915 | M11–M15 | Không phải hội thoại | NARRATOR kể lại đủ ý; trích ngắn có báo là nguyên văn |
| Addendum III findings, TXT L922–995 | M16–M18 | Không phải hội thoại | NARRATOR diễn nghĩa, giữ mức chắc chắn |
| Addendum III NOTES, TXT L999–1007 | M19 | **1** | ROLE_GEARS nguyên văn trọn khối, tách dòng ở ranh câu/đoạn. Nhãn tiêu đề "NOTES:" **không đọc** (user đồng ý 2026-12-02) |

### Động tác người dẫn theo cảnh

| Cảnh | Moves | Cách dùng / corpus |
|---|---|---|
| M11 | B7 (signpost), B2, B4 | Báo đổi tài liệu + ngày; giải nghĩa mục đích; chỉ chi tiết "thất bại nhưng hữu ích". 6747 P0032 |
| M12 | B2, B3 | Site-01, GoI; một so sánh quy mô ghi rõ là của người dẫn |
| M13 | B2, B3, B4, B10 | Thuật ngữ → nghĩa thường cho A, D, B; ví von webcrawler gắn nhãn; chỉ vào tên Placeholder-Gears (ghi là suy luận); đây là thiết kế dự định. 6488 P0052–0055, 6747 P0034–0043 |
| M14 | B4, B5, B10 | Đi qua E, F, G/H theo chức năng như 6488 P0052–0058; để khu C cuối, chỉ vào và hẹn (6747 P0044 đặt sẵn khu mất dữ liệu) |
| M15 | B7, B6 | Báo nhảy 15 năm; checkpoint ngắn về kết quả đã biết; 6183 P0049–0053 |
| M16 | B7, B2, B4 | Đổi tài liệu: báo cáo Drygioni; con số; mâu thuẫn khái niệm/vật lý |
| M17 | B4, B5 (payoff), B10 | Trả lời hẹn ở M14, giữ giả thuyết là giả thuyết |
| M18 | B2, B10, B6 | Tách hai nhánh lý do và mục INCONCLUSIVE; không chọn đáp án thay báo cáo |
| M19 | B11, B13 (kết phần) | Dẫn vào lời Gears rồi để ông nói trọn; khép phần bằng hệ quả, không CTA |

## Gates trước khi soạn — kết quả thực tế

| Gate | Kết quả / giới hạn |
|---|---|
| Đọc trọn bài chính | Trọn bài đã đọc khi soạn P01; phiên này đọc lại L806–1025 cho phạm vi viết |
| Thuật ngữ: chú thích → guide → danh mục | Dùng bảng §7 `notes.md` (đã kiểm glossary G5 / guide G1–G3 ở phiên trước): ontokinetic, PH-GOS, Noösphere, Drygioni, eigenweapon. Phiên này **không mở lại trang wiki** |
| Đọc đoạn corpus cùng chức năng | Xem header |
| Bảng phân loại thoại được duyệt trước khi viết | Có, 2026-12-02 |
| Nguồn thứ cấp đóng khi viết | Có; xem ghi chú quarantine |

---

## M11 — Ngày 2/8/2006: bản đề xuất của Genevieve

**Giải thích cảnh:** Đổi tài liệu: từ transcript hội nghị (06/06/2006) sang bản đề xuất chính thức gần hai tháng sau, do Genevieve, Phòng Essophysics, đứng tên. Người dẫn kể nội dung, không dựng cảnh bà đọc trước hội đồng. Mục đích có tên mục tiêu bị bôi đen; phần tóm tắt nhắc nhiều thập kỷ thử tiêu diệt thất bại nhưng vẫn có ích. Không đọc ba mã phép thử (quyết định user trước đó).

**NARRATOR:** Less than two months after that meeting, the idea is on paper. August the second, two thousand six.
> Chưa đầy hai tháng sau cuộc họp kia, ý tưởng đã được đưa lên giấy. Ngày 2/8/2006.

**NARRATOR:** A formal sub-proposal, ANTIKILL number thirteen thousand two hundred twenty-five, signed by Director Harlow Genevieve of the Essophysics Department. The woman who called that meeting is now asking the Foundation to build something.
> Một tiểu đề xuất chính thức, ANTIKILL số 13225, do Giám đốc Harlow Genevieve của Phòng Essophysics ký. Người phụ nữ đã triệu tập cuộc họp kia giờ đề nghị Foundation chế tạo một thứ.

**NARRATOR:** Its purpose fits in one line: construct an anomalous weapon capable of neutralizing [REDACTION SFX]. Even here, in a proposal written to destroy it, the target's name is blacked out.
> Mục đích gói trong một dòng: chế tạo một vũ khí dị thường có khả năng vô hiệu hóa [REDACTION SFX]. Ngay cả ở đây, trong một bản đề xuất viết ra để tiêu diệt nó, tên mục tiêu vẫn bị bôi đen.

**NARRATOR:** And she opens with an admission the meeting had already hinted at. For several decades, ANTIKILL's termination attempts have failed, including tests that used other anomalies against the target. But the proposal does not call those decades wasted. It calls them useful.
> Và bà mở đầu bằng một lời thừa nhận mà cuộc họp đã ngầm nói: suốt nhiều thập kỷ, các nỗ lực tiêu diệt của ANTIKILL đều thất bại, kể cả những phép thử dùng dị thể khác chống lại mục tiêu. Nhưng bản đề xuất không gọi những thập kỷ ấy là phí công. Nó gọi chúng là hữu ích.

**NARRATOR:** Every failure left a record of how the target reacted, and of what followed. That word, too, is blacked out. The Essophysics Department studied those records and compared them closely. And from them it drew a new approach: an anomalous weapon built for one express purpose. To purge the target from reality, tangibly and conceptually.
> Mỗi lần thất bại để lại bản ghi về cách mục tiêu phản ứng, và về những gì xảy ra sau đó (chữ này cũng bị bôi đen). Phòng Essophysics đã nghiên cứu và đối chiếu kỹ các bản ghi ấy, và rút ra một hướng mới: một vũ khí dị thường chế tạo cho đúng một mục đích, xóa mục tiêu khỏi thực tại, cả về vật chất lẫn khái niệm.

**NARRATOR:** Tangibly and conceptually. That's the whole meeting in two words. Not just destroying a body, but removing the idea that keeps the body from dying.
> "Cả vật chất lẫn khái niệm." Đó là toàn bộ cuộc họp gói trong hai chữ: không chỉ phá hủy một cơ thể, mà gỡ bỏ cái ý niệm khiến cơ thể ấy không chết.

**Điểm cần review:**
- "Including tests that used other anomalies" thay cho cụm "█████-testing with -096, -173, -217, etc." Không đọc ba mã theo quyết định user; phần bị bôi trước "-testing" cũng không đoán.
- "Resultant ███████████" được nói là "what followed", kèm lưu ý chữ bị bôi đen; không đoán nghĩa từ bị che.
- Câu cuối là ĐC: nối lại ý của M09 (concept/embodiment), không phải câu của bản đề xuất.

**Production notes:** Thẻ ngày 02/08/2006 và tiêu đề tài liệu "PROJECT ANTIKILL · SUB-PROJECT #13225 · Dir. Harlow Genevieve · Essophysics Department" trên nền hồ sơ. Cue nhiễu đúng ở chỗ tên mục tiêu. Không dựng ảnh 096/173/217.

**Coverage:** II00, TXT L832–862: header (dự án, số tiểu dự án, ngày, tác giả, phòng), PURPOSE, ABSTRACT đủ ý (nhiều thập kỷ thất bại, có phép thử bằng dị thể khác, hữu ích nhờ nghiên cứu/đối chiếu tương tác và hệ quả, hướng mới xóa vật chất + khái niệm). Lược có chủ đích: ba mã phép thử (quyết định user).

## M12 — Đào một căn buồng dưới Site-01

**Giải thích cảnh:** Phần METHOD: vì sao đặt vũ khí dưới Site Hành chính An toàn 01 (tài nguyên hành chính, tính toán, giữ bí mật với các nhóm quan tâm), tên tạm AO-6820, khối lượng đào hơn 50 triệu m³ trong kế hoạch tám tháng nhờ công nghệ dị thường, căn buồng gọi là Cơ sở ANTIKILL A. Đây là kế hoạch, không phải tường thuật quá trình xây.

**NARRATOR:** So where do you hide a weapon like that?
> Vậy giấu một vũ khí như thế ở đâu?

**NARRATOR:** The proposal's answer: beneath Secure Administration Site One. The reasons are practical. Site One gives the weapon ample administrative and computing resources. And it keeps the project secret from relevant groups of interest. Those are the other organizations in this world that know about anomalies, and that the Foundation would rather keep in the dark.
> Câu trả lời của bản đề xuất: bên dưới Site Hành chính An toàn 01. Lý do rất thực tế. Site-01 cho vũ khí nguồn lực hành chính và tính toán dồi dào, và giữ dự án bí mật trước các "nhóm quan tâm" liên quan, tức những tổ chức khác trong thế giới này cũng biết về dị thường, mà Foundation muốn giấu.

**NARRATOR:** To house it, the Foundation would dig out over fifty million cubic meters of earth. That's roughly twenty thousand Olympic swimming pools, carved out from under its own headquarters. Even with anomalous technology speeding the work, the digging alone was planned to take eight months. For now, the weapon has only a working name: AO-sixty-eight twenty.
> Để chứa nó, Foundation sẽ đào lên hơn 50 triệu mét khối đất. Con số đó vào khoảng hai mươi nghìn bể bơi Olympic, khoét ra ngay dưới trụ sở của chính họ. Dù có công nghệ dị thường đẩy nhanh công việc, riêng việc đào đã dự kiến mất tám tháng. Lúc này vũ khí mới chỉ có một tên tạm: AO-6820.

**NARRATOR:** Eight months, just to hollow out the ground. What's left will be a vast chamber beneath the Foundation's own seat of power: ANTIKILL Facility A. And into it goes a machine in eight sections, lettered A to H, each with one job.
> Tám tháng, chỉ để khoét rỗng lòng đất. Thứ còn lại sẽ là một căn buồng mênh mông nằm bên dưới chính trung tâm quyền lực của Foundation: Cơ sở ANTIKILL A. Và vào trong đó là một cỗ máy gồm tám khu, đánh chữ từ A đến H, mỗi khu một việc.
**NARRATOR:** Start with its mind.
> Bắt đầu với bộ óc của nó.


**Điểm cần review:**
- "Carved out from under its own headquarters" và "the Foundation's own seat of power" là ĐC: Site-01 là Site Hành chính An toàn, Gears gọi là "the Foundation's central administrative facilities" (L1005). "A vast chamber" diễn quy mô 50 triệu m³, không thêm dữ kiện. "Start with its mind" là câu chuyển trong truyện thay cho câu meta cũ (rà chất văn #6).
- "Roughly twenty thousand Olympic swimming pools" là phép so sánh của người dẫn (ĐC): 50.000.000 m³ ÷ 2.500 m³ (bể Olympic 50 × 25 × 2 m) = 20.000. Bỏ được nếu muốn giữ thuần dữ kiện.
- "Groups of interest" được giải thành các tổ chức khác biết về dị thường; không nêu tên nhóm nào vì bài không nêu ở đây.
- "Planned to take eight months" chỉ là thời gian đào dự kiến, không phải thời gian xây toàn bộ (M15 cho thấy hoàn thành năm 2021).

**Production notes:** Sơ đồ "Proposed layout for AKF-A" (SVG trong nguồn, `research/SCP-6820/sources/scp-wiki/svg/AKF-A.svg`) **chưa render/kiểm**; nếu dùng, chỉ minh họa bố cục theo nhãn, không tự suy tầng/độ sâu. Có thể dùng lại các ảnh khu `IMG-INTRO-01…05` đã duyệt cho M13–M14.

**Coverage:** II01, TXT L865–873: lý do Site-01 (hành chính, tính toán, bí mật với GoI), AO-6820, hơn 50 triệu m³, đẩy nhanh bằng công nghệ dị thường, kế hoạch tám tháng, tên AKF-A, chứa các cơ cấu, chú thích sơ đồ.

## M13 — Bộ óc của cỗ máy (khu A, khu D) và đôi tay của nó (khu B)

**Giải thích cảnh:** Theo bố cục user duyệt (phương án 2), các khu được kể theo việc chúng làm, không theo chữ cái. Khu A là nút tính toán trung tâm: một mạng nơ-ron tự lặp có hai chức năng (nhận dạng mẫu và thao túng thực tại), học từ hai nhóm hồ sơ về mục tiêu (một nhóm bị bôi đen, và các lần thử tiêu diệt), được huấn luyện để định vị cấu trúc thông tin lượng tử ứng với khái niệm nền của mục tiêu; khi kích hoạt, nó thành "ontokinetic webcrawler". Khu D (điện toán phụ) đi liền sau, vì nó là phần điện toán phục vụ thêm: tự tối ưu, heuristic/metaheuristic, mô phỏng sáng tạo, một mục bị bôi. Khu B (PH-GOS) là cơ cấu neo thực tại khổng lồ và giao diện ontokinetic: đọc toàn bộ thông tin lượng tử của vũ trụ thành dạng đọc được, có thể được điều khiển để sửa cục bộ, và cùng khu A giữ mục tiêu không tồn tại vô thời hạn. Người dẫn chỉ ra tên "Placeholder-Gears" mang hai cái tên từ cuộc họp năm 2006 (Placeholder và Gears).

**NARRATOR:** Section A, the Central Computing Node.
> Khu A, Nút Tính toán Trung tâm.

**NARRATOR:** It's an artificial intelligence, a complex neural network that improves itself by repeating and refining its own work. It has two main jobs. Pattern recognition, and reality manipulation.
> Đó là một trí tuệ nhân tạo, một mạng nơ-ron phức tạp tự cải thiện bằng cách lặp lại và tinh chỉnh chính công việc của nó. Nó có hai nhiệm vụ chính: nhận dạng mẫu và thao túng thực tại.

**NARRATOR:** To learn the pattern, it would be fed records as training data. All the records of the target's termination attempts, and all the records of something else about the target. What that something else is, the file blacks out. From all of it, the network would be conditioned to map one specific thing: a structure of quantum information that corresponds to the target reduced to its underlying concept.
> Để học được mẫu đó, nó sẽ được nạp hồ sơ làm dữ liệu huấn luyện: toàn bộ hồ sơ các lần thử tiêu diệt mục tiêu, và toàn bộ hồ sơ về một điều khác của mục tiêu. Điều khác đó là gì thì hồ sơ bôi đen. Từ toàn bộ dữ liệu, mạng sẽ được rèn để lập bản đồ một thứ duy nhất: một cấu trúc thông tin lượng tử tương ứng với mục tiêu khi được quy về khái niệm nền của nó.

**NARRATOR:** Put simply: teach the machine exactly what the target is, down to the idea underneath. Then it can recognize that idea wherever it shows up.
> Nói đơn giản: dạy cỗ máy biết chính xác mục tiêu là gì, tới tận ý niệm bên dưới, để nó nhận ra ý niệm ấy ở bất cứ đâu nó xuất hiện.

**NARRATOR:** Once the weapon is switched on, the proposal says, the node becomes an "ontokinetic webcrawler." Ontokinetic means reality-bending. Think of the programs search engines send crawling from page to page across the internet. Now picture one crawling through reality itself, hunting every trace of a single idea. And when it finds one, the job is simple: scrub it from consensus reality.
> Khi vũ khí được bật, bản đề xuất viết, nút này trở thành một "ontokinetic webcrawler". Ontokinetic nghĩa là bẻ cong thực tại. Hãy nghĩ tới những chương trình mà các công cụ tìm kiếm thả ra, bò từ trang này sang trang khác trên internet. Giờ hãy hình dung một chương trình như thế bò xuyên qua chính thực tại, săn từng dấu vết của một ý niệm duy nhất. Và khi tìm thấy, việc của nó rất đơn giản: xóa sạch dấu vết ấy khỏi thực tại đồng thuận.

**NARRATOR:** And the mind has help. Section D, Secondary Computing: extra server power for side tasks. The proposal predicts what those functions will be. Self-optimization. Heuristic and metaheuristic analysis, which means rules of thumb for solving problems, and methods for choosing between those rules. Creativity simulations. And one more item, blacked out.
> Và bộ óc ấy có trợ thủ. Khu D, Điện toán Phụ: thêm sức mạnh máy chủ cho các việc phụ. Bản đề xuất dự đoán các chức năng đó gồm: tự tối ưu; phân tích heuristic và metaheuristic, tức các mẹo kinh nghiệm để giải bài toán và các phương pháp để chọn giữa những mẹo ấy; mô phỏng sáng tạo; và một mục nữa, bị bôi đen.

**NARRATOR:** So, a weapon that would improve itself, solve problems its own way, and simulate creativity. On a design document, that's just a list of features.
> Vậy là một vũ khí sẽ tự cải thiện, tự giải bài toán theo cách của nó, và mô phỏng sự sáng tạo. Trên một bản thiết kế, đó chỉ là một danh sách tính năng.

**NARRATOR:** But a mind can only find the target. Erasing it takes something that can act on reality. That's Section B.
> Nhưng một bộ óc chỉ tìm được mục tiêu. Muốn xoá nó thì cần một thứ tác động được lên thực tại. Đó là khu B.

**NARRATOR:** Section B is the Placeholder-Gears Ontokinetic Sink, or PH-GOS. It's designed as an enormous reality anchor, a machine that holds reality steady, and also as an interface with reality.
> Khu B là Placeholder-Gears Ontokinetic Sink, gọi tắt PH-GOS. Nó được thiết kế như một mỏ neo thực tại khổng lồ, tức một cỗ máy giữ thực tại ổn định, đồng thời là một giao diện với thực tại.

**NARRATOR:** The file never explains that name. But notice it carries two from that meeting. Placeholder. And Gears.
> Hồ sơ không bao giờ giải thích cái tên đó. Nhưng hãy để ý: nó mang hai cái tên từ cuộc họp kia. Placeholder. Và Gears.

**NARRATOR:** Its first job: read the universe. All of it. The sum quantum information of everything that exists, encoded in a format other machines can read. In other words, it turns the whole state of reality into data other systems can read, and respond to.
> Việc đầu tiên của nó: đọc vũ trụ. Toàn bộ. Tổng thông tin lượng tử của mọi thứ đang tồn tại, được mã hóa thành dạng mà các cỗ máy khác đọc được. Nói cách khác, nó biến toàn bộ trạng thái thực tại thành dữ liệu mà các hệ thống khác có thể đọc và phản ứng.

**NARRATOR:** Its second task is the one that makes it a weapon. The PH-GOS can be piloted to carry out localized reality-restructuring events. Based on its source data, it would directly edit what the proposal calls the narrative-space-time continuum. Not just space and time, but the story reality is telling.
> Nhiệm vụ thứ hai mới là thứ biến nó thành vũ khí. PH-GOS có thể được điều khiển để tạo ra những sự kiện tái cấu trúc thực tại cục bộ. Dựa trên dữ liệu nguồn của mình, nó sẽ trực tiếp sửa cái mà bản đề xuất gọi là "liên tục tường thuật – không gian – thời gian": không chỉ không gian và thời gian, mà cả câu chuyện mà thực tại đang kể.

**NARRATOR:** So the two sections work as a pair. A recognizes the target. B edits reality wherever the target is found. And together, they are meant to keep it from existing. Indefinitely.
> Như vậy, hai khu hoạt động thành một cặp. A nhận ra mục tiêu. B sửa thực tại ở bất cứ đâu tìm thấy mục tiêu. Và cùng nhau, chúng có nhiệm vụ giữ cho nó không tồn tại. Vô thời hạn.

**Điểm cần review:**
- Dữ liệu huấn luyện: nguồn ghi "all records of ███-███'s ███████████ ████████ and termination attempts". Lời dẫn giữ hai nhóm hồ sơ (một nhóm bị bôi đen + các lần thử tiêu diệt), không mở rộng thành "mọi hồ sơ", không đoán chữ bị che.
- Đây là **thiết kế dự định** ("will", "is designed", "can and will be piloted"). Lời dẫn dùng "would", "is meant to", không nói máy đã làm đúng như vậy.
- "Improves itself by repeating and refining its own work" diễn nghĩa "self-iterative"; ví von webcrawler/công cụ tìm kiếm là của người dẫn (ĐC). Theo Part E1.2, nhãn ĐC ghi ở đây, không nói thành lời trong lời kể (bản trước có câu "That's our comparison, not the file's", đã bỏ ở đợt rà chất văn).
- Câu "Not just space and time, but the story reality is telling" là giải nghĩa của người dẫn cho chữ "narrative" trong cụm; không thêm cơ chế.
- Câu về tên "Placeholder-Gears": bài không giải thích tên (lời dẫn giữ "The file never explains that name"). Nhân vật nguồn ghi "Place H. MD. PhD." / "PHMD" (L737) được dự án viết và đọc là Placeholder (quyết định user 2026-12-02), nên câu chỉ nêu hai cái tên theo đúng thứ tự trong tên khu, không nói "named after".
- Khu D được kể ngay sau khu A (bố cục phương án 2). Câu "On a design document, that's just a list of features" là ĐC, cố ý nhẹ; không báo trước chuyện máy tự trị ở File 2.

**Production notes:** Ảnh khu B đã có: `IMG-INTRO-05` (cột sink, ống kính). Khu A trong INTRO chưa có ảnh riêng; có thể dùng ảnh buồng ngầm `IMG-M04-01` hoặc thẻ chữ. Không dựng cảnh máy đang quét.

**Coverage:** II-A, II-D, II-B, TXT L878–884 và L890–892 (D chuyển lên, xem bản đồ thứ tự trình bày): đủ hai chức năng của A, dữ liệu huấn luyện, mục tiêu học (cấu trúc thông tin lượng tử của khái niệm nền), "ontokinetic webcrawler", phối hợp B, xóa khỏi thực tại đồng thuận; đủ D (năng lực máy chủ phụ; 4 chức năng dự đoán kể cả mục bị bôi); đủ hai vai của B (neo + giao diện), đọc/mã hóa thông tin lượng tử vũ trụ, cho hệ khác đọc và phản ứng, điều khiển được để tái cấu trúc cục bộ, sửa liên tục tường thuật – không gian – thời gian, phối hợp A giữ mục tiêu không tồn tại vô thời hạn.

## M14 — Nguồn điện, đôi mắt, phần có sẵn, và một khu không có lời giải thích

**Giải thích cảnh:** Tiếp tục kể theo chức năng. E: lò phản ứng kép riêng, vừa cấp điện cho máy vừa phụ thuộc vào máy. F: tháp hiệu chuẩn để quan sát, chẩn đoán. G và H: kho dữ liệu của Site-01 và lối thang máy, "các cấu trúc có sẵn". Khu C để cuối cùng: tên bị bôi đen, mô tả chỉ có "Self-explanatory"; người dẫn chỉ vào và hẹn quay lại (trả ở M17), không nói trước đây là lối nhân sự. Dòng danh sách đính kèm khép bản đề xuất. Không đồng nhất C với H.

**NARRATOR:** A machine like this needs power, and it brings its own. Section E, the Dual-Antifusion Reactor: an isolated power source built for the weapon, and dependent on it. The weapon needs the reactor. The reactor needs the weapon.
> Một cỗ máy như vậy cần nguồn điện, và nó mang theo nguồn của riêng mình. Khu E, Lò phản ứng Kép Phản-nhiệt hạch: một nguồn điện riêng biệt dành cho vũ khí, và phụ thuộc vào vũ khí. Vũ khí cần lò. Lò cần vũ khí.

**NARRATOR:** It has two cores. It manipulates an embedded antimatter drive to produce high-energy fusion reactions in pairs, both matter and antimatter. Then it neutralizes them, each at its peak of activity. The proposal goes no further into the physics than that.
> Lò có hai lõi. Nó điều khiển một động cơ phản vật chất gắn bên trong để tạo ra các phản ứng nhiệt hạch năng lượng cao theo từng cặp, cả vật chất lẫn phản vật chất, rồi trung hòa chúng, mỗi cặp ở đúng đỉnh hoạt động của nó. Bản đề xuất không đi sâu hơn vào phần vật lý.

**NARRATOR:** And someone has to watch it work. That's Section F, the Calibration Towers: the main observation and diagnostic facilities, where people would keep an eye on the machine and check that it was doing its job.
> Và phải có người theo dõi nó làm việc. Đó là khu F, các Tháp Hiệu chuẩn: cơ sở quan sát và chẩn đoán chính, nơi con người sẽ để mắt tới cỗ máy và kiểm tra nó có làm đúng việc không.

**NARRATOR:** Then two sections that were already there. Section G, the Site One Secure Database. Section H, Elevator Access. Neither gets a description of its own, just a shared note: "Pre-existing structures." They existed under Site One before the digging began.
> Rồi đến hai khu vốn đã có sẵn. Khu G, Kho Dữ liệu Bảo mật của Site-01. Khu H, Lối Thang máy. Không khu nào có mô tả riêng, chỉ một ghi chú chung: "Các cấu trúc có sẵn." Chúng đã nằm bên dưới Site-01 trước khi việc đào bắt đầu.

**NARRATOR:** That's seven of the eight. The last one is Section C. Its name is blacked out. [REDACTION SFX] And its entire description is one word: "Self-explanatory."
> Vậy là bảy trên tám khu. Khu cuối cùng là khu C. Tên của nó bị bôi đen. [REDACTION SFX] Và toàn bộ phần mô tả chỉ có một chữ: "Tự nó đã rõ."

**NARRATOR:** Notice that. Every other section is explained, or at least labelled. This one gets a blacked-out name and a word that explains nothing. Whoever wrote this assumed the reader would know. We don't. Hold on to Section C. We'll need it later.
> Hãy để ý chỗ đó. Mọi khu khác đều được giải thích, hoặc ít nhất được gắn nhãn. Khu này chỉ có một cái tên bị bôi đen và một chữ chẳng giải thích gì. Người viết cho rằng ai đọc cũng sẽ biết. Chúng ta thì không. Hãy giữ lấy khu C trong đầu. Lát nữa ta sẽ cần đến nó.

**NARRATOR:** One more line closes the proposal: "Find attached a list of relevant departments and research personnel." The file we have doesn't include that list.
> Một dòng nữa khép bản đề xuất: "Kèm theo là danh sách các phòng ban và nhân sự nghiên cứu liên quan." Hồ sơ chúng ta có không kèm danh sách đó.

**Điểm cần review:**
- "Notice that… We'll need it later" là B4/B5; lời hẹn được trả ở M17. Không nói C là lối vào cho người: đó là giả thuyết của báo cáo ở M17.
- Khu E: nguồn viết "generate high-energy fusion reactions between both matter and antimatter pairs, then neutralize them at their respective peak system activities". Câu tiếng Anh nguồn mơ hồ; lời dẫn bám sát chữ và nói rõ bản đề xuất không giải thích thêm. Không gọi đây là lò hạt nhân thường.
- "Pre-existing structures" trong nguồn đứng dưới khu H; lời dẫn áp cho cả G và H ("a shared note"), vì G không có mô tả riêng và chữ "structures" ở số nhiều. User xác nhận giữ cách này 2026-12-02.
- Khu C chuyển xuống cuối danh sách (bố cục phương án 2, user duyệt 2026-12-02); câu "That's seven of the eight" báo rõ đây là khu cuối trong cách kể, không nói bản đề xuất xếp như vậy.
- Câu về danh sách đính kèm: snapshot P1 không cung cấp danh sách; không tự viết thay.

**Production notes:** Ảnh khu đã có: `IMG-INTRO-02` (dữ liệu, G/D), `IMG-INTRO-03` (hai lò, E), `IMG-INTRO-04` (tháp, F), `IMG-INTRO-01` (thang máy, H). Khu C: **không có ảnh**; nền đen/thẻ chữ có vạch ẩn khớp cue. Không vẽ C như một hành lang người đi.

**Coverage:** II-E, II-F, II-GH, II-C, II-L, TXT L886–888 và L894–909 (thứ tự đổi, xem bản đồ thứ tự trình bày): đủ C (tên bị bôi, "Self-explanatory"), E (nguồn cô lập, phụ thuộc hai chiều, hai lõi, động cơ phản vật chất, nhiệt hạch theo cặp, trung hòa ở đỉnh), F (quan sát/chẩn đoán), G, H, "Pre-existing structures", danh sách đính kèm không có trong snapshot.

## M15 — Ngày 4/8/2021: hoàn tất

**Giải thích cảnh:** Dòng UPDATE cuối Addendum II. Người dẫn báo nhảy khoảng 15 năm (2006 → 2021). Hoàn tất ít sự cố, mọi hệ thống hoạt động, chuẩn bị kích hoạt trong 24 giờ. Checkpoint ngắn nối với điều đã biết từ File 1 (kích hoạt 5/8/2021 → sự kiện CK), không dựng cảnh kích hoạt. Chuyển sang báo cáo một tuần sau.

**NARRATOR:** Then one line, added at the bottom. It jumps fifteen years.
> Rồi một dòng, thêm vào cuối. Nó nhảy qua mười lăm năm.

**NARRATOR:** August the fourth, two thousand twenty-one. The sub-project has been completed with minimal incident. All systems are operational. Preparations are being made to activate the weapon within twenty-four hours.
> Ngày 4/8/2021. Tiểu dự án đã hoàn tất, ít sự cố. Mọi hệ thống đều hoạt động. Công tác chuẩn bị đang được tiến hành để kích hoạt vũ khí trong vòng 24 giờ.

**NARRATOR:** Eight months were planned for the digging. The whole project took fifteen years. The file doesn't say what filled them. It only says it ended with minimal incident.
> Kế hoạch dành tám tháng cho việc đào. Cả dự án thì mất mười lăm năm. Hồ sơ không nói những năm ấy có gì, chỉ nói nó kết thúc với ít sự cố.

**NARRATOR:** Okay. We already know the next day from the first file. On August the fifth, the weapon was activated, and reality was restructured. The target was erased, retroactively, along with its place in human thought. The machine kept running.
> Được rồi. Ngày hôm sau, chúng ta đã biết từ hồ sơ thứ nhất: ngày 5/8, vũ khí được kích hoạt và thực tại bị tái cấu trúc. Mục tiêu bị xóa một cách hồi tố, cùng vị trí của nó trong tư duy con người. Cỗ máy vẫn tiếp tục chạy.

**NARRATOR:** So the next document comes from the other side of that day. A week later, someone has to work out what the Foundation just did.
> Vậy tài liệu kế tiếp đến từ phía bên kia của ngày ấy. Một tuần sau, có người phải tìm hiểu xem Foundation vừa làm gì.

**Điểm cần review:**
- "Fifteen years": 02/08/2006 → 04/08/2021. Không dùng con số khác.
- Checkpoint chỉ nhắc lại F1D đã kể ở M04 (CK hồi tố, Noosphere, máy còn chạy); không thêm chi tiết kích hoạt.
- "A week later": báo cáo ghi 12/08/2021, sau kích hoạt 05/08 là 7 ngày.

**Production notes:** Thẻ "UPDATE 2021/08/04". Có thể để một khoảng im ngắn sau "All systems are operational." Không dựng nút bấm, đếm ngược hay cảnh kích hoạt.

**Coverage:** II-U, TXT L912: đủ ba ý (hoàn tất ít sự cố, mọi hệ hoạt động, chuẩn bị kích hoạt trong 24 giờ). Checkpoint F1D (đã kể ở M04) là ĐC nối, không phải nguồn mới.

## M16 — Ngày 12/8/2021: 177 hồ sơ, và một trình tự gen

**Giải thích cảnh:** Đổi tài liệu: báo cáo ban đầu của cuộc điều tra Drygioni 6820-A, do Giám đốc Charles Gears (Dự án ANTIKILL) viết. Đã xem 177 hồ sơ, còn 22.406. Mục thứ nhất: bản chất của đối tượng bị xóa. Ý đồ của ANTIKILL là loại bỏ mục tiêu ở mọi dạng, kể cả mọi sắp xếp dữ liệu có thể truyền nó đi; điều đó gợi rằng nó là một thực thể khái niệm, mâu thuẫn với các bản ghi thử tiêu diệt (hỏng nặng) nói về nó như một thực thể vật lý (như từ "body mass"). Kiểm tra bên trong nút trung tâm cho phép lập bản đồ một phần mẫu dữ liệu nó được huấn luyện để xóa; Phòng Sinh học Ngoài hành tinh (Xenobiology) xác nhận đây là một trình tự gen độc nhất, lai đặc điểm của ba giới Động vật, Thực vật, Nấm, có cấu trúc vô cơ, nổi bật nhất giống lớp Bò sát. Đây là lần đầu dấu bò sát được gieo. Ảnh trong nguồn có chú thích "1/215 trình tự gen của SCP-6820-A".

**NARRATOR:** August the twelfth, two thousand twenty-one. An investigation opens. Drygioni Protocol. Investigation 6820-A. Initial findings.
> Ngày 12/8/2021. Một cuộc điều tra bắt đầu. Giao thức Drygioni. Cuộc điều tra 6820-A. Phát hiện ban đầu.

**NARRATOR:** Drygioni, remember, marks something the Overseers are investigating. And the man writing this report is Director Charles Gears. Project ANTIKILL's director. The same Gears who sat at that table in two thousand six. Now he's investigating his own project.
> Drygioni, như đã nói, đánh dấu thứ đang bị Hội đồng Giám sát điều tra. Và người viết báo cáo là Giám đốc Charles Gears, giám đốc Dự án ANTIKILL. Chính Gears đã ngồi ở chiếc bàn ấy năm 2006. Giờ ông điều tra chính dự án của mình.

**NARRATOR:** At the top, two numbers. Documents reviewed: one hundred seventy-seven. Documents remaining: twenty-two thousand, four hundred and six. So everything that follows comes from less than one percent of the paperwork.
> Ở đầu báo cáo có hai con số. Số tài liệu đã xem: 177. Số tài liệu còn lại: 22.406. Vậy mọi điều sau đây đến từ chưa đầy một phần trăm giấy tờ.

**NARRATOR:** His first question is the obvious one. What, exactly, did they erase?
> Câu hỏi đầu tiên của ông là câu hỏi hiển nhiên nhất. Chính xác thì họ đã xóa cái gì?

**NARRATOR:** From the documents reviewed so far, ANTIKILL's intent is clear. It wanted the target gone in every form. That includes any arrangement of data that might carry the target and help it spread. Gears notes what that suggests: the target may have been a conceptual entity. Something that exists as an idea.
> Từ những tài liệu đã xem, ý đồ của ANTIKILL rất rõ: họ muốn mục tiêu biến mất dưới mọi hình thức, kể cả mọi cách sắp xếp dữ liệu có thể mang mục tiêu và giúp nó lan truyền. Gears ghi nhận điều đó gợi ý gì: mục tiêu có thể từng là một thực thể khái niệm, một thứ tồn tại như một ý niệm.

**NARRATOR:** But that contradicts the termination logs. They're heavily corrupted, but there are a lot of them, and they talk about the target as if it were physical. They often use the phrase "body mass."
> Nhưng điều đó mâu thuẫn với các bản ghi thử tiêu diệt. Chúng hỏng nặng, nhưng có rất nhiều, và chúng nói về mục tiêu như một thứ vật chất. Chúng thường dùng cụm "khối lượng cơ thể".

**NARRATOR:** An idea with a body. Which is exactly what Genevieve described in that meeting.
> Một ý niệm có cơ thể. Đó chính là điều Genevieve đã mô tả trong cuộc họp kia.

**NARRATOR:** Then the report goes inside the machine. Investigators inspected the weapon's central computing node, Section A. They were able to partially map the arrangement of data it was trained to eliminate, the very pattern it was built to recognize.
> Rồi báo cáo đi vào bên trong cỗ máy. Các điều tra viên đã kiểm tra nút tính toán trung tâm của vũ khí, khu A, và lập được bản đồ một phần của mẫu dữ liệu mà nó được huấn luyện để loại bỏ, chính cái mẫu nó được chế tạo để nhận ra.

**NARRATOR:** The Department of Xenobiology analyzed that pattern. Its analysis confirms that the pattern describes a genetic sequence. A unique one. It combines features of three kingdoms of life: animals, plants, and fungi. It contains several embedded structures that aren't organic at all. And its most prominent structures closely resemble one class of animal.
> Phòng Sinh học Ngoài hành tinh đã phân tích mẫu đó. Kết quả phân tích xác nhận mẫu này mô tả một trình tự gen. Một trình tự độc nhất. Nó kết hợp đặc điểm của ba giới sinh vật: động vật, thực vật và nấm. Nó chứa vài cấu trúc gắn bên trong hoàn toàn không phải hữu cơ. Và những cấu trúc nổi bật nhất của nó rất giống một lớp động vật.

**NARRATOR:** Reptiles.
> Bò sát.

**NARRATOR:** The report shows a piece of it. The caption reads: one two-hundred-fifteenth of SCP-6820-A's genetic sequence. A fragment, of something much larger.
> Báo cáo cho thấy một mảnh của nó. Chú thích ghi: 1/215 trình tự gen của SCP-6820-A. Một mảnh nhỏ, của một thứ lớn hơn nhiều.

**Điểm cần review:**
- "Less than one percent": 177 / (177 + 22.406) ≈ 0,78 %. ĐC, có thể bỏ.
- "Suggests… may have been" giữ mức gợi ý của báo cáo (NV của Gears), không kết luận.
- "Which is exactly what Genevieve described" là ĐC nối với M06–M07 (khái niệm có hiện thân), không phải lời Gears.
- "A fragment, of something much larger" là ĐC suy từ 1/215; không thêm dữ kiện.
- "Reptiles" là chữ của nguồn ("class Reptilia"), được tách thành một câu riêng để nhấn. Đây là chỗ đầu tiên được phép gieo bò sát theo outline; không nhắc SCP-682.
- Tên khu "Section A" được người dẫn thêm cho rõ ("central computing node" chính là khu A ở M13).
- Ảnh: nguồn có ảnh với chú thích; lời dẫn chỉ nói về chú thích, không mô tả nội dung ảnh (chưa kiểm ảnh/quyền).

**Production notes:** Thẻ "DRYGIONI PROTOCOL · INVESTIGATION 6820-A · 2021/08/12 · Dir. Charles Gears". Hai con số hiện như bộ đếm. Ảnh trình tự gen trong nguồn **chưa kiểm license**; tạm dùng hình trừu tượng hoặc thẻ chữ chú thích "1/215". Có thể để một nhịp im trước "Reptiles."

**Coverage:** III01, TXT L922–977: header (giao thức, mã điều tra, ngày, tác giả, dự án, loại báo cáo), 177/22.406, ITEMS OF INTEREST, chú thích ảnh 1/215, mục "the nature of the erased subject" đủ hai đoạn (ý đồ loại mọi dạng kể cả vector dữ liệu → gợi thực thể khái niệm → mâu thuẫn log hỏng nặng/"body mass"; kiểm nút trung tâm → bản đồ một phần → Xenobiology → ba giới + vô cơ + nổi bật Reptilia).

## M17 — Khu C biến mất

**Giải thích cảnh:** Ngay sau khi phân tích trên được công bố, một sự kiện tái cấu trúc thực tại cục bộ xảy ra: khu C không còn tồn tại, cũng không còn hồ sơ nào cho biết nó từng là gì. Hiện không có lối vào rõ ràng cho người vào máy, dù nhân sự hẳn đã vào nút trung tâm (và nhớ là đã vào) để phân tích; vì thế báo cáo đặt giả thuyết khu C là một dạng lối vào cho nhân viên. Lý do bị xóa vẫn chưa rõ. Đây là chỗ trả lời hẹn ở M14.

**NARRATOR:** And then, the report says, immediately after this analysis was published, a localized reality-restructuring event occurred.
> Rồi, báo cáo viết, ngay sau khi phân tích này được công bố, một sự kiện tái cấu trúc thực tại cục bộ đã xảy ra.

**NARRATOR:** Section C of ANTIKILL Facility A no longer exists. Nor does any record of what it may have been.
> Khu C của Cơ sở ANTIKILL A không còn tồn tại. Cũng không còn bất kỳ hồ sơ nào về việc nó từng có thể là gì.

**NARRATOR:** That's the section we flagged. Blacked-out name, "self-explanatory." Now even the people who built the facility can't explain it.
> Đó chính là khu chúng ta đã đánh dấu: tên bị bôi đen, "tự nó đã rõ". Giờ thì ngay cả những người xây cơ sở cũng không giải thích được nó.

**NARRATOR:** But there's a clue in what's missing. Right now, there is no clear way for a person to get into SCP-6820. And yet people must have got in. Investigators entered the central node to inspect it, and they remember entering. So the report's hypothesis is this: Section C was some kind of staff access to the chamber.
> Nhưng có một manh mối nằm trong chính thứ bị thiếu. Hiện giờ không có lối nào rõ ràng để con người vào được SCP-6820. Vậy mà người ta chắc chắn đã vào: các điều tra viên đã vào nút trung tâm để kiểm tra, và họ nhớ là đã vào. Nên giả thuyết của báo cáo là: khu C từng là một dạng lối vào cho nhân viên đến căn buồng.

**NARRATOR:** A hypothesis, nothing more. And the report is just as plain about the rest: the reasons for the erasure remain unclear.
> Chỉ là giả thuyết, không hơn. Và báo cáo cũng nói thẳng như vậy về phần còn lại: lý do của việc xóa vẫn chưa rõ.

**Điểm cần review:**
- Nguồn dùng "AKF-A-C"; lời dẫn nói đầy đủ "Section C of ANTIKILL Facility A".
- "Immediately following the publishing of this analysis" được giữ đúng trình tự (phân tích → công bố → sự kiện). Không nói máy cố ý làm vậy; nghi vấn đó thuộc lời Gears ở M19.
- "Even the people who built the facility can't explain it" là ĐC, dựa trên câu "nor does any record of what it may have been".
- Câu "must have entered (and recall entering)" được kể đủ cả hai vế: suy luận (must have) và ký ức (recall).

**Production notes:** Không có ảnh khu C. Có thể dùng nền đen, rồi cue tái cấu trúc ngắn (chọn sau, không dùng tiếng gầm). Thẻ chữ "AKF-A-C: NO LONGER EXISTS".

**Coverage:** III02, TXT L979: đủ (công bố → sự kiện tái cấu trúc cục bộ → C và hồ sơ của nó biến mất → không lối vào rõ → nhân sự phải từng vào và nhớ đã vào → giả thuyết lối nhân sự → lý do chưa rõ).

## M18 — Vì sao họ dồn sức đến thế, và vì sao họ ghét nó

**Giải thích cảnh:** Mục thứ hai của báo cáo: động cơ vô hiệu hóa và nguồn lực chi quá mức. Foundation có nguyên tắc quản thúc chứ không tiêu diệt; chỉ huỷ khi thật sự cần thiết hoặc không có vấn đề đạo đức. Việc kiên trì với ANTIKILL là bất thường và cho thấy mục tiêu là mối đe dọa hàng đầu, vì nó được dành nhiều nguồn lực hơn bất kỳ dị thể đơn lẻ nào (hay vật nào khác), và phần lớn chi cho các lần thử tiêu diệt. Nhưng không có bằng chứng mối đe dọa là sắp xảy ra: dự án kéo dài gần cả thế kỷ, nên nếu có mối đe dọa tồn vong/tổ chức thì nó chưa thể xảy ra trước khi bị xóa. Giả thuyết khác: hiệu ứng memetic/cưỡng bức khiến nhân sự muốn tiêu diệt nó, nhưng khó có chuyện một hiệu ứng mạnh như vậy không bị phát hiện suốt nhiều thập kỷ. Mục thứ ba: động cơ của lòng căm ghét vô điều kiện và phổ quát: KHÔNG KẾT LUẬN.

**NARRATOR:** Then Gears turns to motive. Why kill this target at all? And why spend so much trying?
> Rồi Gears chuyển sang động cơ. Vì sao lại phải giết mục tiêu này? Và vì sao lại tốn nhiều đến thế để thử?

**NARRATOR:** Gears starts from the rules. The Foundation runs on strict protocols, and one of them is to contain anomalies, not eradicate them. Decommissioning, meaning destroying an anomaly, is reserved for two situations. When it's absolutely necessary. Or when it raises no ethical problems at all.
> Gears bắt đầu từ luật lệ. Foundation vận hành theo các giao thức nghiêm ngặt, và một trong số đó là quản thúc dị thường chứ không tiêu diệt chúng. Việc huỷ bỏ, tức phá hủy một dị thể, chỉ dành cho hai trường hợp: khi thật sự cần thiết, hoặc khi nó hoàn toàn không gây vấn đề đạo đức nào.

**NARRATOR:** So ANTIKILL doesn't fit. Its persistence is out of character for the Foundation. And the money points the same way. More resources went into this target than into any other single anomaly, or anything else. The vast majority of those funds were spent on termination attempts. By that measure, the target must have been a prime threat to the Foundation's directives.
> Vậy là ANTIKILL không khớp. Sự kiên trì của nó không giống tính cách Foundation. Và tiền bạc cũng chỉ về cùng một hướng: mục tiêu này được dồn nhiều nguồn lực hơn bất kỳ dị thể đơn lẻ nào, hay bất cứ thứ gì khác. Phần lớn số tiền đó được chi cho các lần thử tiêu diệt. Theo thước đo ấy, mục tiêu hẳn phải là mối đe dọa hàng đầu đối với các chỉ thị của Foundation.

**NARRATOR:** And yet, Gears writes, there's no evidence the threat was imminent. In fact, the project ran for most of the past century. If the target had posed an existential threat, or a threat to the organization, that threat could not yet have happened before the target was erased.
> Thế nhưng, Gears viết, không có bằng chứng mối đe dọa ấy là sắp xảy ra. Thậm chí, dự án đã kéo dài gần suốt thế kỷ qua. Nếu mục tiêu từng là mối đe dọa tồn vong, hay mối đe dọa với tổ chức, thì mối đe dọa đó chưa thể xảy ra trước khi mục tiêu bị xóa.

**NARRATOR:** So he offers an alternative. Maybe the target had a memetic effect, or some other compulsion, that pushed Foundation personnel to destroy it. Put simply: maybe the urge to kill it came from the target itself. But he doesn't find that likely either. An effect that drastic, going unnoticed for several decades? Unlikely.
> Nên ông đưa ra một khả năng khác: có thể mục tiêu có một hiệu ứng memetic, hoặc một kiểu cưỡng bức nào đó, thúc đẩy nhân sự Foundation tiêu diệt nó. Nói đơn giản: có thể chính mục tiêu gieo vào họ ham muốn giết nó. Nhưng ông cũng không thấy khả năng này đáng tin. Một hiệu ứng mạnh đến vậy mà không bị phát hiện suốt nhiều thập kỷ? Khó xảy ra.

**NARRATOR:** Which leaves the last question on his list. Why did everyone hate it? Unconditionally. Universally.
> Vậy là còn câu hỏi cuối cùng trong danh sách của ông. Vì sao mọi người đều căm ghét nó? Vô điều kiện. Phổ quát.

**NARRATOR:** The report's answer is one word. Inconclusive.
> Câu trả lời của báo cáo chỉ có một chữ. Không kết luận được.

**Điểm cần review:**
- "Why kill this target at all?" diễn "motives for neutralization": trong ngữ cảnh báo cáo (decommissioning, eradicate), vô hiệu hoá ở đây là tiêu diệt. "Unconditionally. Universally." giữ hai chữ của tiêu đề nguồn L990.
- Hai nhánh lý do được tách đúng thứ tự nguồn: (1) quy tắc + nguồn lực → mối đe dọa hàng đầu; (2) "And, yet" không có bằng chứng đe dọa cận kề + lập luận thế kỷ; rồi (3) giả thuyết memetic và đánh giá "unlikely".
- "Put simply: maybe the urge to kill it came from the target itself" là B2 diễn nghĩa "memetic or otherwise compulsory effect"; không mạnh hơn nguồn.
- "Decommissioning, meaning destroying an anomaly": diễn nghĩa theo ngữ cảnh câu nguồn ("contain, not eradicate"). Chưa kiểm guide riêng cho từ này (CX về định nghĩa chính thức).
- Mục thứ ba trong nguồn là tiêu đề cộng một chữ "INCONCLUSIVE"; lời dẫn đọc tiêu đề như một câu.

**Production notes:** Thẻ chữ ba mục báo cáo hiện lần lượt; chữ "INCONCLUSIVE" đứng riêng. Có thể giữ im khoảng một giây sau "Inconclusive."

**Coverage:** III03, TXT L982–993: đủ (giao thức contain/eradicate; hai điều kiện decommission; kiên trì bất thường; nguồn lực nhiều nhất, phần lớn cho thử tiêu diệt → mối đe dọa hàng đầu; không bằng chứng cận kề; lập luận gần một thế kỷ; giả thuyết memetic/cưỡng bức + "unlikely"; mục hận thù INCONCLUSIVE).

## M19 — Ghi chú của Gears

**Giải thích cảnh:** Phần NOTES cuối báo cáo, Gears viết ở ngôi thứ nhất. Loại 1: ROLE_GEARS đọc **nguyên văn** toàn khối L999–1007 (bỏ nhãn tiêu đề "NOTES:"), tách dòng ở ranh câu/đoạn. Narrator chỉ dẫn vào và khép lại, không chen giữa. Nội dung: ông vẫn nhớ toàn bộ công việc nhưng không nhớ nội dung; chỉ còn quan hệ cảm xúc (ghê tởm) mà mọi nhân sự đều có; cảm giác không tan, không thỏa mãn; nghi bị thao túng (máy có thể tự tạo ra mình cùng mọi ký ức, bịa ra -A để đánh lạc hướng; xóa lối vào ngay sau khi thông tin quan trọng được công bố; nhưng nghiên cứu còn nguyên lại mâu thuẫn); kết luận không thể tin cỗ máy; kiến nghị huỷ ngay.

**NARRATOR:** Below the findings, Gears adds a section of notes. Here the report stops being a report. He writes them himself, in the first person.
> Bên dưới các phát hiện, Gears thêm một phần ghi chú. Ở đây báo cáo thôi là báo cáo. Ông tự viết phần này, ở ngôi thứ nhất.

**ROLE_GEARS:** As former Project ANTIKILL Director, I feel obligated to share my anecdotal experience regarding this deeply confusing situation.
> Với tư cách cựu Giám đốc Dự án ANTIKILL, tôi thấy mình có bổn phận chia sẻ trải nghiệm cá nhân về tình huống vô cùng khó hiểu này.

**ROLE_GEARS:** To be clear: I retain all memories of working on the project, insofar as I can discern. I have grown rather accustomed to horrifying phenomena over my lengthy tenure with the Foundation, yet I distinctly recall an intense reaction to… something, on levels both administrative and personal.
> Nói cho rõ: tôi vẫn giữ mọi ký ức về quãng thời gian làm dự án, trong chừng mực tôi có thể nhận biết. Qua nhiệm kỳ dài ở Foundation, tôi đã khá quen với những hiện tượng kinh hoàng, vậy mà tôi vẫn nhớ rõ một phản ứng dữ dội trước… một thứ gì đó, cả ở cấp hành chính lẫn cá nhân.

**ROLE_GEARS:** I recall my presence and involvement in drafting relevant documents, submitting and approving termination attempt requests, organizing increasingly involved projects, and yet, I know not the content of these events; hardly any information which would distinguish SCP-6820-A from any other item or entity has persisted, and none of it is in my head.
> Tôi nhớ mình có mặt và tham gia soạn các tài liệu liên quan, nộp và duyệt các yêu cầu thử tiêu diệt, tổ chức những dự án ngày càng phức tạp, vậy mà tôi không biết nội dung của những sự việc ấy; hầu như không còn thông tin nào giúp phân biệt SCP-6820-A với bất kỳ vật thể hay thực thể nào khác, và trong đầu tôi không còn chút nào.

**ROLE_GEARS:** Strikingly, all I can recall of the subject is my emotional relationship to it, which is apparently shared by all other ANTIKILL personnel: SCP-6820-A was universally perceived as loathsome, directly prejudicial to life, and "disgusting".
> Điều đáng chú ý là tất cả những gì tôi nhớ được về đối tượng chỉ là mối quan hệ cảm xúc của tôi với nó, và có vẻ mọi nhân sự ANTIKILL khác cũng vậy: SCP-6820-A bị tất cả coi là đáng ghê tởm, trực tiếp gây hại cho sự sống, và "kinh tởm".

**ROLE_GEARS:** Whatever it was, I detested it, as did my peers and, as it seems, all whom it came into contact with. Despite its erasure, these feelings have not dissipated, nor have I felt satisfaction in our "defeat" of SCP-6820-A.
> Dù nó là gì, tôi căm ghét nó, đồng nghiệp tôi cũng vậy, và có vẻ là tất cả những ai từng tiếp xúc với nó. Dù nó đã bị xóa, những cảm giác ấy vẫn chưa tan, và tôi cũng chẳng thấy thỏa mãn gì với việc chúng ta "đánh bại" SCP-6820-A.

**ROLE_GEARS:** Instead, I am wary that we have been manipulated — it is entirely possible that SCP-6820 brought itself into existence, along with all related memories, during its initial reality-restructuring event, and manufactured the supposed existence (and subsequent non-existence) of SCP-6820-A to distract us.
> Thay vào đó, tôi e rằng chúng ta đã bị thao túng: hoàn toàn có thể SCP-6820 đã tự đưa chính nó vào tồn tại, cùng mọi ký ức liên quan, trong sự kiện tái cấu trúc thực tại đầu tiên của nó, rồi bịa ra sự tồn tại được cho là có (và sự không-tồn-tại sau đó) của SCP-6820-A để đánh lạc hướng chúng ta.

**ROLE_GEARS:** It appears to have erased the access shaft to its chamber, limiting research and investigation of its components, immediately following the publishing of information vital to the nature of SCP-6820-A.
> Có vẻ nó đã xóa đường hầm dẫn vào căn buồng của nó, hạn chế việc nghiên cứu và điều tra các bộ phận của nó, ngay sau khi thông tin then chốt về bản chất của SCP-6820-A được công bố.

**ROLE_GEARS:** This could be excused as it fulfilling its function, keeping SCP-6820-A excluded from the Noösphere — though, the fact that our research is still intact is contradictory to this.
> Có thể bào chữa rằng nó chỉ đang làm đúng chức năng, giữ SCP-6820-A bị loại khỏi trí quyển; nhưng việc nghiên cứu của chúng ta vẫn còn nguyên lại mâu thuẫn với điều đó.

**ROLE_GEARS:** Given that our dedication to such a project as ANTIKILL does not "add up", as it were, I am inclined to believe that we cannot trust the intelligent, omniscient, omnipotent paraweapon beneath the Foundation's central administrative facilities.
> Bởi sự tận tụy của chúng ta với một dự án như ANTIKILL, nói sao nhỉ, "không hợp lý", tôi nghiêng về việc tin rằng chúng ta không thể tin tưởng thứ vũ khí siêu nhiên thông minh, toàn tri, toàn năng nằm bên dưới cơ sở hành chính trung tâm của Foundation.

**ROLE_GEARS:** Recommending immediate decommissioning of SCP-6820, by any means necessary.
> Kiến nghị huỷ bỏ SCP-6820 ngay lập tức, bằng mọi biện pháp cần thiết.

**NARRATOR:** Not the target, this time. The weapon. The man who ran the project to erase SCP-6820-A is now asking for the machine itself to be destroyed, by any means necessary.
> Lần này không phải mục tiêu. Mà là vũ khí. Người từng điều hành dự án xóa SCP-6820-A giờ yêu cầu phá hủy chính cỗ máy, bằng mọi biện pháp cần thiết.

**NARRATOR:** Notice what Gears has done. He has put two explanations on the table. Maybe the machine invented its own target. Or maybe it is just doing its job. He admits the evidence doesn't settle it. What he's sure of is how he feels about something he can no longer remember.
> Hãy để ý điều Gears vừa làm. Ông đặt lên bàn hai cách giải thích: có thể cỗ máy đã tự bịa ra mục tiêu của nó, hoặc có thể nó chỉ đang làm đúng việc của mình. Ông thừa nhận bằng chứng chưa phân định được. Điều ông chắc chắn là cảm giác của mình về một thứ mà ông không còn nhớ.

**NARRATOR:** That's where the first file ends. The people who built the weapon now want it destroyed. The second file is what they found when they looked closer.
> Hồ sơ thứ nhất kết thúc ở đó. Những người chế tạo vũ khí giờ muốn phá hủy nó. Hồ sơ thứ hai là những gì họ tìm thấy khi nhìn kỹ hơn.

**Điểm cần review:**
- **Nhãn "NOTES:" không đọc** (user đồng ý 2026-12-02). Nguồn L999 bắt đầu "NOTES: As former…". "NOTES:" là tiêu đề mục của báo cáo, không phải lời Gears; bỏ nó nằm ngoài danh sách thay đổi kỹ thuật, nên đã hỏi và được duyệt. Người dẫn thay chức năng tiêu đề bằng câu "Gears adds a section of notes".
- Mọi lượt khác nguyên văn L999–1007, kể cả dấu "…" sau "reaction to", dấu ngoặc kép quanh "disgusting", "defeat", "add up", dấu gạch dài và câu kiến nghị không có chủ ngữ. Tách thành 9 dòng tại ranh đoạn/câu; không gộp, không cắt, không đổi thứ tự.
- "Noösphere" có dấu tách âm như nguồn; phát âm "noh-uh-sfeer" thuộc bước voice (pronunciation), không sửa chữ.
- Câu người dẫn "Maybe the machine invented its own target. Or maybe it is just doing its job." chỉ nhắc lại hai giả thuyết **sau khi** Gears nói xong, ở mức ông nói (B10). Không chọn đáp án.
- Câu kết không đọc header File 2, không nói nội dung của nó. "The second file is what they found when they looked closer" chỉ báo có tài liệu tiếp theo; không hứa một tiết lộ cụ thể.

**Production notes:** Giọng Gears như ở P01 (đã duyệt), đọc như người đang viết báo cáo: mệt, cẩn trọng, có chút tự giễu ở "as it were". Khoảng lặng ngắn ở "an intense reaction to… something". Sau dòng kiến nghị: im khoảng 1,5 giây trước câu khép của người dẫn. Kết phần: nền hồ sơ, có thể đen khoảng 2 giây; không CTA. Nếu ráp liền P03, đây là ranh chuyển tài liệu sang "FILE 2/2".

**Coverage:** III04, TXT L999–1007, nguyên văn trọn khối (trừ nhãn "NOTES:"); END ADDENDUM L1010. Đủ: nhớ việc nhưng không nhớ nội dung; chỉ còn quan hệ cảm xúc, chung cho mọi nhân sự; ghê tởm, gây hại sự sống, "disgusting"; cảm giác không tan, không thỏa mãn; nghi bị thao túng (tự tạo ra mình và ký ức, bịa -A để đánh lạc hướng); xóa đường hầm ngay sau công bố; có thể biện hộ là đúng chức năng nhưng nghiên cứu còn nguyên là phản chứng; không thể tin máy; kiến nghị huỷ.

---

## Bảng phủ nguồn

| Đơn vị nguồn | TXT | Cảnh | Trạng thái |
|---|---|---|---|
| II header + PURPOSE + ABSTRACT | L832–862 | M11 | Đủ; ba mã phép thử không đọc (quyết định user) |
| II METHOD + chú thích sơ đồ | L865–873 | M12 | Đủ |
| II Section A, D, B | L878–884, L890–892 | M13 | Đủ (D chuyển lên) |
| II Section E, F, G, H, C + đính kèm | L886–888, L894–909 | M14 | Đủ (C chuyển xuống cuối); danh sách đính kèm không có trong snapshot |
| II UPDATE 2021/08/04 | L912 | M15 | Đủ |
| III header, số liệu, chú thích ảnh, mục 1 | L922–977 | M16 | Đủ |
| III mục 1, đoạn khu C | L979 | M17 | Đủ |
| III mục 2, mục 3 | L982–993 | M18 | Đủ |
| III NOTES | L999–1007 | M19 | Nguyên văn trừ nhãn "NOTES:" (user duyệt) |

Không có omission vật chất. Những chỗ lời dẫn thêm (so sánh bể bơi, "less than one percent", ví von webcrawler, nối với Genevieve) đều là ĐC và được ghi ở "Điểm cần review" của từng cảnh.

## Sổ thuật ngữ — dùng trong phần 2

| Thuật ngữ | Nguồn kiểm | Cách dùng |
|---|---|---|
| Ontokinetic | `notes.md` §7 (glossary G5, kiểm phiên trước); II-A/II-B | "Reality-bending"; không thêm hệ phân hạng |
| PH-GOS / reality anchor | `notes.md` §7; II-B | Thiết kế riêng của bài: neo + giao diện thực tại; không đổi thành thiết bị neo phổ thông |
| Noösphere | P1 footnote File 2; G5 (qua `notes.md`) | Trong lời Gears giữ chữ nguồn; nghĩa đã giải ở P01 |
| Drygioni | Footnote File 1; G3 (qua `notes.md`) | Đối tượng được Hội đồng Giám sát điều tra; nhắc lại ngắn |
| Groups of interest | Ngữ cảnh II01 | Các tổ chức khác biết về dị thường; **chưa kiểm guide riêng phiên này** |
| Decommissioning | Ngữ cảnh III03 | Phá hủy dị thể; **chưa kiểm guide riêng** |
| Heuristic / metaheuristic | Nghĩa thông thường (ngoài SCP) | Mẹo kinh nghiệm / phương pháp chọn giữa các mẹo |

## Bảng phút cộng dồn (ước lượng 150 từ/phút, chỉ lời nói)

Số từ do `check_overlap.py` đếm trên lời EN của từng cảnh. Chỉ để lên lịch thu/dựng, không phải quota; tốc độ voice thật (orbit) sẽ khác.

| Cảnh | Từ | Phút cộng dồn |
|---|---|---|
| M11 | 203 | 1,4 |
| M12 | 166 | 2,5 |
| M13 | 466 | 5,6 |
| M14 | 247 | 7,2 |
| M15 | 132 | 8,1 |
| M16 | 312 | 10,2 |
| M17 | 132 | 11,1 |
| M18 | 246 | 12,7 |
| M19 | 471 | 15,8 |

Tổng 2.424 từ, **khoảng 16 phút** (sau đợt rà chất văn). Không cắt gì để kéo về con số ước lượng cũ.

## Gates sau khi soạn — QA và originality

| Kiểm | Kết quả |
|---|---|
| Nguyên văn loại 1 (M19) | `check_dialogue.py` **exit 0**: 1 lượt (9 dòng script nối lại) khớp nguyên văn. Báo cáo: `part02-dialogue-check-M19.md`. **Giới hạn:** khối NOTES trong P1 không có nhãn người nói, và dòng L1001 bắt đầu bằng "To be clear:" (công cụ sẽ hiểu nhầm là tên người nói). Vì vậy công cụ chạy trên một **bản sao** của P1 trong scratchpad, chỉ khác là thêm "Dir. Gears: " vào đầu mỗi đoạn L999–1007 và bỏ nhãn "NOTES: " ở L999. Đã diff bản sao với P1: chỉ khác đúng các nhãn đó. Công cụ không kiểm chữ nghiêng |
| Trùng lặp với nguồn thứ cấp | `check_overlap.py` **exit 0** ở lần chạy cuối (`part02-overlap-report.txt`). Lần 1 exit 1, một cụm "in mind it comes back" trùng **khung mẫu của dự án** trong `NARRATOR_MOVES_EN.md`, không phải nguồn thứ cấp; đã đổi cách nói. Chỉ là kiểm từ vựng |
| Đọc tay | Sửa 2 chỗ lệch nguồn: M13 dữ liệu huấn luyện (trước viết "mọi hồ sơ về mục tiêu", nguồn là hồ sơ một nhóm bị bôi đen + các lần thử tiêu diệt); M16 bỏ hành động tự thêm "chuyển mẫu cho Xenobiology" (nguồn chỉ ghi "analysis by the Department of Xenobiology confirms"). Đã kiểm lại: Genevieve đúng là người triệu tập cuộc họp (FOREWORD L733) |
| Chất văn (rà 2026-12-02) | 20 câu sửa theo `part02-style-pass.md` (user duyệt) + 1 sửa phát sinh (bỏ lặp "one week" ở M16). `check_dialogue` M19 exit 0. `check_overlap` exit 1: 7 cụm trùng đều là câu của chính P02 được trích làm ví dụ trong `NARRATOR_MOVES_EN.md` Part E (trùng vòng tròn với tài liệu nội bộ); 0 trùng với inbox/Reddit. Ghi trong `part02-overlap-report.txt` |
| Bố cục (sau phương án 2) | `check_overlap.py` exit 0 và `check_dialogue.py` exit 0 chạy lại sau khi sửa (có thêm `SOURCE_DIGEST.md` vào danh sách so) |
| Gieo/trả (skill bước 5.3) | Theo digest §6: gieo trung tính 50 triệu m³ (M12), GoI (M12), khu D (M13), khu E phụ thuộc (M14), khu G, H (M14), PH-GOS và tên của nó (M13); gieo rõ bò sát (M16); chỉ vào + hẹn khu C (M14) → trả M17; giữ nguyên văn "disgusting" (M19); giữ giả thuyết Gears (M19). Không lộ File 2, IV, V, VI, tệp cuối; không nhắc O5-8, 682, HCl |
| Ý và cấu trúc | Không mở nguồn thứ cấp khi viết. Thứ tự cảnh theo thứ tự P1; không đổi thứ tự bằng chứng |
| Chưa kiểm | Chưa đọc to ở tốc độ voice thật; ảnh trình tự gen và sơ đồ AKF-A chưa kiểm license/chưa render; "groups of interest", "decommissioning" chưa kiểm guide riêng |

### Những điểm user cần review

Đã trả lời 2026-12-02: (1) không đọc nhãn "NOTES:", **đồng ý**; (2) "Pre-existing structures" giữ cho G và H; (3) giữ các câu ĐC (bể bơi, "less than one percent", nối với Genevieve); (4) giữ checkpoint nhỏ ở M15; bố cục phương án 2; thêm câu về tên Placeholder-Gears.

Còn chờ: user review toàn bản sau khi sửa bố cục.
