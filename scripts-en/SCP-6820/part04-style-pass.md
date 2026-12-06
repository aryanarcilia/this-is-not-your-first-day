# SCP-6820 P04 — style pass (NARRATOR_MOVES_EN Part E3)

Ngày 2026-12-05. Lý do: user sửa 2 câu M25 ("The weapon has to die." phải là destroy; "The file records six attempts…" lủng củng, mang tính liệt kê) và yêu cầu rà lại văn phong một lượt. Đây là lượt rà thật theo E3: đọc lần lượt **69/69** câu NARRATOR của `part04-review.md`, đánh OK hoặc cờ. **Chưa sửa kịch bản**: chờ user duyệt bảng này.

## Vì sao lượt tự rà ở bản nháp 1 bỏ sót

1. **Không làm đúng E3.** Mục QA bản nháp ghi "đã đọc từng câu NARRATOR" nhưng không có bảng từng câu như E3 yêu cầu; thực tế chỉ quét nhanh theo danh sách cờ E2. Ghi như vậy là nói quá việc đã làm.
2. **Danh sách cờ E2 không có mục "chữ khác nghĩa với nguồn".** "Die" không phải từ sáo rỗng hay giọng hồ sơ nên lọt. Nhưng nguồn viết "must be terminated", và P03 đã chốt "It must be destroyed." / "Now the weapon itself must be destroyed." Đổi sang "die" là chọn chữ cho kịch tính, trái E1.8 (chính xác thắng mọi xung đột) và lệch với câu đã duyệt.
3. **Không đối chiếu với câu kết của P03.** P03 kết bằng "Now the weapon itself must be destroyed. The pages that follow record how they tried." Câu mở P04 nói lại đúng ý đó lần nữa, rồi câu 2 lại "The file records…": cùng một bước chuyển nói hai lần, nên nghe như liệt kê.
4. **Chỉ soi cờ "khung lặp" trong từng cảnh, không soi xuyên cảnh.** Năm cảnh liền mở bằng "The second/third/fourth/fifth/last attempt…" — đúng mẫu E2 "Repeated frame".
5. **Viết và tự rà trong cùng một lượt**, ngay sau khi viết: tai đã quen câu của mình.

Đề xuất sửa quy trình (chờ user đồng ý, chưa sửa file skill): (a) mục QA phải dẫn link tới file `partNN-style-pass.md` có bảng 100% câu, không được chỉ ghi "đã đọc"; (b) thêm 3 dòng cờ vào E2: *chữ mạnh hơn/khác nghĩa thuật ngữ nguồn hoặc thuật ngữ đã duyệt*, *mở đầu cảnh lặp xuyên cảnh*, *câu mở part nói lại câu kết part trước*. Theo skill, quy tắc chỉ được nâng ở vòng học (khi duyệt draft CapCut); hai lỗi này đã nằm trong `text_history` khi sync.

## Bảng sửa đề xuất (15 cờ / 69 câu)

| # | Câu | Trước | Sau (đề xuất) | Cờ | Lý do / nguồn |
|---|---|---|---|---|---|
| 1 | M25-1 | The weapon was built to wipe SCP-6820-A out of existence. Now it carries SCP-6820-A inside it, and lets its influence spread. So the next addendum opens with a plain conclusion. The weapon has to die. | The weapon now carries the very thing it was built to erase. Before SCP-6820-A can spread any further through it, the weapon must be destroyed. | **User**; E1.8; giọng hồ sơ; lặp câu kết P03 | Nguồn "must be terminated to prevent the spread"; dùng "destroyed" như P03. Bỏ câu "the next addendum opens…" (nói về tài liệu). Gọn từ 4 câu xuống 2 vì P03 vừa nói ý này |
| 2 | M25-2 | The file records six attempts, none of them dated. The first one uses a picture. | They try six times, and the file dates none of them. The first time, they come armed with a picture. | **User** (lủng củng, liệt kê); E1.4 | Người hành động thay cho "the file records"; câu 2 thành hình ảnh |
| 3 | M25-4 | The Foundation alters one version of that emblem. The aim is to demote SCP-6820, retroactively, to D-Class: the expendable personnel at the very bottom of the Foundation. The plan abuses a hard-coded directive to obey the Foundation's own bureaucracy. | They alter one version of that emblem, and aim it at the weapon. If it works, SCP-6820 will always have been D-Class: the expendable personnel at the very bottom of the Foundation. The plan counts on a hard-coded directive to obey the Foundation's own bureaucracy. | Liệt kê (The Foundation / The aim / The plan) | "will always have been" nói đúng chữ "retroactively" bằng hình; chủ của chỉ thị vẫn không gán (nguồn mơ hồ) |
| 4 | M25-12 | Then parts of the weapon's metadata that had never been readable become visible. They back up what, the file says, other documents already claimed. SCP-6820 occupies, and has always occupied, the position of O5-8. | Then parts of the weapon's metadata that no one could ever read become visible. They agree with what other documents had already claimed. SCP-6820 occupies, and has always occupied, the position of O5-8. | Tai (mệnh đề chen "what, the file says,") | Câu chen gãy nhịp; ý "các tài liệu khác" giữ nguyên |
| 5 | M26-1 | The second attempt turns information into a weapon. They will upload a verbal description of an infohazard into the central node, to disable everything inside it. | So they turn to information. The plan is to upload a verbal description of an infohazard into the central node, and disable everything inside it. | Khung lặp xuyên cảnh ("The Nth attempt") | Chuyển bằng nhân quả từ thất bại trước (E1.3) |
| 6 | M26-12 | And the result changes this file more than any other. SCP-6820-A now has greater power over any text that describes it in words. It corrupts document metadata. It adds footnotes, and highlights ideas that feed its own structure. | The tentacles never come back. What stays is a change to this file itself. SCP-6820-A now has greater power over any text that describes it in words. It corrupts document metadata, adding footnotes, and highlighting ideas that feed its own structure. | Kết cảnh tóm tắt (E1.6) | Đưa câu "không tái diễn" lên trước (cùng đoạn RESULT của nguồn) để cảnh kết bằng cú đảo ở #7 |
| 7 | M26-13 | Footnotes. The red words that have surfaced since the second file now have an explanation. The tentacles, at least, never come back. | Footnotes. Every red word since the second file has been one. | Kết tóm tắt + đuôi yếu (E1.6) | Đúng HTML: cả H01–H11 đều là footnote (`fnnum`/`fncon lizard`). Không nói thời điểm chèn |
| 8 | M27-1 | The third attempt goes after SCP-6820-A itself. The goal is to force it out of the weapon. | This time, they go after SCP-6820-A itself, to force it out of the weapon. | Khung lặp xuyên cảnh | — |
| 9 | M27-4 | …It goes inside. So far, as far as the log shows, nothing has moved. The weapon is now the inside… | …It goes inside. As far as the log shows, nothing has moved yet. The weapon is now the inside… | Tai ("So far, as far") | Giữ nhãn "as far as the log shows" (ĐC) |
| 10 | M27-9 | The weapon's central node has turned inside out. Everything that was in it is now on the outside, exposed to the chamber. What it held, the file says, eludes human conception. | The weapon's central node has been reversed. Everything that was in it now sits on the outside, exposed to the chamber. What it held, the file says, eludes human conception. | Lặp chữ ("inside out" hai lần liền với câu #M27-10) | Nguồn "turned inside-out": để cụm này cho câu đảo cuối cảnh |
| 11 | M28-1 | The fourth attempt asks another machine for help. Pieces salvaged from the corrupted documents suggest some kind of relationship between SCP-079 and SCP-6820-A, as it was before the erasure. | Then they ask another machine for help. Among the corrupted documents, they salvage a few fragments, and the fragments suggest some kind of relationship between SCP-079 and SCP-6820-A, as it was before the erasure. | Khung lặp; câu 2 danh từ dày | Người hành động; giữ "some kind of" |
| 12 | M28-5 | The algorithm is run across every Section of the chamber they can reach, on a strictly timed schedule. … | They run the algorithm across every Section of the chamber they can reach, on a strictly timed schedule. … | Bị động (E1.4) | Phần sau giữ nguyên |
| 13 | M29-1 | The fifth attempt treats the weapon as something that might be alive. The aim is to cripple any biological parts the central node might hold, with SCP-217. | Their fifth idea is that the weapon might be partly alive. If the central node holds anything biological, SCP-217 should cripple it. | Khung lặp; "The aim is" | Nguồn "possible biological elements": giữ "might", "if" |
| 14 | M25-1 → P03 nối | (P03 kết: "…Now the weapon itself must be destroyed. The pages that follow record how they tried.") | Không sửa P03. Câu #1 mới không nhắc lại "how they tried" | Nối part | Ghi để kiểm khi nghe liền P03→P04 |
| 15 | M30-1 | For the last attempt, the Foundation reaches for… | (giữ) | OK sau khi các cảnh khác đổi mở đầu | Còn duy nhất một câu dạng "attempt" ở đầu cảnh |

Các câu còn lại (54): OK. Đáng chú ý giữ nguyên: M25-8 ("no sign that they care whether they live"), M25-13 (roll call O5-8), M26-2/3/4 (QĐ2), M27-6/7, M28-8, M29-2, M30-6 ("The ground has come back."), M30-11.

Sau khi sửa: số câu không đổi (69), số từ giảm khoảng 20.

## Vòng 2 — M27 viết lại (bản nháp 3, 2026-12-05)

User: "Bản M27 có vẻ hơi khó hiểu vì khái niệm bên trong > Xem lại. Còn lại ok." Lý do khó hiểu ở bản nháp 2: câu giới thiệu 2719 nói "goes inside / becomes inside" rồi ngay sau đó thừa nhận "What inside is, its file never says", nên người nghe bước vào bảy dòng mà không có hình dung nào; các câu sau lại dùng "inside" theo ba nghĩa (bên trong, nơi chốn, "Inside" viết hoa). Cách sửa: dạy khái niệm bằng một ví dụ có thật trong log 2719 (Uleåborg: thành phố became inside, dân went inside, "Successful use as evacuation procedure"), chốt hai nghĩa *become inside = biến thành nơi đó*, *go inside = vào nơi đó*, rồi gọi nhất quán là "the place".

Đọc lại 12/12 câu M27 sau khi viết, theo thứ tự, kèm câu cuối M26 và câu đầu M28:

| # | Câu | Bản viết đầu | Sau | Cờ | Lý do / nguồn |
|---|---|---|---|---|---|
| 1 | M26 cuối → M27-1 | "Footnotes. Every red word…" → "This time, they go after…" | (giữ) | OK nối cảnh | — |
| 2 | M27-2 | …a pointer, and a pointer does one thing. | …a pointer, and it does only one thing. | Nói quá nguồn | Nguồn nói về 2719, không nói về "con trỏ" nói chung |
| 3 | M27-3 | Its test log shows it instead. They aimed it at a town in Finland… | Its test log gives an example. They aimed it at a city in Finland… | Tai; sai sự kiện | Uleåborg = Oulu, thành phố. "shows it instead" gãy |
| 4 | M27-4 | Whatever goes inside walks into it. | Whatever goes inside ends up in it. | Chữ khác nghĩa | Log 2719 có cả xe, buồng giam "went inside": không "walk" |
| 5 | M27-4 | …the place can suffer. Once, inside was distressed. Once, it died. | (giữ) | OK, ĐC có báo "judging by the log" | "Inside distressed." / "Inside dies." |
| 6 | M27-5 | …incapable of thinking. | …incapable of conceiving. | Lệch thuật ngữ nguồn (cờ E2 mới) | Nguồn "incapable of conceiving" |
| 7 | M27-6 | Nothing has changed yet… just as before. | (giữ) | OK | ĐC: -A vốn trong máy |
| 8 | M27-7 | Then they aim at the Anti-Noosphere, the realm of thought where, the second file said, the weapon's mind meets SCP-6820-A. | Then they aim at the Anti-Noosphere. Remember, part of the weapon is stored outside the Noosphere, and that is what left it open to SCP-6820-A. Now that realm becomes inside too. | Tai (mệnh đề chen); nói quá nguồn | Gọi lại đúng câu P03 M23 (HS L1172); nối Anti-Noosphere = ngoài Noosphere là ĐC theo định nghĩa |
| 9 | M27-8 | …"Inside." With a capital I, in quotation marks. Not the inside of the weapon. The place itself. | (giữ) | OK | Chữ hiện trên màn hình cùng lúc |
| 10 | M27-9 | Every outcome so far has been some kind of inside. | (giữ) | OK | Đúng 6 dòng trước |
| 11 | M27-10 | Unwelcome. | (giữ) | OK (H08, loại 1) | — |
| 12 | M27-11 | The weapon's central node has been reversed… | (giữ) | OK | Giữ cờ #10 vòng 1 |
| 13 | M27-12 | …Inside traumatized. The place itself has been hurt… | (giữ) | OK; lặp "The place itself" với M27-8 là chủ ý | Trả lại ý "the place can suffer" |
| 14 | M27 cuối → M28-1 | "…inside out." → "Then they ask another machine for help." | (giữ) | OK nối cảnh | — |

Sau sửa: M27 12 câu (bản nháp 2: 10), toàn P04 71 câu, 1.909 từ (~11,4 phút).

## Vòng 3 — M27 viết lại (bản nháp 4, 2026-12-05)

User: bản nháp 3 vẫn khó hiểu. Yêu cầu: trình bày 2719 theo cách người dẫn hiểu từ nhật ký thử nghiệm (đã kiểm với `research/SCP-6820/sources/linked/scp-2719.txt`): mỗi lần chĩa, mục tiêu hoặc *become inside* (nhận danh hiệu, mỗi lúc một thứ giữ) hoặc *go inside* (đi vào thứ đang giữ); không chọn được; *Outside* = ra khỏi tầm con trỏ; làm rõ bước chuyển danh hiệu sang Anti-Noosphere. Lý do bản nháp 3 khó hiểu: "inside là một nơi chốn" không giải thích được vì sao chĩa vào Anti-Noosphere lại kéo -A ra; ví dụ Uleåborg (dân "went inside" thành phố mình đang ở) còn rối hơn luật cần dạy.

Đọc lại 15/15 câu M27 sau khi viết, theo thứ tự, thành tiếng, kèm câu cuối M26 và câu đầu M28:

| # | Câu | Bản viết đầu | Sau sửa | Cờ | Ghi chú |
|---|---|---|---|---|---|
| 1 | M26 cuối → M27-1 | "Footnotes…" → "This time, they go after…" | (giữ) | OK nối cảnh | Không lặp khung "The Nth attempt" |
| 2 | M27-2 | …and one of two things happens. | …and usually, one of two things happens. | Mâu thuẫn nội bộ | Câu M27-6 đưa ra câu trả lời thứ ba |
| 3 | M27-3 | inside works like a title… | (giữ) | OK, ĐC có báo "judging by its test log" | Nguồn 2719 không định nghĩa inside |
| 4 | M27-4 | …whoever holds the pointer doesn't get to choose… | …the people using it don't get to choose… | Tai ("holds" hai nghĩa sát nhau) | "holds the title" ở cùng câu |
| 5 | M27-5 | …inside was distressed… inside died. | (giữ) | OK thuật ngữ | Nguồn 2719 "distressed", "dies": không phải lệch "die" như P04 vòng 1 |
| 6 | M27-6 | And once in a while… They once aimed it… | Sometimes… They aimed it at chronology itself, and… | Tai ("once" lặp) | — |
| 7 | M27-7 | …beyond human thought. That is how SCP-6820-A got into it. | …outside the Noosphere. That is what left it partly corrupted by SCP-6820-A. | Lệch chữ đã duyệt P03 + nói quá nguồn | P03 M23: "outside the Noosphere", "partly corrupted" |
| 8 | M27-8 | …Right where it already was. Nothing has changed yet. | (giữ) | OK | ĐC: -A vốn ở trong máy |
| 9 | M27-9 | …passes to the realm of unthinkable thought. | …passes to the Anti-Noosphere. | Rõ nghĩa | Bước chính của cảnh: gọi đúng tên, không thay bằng cụm hoa mỹ |
| 10 | M27-10 | That's the move… it has to leave the weapon to do it. | (giữ) | OK; "if… has to" không khẳng định -A đã rời | Ý định IV03 "forcing it to exit" |
| 11 | M27-11 | …Something already there, deep down, that no one had given the title to. | …Not something they had pointed at. Something it found, already there, deep down. | Nói quá nguồn; đuôi giới từ khó nghe | Dựa vào "Found" |
| 12 | M27-12 | The answer comes back… it no longer answers… | The result comes back… | Lặp chữ | — |
| 13 | M27-13 | Unwelcome. | (giữ) | OK (H08, loại 1) | — |
| 14 | M27-14 | The weapon's central node has been reversed… | (giữ) | OK | Giữ cờ #10 vòng 1 |
| 15 | M27-15 | …Inside traumatized… turned the weapon's mind inside out. | (giữ) | OK | Trả gieo "not always safe" (M27-5) mà không nói lại |
| 16 | M27 cuối → M28-1 | "…inside out." → "Then they ask another machine for help." | (giữ) | OK nối cảnh | — |

Sau sửa: M27 15 câu, 385 từ (bản nháp 3: 12 câu); toàn P04 74 câu, 1.963 từ (~11,8 phút).
