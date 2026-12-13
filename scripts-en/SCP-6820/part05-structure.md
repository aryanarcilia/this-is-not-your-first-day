# SCP-6820 P05 — hiểu toàn bộ SCP, thiết kế bố cục, phân loại thoại

Ngày 2026-12-06. Theo skill `scp-script-writer` bước 1–3 và `production/STRUCTURE_DESIGN.md`.
Phạm vi đề xuất: **M31–M36 = ADDENDUM 6820.V: Emergency Conference** (TXT L1318–1448), phần G của `outline.md`. Nối sau câu kết P04 ("It is the transcript of an emergency conference."), dừng ở AFTERWORD/END ADDENDUM, trước Addendum VI.
Trạng thái: **user duyệt 2026-12-06**: PA1; phân loại ok; QĐ1 B (câu 3125, 055 ok); QĐ2 A; QĐ3 bleep "fuck" + "shit"; QĐ4 A (mục 9–10). Bản nháp: `part05-review.md`.

Lưới an toàn vòng học (AGENTS.md): `learning_audit.py audit` chạy đầu phiên → P00–P04 đều OK, 0 chỗ hở. Không có part nào `CHƯA HỌC`.

## 1. Đường đọc (bước 1)

**Đường B**, trong phiên này:

- Toàn bộ `research/SCP-6820/SOURCE_DIGEST.md` (§1–§8).
- Bài gốc TXT `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`: **L1310–1463** (END Addendum IV → toàn bộ Addendum V → INTENTION/INTERACTION của Addendum VI, chỉ để biết kế hoạch được dùng thế nào, không viết vào P05).
- HTML snapshot: **L6159–6246** (toàn bộ Addendum V: H12 class `fncon lizard`, chữ `bt st` RAGE-STATE EVENT và PENTAGONAL RED, `<tt>rage-state</tt>`, các chữ in nghiêng, link `/scp-3125`, và **class `.no` (chữ trong suốt) trên O5-7, O5-10, O5-12**); CSS `.no { color: transparent; }` H207–209.
- Đoạn gốc của mọi chỗ gieo/trả nối với V (digest §6, cả hai chiều): **L712–714** (F1D: bản ghi khái niệm duy nhất "likely stored, inaccessibly, within SCP-6820"), **L790–806** (I04–I05: "only partially intersect with the Noösphere", "As far as we understand it", "killable"), **L999–1007** (III04b: Gears nhớ việc mà không nhớ nội dung; máy "erased the access shaft"; "by any means necessary"), **L1149–1157** (F2P: 13 PH-GOS, đội bảo trì, ngưỡng "a majority of the Sinks" → bỏ AKF-A, ngập HCl), **L1187–1198** (F2D: "adaptiveness", "foreign ideatic predators", RAGE-STATE), **L1493–1539** (VI: nhện năm chân, khoá, chìa — để biết cái **không được** lộ ở P05).
- `outline.md` (quy ước vai, bảng phân loại, phần G M31–M36, bảng ranh dừng), `notes.md` mục Addendum V, VI, bảng 13 chú thích (H12), thuật ngữ §7 (antimeme, memeplex, XK); `EPISODE_BRIEF.md` reveal plan (M31–M36, M37–M40) và bảng manh mối; `part04-structure.md` (làm mẫu); cuối `part04-review.md` (M30, QA); các câu P01–P04 có chữ Noosphere/Sinks/adapt (để nối thuật ngữ đã duyệt); một khối thoại P01 (M05–M06) để giữ định dạng loại 1.
- AGENTS.md, EDITORIAL_CONTRACT (toàn bộ), DIALOGUE_HANDLING, `templates/NARRATIVE_RETELLING.md`, STRUCTURE_DESIGN, skill scp-script-writer.
- **Sẽ đọc khi viết** (sau khi duyệt): `knowledge/README.md` → STYLE_SYNTHESIS → NARRATOR_MOVES_EN (Part E) → CORPUS_REGISTER + đoạn corpus về cảnh hội thoại/khủng hoảng; skill `scp-english-narration` (EXEMPLARS, TTS_NOTES); và nếu QĐ1 = B, bài gốc SCP-055 và SCP-3125.

**Khai thật về quarantine:** khi tìm mục Addendum V trong `notes.md` bằng grep, tôi đã thấy 3 dòng của `notes.md` §8 (bảng "Reddit: nhận định cần kiểm/đã kiểm", L332–334: 3125 bị nuốt trọn, 055 là chìa, 055 là mảnh của -A) kèm phán quyết đối chiếu với bài gốc. Đây là ghi chú của dự án, không phải văn bản Reddit/declass, và không có câu văn nào để chép; nội dung trùng với điều digest đã nói (giữ ở mức suy đoán). Không mở `inbox/`, `sources/reddit/`, `sources/declass/`. Nếu bạn muốn chặt hơn, tôi viết P05 ở một phiên sạch.

## 2. Tự tóm (bước 1.3, lời của tôi)

- **SCP này là gì:** Foundation tự chế một cỗ máy (khu A là AI, khu B là PH-GOS sửa thực tại) để xoá -A, thứ họ không giết nổi suốt hơn nửa thế kỷ, bằng cách đẩy khái niệm của nó ra khỏi tư duy loài người. Kích hoạt ngày 5/8/2021: thế giới quên -A, chỉ còn lòng căm ghét. Nhưng máy nghĩ vượt người, một phần tư duy của nó nằm ngoài Noösphere, nên -A vẫn sống trong đó, làm hỏng nó, và máy thành vật chủ: tự trị, sửa thực tại, tự chèn mình vào lịch sử thành O5-8, chen chữ đỏ vào chính hồ sơ.
- **Các cú lật và lúc hồ sơ tiết lộ:** máy là vật chủ, -A là memeplex căm ghét (File 2, đã kể ở P03); máy luôn giữ ghế O5-8 (IV01, P04). **Cú lật của P05:** ngay trong cuộc họp, người ta nói ra lần đầu **vì sao** máy thất bại: nó chỉ xoá -A khỏi tư duy người, không khỏi tư duy của chính nó, nên trong bộ nhớ nó còn một bản sao. Từ đó có kế hoạch: dùng một "anti-idea" (SCP-055) giữ -A tránh xa đủ lâu để máy hiểu điều đó và tự xoá mình. Sau P05: kế hoạch được thử nhưng mất dữ liệu, rồi giọng -A nói nó đã hoàn hảo (nhện năm chân, chìa khoá), rồi tệp cuối kiểu 682 và log Genevieve.
- **Người nghe vào P05 đã biết:** sáu lần thử đều thất bại và lần nào máy cũng ra về với thứ mới; 13 Sink và đội bảo trì; quy trình khi quá nửa Sink hỏng (bỏ AKF-A, ngập HCl); RAGE-STATE; -A thích nghi ("adaptiveness"); 11 chữ đỏ; ngày 7/1/2022 và chữ "emergency conference" (câu cuối P04).
- **Rời P05 phải biết:** chín Sink hỏng cùng lúc, đội bảo trì bị thứ gì đó điều khiển và đang đấu lại Sink chứ không sửa; một memeplex từng gây tận thế quay lại, theo Genevieve là biến thể của -A mang yếu tố 3125, gặp nhau ngoài Noösphere (Gears: có thể đã nuốt trọn); ba trong bốn O5 biến mất (O5-7 ra khỏi khung, O5-10 và O5-12 bị chi đỏ ngũ giác đâm); họ không còn nhớ đã từng thử gì (kể cả bom); lý do thất bại (bản sao trong bộ nhớ máy); kế hoạch dùng SCP-055. Kết P05: có kế hoạch, chưa có kết quả.
- **P05 phải gieo:** 3125 (→ VI nhện năm chân; **không** nói hình dạng nhện), "adaptation-meme" (→ VI "adaptation-concept"), SCP-055 / "anti-idea" (→ VI dùng làm thuốc quên; **không** nói 055 là chìa), giả thuyết "subsumed the entity entirely" (→ VI "I let it ride on my back"; giữ là suy đoán của Gears), H12 *epiphany*, số phận O5-7 (không trả, giữ trống như nguồn).
- **P05 trả:** F1D "only extant record… likely stored, inaccessibly, within SCP-6820" (P01) → Gears/Genevieve: bản sao trong bộ nhớ; I04 "only partially intersect" / "As far as we understand it" (P01) và F2D "foreign ideatic predators" (P03) → "encountered it outside the Noösphere"; F2P 13 Sink + đội bảo trì + ngưỡng quá nửa (P03) → chín Sink hỏng cùng lúc, chính đội bảo trì quay sang đấu lại Sink; IV02 bốn Sink bị kéo xuống (P04) → nay chín; III04b Gears nhớ việc mà không nhớ nội dung (P02) → "it'd help if we could remember what we've already tried" và "You think they — we — never tried bombing the thing?"; III04b "erased the access shaft" (P02) → "The access shaft was inexplicably sealed"; F2D "adaptiveness" + "It always adapts" xuyên P03–P04 → "It always adapts to us, so how can we adapt to it?"; ví dụ "đỏ: giận dữ, khao khát, ác ý" (P01) → ánh đỏ hành lang, chi PENTAGONAL RED (chỉ để hình, không bình luận).
- **Giữ lại, không trả trong P05:** nhện năm chân, chìa khoá, kết quả thử 055, SCP-682, tệp cuối, số phận O5-7, ngưỡng HCl có được kích hoạt hay không (nguồn không nói).

## 3. Tính chất của đoạn này và hai phương án

Addendum V là **một bản ghi video liền mạch, thời gian thực**: sáu người trong một thang máy đang xuống bunker, vừa xem camera vừa cãi nhau, trong lúc người quanh họ biến mất từng người một. Đây là cảnh "sống" duy nhất của cả hồ sơ, và cũng là nơi lời giải được nói ra. Mọi lượt thoại đều mang mâu thuẫn hoặc manh mối. Người nghe cần: biết ai đang nói (sáu giọng, bốn người chỉ có số), theo được những gì camera cho thấy (chỉ có hành động trong `< >`), và nghe trọn chuỗi suy luận ở cuối mà không bị người dẫn nói trước. Rủi ro lớn: người dẫn chen quá nhiều làm vỡ nhịp; hoặc chen quá ít làm người nghe lạc ở 3125/055.

### Phương án 1 — thứ tự hồ sơ, một cuộc họp liền, chia sáu cảnh để review (**đề xuất**)

| Cảnh | Đơn vị (TXT) | Nội dung |
|---|---|---|
| M31 | V00 L1318–1342, L1350 | Không lặp ngày/"emergency conference" (P04 đã nói). Mở bằng FOREWORD: RAGE-STATE tự phát → **H12 epiphany** → chín PH-GOS hỏng cùng lúc. Người dẫn chỉ ra: chín trên mười ba, quá nửa, đúng ngưỡng File 2 đặt ra để bỏ cơ sở và ngập axit; hồ sơ không ghi có ai mở van hay không. → đội bảo trì OVERKILL phát tín hiệu cầu cứu, sơ tán toàn site → đường hầm vào bị bịt kín, không rõ lý do (gọi nhẹ: lần trước Gears ghi máy đã xoá đường hầm) → kẹt người dưới đất, mất liên lạc. Khung: sáu người trong một buồng thang máy lớn đang xuống bunker chỉ huy omni-secure; giới thiệu người dự theo header: bốn thành viên Hội đồng Giám sát O5-3, O5-7, O5-10, O5-12; Giám đốc dự án Gears; Giám đốc Essophysics Genevieve |
| M32 | V01 L1352–1368 | O5-7 hỏi bảo trì/sửa Sink → Gears chiếu feed lên tường: hành lang tối, ánh đỏ, tiếng thét nghẹn, tiếng cười méo, nữ kỹ thuật viên áo dính chất lỏng sẫm vẫy tay, bàn tay không còn ngón → O5-10 chửi, nôn → Gears: có thứ, có thể là 6820-A, đang điều khiển họ → O5-3 đòi cứu → im lặng → O5-3 thúc → Gears: "Sophia… They're not human anymore." → O5-7 bước ra khỏi khung, không còn được thấy hay nghe nữa |
| M33 | V02 L1370–1376 | O5-3 (bực): nó muốn gì, họ đang làm gì → thêm người tràn vào khung, chỉnh dây hở ở chân một PH-GOS, không đồ bảo hộ; một đám kỹ thuật viên áo đẫm máu, thiếu ngón hoặc cả bàn tay, mỉm cười, với lên phủ camera bằng chân tay → mất tín hiệu → Gears: camera cuối; không sửa, mà hiệu chuẩn lại hoặc đấu lại toàn bộ Sink → O5-12: làm gì bây giờ |
| M34 | V03 L1378–1394 | Genevieve: "Hey — you need to see this." → tablet mọi người nhận thông báo, O5-12 thở hắt → memeplex rất hung hãn từng gây XK vài thập kỷ trước tái xuất → O5-10: lại một khái niệm thù địch? nó gây ra rage-state? → Genevieve: không; tín hiệu là đột biến của cấu trúc memetic -A có yếu tố khái niệm 3125; nếu là 3125 đầy đủ thì đã chết hết; đoán adaptation-meme gặp nó ngoài Noösphere và buộc phải thích nghi → Gears: có thể đã nuốt trọn; phải đưa Sink trở lại → **người dẫn (tuỳ QĐ1):** 3125 là gì, đặt sau lượt Gears → chi đỏ ngũ giác từ ngoài khung đâm O5-10 và O5-12 từ sau lưng; hai người biến mất không một tiếng → thang kẽo kẹt chậm lại, dừng, mở vào buồng trung tâm bunker → **(tuỳ QĐ2)** chỉ ra tên ba O5 vốn trong suốt trên trang |
| M35 | V04 L1396–1402 | O5-3: kích hoạt đầu đạn tại chỗ → Gears: "You think they — we — never tried bombing…", sợ nó thích nghi với vũ khí năng lượng → Genevieve: không ai ném bom; "We solve problems, not obliterate them"; nó luôn thích nghi với ta, ta thích nghi với nó thế nào → im lặng |
| M36 | V05 L1404–1440 | Genevieve: các vị được biết mọi thứ → Gears: giá mà nhớ được đã thử gì → O5-3: có vài thứ chỉ vài người biết → Genevieve bắt được chữ "remembering": mối đe dọa phản ký ức (antimemetic), ta có antimeme khác không → O5-3: có một cái ở đây, ít ai biết, vì lý do hiển nhiên → gửi tài liệu → Gears: "There is no SCP-055." → "Gold star for missing the point." → Gears: nó giúp gì → Genevieve: vì sao 6820 thất bại → Gears: chỉ xoá khỏi tư duy **người**, không khỏi tư duy của nó → Genevieve: còn bản sao trong bộ nhớ; làm AI hiểu điều đó, nó sẽ phải tự xoá, nếu giữ adaptation-meme tránh xa đủ lâu → O5-3: bằng cách nào → "I've got an anti-idea." → **người dẫn (tuỳ QĐ1):** 055 là gì, đặt sau "Gold star…" hoặc sau câu cuối → kết (QĐ4) |

Người dẫn chỉ làm bốn việc: dựng khung (M31), kể hành động trong `< >`, nói ai đang nói khi cần, và tối đa hai chỗ giải nghĩa (3125, 055) đặt **sau** lượt thoại, không trước. Không tóm lời giải trước khi Gears/Genevieve nói (outline M36). Cảnh chia để review; khi dựng là một cuộc họp liền, không timeskip.

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | Header, FOREWORD + H12, 30 lượt thoại, 11 chỗ hành động/im lặng/giọng, AFTERWORD |
| C2 Nhân quả | Đạt | Sink hỏng → xem feed → mất camera → biết vì sao (3125) → mất người → đề xuất bom → bác → nhớ → antimeme → lời giải; mỗi bước sinh ra bước sau |
| C3 Nghe bằng tai | Đạt, có điều kiện | Sáu giọng, bốn người chỉ có số: giới thiệu đủ ở M31, người dẫn gọi tên khi O5-10/O5-12 nói lần đầu; thẻ tên trên hình |
| C4 Kiểm soát tiết lộ | Đạt | Không nói nhện, chìa, kết quả VI, 682 |
| C5 Gieo/trả | Tốt | Trả F1D (P01) đúng lúc Gears nói ra; trả ngưỡng Sink/axit (P03), trí nhớ của Gears (P02) |
| C6 Cuốn hút | Tốt | Áp lực tăng theo thang máy đi xuống; người biến mất giữa câu; kết bằng một câu ngắn mở ra phần sau |
| C7 Đúng tri thức | Đạt | Giữ "possibly", "I'd guess", "may even", "probably"; số phận O5-7 để trống |

### Phương án 2 — mở ngay trong bản ghi, rồi lùi lại FOREWORD

M31 mở bằng hình đầu tiên của feed (hành lang đỏ, bàn tay không ngón vẫy), rồi người dẫn lùi lại: "Trước khi bản ghi bắt đầu, phần FOREWORD cho biết…" (chín Sink, cầu cứu, đường hầm bịt, thang máy, người dự). Sau đó quay lại O5-7 hỏi và chạy tiếp như PA1.

| Tiêu chí | Đánh giá | Ghi chú |
|---|---|---|
| C1 Đủ | Đạt | |
| C2 Nhân quả | Yếu | Câu hỏi đầu của O5-7 ("repair the Sinks?") chỉ có nghĩa sau FOREWORD; phải phát hình feed hai lần |
| C3 Nghe bằng tai | Yếu | Người nghe vào cảnh khi chưa biết ai, ở đâu |
| C4 Kiểm soát tiết lộ | Đạt | Cùng một tài liệu |
| C5 Gieo/trả | Đạt | |
| C6 Cuốn hút | Tốt hơn ở 10 giây đầu | Nhưng P04 đã kết bằng câu dẫn vào cuộc họp, nên móc câu này ít cần |
| C7 Đúng tri thức | Đạt | |

### Đề xuất

**Phương án 1.** Bản ghi đã tự leo thang theo thời gian thực; chen một cú mở ngược chỉ làm người nghe lạc ai/ở đâu, trong khi P04 đã kéo người nghe tới cửa cuộc họp. Ước lượng ~1.300–1.600 từ lời nói (~8–10 phút), khoảng 450 từ trong đó là thoại nguyên văn (cả bản ghi kể cả hành động ~700 từ).

## 4. Bản đồ thứ tự trình bày (phương án 1)

Không đơn vị nào đổi vị trí.

| Đơn vị | TXT / HTML | Cảnh |
|---|---|---|
| Tiêu đề V, header VIDEO TRANSCRIPT OVERKILL/13, ngày, người dự | L1318–1334 / H6161–6174 | M31 (thẻ + người dẫn giới thiệu người dự; ngày không nhắc lại bằng lời) |
| FOREWORD + H12 | L1337 / H6175 | M31 |
| «BEGIN TRANSCRIPT» + hành động thang máy | L1342–1350 / H6179–6183 | M31 (thẻ; người dẫn kể) |
| Lượt O5-7 → O5-7 ra khỏi khung | L1352–1368 / H6185–6193 | M32 |
| O5-3 → O5-12 | L1370–1376 / H6194–6197 | M33 |
| Genevieve "Hey" → thang dừng | L1378–1394 / H6198–6206 | M34 |
| Warheads → im lặng | L1396–1402 / H6207–6210 | M35 |
| "Come on…" → "anti-idea", «END», AFTERWORD, END ADDENDUM | L1404–1448 / H6211–6232 | M36 |

## 5. Phân loại thoại (bước 3, chờ duyệt)

| # | Đoạn nguồn | Cảnh | Loại | Lý do / cách làm |
|---|---|---|---|---|
| 1 | Header + FOREWORD (L1322–1337) | M31 | Không phải hội thoại | NARRATOR kể lại đủ ý. Trích nguyên văn ngắn khi có giá trị: "inexplicably sealed". Ngày đã nói ở P04, chỉ để thẻ hình |
| 2 | H12 *epiphany* (sau RAGE-STATE EVENT, L1337) | M31 | **1** (một chữ, đúng vị trí) | Như P03/P04: NARRATOR đọc dòng riêng ngay sau chữ nó bám; Glitchy + glitch đỏ `#C72E33`; cue `[VISUAL H12]`. Không giải nghĩa (không kể trước kế hoạch) |
| 3 | **Toàn bộ bản ghi** L1350–1430: 30 lượt (O5-7 ×1, O5-10 ×2, O5-12 ×1, O5-3 ×7, Gears ×9, Genevieve ×10) | M31–M36 | **1, không tách** | Đạt cả ba tiêu chí: mâu thuẫn (cứu người hay bỏ; bom hay "solve"; quyền được biết), manh mối lớn (3125 trong -A; quên cả những gì đã thử; bản sao trong bộ nhớ; 055), bối cảnh (thang máy, Sink, đội bảo trì). Không có đoạn nào chỉ là định dạng chuyển thông tin. Vai diễn **nguyên văn từng lượt, đúng thứ tự**, giữ "Sophia", "Jesus Christ", "Gold star…", và câu chửi của O5-10 (xem QĐ3) |
| 4 | Hành động trong `< >` (L1350, 1354, 1362, 1368, 1372, 1380, 1394, 1402, 1414) | M31–M36 | Chuyển cho NARRATOR (thay đổi kỹ thuật được phép) | Kể lại bằng văn mới, đủ mọi chi tiết (ánh đỏ, tiếng thét nghẹn, tiếng cười méo, áo dính chất lỏng sẫm, bàn tay không ngón; dây hở, không bảo hộ; mỉm cười, phủ camera bằng chân tay; PENTAGONAL RED, từ ngoài khung, từ sau lưng, biến mất không tiếng; kẽo kẹt, dừng, buồng trung tâm). Hai chỗ `<Silence on recording.>`: người dẫn nói ngắn hoặc để khoảng lặng (như P01 M05) |
| 5 | `<retches>` (L1356) và `<exasperated>` (L1370) | M32, M33 | Cách diễn | `<retches>`: người dẫn một câu ngắn sau lượt O5-10 (như P01 "Eight nods."). `<exasperated>`: chỉ dẫn giọng cho O5-3, không đọc (nếu O5-3 dùng ElevenLabs thì thành audio tag ở bước voice) |
| 6 | Câu O5-10 bị cắt: "…responsible for the" / `rage-state` (font máy, dòng riêng) / "?" (L1384–1388) | M34 | **1** | O5-10 nói đủ chữ, có ngắt trước "rage-state" đúng như trang; thẻ chữ font máy trên hình. Không giải thích (nguồn không nói vì sao) |
| 7 | Chữ in nghiêng nhấn mạnh: *fuck me*, *Another*, *need*, *solve*, *we*/*it*, *everything*, *remember*, *remembering*, *human* | M32–M36 | Ghi chú diễn | Không đánh dấu trong chữ tiếng Anh (giữ nguyên văn); ghi vào "Ghi chú diễn" để bước voice nhấn đúng chữ |
| 8 | AFTERWORD "See ADDENDUM 6820.VI." (L1440) | M36 | Không phải hội thoại | Thẻ hình; lời theo QĐ4 |

Vai: `ROLE_O5_3`, `ROLE_O5_7`, `ROLE_O5_10`, `ROLE_O5_12` (mới), `ROLE_GEARS`, `ROLE_GENEVIEVE` (giữ giọng cũ), `NARRATOR`. Không thêm vai cho kỹ thuật viên (không có lời).

## 6. Bốn quyết định cần user chọn

**QĐ1 — giải nghĩa SCP-3125 và SCP-055:**
- **A.** Chỉ dùng điều bài 6820 nói trong chính cuộc họp: 3125 là "a highly aggressive memeplex, one that caused an XK a few decades back"; 055 là một antimeme. Người dẫn giải antimeme một câu (một ý tưởng tự xoá mình khỏi trí nhớ, theo glossary đã kiểm). Không đọc thêm trang nào.
- **B (đề xuất, giống QĐ1 B của P04).** Tôi tải bài gốc SCP-055 và SCP-3125 trên wiki (không phải bài giải thích), lưu vào `research/SCP-6820/sources/linked/`, ghi vào `LINKED_DIGEST.md`, rồi mỗi cái **một đến hai câu**, nói rõ "theo hồ sơ riêng của nó". Vị trí: 3125 sau lượt Gears "subsumed" (trước khi chi đỏ xuất hiện); 055 sau "Gold star for missing the point." để người nghe hiểu vì sao Gears vừa đọc xong lại nói "không có SCP-055". **Danh sách cấm sẽ ghi trước khi đọc:** không tả hình dạng/thân thể của 3125 (VI có nhện năm chân); không nói 055 liên quan tới "chìa" hay tới -A; không kể lại cốt truyện riêng của hai bài.

**QĐ2 — tên ba O5 trong suốt trên trang:** trong HTML, chữ "O5-7", "O5-10", "O5-12" (ở danh sách người dự, nhãn người nói và dòng hành động) mang class `.no` = **màu trong suốt**: người đọc trang chỉ thấy chỗ trống, phải bôi đen mới thấy tên. Chỉ ba người biến mất bị như vậy; O5-3, Gears, Genevieve hiện bình thường.
- **A (đề xuất).** Vai vẫn nói bình thường (người nghe cần biết ai nói). Trên hình, thẻ tên ba người này mờ/trống. Người dẫn chỉ ra **một lần, sau khi O5-10 và O5-12 biến mất**: trên trang hồ sơ, tên ba người này vốn đã là chữ trong suốt, từ danh sách người dự trở đi. Nói đúng là sự thật về trang, không đoán ai làm.
- **B.** Chỉ làm trên hình, không nói.
- **C.** Bỏ qua chi tiết này.

**QĐ3 — câu "Oh, fuck me." của O5-10:** hợp đồng chỉ cho phép đổi kỹ thuật; che tiếng (bleep) là thay đổi cần bạn duyệt.
- **A (đề xuất).** Giữ nguyên văn, không bleep (nằm giữa video, không ở 7 giây đầu; YouTube chấp nhận chửi thề thưa thớt). Phụ đề giữ nguyên.
- **B.** Giữ chữ trong kịch bản/phụ đề nhưng bleep trong audio.

**QĐ4 — kết P05:**
- **A (đề xuất).** Kết bằng "I've got an anti-idea.", một nhịp lặng, rồi một câu người dẫn ngắn: bản ghi dừng ở đó, phần cuối chỉ ghi "xem Addendum Sáu". Không nói tên hay nội dung VI.
- **B.** Kết ngay trên câu của Genevieve, không lời người dẫn; câu chuyển để đầu P06.

## 7. Craft dự kiến (đọc trực tiếp trước khi viết)

- `knowledge/NARRATOR_MOVES_EN.md` Part E: hành động trong `< >` kể bằng hình ảnh từ nguồn, câu ngắn, không chen giữa một chuỗi lượt nói liền; B11 (để im lặng có chức năng), B10 (giữ mức chắc chắn), B4 (chỉ chi tiết: chín trên mười ba; tên trong suốt), B5 (trả F1D, ngưỡng axit, trí nhớ Gears).
- EXEMPLARS + TTS_NOTES của `scp-english-narration`; khối hội thoại P01 M05–M09 làm mẫu nhịp người dẫn quanh loại 1.
- Corpus: đoạn cảnh hội nghị/khủng hoảng có nhiều vai trong `CORPUS_REGISTER.md` (dự kiến SRC-b3dc3e058470, 6183 như P01); sẽ ghi số P cụ thể trong header bản nháp.

## 8. Quarantine

Không mở `research/SCP-6820/inbox/`, `sources/reddit/`, `sources/declass/`, bài giải thích cộng đồng nào. Đã thấy 3 dòng `notes.md` §8 qua grep (khai ở mục 1).

## 9. Vòng 2 — phản hồi user 2026-12-06

User: QĐ1 **B** (phải giữ vị trí then chốt của hai thực thể trong mảng antimemetics); QĐ2 **A**; QĐ3 đánh giá lại rủi ro YouTube, cao thì bleep; QĐ4 **A**. Bố cục PA1 và bảng phân loại: **chưa có lời duyệt riêng**, chờ xác nhận.

**QĐ1 B — đã làm:** tải bài gốc SCP-055, SCP-3125 (vỏ trang + iframe) và Antimemetics Division Hub; tóm và danh sách cấm ở `research/SCP-6820/sources/linked/LINKED_DIGEST.md`. Giới hạn: phần mô tả đầy đủ của 3125 **bị mã hoá** trên trang (cần mã), tôi không giải mã; ý "hơn 400 tổ chức nghiên cứu, nay chỉ còn Antimemetics Division" lấy từ tập SCP-3125 cũ của chính kênh, chưa đối chiếu bản giải mã.

Bản nháp câu giải nghĩa (chờ duyệt, sẽ qua style pass khi viết):

- **3125**, đặt sau lượt Gears "subsumed the entity entirely", trước chi đỏ:
  > SCP-3125, by its own file, is kept in a sealed room at Site Forty-One. No coherent information may leave that room, and anyone walking out has their memory flushed. A senior member of the Antimemetics Division must visit it every six weeks. *(công khai, HS)*
  > Its full description is locked behind a code. The channel's earlier episode on it told what lies there: a vast, hostile mass of ideas from outside our reality. Of the four hundred research groups that could once detect it, only one is left. The Foundation's Antimemetics Division. *(corpus kênh — **lựa chọn**: dùng / bỏ câu "channel's earlier episode" / bỏ hẳn đoạn này)*
- **055**, đặt sau "Gold star for missing the point.":
  > SCP-055 is what its file calls a self-keeping secret. An anti-meme. Anyone can walk into its room and look at it. Afterwards, the memory leaks away. Asked about it, the staff say they don't think there is a 55. The only thing anyone can hold on to is what it is not.
  > It is the antimeme the Foundation's whole study of antimemes starts from. *(hub: "Critical background reading", "earliest… outside of SCP-055")*
  Gears vừa đọc tài liệu xong đã nói "There is no SCP-055": đúng câu nhân viên trong hồ sơ 055 nói. Người dẫn để người nghe tự nối, không nói thay.

**QĐ3 — đánh giá lại:** từ 7/2025 YouTube bỏ phạt chửi nặng kể cả trong 7 giây đầu; vẫn bị hạn chế quảng cáo nếu chửi dày đặc trong video hoặc có trong tiêu đề/thumbnail. P05 chỉ có một câu "fuck me" giữa video, do nhân vật nói, cộng vài từ nhẹ ("shit", "hell", "Jesus Christ"). **Rủi ro thấp → giữ nguyên, không bleep.** Không đưa câu này vào tiêu đề/thumbnail/phụ đề đầu video.

**Số part:** P05 = M31–M36. Còn Addendum VI (M37–M40) và tệp cuối + log + khép hồ sơ (M41–M45): ít nhất P06; gộp hay tách thành P07 quyết ở bước bố cục của part đó.

## 10. Vòng 3 — user 2026-12-06

**3125 bản giải mã:** user dán nguyên văn phần mã hoá (lưu `research/SCP-6820/sources/linked/scp-3125-decrypted-user-2026-12-06.txt`). Phần thủ tục khớp từng chữ với phần công khai đã tải; tôi không tự giải mã để kiểm phần còn lại. Câu 3125 giờ lấy từ bài gốc, **bỏ hẳn câu nhắc tập cũ của kênh**:
  > SCP-3125, by its own file, is a vast and highly aggressive complex of ideas from outside our reality. Those it takes over stop being recognisable as human. The only place it is safe even to write about it is a sealed room at Site Forty-One. In two thousand eight, more than four hundred institutions were doing research likely to uncover it. By the time its file was written, only one was left: the Foundation's Antimemetics Division.
  Nguồn: "highly aggressive anomalous metastasized meme complex originating externally to our reality"; "cease to be externally recognisable as human"; CCU-3125 "the only location… safe to observe, record or even acknowledge"; "more than 400 institutions… None of these groups still exist, except for the Foundation's Antimemetics Division." Câu "not recognisable as human" trả lời ngầm câu Gears ở M32 ("They're not human anymore"); người dẫn không chỉ ra thêm. Không dùng: "true shape", topology Θ', Hughes/irreality amplifier, các addendum của Marion/Adam Wheeler, khung "MK" (6820 nói XK, giữ theo 6820).

**QĐ3 — user muốn an toàn tuyệt đối, hỏi đổi thoại né chữ "fuck":** đây là thay đổi loại 1 ngoài danh sách kỹ thuật, cần user chọn cách (mục chờ trả lời trong chat).
