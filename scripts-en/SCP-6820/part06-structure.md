# SCP-6820 P06 — hiểu toàn bộ SCP, thiết kế bố cục, phân loại thoại

Ngày 2026-12-12. Theo skill `scp-script-writer` bước 1–3 và `production/STRUCTURE_DESIGN.md`.
Phạm vi đề xuất: **M37–M45 = ADDENDUM 6820.VI: Final Termination Attempt + tệp ẩn "Another file" + log cuối** (TXT L1455–1680), phần H–I của `outline.md`. Nối sau câu kết P05 (bản ghi dừng ở "I've got an anti-idea.", AFTERWORD chỉ ghi xem Addendum VI). Kết thúc ở dòng series nav "TERMINATION ATTEMPT"; không nói gì về "CHAOS THEORY" (SCP-6747).
Trạng thái: **user duyệt 2026-12-12**: PA1; phân loại ok; QĐ1 A, QĐ2 A, QĐ3 A, QĐ6 A, QĐ7 A; **QĐ4 thiết kế riêng** (mục 9); **QĐ5 B**. Bản nháp: `part06-review.md`.

Lưới an toàn vòng học (AGENTS.md): `learning_audit.py audit` chạy đầu phiên → P00–P05 đều OK, 0 chỗ hở. Không có part nào `CHƯA HỌC`.

## 1. Đường đọc (bước 1)

**Đường B**, trong phiên này:

- Toàn bộ `research/SCP-6820/SOURCE_DIGEST.md`.
- Bài gốc TXT `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`: **L1440–1700** (AFTERWORD V → toàn bộ VI → tệp ẩn → log → series nav → credit) và **NOTICE L530** (để làm cú gọi lại M45).
- HTML snapshot: **L6236–6420** (VI: INTERACTION `[DATA LOST]` + H13 `apotheosis` class `fncon lizard`; RESULT 13 khổ ba dòng, chữ thường, class `lizard`, có khoảng trống lớn giữa các khổ; collapsible "ERR: Another file is available. Click to view." → khi mở là "Repulsive."; khung `document sigma`; ảnh `Erasure.jpg`; tên đối tượng `███-███` và tên bác sĩ `██████` mang class `.no` = chữ trong suốt; chữ `<tt>` font máy trong thủ tục/mô tả; "SCP-079" màu đỏ `#b01`; chữ *nightmare* trong tiêu đề log là `.no`; "disgusting" đỏ đậm). Đã kiểm lại: câu "What did we do wrong?…" chỉ xuất hiện **một lần** (H6340), khớp TXT L1646.
- Đoạn gốc các chỗ gieo nối với P06 (digest §6): V L1414–1430 (kế hoạch 055, "adaptation-meme", "subsumed"), F2P3 (acid/HCl, RAGE-STATE), III01 (Reptilia), IV04 (079), III04/F2D3 (lời ghê tởm), F1P (căm ghét sống sót sau xoá).
- `outline.md` (phần H–I, bảng phân loại: Addendum VI và log cuối đang "chưa phân loại"); `EPISODE_BRIEF.md` §3–§6 (spoiler ceiling M37–M45, bảng manh mối, vai `ROLE_ENTITY`, `ROLE_DOCTOR_UNKNOWN`); `LINKED_DIGEST.md` (danh sách cấm 682 trong P04–P05); `part05-structure.md` (làm mẫu); cuối `part05-review.md`.
- AGENTS.md, EDITORIAL_CONTRACT, STRUCTURE_DESIGN, skill scp-script-writer.
- **Sẽ đọc khi viết** (sau khi duyệt): `knowledge/README.md` → STYLE_SYNTHESIS → NARRATOR_MOVES_EN → CORPUS_REGISTER + đoạn corpus về kết tập / tài liệu bị biến đổi; skill `scp-english-narration` (EXEMPLARS, TTS_NOTES).

## 2. Tự tóm (bước 1.3, lời của tôi)

- **SCP này là gì:** Foundation chế cỗ máy 6820 để xoá -A khỏi tư duy loài người. Nó làm được với loài người, nhưng một phần tư duy của máy nằm ngoài Noösphere, nên -A sống lại trong máy, biến máy thành vật chủ (O5-8, chữ đỏ, sửa thực tại). Sáu lần thử diệt máy thất bại. P05: chín Sink hỏng, đội bảo trì bị điều khiển, -A mang yếu tố 3125, ba O5 biến mất; Gears và Genevieve hiểu lý do thất bại (bản sao trong bộ nhớ máy) và đưa ra kế hoạch dùng SCP-055.
- **P06 kể gì:** lần thử cuối. Ý định đọc rõ (055 làm thuốc quên làm -A choáng; trong lúc đó sửa utility function để máy xoá cả chính nó). Phần diễn biến **mất dữ liệu**, chỉ còn một chữ đỏ: *apotheosis*. Phần kết quả không phải báo cáo mà là **tiếng nói của thực thể**: nó thấy trạng thái này thú vị, kể về một con nhện năm chân bị thương ở mắt từng cố ngăn sự xâm nhiễm và bị "các người" làm mù, nó cho con nhện cưỡi lưng; "các người" mang đến chiếc chìa như định mệnh; hình hài nó đã trọn vẹn, nó hoàn hảo, và loài người đã chứng tỏ xứng đáng với lòng căm ghét thật sự.
- **Rồi hồ sơ tự đổi:** một tệp khác hiện ra ("Repulsive."). Đó là một hồ sơ kiểu cũ: ảnh trống, chú thích về một sinh vật vừa trốn, còn đang hồi phục sau khi ngâm axit; Object Class "Perfect"; thủ tục chỉ là một câu lặp mười một lần "must be destroyed as soon as possible"; mô tả giống bò sát, tinh ý, từng phối hợp chiến lược với SCP-079, "understand what's really going on here"; các chữ font máy (subjugation, tortured with acid, purging and purifying…). Đây là hồ sơ của chính loài người được viết từ phía nó, đảo vai.
- **Log cuối:** Genevieve thẩm vấn "why did you kill those farmers?", rồi nhận ra mình không biết mình đang ở đâu; cô nói "we erased you again and again", hỏi ta đã làm gì sai; nó nói "You are… disgusting…"; buồng của cô ngập HCl, micro tan, tiếng thét. Tiêu đề log gọi đây là bản ghi của *nightmare* (chữ trong suốt).
- **Người nghe vào P06 đã biết:** mọi điều trên tới kế hoạch 055 (chưa biết kết quả); 3125 theo hồ sơ riêng (P05 nói 1–2 câu, không tả hình dạng); 055 là antimeme; acid/rage-state; Reptilia; quan hệ 079; 12 chữ đỏ (H01–H12); NOTICE mở đầu: tài liệu nhận từ một dòng thời gian khác sau một XK-Class Event không thể khắc phục, "for cautionary purposes".
- **Rời P06 phải biết:** kế hoạch đã được thực hiện, dữ liệu mất, máy/-A đạt "apotheosis"; -A tự nói nó đã trọn vẹn nhờ "chìa" con người mang tới; hồ sơ cuối đảo vai (con người là đối tượng bị giam/ngâm axit, nó là kẻ viết hồ sơ); Genevieve trong log; và vì sao dòng thời gian này kết thúc thành lời cảnh báo.
- **P06 trả:** NOTICE (P01) → M45; 3125 + "adaptation-meme" (P05) → con nhện + "the infestation"; 055 / "anti-idea" (P05) → "you brought us the key" (chỉ là đọc hiểu, xem QĐ3); "subsumed the entity entirely" (Gears, P05) → "I let it ride on my back"; acid/HCl (P03 F2P3, P04) → "tortured with acid", buồng Genevieve ngập HCl; Reptilia (P02 III01) → "vaguely reptile-like"; 079 (P04 IV04) → "complex strategy with SCP-079"; lời ghê tởm (P02 III04, P03 F2D3) → "disgusting"; căm ghét sống sót sau xoá (P01 F1P) → "proven worthy of true hatred".
- **Không trả, giữ mở như nguồn:** cách 055 được đưa vào (mất dữ liệu); số phận O5-7 và những người còn lại; *nightmare* là gì (giấc mơ, địa ngục, hay thời điểm nào); ai là Dr. ██████; dòng thời gian của log so với các addendum.

## 3. Tính chất của đoạn này và hai phương án

Đoạn cuối không còn là hồ sơ Foundation viết về một vật thể: nó là **hồ sơ bị chiếm**. Ba lớp chồng lên nhau, mỗi lớp lạ hơn lớp trước: một khối INTENTION/INTERACTION/RESULT quen thuộc nhưng diễn biến bị xoá và kết quả là một bài thơ; một tệp ẩn đảo vai; một log mà người thẩm vấn trở thành người bị giam. Người nghe đã quen khuôn INTENTION/INTERACTION/RESULT qua sáu lần thử ở P04, nên **chính cái khuôn bị vỡ** là cú sốc. Rủi ro lớn: người dẫn giải nghĩa quá nhiều (lấy mất sự rợn của bài thơ và của sự đảo vai), hoặc quá ít (người nghe chỉ bằng tai không nhận ra hồ sơ cuối đang đảo vai, không biết ai đang nói trong log).

### Phương án 1 — thứ tự hồ sơ; độc thoại liền mạch; một chỗ người dẫn dừng lại sau độc thoại (**đề xuất**)

| Cảnh | Đơn vị (TXT) | Nội dung |
|---|---|---|
| M37 | VI header + INTENTION L1455–1459 | Thẻ "ADDENDUM 6820.VI: Final Termination Attempt". Người dẫn kể INTENTION đủ hai vế (055 làm thuốc quên làm -A choáng, chống lại thích nghi từ 3125; trong lúc đó sửa utility function: việc xoá adaptation-concept phải áp cho cả chính máy). Khuôn quen của P04: tôi để người nghe chờ INTERACTION như sáu lần trước |
| M38 | INTERACTION L1461 | "[DATA LOST]." Một nhịp lặng. H13 *apotheosis* đọc dòng riêng như H12 (glitch đỏ). Không giải nghĩa chữ |
| M39 | RESULT L1463–1551 (13 khổ) | Người dẫn một câu: phần kết quả không có số liệu, chỉ có những dòng này. **ROLE_ENTITY đọc trọn 13 khổ, không ai chen**; khoảng trống giữa khổ giữ thành nhịp lặng (theo khoảng trắng trên trang) |
| M40 | sau RESULT | Điểm dừng ngắn của người dẫn (≤ 4–5 câu): những gì bài thơ khớp với điều P05 đã nói (con nhện bị thương "cố ngăn sự xâm nhiễm" ↔ 3125; "the key" ↔ 055; "ride on my back" ↔ "subsumed"), **có nhãn là đọc hiểu** theo QĐ3; giữ "hồ sơ không nói 055 đã được dùng ra sao" |
| M41 | "ERR: Another file…" / "Repulsive." L1584–1588 | Người dẫn kể: dưới kết quả, trang báo có một tệp khác; khi mở, dòng chữ đổi thành "Repulsive." (đọc dòng riêng, glitch). Đây là chữ của trang, không gán người nói |
| M42 | Ảnh + chú thích + Object Class L1600–1608 | Ảnh trống (`Erasure.jpg`); chú thích "███-███ shortly after escaping from containment, still recovering from acid immersion."; Object Class: **Perfect** (người dẫn chỉ ra: không phải Safe, Euclid, Keter) |
| M43 | Thủ tục + mô tả L1610–1622 | "must be destroyed as soon as possible" ×11 theo QĐ4; mô tả: giống bò sát, tinh ý, phối hợp chiến lược với SCP-079, "appears to understand what's really going on here", phỏng vấn trong lúc "subjugation"; thủ tục khi phá giam: mọi MTF truy và "challenge", không đội nào dưới bảy người, 17 lần thử phá giam, 6 lần thành công. Người dẫn chỉ ra sự đảo vai **một lần**, sau mô tả: đây là khuôn hồ sơ của chính Foundation, nhưng giờ ai đang ở trong nó, theo QĐ2 có/không gọi tên 682 |
| M44 | Addendum ███-B: log L1624–1658 | Tiêu đề log (chữ *nightmare* trong suốt theo QĐ5); "skip to 00h-21m-52s"; toàn bộ log loại 1; hành động `< >` cho người dẫn; "disgusting" giữ đỏ trên hình |
| M45 | sau `<End Log>`; series nav L1673 | Gọi lại NOTICE (P01): tài liệu này đến từ một dòng thời gian đã kết thúc, gửi sang "for cautionary purposes". Thẻ "TERMINATION ATTEMPT". Theo QĐ7 |

Người dẫn chỉ làm năm việc: dựng khuôn (M37), giữ khoảng lặng (M38–M39), một điểm dừng có nhãn đọc hiểu (M40), chỉ ra những gì trang làm mà tai không thấy (tệp ẩn, chữ trong suốt, font máy, đảo vai; M41–M44), và đóng khung (M45). Không timeskip: đây là một chuỗi trang liền.

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | INTENTION hai vế, [DATA LOST], H13, 13 khổ, tệp ẩn, ảnh/chú thích, class, thủ tục ×11, mô tả, thủ tục phá giam (7 người, 17/6), log 12 lượt + 2 hành động, series nav |
| C2 Nhân quả | Đạt | Kế hoạch → dữ liệu mất → kẻ thắng tự nói → nó viết lại hồ sơ → con người ở trong lồng → vì vậy đây là lời cảnh báo |
| C3 Nghe bằng tai | Đạt, có điều kiện | Độc thoại dài không người dẫn: cần giọng ROLE_ENTITY khác hẳn mọi vai trước và một câu báo trước "these lines"; log: người dẫn nói Genevieve đang ở phía nào của micro trước khi log chạy |
| C4 Kiểm soát tiết lộ | Đạt | Không giải bài thơ trước khi nghe; không nói kết quả trước tệp ẩn; không spoil 6747 |
| C5 Gieo/trả | Tốt | Trả gần như mọi manh mối lớn còn mở (bảng ở mục 2) |
| C6 Cuốn hút | Tốt | Mỗi lớp vỡ khuôn hơn lớp trước; kết bằng NOTICE đổi nghĩa |
| C7 Đúng tri thức | Đạt | Giữ "appears", "vaguely", "[DATA LOST]"; đọc hiểu có nhãn; *nightmare* không giải |

### Phương án 2 — độc thoại chia ba chặng, người dẫn bắc cầu giữa các chặng

Chặng 1 (khổ 1–4: trạng thái mới, không luật tự nhiên), chặng 2 (khổ 5–9: con nhện, làm mù, cưỡi lưng), chặng 3 (khổ 10–13: chìa, hoàn hảo, căm ghét). Giữa các chặng, người dẫn 1–2 câu nối với điều P05 đã nói. Phần còn lại như PA1, bỏ M40.

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | |
| C2 Nhân quả | Đạt | |
| C3 Nghe bằng tai | Tốt hơn | Người nghe được nhắc 3125/055 ngay khi chữ tới |
| C4 Kiểm soát tiết lộ | Rủi ro | Cầu nối giữa bài thơ dễ giải nghĩa "chìa" trước khi thực thể nói hết; gần mức vi phạm "không giải bản chất khóa như đã biết" (brief) |
| C5 Gieo/trả | Đạt | |
| C6 Cuốn hút | Yếu hơn | Cắt nhịp lặng của bài thơ; tiếng nói thực thể mất quyền chiếm hẳn phần kết quả (brief: "VI tiếng nói chiếm hẳn phần kết quả") |
| C7 Đúng tri thức | Đạt, nếu có nhãn | |

### Đề xuất

**Phương án 1.** Brief đã định "tiếng nói chiếm hẳn phần kết quả", và cú sốc nằm ở chỗ khuôn báo cáo bị một giọng thay thế; chen người dẫn giữa bài thơ phá đúng điều đó. Điểm dừng M40 sau bài thơ đủ để người nghe bằng tai nối lại.

**Ước lượng độ dài:** thoại nguyên văn ~330 từ (độc thoại 171, log ~160) + lời người dẫn ~550–700 từ (tệp ẩn ~390 từ nguồn kể lại gọn) ≈ **900–1.050 từ ≈ 5,5–6,5 phút**, cộng khoảng lặng (sau [DATA LOST], giữa các khổ, sau log) ≈ 7–8 phút. Ngắn hơn P05 một chút, nên đề xuất **một P06 duy nhất** (QĐ1).

## 4. Bản đồ thứ tự trình bày (phương án 1)

Không đơn vị nào đổi vị trí.

| Đơn vị | TXT / HTML | Cảnh |
|---|---|---|
| Tiêu đề VI + INTENTION | L1455–1459 | M37 |
| INTERACTION [DATA LOST] + H13 apotheosis | L1461 | M38 |
| RESULT 13 khổ | L1463–1551 | M39 (+ M40 điểm dừng) |
| ERR: Another file… / Repulsive. | L1584–1588 | M41 |
| Ảnh Erasure.jpg + chú thích; Object Class Perfect | L1600–1608 | M42 |
| Special Containment Procedures ×11; Description; thủ tục phá giam (7 người; 17/6; ██-██-████) | L1610–1622 | M43 |
| Addendum ███-B: log nightmare, Begin → End Log | L1624–1658 | M44 |
| Series nav "TERMINATION ATTEMPT" (bỏ link "CHAOS THEORY") | L1673–1680 | M45 |
| Credit ADMO / tác giả | sau L1680 | Không đọc; nằm trong CREDITS.md và description |

## 5. Phân loại thoại (bước 3, chờ duyệt)

| # | Đoạn nguồn | Cảnh | Loại | Lý do / cách làm |
|---|---|---|---|---|
| 1 | INTENTION L1459 | M37 | Không phải hội thoại | NARRATOR kể đủ hai vế; trích ngắn nguyên văn "amnestic agent", "utility function", "must be extended to itself" |
| 2 | "[DATA LOST]." + H13 *apotheosis* | M38 | **1** (đúng chữ, đúng vị trí) | NARRATOR đọc "Data lost." rồi dòng riêng *apotheosis* như H12 (Glitchy, đỏ `#C72E33`, cue `[VISUAL H13]`). Không giải nghĩa |
| 3 | **RESULT, 13 khổ** L1463–1551 | M39 | **1, không tách** | Cả ba tiêu chí: manh mối lớn (nhện, chìa, hoàn hảo), mâu thuẫn (căm ghét), bối cảnh (trạng thái ngoài luật tự nhiên). `ROLE_ENTITY` đọc nguyên văn, giữ chữ thường trên thẻ hình; khoảng trắng giữa khổ = nhịp lặng. Không thêm/bớt chữ |
| 4 | "ERR: Another file is available. Click to view." / "Repulsive." | M41 | **1** (chữ của trang) | NARRATOR kể lời báo lỗi; "Repulsive." đọc dòng riêng kiểu chú thích xâm nhập (như các H), không gán người nói. Thẻ hình hiện cả hai trạng thái |
| 5 | Chú thích ảnh, Object Class, thủ tục, mô tả, thủ tục phá giam L1602–1622 | M42–M43 | Không phải hội thoại | NARRATOR kể đủ ý; **trích nguyên văn** các cụm mang dấu đảo vai: chú thích ảnh, "Perfect", "must be destroyed as soon as possible", "vaguely reptile-like", "extremely observant", "complex strategy with SCP-079", "understand what's really going on here", "subjugation", "tortured with acid", "putrid", "purging and purifying", "self-evident". Chữ `<tt>` = thẻ font máy trên hình. ×11 theo QĐ4 |
| 6 | **Log Addendum ███-B** L1626–1656: Genevieve ×5, ███-███ ×6 (3 "(No verbal communication)", 3 "(Incomprehensible)" kể cả "You are… (Incomprehensible)"), "You are… disgusting…", Dr. ██████ ×1 | M44 | **1, không tách** | Mâu thuẫn (ai đã làm gì sai), manh mối (đảo vai, acid), bối cảnh (người thẩm vấn thành người bị giam). `ROLE_GENEVIEVE` (giọng cũ), `ROLE_ENTITY`, `ROLE_DOCTOR_UNKNOWN` (mới). "(No verbal communication)" và "(Incomprehensible)" **không đọc thành chữ**: là im lặng / âm thanh không thành lời (SFX hoặc tiếng ROLE_ENTITY không có chữ, quyết ở bước voice); trên hình là thẻ chữ đúng nguyên văn |
| 7 | Hành động `<…>` L1652, L1656; "<Begin Log, skip to 00h-21m-52s>" | M44 | Chuyển cho NARRATOR (thay đổi kỹ thuật) | Kể đủ: ba điểm sáng nhấp nháy trong bóng tối, mùi căm ghét ấm làm cô nôn; buồng ngập HCl, cô đánh rơi micro, micro tan, tiếng thét đầy buồng. "skip to 00h-21m-52s" = người dẫn nói log bắt đầu ở phút 21 |
| 8 | Chữ trong suốt: `███-███`, `██████`, *nightmare* | M42–M44 | Ghi chú hình + QĐ5 | Như QĐ2 của P05 |
| 9 | Series nav "TERMINATION ATTEMPT" | M45 | Không phải hội thoại | Thẻ hình; lời theo QĐ7 |

Vai: `NARRATOR`, `ROLE_ENTITY` (mới), `ROLE_GENEVIEVE` (giữ giọng). ~~`ROLE_DOCTOR_UNKNOWN`~~ bỏ (mục 11). Hai vai mới theo quy tắc ElevenLabs từ P05 trở đi; casting làm ở bước voice, cần preview và mã duyệt như mọi lần.

## 6. Bảy quyết định cần user chọn

**QĐ1 — phạm vi:**
- **A (đề xuất).** Một P06 cho M37–M45 (~7–8 phút kể cả lặng). Đây là part cuối của thân bài.
- **B.** Tách: P06 = VI (M37–M40), P07 = tệp ẩn + log + kết (M41–M45), mỗi part ~3,5–4 phút.

**QĐ2 — gọi tên SCP-682:** tệp cuối là khuôn hồ sơ 682 (bò sát, axit, 079, "Addendum -B"); ảnh `Erasure.jpg` theo box giấy phép của trang là bản phái sinh từ ảnh SCP-682. Từ P01 đến P05 chưa câu nào nói "682" (LINKED_DIGEST cấm tới tệp cuối).
- **A (đề xuất).** Người dẫn gọi tên **một lần**, ở M43 sau mô tả, như nhận diện qua dấu vết: người quen hồ sơ Foundation sẽ nhận ra khuôn này: một sinh vật giống bò sát, ghét mọi sự sống, bị ngâm axit, từng nói chuyện với 079: SCP-682. Rồi chỉ ra: lần này khuôn đã đảo, và tên trong hồ sơ là chữ trong suốt.
- **B.** Không bao giờ nói "682"; chỉ chỉ ra sự đảo vai, để người xem tự nhận.
- **C.** Gọi tên ở M45, sau log, như câu khoá cuối.

**QĐ3 — đọc hiểu con nhện / chìa:**
- **A (đề xuất).** Điểm dừng M40 sau bài thơ, có nhãn rõ ("the file never says this outright, but…"): con nhện năm chân bị thương ở mắt, từng cố ngăn sự xâm nhiễm ↔ 3125 mà Genevieve nói đã bị trộn vào -A; "the key" ↔ thứ duy nhất con người mang vào ở lần thử cuối là 055. Không khẳng định 055 là mảnh của -A.
- **B.** Không giải; để người nghe tự nối (P05 đã gieo đủ).

**QĐ4 — câu thủ tục lặp ×11:**
- **A (đề xuất).** Đọc trọn **11 lần**, chữ thứ 11 dừng hẳn; trong CapCut các lần sau chồng nhẹ, nhanh dần, thẻ chữ hiện từng dòng. ~30 giây, đúng sự ám ảnh của trang. Người đọc: NARRATOR (đây là chữ hồ sơ).
- **B.** Đọc 2–3 lần, phần còn lại chỉ hiện trên hình, người dẫn nói "eleven times".

**QĐ5 — chữ trong suốt** (`███-███`, `██████`, *nightmare*):
- **A (đề xuất).** Người dẫn chỉ ra **một lần, ở tiêu đề log**: trên trang, chữ cuối của tiêu đề là chữ trong suốt; bôi đen mới thấy: *nightmare*. Không giải nghĩa nó. Nhãn `███-███` / `██████` để trống trên thẻ tên.
- **B.** Chỉ làm trên hình, không nói.

**QĐ6 — Genevieve trong log:**
- **A (đề xuất).** Người dẫn chỉ nói điều trang cho thấy: tên người hỏi là Genevieve, và giữa log cô không biết mình đang ở đâu. Không nói đây có phải cùng Genevieve của Addendum V, không nói khi nào.
- **B.** Thêm một câu nối: người cuối cùng hiểu ra lời giải ở P05 là người ở trong buồng. (Rủi ro C7: nguồn không xác nhận.)

**QĐ7 — kết P06 (cũng là kết thân bài):**
- **A (đề xuất).** Sau tiếng thét và `<End Log>`, một nhịp lặng; người dẫn gọi lại NOTICE: tài liệu này được gửi sang từ một dòng thời gian không còn cứu được, "for cautionary purposes"; giờ ta biết lời cảnh báo nói về điều gì. Thẻ "TERMINATION ATTEMPT". Không đọc AU-6820, không nhắc 6747, không chốt bài học triết học.
- **B.** Kết trên tiếng thét + thẻ "TERMINATION ATTEMPT", không lời người dẫn; phần gọi lại NOTICE để cho outro (nếu có).

## 7. Craft dự kiến (đọc trực tiếp trước khi viết)

- `knowledge/NARRATOR_MOVES_EN.md`: B11 (im lặng có chức năng, quanh [DATA LOST] và giữa khổ), B10 (giữ mức chắc chắn: "appears", "vaguely"), B4 (chi tiết: Perfect, mười một lần, bảy người, 17/6), B5 (trả manh mối mà không tóm lại cả tập).
- EXEMPLARS + TTS_NOTES (`scp-english-narration`): đọc chú thích đỏ dòng riêng (H12), bleep/tag; khối log P05 làm mẫu nhịp người dẫn quanh loại 1.
- Corpus: đoạn kết tập có tài liệu bị biến đổi / người kể bị đảo vai trong `CORPUS_REGISTER.md`; sẽ ghi số P cụ thể trong header bản nháp.

## 8. Quarantine

Phiên này không mở `research/SCP-6820/inbox/`, `sources/reddit/`, `sources/declass/` hay bài giải thích cộng đồng nào. Không đọc bài SCP-682 hay SCP-6747; nếu QĐ2 = A, câu nhận diện chỉ dùng điều trang 6820 tự cho thấy và box giấy phép của nó.

## 9. Vòng 2 — user duyệt 2026-12-12

User: "QĐ4: Chỉ đoc 1 lần giọng nghiêm trọng đồng thời hiện lên màn hình dòng chữ tương ứng > sau đó dùng effect sfx gì đó tao cảm giác lỗi lặp r hiện lên màn hình > r hiện thêm 10 lần tốc độ nhanh dần. QĐ5: B. Còn lại theo đề xuất." và: "hay lưu tâm đến đoạn thơ, theo view người biên tặp đó là giọng của SCP-6820-A hay SCP-682 do đó cần đánh giá đúng và đoc theo hướng pu hợp (Trầm lặng, nguy hiểm và có thể chon giọng theo giới tính của SCP-682 nếu có thông tin)".

- QĐ4 (mới): NARRATOR đọc câu thủ tục **một lần**, giọng nghiêm, chữ hiện cùng lúc → SFX lỗi lặp, dòng hiện lại → thêm 10 dòng nhanh dần. Thay cả A và B.
- QĐ5 B: chữ trong suốt chỉ làm trên hình, không nói.
- Giọng bài thơ: đánh giá ghi ở `part06-review.md` header "Đánh giá giọng". Kết luận: người nói là SCP-6820-A, tức (theo dấu vết) SCP-682 đã bị xoá, nói qua máy và trộn với 3125. Bài SCP-682 (rev. 69, đọc 2026-12-12) dùng "it", **không ghi giới tính** → không gán giới; giọng trầm, thấp, chậm, bình thản, nguy hiểm; log thì khàn, đứt.

## 10. Vòng 3 — nhấn trong bài thơ (user 2026-12-12)

User: "Trong các câu thơ nên có điểm nhấn ví dụ ở câu cuối: finally you have proven worthy of true hatred — "true" "hatred" có thể tách làm 2 chữ đọc cách nhau ra để nhấn như 1 lời kết… có thể chỉ cần nhấn đúng 2 chữ cuối đó và làm visual để 2 chữ đó tách ra to và hiện trọn màn hình."
Áp dụng vào `part06-review.md` M39: chữ giữ nguyên (loại 1); ngừng ở audio (spoken-only) + timeline; "true" rồi "hatred" kín màn hình. Xét cả bài: chỉ khổ cuối được tách chữ; ngừng ngắn sau hai "finally"; đề xuất nhẹ (chờ user) chậm lại ở "but perfection" và "I am perfect". Bản trước: `archive/part06-review-draft1-before-poem-emphasis-2026-12-12.md`.

## 11. Vòng 4 — bỏ vai Dr. ██████ (user 2026-12-12, sau khi duyệt kịch bản)

User: "ROLE_DOCTOR_UNKNOWN chỉ có 1 câu mà phải chọn giọng thì k cần thiết > sửa thành narrator tường thuật lại có 1 kĩ thuật viên nhắc Genevieve về micro".
Phân loại đổi: lượt L1650 "(To Dr. Genevieve) That microphone has only so much gain, move it closer to it!" → **loại 2, NARRATOR kể lại**, gộp với hành động `< >` L1652 thành một câu (M44). Các lượt khác của log vẫn loại 1. Nguồn gọi người nói là "Dr. ██████". Vòng 4b (user 2026-12-12: "thay Doctor và tiếng nhiễu… 'Trong lúc Genevieve đang muốn tiếp tục thì Doctor [redaction] chen vào nhắc…'"): câu kể đọc "Before Genevieve can go on, Doctor [REDACTION SFX] cuts in: …"; không gán giới tính. Preview audition `preview-v10` (mã 4FE30F) bỏ, không chạy. Kịch bản sync lại; P06 vẫn approved theo ý user.

## 12. Vòng 5 — đề xuất đưa đoạn thơ xuống làm kết video (user 2026-12-12, chờ duyệt)

User (sau khi duyệt 65 take): "xem xét lại kịch bản có cách nào switch để đoạn thơ là cái kết của video không, tức là ta sẽ switch phần phụ lục kết thúc lên cũng giải thích mọi thứ rồi dùng đoạn thơ như 1 đoạn SCP-6820-A nói với tổ chức và cả người xem". Kèm ghi chú dựng: "trước khi vào đoạn thơ có khoảng nghỉ với nhạc nền chuẩn bị cho hoành tráng… như 1 cao trào… khi SCP-6820-A lần đầu lộ diện với quyền năng của mình".

### PA-B — thơ là cảnh cuối (đề xuất)

Thứ tự mới: M37 kế hoạch → M38 [DATA LOST] + *apotheosis* → **M39a hứa quay lại** (kết quả có đó, sẽ nghe ở cuối) → M41 tệp ẩn → M42 Perfect → M43 hồ sơ bị lật + 682 → M44 log + 682-B → **M45a NOTICE + dựng lại 3125/055** → **khoảng nghỉ + nhạc dâng** → **M39 thơ 13 khổ** → "true… hatred" kín màn hình → đen → thẻ "TERMINATION ATTEMPT".

Bỏ M40 (điểm dừng đọc hiểu sau thơ): phần nhắc 3125/055 chuyển lên **trước** thơ làm câu dựng (gieo lại ngay trước khi trả), phần "con nhện cưỡi lưng / ta mang chìa" bỏ, để người nghe tự nối khi nghe thơ. Không còn câu giải thích nào sau thơ.

| Tiêu chí | PA-A (hiện tại) | PA-B (thơ cuối) |
|---|---|---|
| C1 Đủ | Đạt | Đạt: mọi đơn vị còn; RESULT chỉ đổi chỗ trình bày, có báo trước |
| C2 Nhân quả | Đạt | Tốt hơn: "đọc như thể chính thứ được mô tả đã viết ra nó" (M43) → log → "hồ sơ không còn là của họ" (M45) → giọng của kẻ đã viết: thơ |
| C3 Nghe bằng tai | Đạt | Đạt, có điều kiện: M39a phải nói rõ "kết quả ở đây, ta sẽ quay lại ở cuối"; M41 đổi "Below the last line" → "Below the result" |
| C4 Kiểm soát tiết lộ | Đạt | Đạt: thứ tự trình bày khác thứ tự trang, nhưng không lộ gì sớm hơn; 682 vẫn được gọi tên ở M43 như cũ; thơ nghe sau khi người nghe đã biết người nói là ai |
| C5 Gieo/trả | Tốt | Tốt: 3125/055 được nhắc lại ngay trước thơ, "the key" và con nhện tự trả khi nghe |
| C6 Cuốn hút | Tốt | **Tốt hơn**: kết video bằng chính giọng của 6820-A, câu cuối "true… hatred" kín màn hình, đúng cao trào user muốn |
| C7 Đúng tri thức | Đạt | Đạt: không đổi điều nhân vật/hồ sơ biết; chỉ đổi lúc người nghe được nghe |

Cái giá: kết video không còn câu người dẫn sau cùng (câu NOTICE chuyển lên trước thơ). Cách hiểu "thơ nói với cả người xem" là đọc của người dẫn (ĐC): nguồn chỉ nói "you" = loài người; câu dựng chỉ gợi bằng NOTICE (tài liệu được gửi cho "mọi bên khác"), không khẳng định.

### Câu thay đổi (trước → sau), voice: thơ và log giữ nguyên take (không tốn credit); người dẫn render lại ~5 dòng (Aryice)

| # | Vị trí | Trước | Sau |
|---|---|---|---|
| 1 | M39-001 (người dẫn trước thơ) → thay bằng M39a ngay sau *apotheosis* | "The result that follows has no readings and no numbers in it. There are only short lines, set in the same type as the red words that have been breaking into this file." | "Under that word comes the result, and it is unlike anything else in this file. We will come back to it at the very end, because the page keeps going below it." |
| 2 | M40-001…005 | 5 câu đọc hiểu sau thơ | **Bỏ** (M40-002 và M40-004 chuyển xuống M45a, sửa lời, xem #5) |
| 3 | M41-001 | "Below the last line, after a long stretch of empty page, the page reports an error: …" | "Below the result, after a long stretch of empty page, the page reports an error: another file is available, click to view." |
| 4 | M45-001, M45-002 | Giữ nguyên lời (NOTICE; "…the file stopped being theirs.") | Giữ nguyên, nay đứng trước thơ |
| 5 | M45a (mới, sau #4) | — | "In the elevator, Genevieve said 6820-A carried pieces of 3125, picked up somewhere outside the Noösphere. Gears guessed it might have taken 3125 in entirely. And the one thing the Foundation carried in, on that last attempt, was SCP-055." |
| 6 | M45a (mới) | — | "So here, at last, is the result of that attempt. It has no readings and no numbers, only short lines, set in the same type as the red words that have been breaking into this file." |
| 7 | Sau thơ | M45 kết bằng thẻ | Thơ → đen → thẻ "TERMINATION ATTEMPT"; không lời người dẫn |

### Ghi chú dựng (user): cao trào trước thơ

Sau câu #6: khoảng nghỉ (~2–3 s gần im lặng: nền tắt, chỉ còn một tiếng trầm), rồi nhạc dâng (bed trầm, tăng dần, có nhịp đập chậm) vào khổ 1; nhạc giữ thấp dưới giọng (quy tắc nền dài dưới thoại −4…−12 dB, `EDIT_LESSONS.md`), dồn lên ở khổ 12–13, **cắt hẳn** ngay trước "true", để "true" và "hatred" đứng trên im lặng, kín màn hình; đen; thẻ. Nhạc là thủ công (brief), SFX qua `scp-sound-finder`. Áp dụng cho cả PA-A nếu user giữ thứ tự cũ (cao trào ở M39).


### 12b. Duyệt và thực hiện PA-B (2026-12-12)

User: "PA-B duyệt". Đã thực hiện đúng bảng mục 12 trong `part06-review.md` (bản cũ ở `archive/part06-review-PA-A-before-poem-finale-2026-12-12.md`). Chạy lại kiểm tra: verbatim M39/M44 exit 0; overlap 0; style pass vòng 4. Đã sync và thu 4 câu NARRATOR mới hoặc sửa; timeline dựng lại. Hai việc chuyển sang bản handoff CapCut P06: cue cao trào (nghỉ, nhạc dâng, cắt trước "true") và thẻ kết sau thơ.
