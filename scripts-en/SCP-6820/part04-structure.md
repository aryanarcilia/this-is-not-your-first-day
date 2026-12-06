# SCP-6820 P04 — hiểu toàn bộ SCP, thiết kế bố cục, phân loại thoại

Ngày 2026-12-05. Theo skill `scp-script-writer` bước 1–3 và `production/STRUCTURE_DESIGN.md`.
Phạm vi đề xuất: **M25–M30 = ADDENDUM 6820.IV: Termination Attempts** (TXT L1207–1311), phần F của `outline.md`. Bắt đầu ngay sau câu kết P03 ("The pages that follow record how they tried."), dừng ở END ADDENDUM, trước hội nghị khẩn 07/01/2022 (Addendum V).
Trạng thái: **user duyệt 2026-12-05**: PA1; QĐ1 B; QĐ2 đếm chấm ra 2521 (xem thử trong kịch bản); QĐ3 kể lại; QĐ4 A; QĐ5 A; yêu cầu giảm độ dài. Bản nháp: `part04-review.md`.

Lưới an toàn vòng học (AGENTS.md): `learning_audit.py audit` chạy đầu phiên → P00–P03 đều OK, 0 chỗ hở. Không có part nào `CHƯA HỌC`.

## 1. Đường đọc (bước 1)

**Đường B**, trong phiên này:

- Toàn bộ `research/SCP-6820/SOURCE_DIGEST.md` (§1–§8, gồm bảng đơn vị nguồn §5 từ N01 tới P1-A, bảng gieo/trả §6, chỗ chưa rõ §7, liên kết ngoài §8).
- Bài gốc TXT `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`: **L1198–1315** (cuối File 2 → toàn bộ Addendum IV → END ADDENDUM).
- HTML snapshot: **L6086–6157** (toàn bộ Addendum IV: khối nền đen `rgb(10,0,0)`, bảng 7 dòng, 6 ghi chú đỏ H06–H11 class `fncon lizard`, chữ in đậm/đặc biệt `bt st`, footnote omnikinetic, khối `papernote` font máy của tệp KATE, các link), L6056–6082 (H01–H05 để so cách đặt), L6175 (H12 ở V, chỉ để biết vị trí, chưa dùng).
- Nguồn liên kết bị chạm tới (theo digest §6, cả hai chiều): F1H/I01–I05 (O5-8 → IV01), F2D (vaguely-reptilian, RAGE-STATE → IV02, IV05), II-E (lò phụ thuộc → IV04), II01 (đào 50 triệu m³ → IV06), II-G (kho dữ liệu → IV06 DEEPWELL), II01 (giữ bí mật với GoI → IV05), III01 (dấu hữu cơ/Reptilia), III02 + §7 (khu C đã mất nhưng IV06 vẫn liệt kê C–H), E02 (079, "invariability"): đọc qua bảng đơn vị digest §5; nguyên văn các câu này đã được P01–P03 trích từ bài gốc.
- `outline.md` (quy ước, bảng phân loại, phần E–F, bảng ranh dừng), `notes.md` mục Addendum IV + 13 ghi chú đỏ (H06–H11) + thuật ngữ (Anti-Noösphere, omnikinetic, HATEFUL), `EPISODE_BRIEF.md` (các dòng M25–M30 và plant), `part03-structure.md` toàn bộ, `part03-review.md` (M24 và quy ước cue H0x).
- AGENTS.md, EDITORIAL_CONTRACT, STRUCTURE_DESIGN, skill scp-script-writer; STYLE_SYNTHESIS (mục "Comprehension is built into the scene").
- **Sẽ đọc khi viết** (sau khi duyệt): DIALOGUE_HANDLING, `templates/NARRATIVE_RETELLING.md`, `NARRATOR_MOVES_EN.md` (Part E, E1.9), skill `scp-english-narration` (EXEMPLARS §1–11, TTS_NOTES), các đoạn corpus ở mục 7.

## 2. Tự tóm (bước 1.3, lời của tôi)

- **SCP này là gì:** vũ khí Foundation tự chế (khu A là AI, khu B là PH-GOS sửa thực tại) để xoá -A bằng cách đẩy khái niệm của nó ra khỏi tư duy người. Kích hoạt 5/8/2021 thành công trên thế giới, nhưng máy nghĩ vượt người nên vẫn chứa -A trong phần tư duy ngoài Noösphere và bị -A làm hỏng. Máy thành vật chủ phải huỷ.
- **Cú lật và lúc hồ sơ tiết lộ:** cú lật chính (máy là vật chủ, -A là memeplex căm ghét) đã lộ ở P03. P04 có **một cú lật lớn** ở IV01: metadata cho thấy SCP-6820 **giữ, và luôn luôn giữ,** vị trí O5-8. Các cú sau nằm ngoài P04: vì sao máy thất bại (bản sao trong bộ nhớ, V), 3125/055 (V–VI), -A hoàn nguyên (VI, tệp cuối).
- **Người nghe vào P04 đã biết:** toàn bộ File 2: OVERKILL, 13 sink, quy trình ngập HCl, RAGE-STATE là gì, -A là memeplex căm ghét gồm năm thành phần (có HCl, "adaptiveness", "vaguely-reptilian"), 5 chữ đỏ đầu tiên chưa được giải thích, "It must be destroyed." / "Mutual."
- **Rời P04 phải biết:** sáu lần thử, mỗi lần đủ ý định → tương tác từng chặng → kết quả; máy đổi gì sau mỗi lần (O5-8 trong metadata; -A sửa được metadata/chú thích → đây là cơ chế của chữ đỏ; lõi lộn trái; buồng phủ hợp kim bất khả và màu HATEFUL; hai bán cầu quay như đồng hồ, GoI-004 thánh chiến; tệp KATE biến mất); không cách nào hiệu quả; ba người chết ở IV04; Site-01 bị hư hại nặng ở IV06.
- **P04 phải gieo:** sink bị phá (4 ở IV02 → 9 sink hỏng ở V); "adaptation" lặp mỗi lần (→ V "adaptation-meme"); quan hệ 079 với -A trước khi xoá (→ E02, giữ trung tính); "vaguely-reptilian vocalizations" (→ tệp cuối; giữ 682 như QĐ2 của P03); GoI biết vị trí (thế giới ngoài bắt đầu bị cuốn vào); chữ đỏ H06–H11 đúng chỗ; H06 *invariable* (→ E02 "invariability", trung tính, không chỉ ra).
- **P04 trả:** O5-8 là cố vấn dự án (F1H) và người hoài nghi ở hội nghị 2006 (I01–I05) → IV01; Gears nghi máy tự đưa mình vào lịch sử cùng ký ức (III04b) → IV01 đúng một phần theo cách khác (vẫn chỉ là thứ hồ sơ ghi, không nói thêm); 5 chữ đỏ ở P03 → IV02 ghi -A làm hỏng metadata bằng footnote/tô sáng; khu B có ống kính quan sát → IV01; khu A hình cầu, hai cực (ảnh) → IV02, IV05; khu E phụ thuộc hai chiều → IV04 tắt hết **trừ lò và lõi**; bí mật với các GoI (II01) → IV05; đào hơn 50 triệu m³ (II01) → IV06 lấp lại bằng đất đã đào; kho dữ liệu Site-01 (II-G) → IV06 tệp KATE biến khỏi DEEPWELL; HCl + RAGE-STATE (F2P) → IV05 dùng chính dung dịch axit; III04a INCONCLUSIVE/căm ghét → IV04 màu HATEFUL.
- **Giữ lại, không trả trong P04:** bản sao trong bộ nhớ, vì sao máy thất bại (V); 3125, 055; nhện; số 682; khu C (IV06 vẫn liệt kê C–H, giữ nguyên như nguồn, không giải thích); người dân thường mang thẻ trắng là ai (nguồn không nói).

## 3. Tính chất của đoạn này và hai phương án

Addendum IV là **log thử nghiệm**: một câu FOREWORD, rồi sáu khối cùng khuôn INTENTION → INTERACTION → RESULT, không ngày, không người phụ trách. Thứ tự có quan hệ nhân quả ngầm: IV02 phải giải mã hơn 60 giờ mới vào lại được lõi; kết quả IV02 (-A làm hỏng hồ sơ) là thứ IV04 dựa vào ("data salvaged from corrupted documents"); IV05 làm giữa một RAGE-STATE tự phát; IV06 nhắc "prior efforts". Mỗi lần dùng một loại vũ khí khác (hành chính, thông tin, khái niệm, một AI khác, sinh học, toàn năng) và **mỗi lần máy ra khỏi phép thử với một thứ mới**. Người nghe cần: hiểu từng công cụ vừa đủ để thấy vì sao họ tin nó sẽ thắng, theo dõi từng chặng, và cảm được nhịp leo thang. Rủi ro lớn nhất là thành catalogue "thử X, máy thích nghi".

### Phương án 1 — thứ tự hồ sơ, một cảnh một lần thử, cả Addendum IV trong P04 (**đề xuất**)

| Cảnh | Đơn vị | Nội dung |
|---|---|---|
| M25 | IV00 L1210 + IV01 L1214–1220 | Mở bằng FOREWORD (máy giờ là vector của chính thứ nó được chế ra để diệt). Lần 1: 2140-1 chỉnh sửa để hạ máy xuống D-Class hồi tố, lợi dụng chỉ thị cứng tuân thủ hành chính Foundation → chiếu lên tường xa trước ống kính khu B → vỏ khu A rung, một tấm dưới mở → đội sinh vật cao, méo, da tái, áo cam mang đồ nghề hàn huy hiệu khổng lồ lên mặt hướng camera, không chút thận trọng → người thừa quay vào → huy hiệu là một 2140-1 khác, chưa ai trong Foundation từng thấy vì ai thấy cũng hoá dân thường → cổ tự Daevite "one who sees" → **H06 invariable** → metadata: máy giữ, và luôn giữ, vị trí O5-8 (gọi lại hội nghị 2006) → nhà khoa học dân thường với thẻ E-Class trắng ở Site-01, tẩy nhớ, trả về xã hội |
| M26 | IV02 L1223–1227 | Lần 2: mô tả bằng lời của một infohazard ghi bằng ký hiệu ●●\|●●●●●\|●●\|● → hơn 60 giờ giải mã mới vào lại lõi → upload → 30 giây: mây đen từ hai cực trùm quả cầu, tiếng kêu "vaguely-reptilian" (**tiếng gầm INTRO quay lại**, user đã duyệt) + nhiễu âm đúng hiệu ứng infohazard → RAGE-STATE EVENT → **H07 vain** → bất đáp ~4 giờ → 4 PH-GOS bị tua đen kéo xuống đất vài mét, phá hệ lân cận → tua tan khi infohazard bị đẩy ra; sợi đen như ruy băng vương trên hình dạng nó trước khi demanifest → kết quả: -A tăng ảnh hưởng lên mọi văn bản mô tả nó bằng lời, làm hỏng metadata bằng **footnote và tô sáng** (người dẫn chỉ ra: đây là những chữ đỏ ta đã thấy từ File 2) → phần phụ không tái diễn |
| M27 | IV03 L1230–1276 | Lần 3: con trỏ khái niệm 2719; định nghĩa Anti-Noösphere = mọi ý nghĩ con người không thể nghĩ; mục đích ép -A rời máy → bảng **7 dòng đọc đủ** (hai dòng "Went further inside" đều đọc) → Inside → OUTSIDE → **H08 unwelcome** → lõi lộn trái, linh kiện bên trong lộ ra AKF-A; thứ bên trong vượt khả năng nhận thức của người; "Inside traumatized." |
| M28 | IV04 L1279–1285 | Lần 4: dữ liệu cứu từ hồ sơ hỏng (kết quả M26) gợi quan hệ giữa 079 và dạng -A trước khi xoá → 079 được cấp hồ sơ cũ + mới và tài nguyên tính toán qua ổ ngoài → xác nhận hiểu mức nghiêm trọng, đưa thuật toán đối kháng phức tạp, nhấn mạnh gây chết người, khuyên không quan sát → áp theo giờ chặt lên các khu tiếp cận được → mọi bộ phận tắt **trừ lò và lõi** (gọi lại khu E) → lõi ngủ 16 phút → mất điện từ toàn site, 3 nhân sự hành chính tăng cường chết; 1 giờ rồi hồi phục → buồng tái cấu trúc: bố trí giữ nguyên, mặt ngoài phủ hợp kim tungsten-kim cương "theoretically impossible", ống dẫn/siêu dẫn đổi sang beryllium-đồng; không nguồn sáng nào ngoài trắng mà ai cũng thấy màu HATEFUL → **H09 reunion** |
| M29 | IV05 L1288–1292 | Lần 5: virus para-organism 217 nhắm phần có thể là sinh học trong lõi → giữa một RAGE-STATE tự phát, pha 217 vào chính dung dịch HCl trước khi xả vào khu A → phản ứng ngay với dấu hữu cơ trong không khí lõi, bắt đầu tạo đại cấu trúc thì mất camera trong → camera ngoài: 22 phút sau mây hạt phản quang ra từ cổng tây → nanobot silicon-protein xếp thành bánh răng khổng lồ quanh xích đạo → hai bán cầu quay độc lập, theo chu kỳ, tiếng máy đồng hồ → GoI-004 (đủ 5 nhánh) bỗng biết vị trí, thánh chiến nhân danh WAN → **H10 unbroken** |
| M30 | IV06 L1295–1308 | Lần 6: lực omnikinetic (footnote) 001-KATE → gõ vào tệp KATE: đọc **nguyên văn** hai câu → "The file was then saved." → khu C tới H bị thay bằng đất dữ dội, lộn xộn; dầm siêu đặc và khung kim loại của các nỗ lực trước cong gãy, phần ngầm Site-01 hư hại nặng → đào vào A, B: hoàn toàn không đổi, máy cũng vậy → phân tích phân tử: vết khoáng và hữu cơ giữa các nguyên tử của buồng → tệp KATE biến khỏi DEEPWELL và mọi bản sao; "purportedly never been in circulation" → **H11 abhorrent** → END ADDENDUM. Kết P04 bằng một câu dẫn sang hội nghị khẩn mà không lộ nội dung V |

Mỗi cảnh cùng một khung nghe: **vì sao họ tin cách này sẽ thắng → thiết lập → từng chặng → kết quả → máy giờ có thêm gì**. Nhãn INTENTION / INTERACTION / RESULT lên thẻ hình, không đọc thành lời (quy tắc E1.9). Người dẫn đếm lần thử theo thứ tự trong hồ sơ ("the first attempt"…), không gán ngày, không nói "vài tuần sau".

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | FOREWORD, sáu khối, đủ chặng, bảng 7 dòng, footnote omnikinetic, tệp KATE, H06–H11 |
| C2 Nhân quả | Đạt | Mỗi lần thử đáp lại cái máy vừa có thêm; IV02→IV04 (hồ sơ hỏng), IV05 (RAGE-STATE tự phát), IV06 ("prior efforts") nối rõ |
| C3 Nghe bằng tai | Đạt, có điều kiện | Sáu công cụ lạ: mỗi cái một câu giải nghĩa từ chính bài 6820 (QĐ1). Bảng IV03 dễ rối: đọc theo cách ở QĐ3 |
| C4 Kiểm soát tiết lộ | Đạt | Không vượt Addendum IV; không nói bản sao trong bộ nhớ, 3125, 055, 682 |
| C5 Gieo/trả | Tốt | O5-8 trả ngay đầu part; cơ chế chữ đỏ trả ở M26 sau khi người nghe đã gặp 6 chữ (H01–H06) |
| C6 Cuốn hút | Tốt | Leo thang rõ: hành chính → thông tin → khái niệm → AI khác → sinh học → toàn năng; lần cuối mạnh nhất cũng thất bại, kết bằng tệp biến mất |
| C7 Đúng tri thức | Đạt | Thứ tự hồ sơ giữ nguyên nên không ngầm đổi trình tự sự kiện; không đoán động cơ 079 |

### Phương án 2 — cùng thứ tự, nhưng tách làm hai part

P04 = M25–M27 (FOREWORD, IV01–IV03: đánh vào thân phận, thông tin, khái niệm), kết ở "Inside traumatized."; P05 = M28–M30 (IV04–IV06: nhờ AI khác, sinh học, toàn năng). Các part sau đánh số lùi một (V thành P06…).

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | |
| C2 Nhân quả | Đạt | Nhưng mối nối IV02 → IV04 (hồ sơ hỏng) bị cắt qua hai part |
| C3 Nghe bằng tai | Đạt | Mỗi part ngắn hơn (~7–8 phút) |
| C4 Kiểm soát tiết lộ | Đạt | |
| C5 Gieo/trả | Đạt | |
| C6 Cuốn hút | Khá | "Inside traumatized." là điểm dừng mạnh; nhưng mất cảm giác sáu lần liền một mạch |
| C7 Đúng tri thức | Đạt | |

### Đề xuất

**Phương án 1.** Addendum IV là một khối liền, có END ADDENDUM riêng, và sức nặng của nó nằm ở chỗ sáu lần thử nối nhau mà lần nào máy cũng mạnh lên. Ước lượng 2.000–2.500 từ (~13–16 phút), tương đương P02, vẫn là một đơn vị sản xuất được. Phương án 2 chỉ đáng chọn nếu bạn muốn chia nhỏ để làm voice/hình nhanh hơn.

## 4. Bản đồ thứ tự trình bày (phương án 1)

Không đơn vị nào đổi vị trí.

| Đơn vị | TXT / HTML | Cảnh |
|---|---|---|
| Tiêu đề Addendum IV + FOREWORD | L1207–1210 / H6088–6090 | M25 |
| IV01 INTENTION, INTERACTION (2 đoạn) + H06 | L1214–1218 / H6092–6094 | M25 |
| IV01 RESULT | L1220 / H6095 | M25 |
| IV02 INTENTION, INTERACTION + H07, RESULT | L1223–1227 / H6097–6099 | M26 |
| IV03 INTENTION, bảng 7 dòng + H08, RESULT | L1230–1276 / H6101–6137 | M27 |
| IV04 INTENTION, INTERACTION (2 đoạn), RESULT + H09 | L1279–1285 / H6139–6142 | M28 |
| IV05 INTENTION, INTERACTION, RESULT + H10 | L1288–1292 / H6144–6146 | M29 |
| IV06 INTENTION + footnote omnikinetic, tệp KATE, "The file was then saved.", RESULT (2 đoạn) + H11 | L1295–1308 / H6148–6155 | M30 |
| END ADDENDUM | L1311 / H6157 | M30 (thẻ, không đọc) |

## 5. Phân loại thoại và chữ cần diễn (bước 3, chờ duyệt)

Addendum IV **không có hội thoại**. Các loại chữ:

| # | Đoạn nguồn | Cảnh | Loại | Lý do / cách làm |
|---|---|---|---|---|
| 1 | FOREWORD + sáu khối INTENTION/INTERACTION/RESULT (L1210–1308, trừ dòng 2–5 dưới) | M25–M30 | Không phải hội thoại | NARRATOR kể lại đủ ý từng câu, theo từng chặng. Trích ngắn, báo rõ là nguyên văn, các cụm có giá trị: "one who sees", "occupies, and has always occupied, the position of O5-8", "vaguely-reptilian vocalizations", "footnotes and highlighting", "elude human conception", "Inside traumatized.", "theoretically impossible", "the color HATEFUL", "in the name of WAN", "purportedly never been in circulation". Giữ mức chắc chắn: "some form of relationship", "possible biological elements", "translating roughly", "purportedly" |
| 2 | Bảng con trỏ IV03, 7 dòng POINTER/OUTCOME (L1236–1272) | M27 | **1** (nguyên văn từng ô, đúng thứ tự) | Manh mối chính của phép thử, chữ đã cố ý lạ ("Became inside."), không kể lại được mà không mất nghĩa. NARRATOR đọc; cách đọc xem QĐ3. Màn hình dựng bảng từng dòng |
| 3 | Tệp KATE: "AKF-A, SCP-6820, and SCP-6820-A will immediately and entirely be removed from existence upon the saving of this document. The area physically occupied by AKF-A and SCP-6820 will be filled with the material that was excavated from it." + "The file was then saved." (L1301–1304) | M30 | **1** (nguyên văn) | Văn bản là chính hành động của phép thử, và vế thứ hai được trả ngay trong kết quả (đất lấp lại, nhưng sai chỗ). NARRATOR đọc như trích dẫn; màn hình chữ font máy gõ từng chữ (khối `papernote` của nguồn) |
| 4 | 6 ghi chú đỏ H06 *invariable* (sau "one who sees"), H07 *vain* (sau RAGE-STATE EVENT), H08 *unwelcome* (sau OUTSIDE), H09 *reunion* (sau HATEFUL), H10 *unbroken* (sau WAN), H11 *abhorrent* (sau "never been in circulation") | M25–M30 | **1** (từng chữ, đúng vị trí) | Giữ cách đã duyệt ở P03: NARRATOR đọc, dòng riêng ngay sau chữ nó bám vào; voice filter CapCut Glitchy, glitch đỏ `#C72E33` kèm chữ; cue `[VISUAL H0x]`. Người dẫn không giải nghĩa từng chữ (notes.md: không suy động cơ) |
| 5 | Chữ in đặc biệt trong nguồn: RAGE-STATE EVENT, OUTSIDE, HATEFUL, RAGE-STATE, WAN (class `bt st`, WAN font máy) | M26–M29 | Đọc như lời kể | Chỉ là cách trình bày; ghi chú để bước dựng làm thẻ chữ giống RAGE-STATE ở P03 |

## 6. Năm quyết định cần user chọn

**QĐ1 — giải nghĩa sáu công cụ (2140-1, ký hiệu infohazard, 2719, 079, 217, 001-KATE):**
- **A (đề xuất).** Chỉ dùng những gì bài 6820 tự nói (mỗi INTENTION đã mô tả công cụ: "onto-memetic trigger" có chỉ thị hành chính, "infohazardous trigger", "variable abstract-metaphysical concept pointer", "non-conscripted AI system", "viral para-organism", "insurmountable omnikinetic force" + footnote). Đủ để hiểu vì sao họ chọn nó. Đúng quy tắc outline: chưa đọc hồ sơ liên kết thì không thêm.
- **B.** Tôi tải và đọc 6 trang SCP liên kết (bài gốc trên wiki, không phải giải thích cộng đồng), lưu snapshot vào `research/SCP-6820/sources/`, rồi thêm tối đa một câu giải nghĩa mỗi công cụ, ghi rõ nguồn. Tốn thêm một vòng research; nguy cơ kể lan sang truyện khác (outline M30: "không retell toàn truyện Nakayama").

**QĐ2 — đọc ký hiệu ●●|●●●●●|●●|● thế nào:**
- **A (đề xuất).** Không đọc ký hiệu. Người dẫn: "an infohazard the file can only write as a row of dots and bars"; màn hình hiện đúng ký hiệu. Không nói số SCP (bài chỉ để link, không in số).
- **B.** Nói số SCP của link (2521). Không đề xuất: bài cố ý không in số.

**QĐ3 — cách đọc bảng 7 dòng của IV03:**
- **A (đề xuất).** Người dẫn giải trước hai cột ("On the left, what the pointer was aimed at. On the right, what happened."), rồi đọc từng dòng đủ hai ô theo dạng "SCP-6820. Became inside." Bảy dòng, kể cả hai dòng "Went further inside." giống nhau. Dòng cuối "Inside. OUTSIDE." rồi H08. Màn hình hiện bảng lớn dần.
- **B.** Đọc đủ nhãn mỗi dòng: "Pointer: SCP-6820. Outcome: became inside." Rõ hơn nhưng nặng tai (14 lần nhãn).

**QĐ4 — mức gọi lại O5-8 ở IV01 (cú lật lớn của part):**
- **A (đề xuất).** Người dẫn nhắc đúng những gì người nghe đã nghe: O5-8 đứng tên dẫn dự án ở đầu File 1, và là người hoài nghi trong cuộc họp ngày 6/6/2006; rồi đọc nguyên văn "occupies, and has always occupied, the position of O5-8"; rồi người dân thường với thẻ trắng. Kết bằng điều hồ sơ không nói: không nói người đó là ai, cũng không nói người ngồi trong phòng năm 2006 là gì. Không khẳng định hai người là một.
- **B.** Chỉ kể kết quả, không gọi lại hội nghị; để người nghe tự nối.

**QĐ5 — kết part (M30 → V):**
- **A (đề xuất).** Một câu dẫn ngắn: hồ sơ khép Addendum IV, phần tiếp theo có ngày, và nó ghi lại một cuộc họp khẩn. Không nói ai, ở đâu, chuyện gì.
- **B.** Kết bằng "abhorrent" và nhịp lặng, không câu dẫn; câu chuyển để đầu P05.

## 7. Craft dự kiến (đọc trực tiếp trước khi viết)

- `knowledge/STYLE_SYNTHESIS.md` "Comprehension is built into the scene": mỗi thử nghiệm giữ lý do, thiết lập, các chặng, kết quả, cái đổi sau đó.
- `knowledge/NARRATOR_MOVES_EN.md` Part E (đặt người nghe vào chỗ, hình ảnh từ nguồn, chuyển cảnh trong truyện) và E1.9 (nhãn lên thẻ, lời kể theo người/vật).
- EXEMPLARS §8–11 (P03: kể gọn, trích lồng vào lời kể; cách dẫn chữ đỏ), TTS_NOTES (RAGE-STATE → "rage state", đuôi "..." cho câu một chữ).
- Corpus: tìm và đọc các đoạn kể log thử nghiệm/leo thang trong `CORPUS_REGISTER.md` (dự kiến 6747 và 6659 nếu có đoạn thử nghiệm); sẽ ghi số P cụ thể trong header bản nháp.
- Moves dự kiến: B2 (thuật ngữ → nghĩa thường: D-Class, Anti-Noösphere, pointer, omnikinetic, GoI), B4 (chỉ chi tiết: "has always occupied"; "the material that was excavated from it" so với 50 triệu m³), B5 (trả: O5-8, khu E, chữ đỏ, kho G, GoI), B10 (giữ mức chắc chắn: "some form of relationship", "purportedly").

Ước lượng thô: 2.000–2.500 từ, khoảng 13–16 phút. Không phải quota.

## 8. Quarantine

Phiên này không mở `research/SCP-6820/inbox/`, `sources/reddit/`, declass/explainer nào, và không đọc `notes.md` §8. Đủ điều kiện viết lời.

## 9. Vòng 2 — phản hồi user 2026-12-05 và đề xuất mới

User trả lời: QĐ1 **B**; QĐ2 tìm cách vừa giữ hồ sơ vừa nói được ký hiệu là SCP-2521; QĐ3 viết thành văn giải thích bảng ("chỉ đọc SCP-6820 became inside thì không hiểu gì"); QĐ4 cần giải thích cú lật trước khi chọn; QĐ5 **A** (chốt). Bố cục PA1/PA2 chưa trả lời.

**QĐ1 B — đã làm:** tải 6 bài gốc liên kết, tóm ở `research/SCP-6820/sources/linked/LINKED_DIGEST.md`. Mỗi công cụ một hai câu, đặt ngay ở INTENTION của lần thử đó, nói rõ là "theo hồ sơ riêng của nó". Hai chỗ **phải giấu** vì lộ SCP-682 (đang giữ tới tệp cuối): đoạn 079 từng nhốt chung với 682, và các dòng 682 trong log của 2719.

**QĐ2 — đề xuất C (mới):** màn hình hiện đúng ký hiệu ●●|●●●●●|●●|●, rồi các chấm đếm thành số 2 · 5 · 2 · 1 → "SCP-2521". Người dẫn: hồ sơ không viết tên nó, chỉ có dãy chấm; đếm chấm thì ra 2521; hồ sơ của chính nó không có chữ nào, chỉ có hình, vì nó tới lấy mọi thông tin về nó được viết, lưu hay nói thành lời (và lấy luôn người viết). Rồi chỉ ra cái táo bạo: Foundation cố ý nạp một **mô tả bằng lời** về nó vào máy. Không đọc ký hiệu thành âm.

**QĐ3 — đề xuất (chờ user OK):** đổi bảng IV03 từ loại 1 sang **loại 2 có bản nguyên văn trên màn hình**. Màn hình dựng đủ 7 dòng nguyên văn; người dẫn kể bằng văn từng bước, trích các chữ khoá ("became inside", "went further inside", "found 'Inside'", "OUTSIDE"), không đọc từng ô. Phần nào là diễn giải của người dẫn thì nói rõ, vì hồ sơ không giải thích từng dòng. Cần user xác nhận việc đổi loại (hợp đồng: thay đổi ngoài danh sách kỹ thuật phải hỏi).

**QĐ4 — giải thích cú lật gửi user trong chat**; vẫn chờ chọn A/B.
