# SCP-6820 P03 — hiểu toàn bộ SCP, thiết kế bố cục, phân loại thoại

Ngày 2026-12-04. Theo skill `scp-script-writer` bước 1–3 và `production/STRUCTURE_DESIGN.md`.
Phạm vi đề xuất: **M20–M24 = FILE 2/2** (header, thủ tục, mô tả; TXT L1021–1198), phần E của `outline.md`. Dừng ngay trước ADDENDUM 6820.IV (L1207).
Trạng thái: **user duyệt 2026-12-04**: phương án 1; QĐ1 = narrator đọc ghi chú đỏ, dòng riêng sau RAGE-STATE, hiệu ứng giọng CapCut + glitch đỏ kèm chữ (biến thể của B); QĐ2 A; QĐ3 A; thêm yêu cầu kể gọn phần hành chính, trích nguyên văn chỗ quan trọng, chuyển tiếp liền mạch. Bản nháp: `part03-review.md`.

## 1. Đường đọc (bước 1)

**Đường A**, trong phiên này:

- P1 TXT `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`: đọc mọi dòng có chữ L1–102, **L377–1720** (NOTICE → File 1 → I → II → III → File 2 → IV → V → VI → tệp cuối và log → điều hướng series) và L1720–1860 (license, NOTE mượn từ SCP-682, code chữ ẩn từ SCP-5251). L103–376 là menu wiki (92 dòng, đã xác nhận ở phiên lập digest; phiên này không đọc lại).
- HTML: L160–235 (CSS `.lizard`, `.no`), L600–680 (CSS phụ), **L5990–6085** (header File 2, thủ tục, chú thích ảnh, mô tả, 5 ghi chú đỏ H01–H05), và grep các ghi chú đỏ còn lại (L6094–6245).
- Toàn bộ `research/SCP-6820/SOURCE_DIGEST.md`; `outline.md` toàn bộ; `notes.md` mục File 2, mục 5 (13 ghi chú đỏ), các dòng thuật ngữ §7 (Apollyon, Amida, Critical, memeplex, Class IX). **Không mở** §8 (bảng nhận định Reddit), `inbox/`, `sources/reddit/`, declass.
- Đã đọc: AGENTS, EDITORIAL_CONTRACT, DIALOGUE_HANDLING, STRUCTURE_DESIGN, knowledge/README, STYLE_SYNTHESIS, CORPUS_REGISTER, episodes/ADMONITION, EPISODE_BRIEF (§1, §3–6), `part02-structure.md`, `part02-review.md` (header và M19 → kết), P01 M02–M04 (lời người dẫn).
- **Sẽ đọc khi viết** (sau khi duyệt): `NARRATOR_MOVES_EN.md` (Part E), `templates/NARRATIVE_RETELLING.md`, skill `scp-english-narration` (EXEMPLARS, TTS_NOTES), các đoạn corpus nêu ở mục 7.

### Hai chỗ digest cần lưu ý (đã đối chiếu nguồn)

- Digest gọi câu "When perceived at the correct angle… It must be destroyed." là **chữ ẩn**. Trong HTML snapshot (L6080–6082) câu này **không** nằm trong class ẩn: nó hiện ra, giãn khoảng trắng bất thường, ba tính từ và câu cuối đặt font máy chữ (`<tt>`), câu cuối căn phải. Bài có dùng code chữ ẩn của SCP-5251 (L1817) nhưng phiên này chưa xác định nó nằm ở đâu và chưa xem trang render. Kịch bản sẽ mô tả nó là "câu lạ chen vào", không nói "chữ ẩn".
- Header File 2 **không có** hàng Site / Project Leads / Research Heads như File 1 (HTML L6023–6050 chuyển thẳng từ ô phân loại sang thủ tục). Đây là một vắng mặt, không phải một câu của hồ sơ (xem quyết định 3).

## 2. Tự tóm (bước 1.3, lời của tôi)

- **SCP này là gì:** SCP-6820 là vũ khí Foundation tự chế để xoá -A. Theo essophysics, -A là một khái niệm có hiện thân; đẩy khái niệm ra khỏi tư duy con người thì hiện thân giết được. Khu A (AI) học cấu trúc khái niệm, khu B (PH-GOS) sửa thực tại để xoá nó. Kích hoạt 5/8/2021: -A bị xoá hồi tố khỏi thực tại và trí nhớ, chỉ còn lòng căm ghét.
- **Cú lật và lúc hồ sơ tiết lộ:** chính ở P03. File 2 nói thẳng: máy thông minh hơn người nên một phần nằm ngoài Noösphere, và vì thế bị -A làm hỏng một phần; máy giờ là thứ phải huỷ. -A được định nghĩa lần đầu: một memeplex đặc xoay quanh căm ghét, mô tả chính xác ranh giới sống/chết. Cú lật kế tiếp (IV01: máy luôn là O5-8), giải thích bản sao trong bộ nhớ (V), và -A hoàn nguyên thành sinh vật "Perfect" (VI, tệp cuối) nằm **sau** P03.
- **Người nghe vào P03 đã biết:** vũ khí, mục tiêu, kích hoạt 2021; năm câu hỏi điều tra; lý thuyết hiện thân; bản thiết kế A–H; 15 năm xây; báo cáo Gears: trình tự gen lai ba giới, nổi bật bò sát; khu C biến mất ngay sau công bố; động cơ không lý giải được; căm ghét còn nguyên; Gears nghi máy và đề nghị huỷ. P02 kết: "The second file is what they found when they looked closer."
- **Rời P03 phải biết:** Foundation đã chuyển sang chống lại chính cỗ máy (OVERKILL, 13 sink, chưa có cách nào ngoài gây hỏng tạm, dự báo tối đa 18 tuần, quy trình ngập axit khi sink sụp); máy là AI siêu trí tuệ tự trị, có PH-GOS riêng; nó nghĩ vượt người nên chạm tới -A ở ngoài tư duy người; -A là gì (memeplex, năm thành phần); vì sao xưa nay không giết được (không sống cũng không chết); RAGE-STATE là gì; hồ sơ bắt đầu bị chen chữ lạ.
- **P03 phải gieo:** RAGE-STATE (→ IV02, IV05, V); 13 sink (→ IV02 bốn sink bị kéo xuống, V chín sink hỏng); axit HCl hai lần, trong thủ tục và trong memeplex (→ IV05, E01, E03); "adaptiveness"/thích nghi tạm (→ IV, V "adaptation-meme"); hạn chế người biết OVERKILL (→ V O5-3 "only some of us get to know"); "largest human-comprehensible cross-section" (→ IV03 "elude human conception"); 5 ghi chú đỏ đầu tiên (→ IV02 giải cơ chế footnote). Giữ trung tính: backup ngoài vũ trụ Delta, đảo entropy cục bộ.
- **P03 trả:** I04 "only partially intersect with the Noösphere" / "As far as we understand it" (Genevieve) → máy chạm -A ngoài Noösphere; II-D tự tối ưu, mô phỏng sáng tạo → "creative solutions and adaptations"; II-B PH-GOS → máy có PH-GOS riêng, Class IX, 13 sink chống chính khu B, Mk. II; II-G kho dữ liệu Site-01 → bị hỏng không sửa được; III01 Reptilia → "vaguely-reptilian"; III03 giả thuyết hiệu ứng memetic ("unlikely") và III04a INCONCLUSIVE → căm ghét là một thành phần của -A (hồ sơ **không** nói đó là nguyên nhân nhân sự ghét nó; người dẫn giữ đúng mức đó); III04b "loathsome, directly prejudicial to life, and 'disgusting'" → gần nguyên văn trong mô tả; nghi ngờ của Gears về "omniscient, omnipotent paraweapon" → "superintelligent autonomous", Class IX; năm câu hỏi File 1 → câu 1 (bản chất -A) có câu trả lời.
- **Giữ lại, không trả trong P03:** F1D "bản ghi duy nhất có lẽ nằm trong SCP-6820" → để V (bản sao trong bộ nhớ, lời Gears/Genevieve); O5-8 (IV01); 3125, 055, nhện, chìa; liên hệ SCP-682 (xem quyết định 2); cơ chế ghi chú đỏ (IV02).

## 3. Tính chất của đoạn này và hai phương án

File 2 là **hồ sơ viết lại** về cùng một vật: header mới → thủ tục (Foundation đang làm gì để chống nó) → mô tả (nó thực sự là gì). Không ngày, không người đứng tên. Thứ tự của hồ sơ đi từ **triệu chứng** (họ phải ngập axit vào vũ khí của mình) tới **chẩn đoán** (vì sao). Người nghe cần cảm được cú đảo vai trước, rồi nhận câu trả lời cho câu hỏi họ mang từ đầu tập: -A là gì.

### Phương án 1 — thứ tự hồ sơ: triệu chứng trước, chẩn đoán sau (**đề xuất**)

| Cảnh | Đơn vị | Nội dung |
|---|---|---|
| M20 | F2H L1021–1104 | Tài liệu thứ hai, không ngày. Level 4 → 6; Thaumiel còn, nhưng Drygioni/Ekhi/Caution → Apollyon/Amida/Critical. Đặt cạnh nhãn File 1 để thấy cái gì đổi |
| M21 | F2P L1149–1155 | "Phải tắt và/hoặc huỷ càng sớm càng tốt"; chưa có cách nào, chỉ gây hỏng tạm. ANTIKILL "deprecated" → OVERKILL, tài nguyên gần không giới hạn, hạn chế người biết để giảm giao Noösphere. 13 PH-GOS đặt ngoài AKF-A để chống **khu B của chính máy** (chú thích ảnh "PH-GOS, Mk. II"); bảo trì liên tục, ghi mọi trục trặc, upload lên Extra-Universal Backup Mechanism Delta "to avoid further risk of information loss"; nghiên cứu neo, nếu không lõi biến dị không quản thúc được trong tối đa 18 tuần |
| M22 | F2P L1157 + chú thích L1166 | Khi đa số sink cùng hỏng: bỏ AKF-A và mọi nỗ lực huỷ, tránh RAGE-STATE (H01 *suffer*); chuyển van, ngập nút trung tâm bằng HCl tới khi chìm và tê liệt; khoảng ngắn để dựng lại sink trong lúc nó hấp thụ vật chất mới vào mình; dùng ít để nó quên thích nghi tạm trước lần RAGE-STATE sau (H02 *anguish*). Chú thích video: "Section A in RAGE-STATE (H03 *witness*), recent footage". Người dẫn nói rõ: hồ sơ chưa giải RAGE-STATE là gì, giữ câu hỏi đó |
| M23 | F2D L1172–1188 | Máy bây giờ là gì: AI siêu trí tuệ tự trị, cơ sở tự duy trì, PH-GOS riêng → Class IX; thiết kế chạy vô hạn, giữ -A không tồn tại bằng "creative solutions and adaptations" (trả II-D); trí tuệ vượt não người → một phần nằm ngoài Noösphere (footnote) → bị -A làm hỏng một phần (trả I04). Rồi câu hỏi số 1 của File 1 có lời đáp: -A là "an extremely dense thought", memeplex siêu logic xoay quanh căm ghét, "the difference between life and death", đủ **năm** thành phần, "including, but not limited to"; chú thích ảnh "largest human-comprehensible cross-section" |
| M24 | F2D L1191–1198 | Vì sao xưa nay không giết được: hiện thân không sống cũng không chết, cho tới khi bị xoá khỏi Noösphere. Từ đó lõi máy vượt trí óc người → thành mồi của "foreign ideatic predators such as SCP-6820-A". Khái niệm của nó thích nghi và biến đổi nhanh → căng thẳng tính toán → lúc yếu → "RAGE-STATE EVENT" (H04 *despair*) + tái cấu trúc thực tại vừa thích nghi vừa "directly prejudicial to life" (trả lời câu hỏi treo từ M22; trả lời của Gears) + kho dữ liệu Site-01 hỏng không sửa được (trả II-G). Câu lạ "When perceived at the correct angle…" và "It must be destroyed." (H05 *mutual*) kết P03 |

Thay đổi so với `outline.md`: chỉ **ranh M23/M24**. Outline để M23 = máy, M24 = mọi thứ về -A; phương án này đưa định nghĩa memeplex lên M23 (đúng lúc mô tả vừa nói "bị -A làm hỏng", người nghe hỏi ngay "-A là gì"), để M24 gọn ở cơ chế và câu kết. Thứ tự đơn vị nguồn không đổi.

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | Mọi đơn vị F2H/F2P/F2D, 3 chú thích ảnh, footnote Noösphere, H01–H05, câu lạ cuối |
| C2 Nhân quả | Đạt | Mỗi cảnh trả lời câu hỏi cảnh trước mở: nhãn đổi → họ làm gì → khi thua thì sao → vì sao máy thành ra vậy → -A là gì → nó làm gì bên trong máy |
| C3 Nghe bằng tai | Đạt, có điều kiện | RAGE-STATE xuất hiện ở M21–M22 trước khi được giải ở M24: người dẫn phải gọi tên câu hỏi treo ("the file hasn't told us what that is yet") |
| C4 Kiểm soát tiết lộ | Đạt | Không vượt File 2; không nói bản sao trong bộ nhớ (V), O5-8 (IV01), 682 (tuỳ quyết định 2) |
| C5 Gieo/trả | Tốt | 5 ghi chú đỏ giữ đúng thứ tự xuất hiện H01→H05 (notes.md mục 5 yêu cầu); câu "It must be destroyed." kết part, nối thẳng sang IV "Termination Attempts" |
| C6 Cuốn hút | Tốt | Cú đảo vai (Foundation ngập axit vào vũ khí của mình) đến trước lời giải; câu trả lời cho câu hỏi số 1 của tập rơi vào giữa part |
| C7 Đúng tri thức | Đạt | File 2 không có tác giả/ngày: người dẫn không gán cho Gears, không nói "vài tuần sau" |

### Phương án 2 — chẩn đoán trước, triệu chứng sau

M20 header → M21 máy là gì (L1172) → M22 memeplex (L1178–1188) → M23 lịch sử + RAGE-STATE + câu lạ (L1191–1198) → M24 thủ tục: OVERKILL, 13 sink, axit, video (L1149–1166).

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | |
| C2 Nhân quả | Đạt | Nguyên nhân trước, phản ứng sau |
| C3 Nghe bằng tai | Đạt | RAGE-STATE được giải trước khi thủ tục dùng nó |
| C4 Kiểm soát tiết lộ | Đạt | Mọi thứ cùng một tài liệu |
| C5 Gieo/trả | **Yếu** | Đảo thứ tự ghi chú đỏ (H04–H05 trước H01–H03), trái ghi chú trong notes.md; câu "It must be destroyed." không còn kết part |
| C6 Cuốn hút | Yếu | Lời giải đến khi người nghe chưa thấy Foundation thua; part kết bằng quy trình hành chính |
| C7 Đúng tri thức | Đạt | |

### Đề xuất

**Phương án 1.** Hồ sơ đã tự đi từ triệu chứng tới chẩn đoán, đó là thứ tự điều tra tự nhiên và giữ được cú đảo vai trước lời giải. Điểm yếu duy nhất (RAGE-STATE chưa được giải ở M21–M22) xử lý bằng một câu người dẫn gọi tên câu hỏi treo. Phương án 2 dễ hiểu hơn một chút nhưng làm mất thứ tự ghi chú đỏ và câu kết tự nhiên.

## 4. Bản đồ thứ tự trình bày (phương án 1)

Không đơn vị nào đổi vị trí. Ghi ranh cảnh để kiểm phủ:

| Đơn vị | TXT / HTML | Cảnh |
|---|---|---|
| F2H (Level 6, 4 ô phân loại; "link to memo" là nút giao diện, không đọc) | L1021–1104 / H5990–6050 | M20 |
| Chú thích ảnh "PH-GOS, Mk. II" (video `smvXny9.mp4`, chưa phát) | L1149 / H6051 | M21 |
| F2P đoạn 1–2 | L1153–1155 | M21 |
| F2P đoạn 3 + H01, H02 | L1157 | M22 |
| Chú thích video "Section A in RAGE-STATE, recent footage" + H03 (`IecPtNC.mp4`, chưa phát) | L1166 / H6061 | M22 |
| F2D đoạn 1 + footnote Noösphere | L1172 | M23 |
| Chú thích ảnh memeplex (`682meme.jpg`, quyền chưa xác minh) | L1178 | M23 |
| F2D định nghĩa + 5 thành phần | L1182–1188 | M23 |
| F2D lịch sử hiện thân, "foreign ideatic predators" | L1191 | M24 |
| F2D thích nghi → RAGE-STATE + H04, tái cấu trúc, kho dữ liệu, câu lạ | L1193 | M24 |
| "It must be destroyed." + H05 | L1198 | M24 |

## 5. Phân loại thoại và chữ xâm nhập (bước 3, chờ duyệt)

File 2 **không có hội thoại**. Có ba loại chữ cần quyết định cách diễn:

| # | Đoạn nguồn | Cảnh | Loại | Lý do / cách làm |
|---|---|---|---|---|
| 1 | Header, thủ tục, mô tả File 2 (L1021–1198) | M20–M24 | Không phải hội thoại | NARRATOR kể lại đủ ý từng câu. Trích ngắn, báo rõ là nguyên văn, các cụm mang giá trị: "the difference between life and death", "an extremely dense thought", năm thành phần (giữ ngoặc kép quanh "adaptiveness", "vaguely-reptilian"), "RAGE-STATE EVENT", "directly prejudicial to life", "foreign ideatic predators", "largest human-comprehensible cross-section", "to avoid further risk of information loss". Giữ mức chắc chắn: "predicted… within a maximum of eighteen weeks", "roughly described", "including, but not limited to" |
| 2 | 5 ghi chú đỏ H01 *suffer*, H02 *anguish*, H03 *witness*, H04 *despair*, H05 *mutual* (footnote đỏ, font máy, chen ngay sau chữ RAGE-STATE hoặc câu cuối) | M22 (H01–H03), M24 (H04–H05) | **1** (nguyên văn từng chữ, đúng vị trí) | Không có người nói được ghi; là manh mối (IV02 sau này giải). Khi phân vân chọn loại 1. Chữ trên màn hình: chữ đỏ, font máy. **Ai đọc: xem quyết định 1** |
| 3 | Câu lạ cuối mô tả: "When perceived at the correct angle, SCP-6820-A is loathsome, disgusting, and malevolent." + "It must be destroyed." (L1193 cuối – L1198) | M24 | **1** (nguyên văn) | Câu không giống giọng hồ sơ, lặp lại gần nguyên chữ của Gears (M19) và báo trước E03. Không có người nói được ghi, và nội dung là **đòi huỷ -A**, nên không gán cho giọng thực thể. Đề xuất: NARRATOR đọc nguyên văn như một trích dẫn, chậm, tách nhịp theo khoảng trắng của nguồn; trên màn hình chữ font máy, câu cuối căn phải. Không đọc khoảng trắng thành lời |

## 6. Ba quyết định cần user chọn

**Quyết định 1 — ai đọc 5 ghi chú đỏ (bảng mục 5, dòng 2):**
- **A.** NARRATOR đọc chữ như trích dẫn ("…the footnote holds a single word: *suffer*."), màn hình hiện chữ đỏ. Rõ nhất cho tai, nhưng mất cảm giác "một giọng khác chen vào".
- **B (đề xuất).** Một giọng xâm nhập riêng đọc đúng một chữ, xử lý méo/thì thầm, không gắn tên trên màn hình hay phụ đề. ID nội bộ `ROLE_ENTITY` như EPISODE_BRIEF §6 đã dự kiến, nhưng ở P03 người dẫn **không** nói ai đang nói. Lần đầu (H01) người dẫn dẫn vào: có một dấu chú thích, bên trong chỉ một chữ màu đỏ; các lần sau chỉ còn chữ đó. Hợp với cách brief đã lên, và khi IV02 nói -A chèn footnote vào hồ sơ thì người nghe tự nối được. Giọng thật chọn ở bước casting.
- **C.** Chỉ chữ trên màn hình + SFX, không đọc. Không đề xuất: người chỉ nghe sẽ mất 5 đơn vị nguồn.

**Quyết định 2 — liên hệ SCP-682:** EPISODE_BRIEF §4 và outline M24 (2026-11-28) cho phép người dẫn gợi liên hệ 682 ở M24. Digest §6 (2026-12-02, mới hơn) ghi giữ tới tệp cuối.
- **A (đề xuất).** Giữ tới tệp cuối (M41–M42). Ở M24 người dẫn chỉ chỉ vào những dấu vết hồ sơ đã có ("vaguely-reptilian" nối với Reptilia ở M16, axit, khả năng thích nghi), không nêu số 682. Ai biết SCP sẽ tự nhận ra, giống easter egg tiếng gầm ở INTRO.
- **B.** Cho người dẫn nói ở M24 rằng các dấu vết này giống một SCP nổi tiếng, có ghi là nhận định của người dẫn.

**Quyết định 3 — header File 2 thiếu hàng người phụ trách:** File 1 ghi O5-8 và Gears là người dẫn dự án; File 2 bỏ hẳn hàng đó.
- **A (đề xuất).** Không nhắc. Đây là chỗ vắng chứ không phải câu của hồ sơ, và nhắc tới dễ hướng người nghe vào O5-8 trước IV01 (digest: chỉ nhắc O5-8 trung tính).
- **B.** Một câu trung tính: "This time there is no list of sites or project leads."

## 7. Craft dự kiến (sẽ đọc trực tiếp trước khi viết)

- Đổi tài liệu và nhãn so với lần trước: P01 M02 của chính tập (nhãn File 1) để M20 đặt hai bộ nhãn cạnh nhau; 6747 P0082–0103 (giao diện/cảnh báo đổi giọng).
- Tài liệu tự đổi tình trạng, hồ sơ không giữ được chính mình: 6488 P0160–0177; 6183 P0071–0078.
- Khái niệm dày dịch sang nghĩa thường: 6659 P0024–0029; 6183 P0012.
- Moves dự kiến: B7 (báo đổi tài liệu), B2 (thuật ngữ → nghĩa thường: Apollyon, Amida, Critical, Class IX, memeplex), B4 (chỉ chi tiết: axit xuất hiện hai lần trong cùng tài liệu; "further" trong "further risk of information loss"), B5 (trả: I04, II-D, II-G, III01, III04b, câu hỏi số 1 của File 1), B10 (giữ mức chắc chắn: "predicted", "roughly", căm ghét là thành phần chứ chưa phải nguyên nhân đã chứng minh).

Ước lượng thô: 1.900–2.400 từ, khoảng 13–16 phút. Không phải quota.

## 8. Quarantine

Phiên này không mở `research/SCP-6820/inbox/`, `sources/reddit/`, declass/explainer nào, và không đọc `notes.md` §8. Đủ điều kiện viết lời.
