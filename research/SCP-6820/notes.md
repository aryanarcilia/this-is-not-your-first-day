# SCP-6820 — nghiên cứu lại từ nguồn

Ngày lập: 2026-11-28, Asia/Ho_Chi_Minh.
Phạm vi sản phẩm hiện tại: ghi chú và kế hoạch, không phải bản lời kể.
Không tìm, phục hồi hay dùng các output SCP-6820 đã xoá làm đầu vào.

## 1. Thứ tự đọc và ranh giới chứng cứ

Đã đọc quy định trước khi nghiên cứu: `production/EDITORIAL_CONTRACT.md`,
`production/WORKFLOW.md`, `knowledge/README.md`,
`knowledge/STYLE_SYNTHESIS.md`, `knowledge/episodes/ADMONITION.md`,
`research/RESEARCH_SOURCE_WORKFLOW.md`. Đã đọc thêm
`knowledge/CORPUS_REGISTER.md`, `knowledge/NARRATOR_MOVES_EN.md`,
`production/DIALOGUE_HANDLING.md`, `templates/NARRATIVE_RETELLING.md`,
skill INTRO trong `.agents/skills/scp-teaser-director/` và bảy reference của skill.
Không dùng những ví dụ nhắc tới output đã xoá trong tài liệu quy trình để khôi phục chúng.

Thứ tự thực hiện:

1. Đọc hết TXT gốc L1–2023, bao gồm điều hướng, nội dung hư cấu, hồ sơ mở thêm và license box.
2. Kiểm HTML tương ứng: CSS khai báo/ghi đè; nội dung và thẻ ẩn; vị trí File 2; ảnh; iframe; license box. Đây là kiểm mã HTML, không phải xem trang render đầy đủ. Không tuyên bố đã đọc từng dòng CSS thư viện lặp lại như nội dung truyện.
3. Xem trực tiếp ảnh khối cầu đã lưu. Sau đó mới đọc thân bài Reddit trong inbox và hai tệp tại `research/SCP-6820/sources/reddit/` theo yêu cầu.
4. Kiểm thuật ngữ trên các trang hướng dẫn của wiki; kiểm chọn lọc những bài liên kết cần cho cơ chế và đối chiếu kết.
5. Xem trực tiếp ảnh Erasure và ảnh memeplex lấy từ URL trong HTML. Đọc mã hai iframe để nhận diện đúng video; chưa phát video.

### Sổ nguồn

| ID | Nguồn / tác giả / xuất xứ | Phạm vi thực đọc ngày 2026-11-28 | Vai trò và giới hạn |
|---|---|---|---|
| P1 | `research/SCP-6820/sources/scp-wiki/scp-6820-2026-11-28.txt`; HTML cùng tên; nguồn `https://scp-wiki.wikidot.com/scp-6820` | Toàn bộ TXT; HTML kiểm phần nội dung, CSS, tài sản, license. Snapshot ghi revision 148, sửa 26/11/2026 16:01; không tự gán múi giờ cho timestamp wiki | Nguồn chính được khóa cho tập. Không thay bằng bản live trong lúc outline |
| P1-M | `research/SCP-6820/sources/scp-wiki/RETRIEVAL.md` | Đọc toàn bộ metadata, không mở những output lịch sử mà metadata nhắc tới | Hồ sơ lưu nguồn, không phải chứng cứ đã xem media |
| P1-A | License box P1 | TXT L1713–1848; HTML L6379–6457 | Citation ghi Placeholder McD, Liryn, syuzhet; cần bảo toàn credit cụ thể từng tài sản |
| R1 | `research/SCP-6820/inbox/01-reddit-18uc3h4.md`; liên kết `https://www.reddit.com/r/SCPDeclassified/comments/18uc3h4/scp6820_termination_attempt/` | Đọc toàn bộ 343 dòng, gồm phần nguồn gốc và ghi chú trống. Thân bài có mở/kết; metadata vẫn ghi phạm vi copy chưa rõ | Bản người dùng cung cấp, không phải lần truy xuất Reddit độc lập. Người viết tự xưng ToErrDivine; tài khoản/ngày đăng chưa xác minh trực tiếp. Không có comment |
| R1-M | `research/SCP-6820/sources/reddit/18uc3h4-retrieval-log.md` | Toàn bộ 27 dòng | Metadata và lịch sử truy xuất, không có thân bài thứ hai. Không coi dấu thành công cũ là kiểm chứng mới |
| R1-N | `research/SCP-6820/sources/reddit/R1-notes.md` | Toàn bộ 23 dòng, sau P1 và R1 | Ghi chú đối chiếu cũ trong thư mục nguồn được user yêu cầu đọc; không dùng làm thẩm quyền. Một số kết luận cần hạ độ chắc chắn, xem mục 8 |
| G1 | `https://scp-wiki.wikidot.com/anomaly-classification-system-guide` | Các mục định nghĩa trục phân loại, Level 4/6, Ekhi/Amida, Caution/Critical, chú ý về Thaumiel. Revision 127 | Kiểm nghĩa thuật ngữ; không đọc toàn bộ ví dụ/code như bằng chứng truyện |
| G2 | `https://scp-wiki.wikidot.com/object-classes` | Mục Thaumiel, Apollyon. Revision 43 | Không coi phân loại là thước đo sức mạnh hoặc xác suất |
| G3 | `https://scp-wiki.wikidot.com/esoteric-classes-complete-list` | Hàng Drygioni; tìm Perfect không có kết quả trong bản lấy được. Revision 1356 | Danh mục là nguồn tra thuật ngữ, không thay cách bài dùng |
| G4 | `https://scp-wiki.wikidot.com/k-class-complete-list` | Mục chính CK và XK, lưu ý cách dùng không thống nhất. Revision 417 | Dùng nghĩa cụ thể trong P1; không kể mọi biến thể của danh mục |
| G5 | `https://scp-wiki.wikidot.com/glossary-of-terms` | Các mục essophysics, eigenweapon, Noösphere, ontokinesis, antimemetic, memetic, infohazard. Revision 373 | Không nhập toàn bộ vũ trụ học từ glossary vào tập |
| G6 | `https://scp-wiki.wikidot.com/departments` | Mục AIAD và phần giới thiệu O5; tìm Essophysics không thấy trong bản lấy được. Revision 244 | Essophysics vẫn kiểm được bằng G5 và chính Addendum I |
| D1 | `https://scp-wiki.wikidot.com/scp-2140` | Thủ tục/mô tả và cơ chế hình ảnh thay lịch sử cá nhân | Kiểm vì sao phép thử hạ cấp có thể tác động hồ sơ. Chỉ cách dùng trong 6820 mới quyết định kết quả tại đây |
| D2 | `https://scp-wiki.wikidot.com/scp-2719` | Định nghĩa pointer và phần bảng đã hiển thị khi kiểm | Chỉ dùng định nghĩa; không nhận đã kiểm toàn bộ bảng hay mọi cách giải thích về Inside |
| D3 | `https://scp-wiki.wikidot.com/scp-079` | Phần đầu Description đến tương tác với 682 | Kiểm AI và quan hệ trước đó; không suy thành động cơ phản bội trong thử nghiệm |
| D4 | `https://scp-wiki.wikidot.com/scp-217` | Phần đầu Description: đường lây, mô hữu cơ thành cơ cấu cơ khí, tiến triển | Không kể toàn hồ sơ bệnh học; P1 quyết định phản ứng với lõi |
| D5 | `https://scp-wiki.wikidot.com/scp-055` | Phần đầu Description về bí mật tự giữ, quan sát được nhưng thông tin rời trí nhớ | Không gán cho 055 bản chất/nguồn gốc đã được giải đáp |
| D6 | `https://scp-wiki.wikidot.com/kate-mctiriss-s-proposal` | Những bản ghi sửa hồ sơ hiển thị, đổi biển tên và mục Mary Nakayama đạt Godhead, thư kết | Kiểm nền cơ chế sửa tệp. Không nhận đã đọc trọn mọi mục; không biến tập thành truyện riêng về Nakayama |
| D7 | `https://scp-wiki.wikidot.com/scp-682` | Thủ tục, mô tả, Addendum 682-B; đã thấy các addenda còn lại trong bản trích nhưng không kiểm sâu termination log liên kết | Nguồn sơ cấp để đối chiếu hồ sơ cuối; không đồng nhất mọi canon của 682 |

Web tool đã được thử để tra wiki nhưng không trả thân bài đọc được trong lượt này.
Các G/D và iframe có nội dung đọc được là qua Python urllib, HTTP 200; bản tạm
nằm tại `/tmp/scp6820-source-check-20261128/`, không phải thư mục tài sản sản xuất.
Fetched không đồng nghĩa full-read: phạm vi thực đọc giới hạn như bảng.

### Phạm vi tham chiếu giọng kênh trong lượt này

- `knowledge/units/SRC-31111bf19e9f.md`: trực tiếp kiểm P0001–0045, trọng tâm P0002–0004 cho mở series và P0008–0017 cho cách chỉ chi tiết.
- `knowledge/units/SRC-b3dc3e058470.md`: trực tiếp kiểm P0001–0031, gồm P0002–0005 và cuộc họp/những khoảng im; không tuyên bố đọc lại toàn tập.
- `knowledge/units/SRC-4486d9c9d70c.md`: trực tiếp kiểm P0001–0035, trọng tâm P0024–0029 cho thuật ngữ rồi nghĩa thường.
- `knowledge/units/SRC-167418878378.md`: trực tiếp kiểm P0001–0012, trọng tâm P0003–0005 cho giải nghĩa trước sự kiện.
- Đây là bản trích text của corpus, không phải lời kịch bản mới, không phải xem/nghe bản dựng. Không có AV review mới trong lượt này. Số liệu bốn INTRO trong skill là báo cáo đã có, không phải phép đo mới.

## 2. Quy ước độ chắc chắn và cách lần nguồn

- **HS**: hồ sơ P1 khẳng định/ghi nhận; không đồng nghĩa người kể toàn tri chứng thực mọi phần hồ sơ đang bị biến đổi.
- **NV**: suy đoán, đánh giá hoặc đề nghị của nhân vật; phải nêu chủ thể.
- **TT**: tiếng nói thực thể/tài liệu bị xâm nhập; là phát ngôn trong truyện, không dùng như báo cáo độc lập.
- **ĐC**: diễn giải được đối chiếu, vẫn không nâng thành phát biểu trực tiếp của nguồn.
- **CX**: chưa xác minh/không có dữ liệu. Không tự lấp chỗ mất.

Tham chiếu `T:Lx–Ly` dưới đây trỏ TXT P1; `H:Lx–Ly` trỏ HTML P1.
Mỗi đơn vị đã đọc và có nơi đến trong outline; trạng thái này chỉ là
**đã lập bản đồ**, chưa phải đã chuyển thể thành script.

## 3. Hai trật tự riêng biệt

### Trật tự tài liệu phải giữ

NOTICE → File 1 (header, thủ tục, mô tả) → Addendum I → Addendum II kèm cập nhật
→ Addendum III → File 2 (header, thủ tục, mô tả) → Addendum IV với đủ sáu thử nghiệm
→ Addendum V → Addendum VI, kể cả toàn bộ kết quả dạng độc thoại
→ giao diện báo có tệp khác → tài liệu cuối và log → kết tập gọi lại NOTICE.

### Niên đại trong truyện

| Mốc | Nội dung | Cách xử lý |
|---|---|---|
| Tháng 01/1968 | ANTIKILL bắt đầu, theo File 1 | Hồi chiếu nằm trong mô tả, không mở riêng toàn bộ tập ở 1968 |
| 06/06/2006 | Hội nghị tiền đề xuất | Sau File 1, báo rõ đang quay về trước kích hoạt |
| 02/08/2006 | Đề xuất nhánh #13225 | Tiến gần hai tháng so với họp, không đọc thành 8 tháng 2 |
| 04/08/2021 | Cập nhật hoàn thành, chuẩn bị kích hoạt trong 24 giờ | Nhảy khoảng 15 năm từ đề xuất, không phải ba năm |
| 05/08/2021 | Kích hoạt; CK xoá hồi tố đối tượng theo File 1 | Được phép kể ở mô tả File 1; tuyệt đối không nằm trong INTRO |
| 12/08/2021 | Báo cáo điều tra Gears | Một tuần sau kích hoạt; theo báo cáo có sự kiện xoá Section C sau công bố phân tích |
| Không ghi ngày | File 2 và sáu thử nghiệm IV | Bài đặt sau III và trước V. Không tự gán mỗi thử nghiệm một ngày hoặc khẳng định không có khoảng trống |
| 07/01/2022 | Hội nghị khẩn cấp V | Báo rõ mốc mới; không suy ra ngày viết File 2 từ dự báo 18 tuần |
| Không ghi ngày | VI, độc thoại, tài liệu cuối | VI tiếp nối kế hoạch V qua afterword; tài liệu cuối là tệp bổ sung không niên đại. Không xác nhận cảnh cuối xảy ra trong cùng buổi hay là một quá khứ đã bị viết lại |
| Không ghi ngày nhận | NOTICE liên dòng thời gian | Là khung tiếp nhận tài liệu; điều kiện XK không phải tên khác của CK ngày kích hoạt |

## 4. Bản đồ đơn vị nguồn theo đúng thứ tự tiết lộ

### NOTICE và File 1

| ID / vị trí / nguồn | Ngày; người hoặc cơ quan | Hành động, kết quả và điều phải giữ | Độ chắc chắn / cảnh |
|---|---|---|---|
| N01 / 01 / T530; H5662–5664 | Ngày nhận không ghi; RAISA/những Foundation ký thỏa thuận | Tài liệu nhận từ dòng thời gian khác theo khoản 3.1 của thỏa thuận 1981; cơ chế tự phát tán khi XK không thể cứu vãn hoặc tương tự, mục đích cảnh báo. Không biến điều khoản thành tường thuật một cảnh tận thế không có trong bài | HS; M01, M45. INTRO chỉ dùng phiên bản rút gọn về chức năng, chưa viết copy |
| F1H / 02 / T541–688 | Sau kích hoạt, ngày soạn không ghi; O5-8, Gears; Site-01/02/19 | Level 4; Thaumiel/Drygioni/Ekhi/Caution; lãnh đạo và nhiều phòng ban. O5-8 có vai Special Projects Advisor. Giữ ý quy mô liên ngành, không biến danh sách thành dàn nhân vật đã xuất hiện | HS; M02 |
| F1P / 03 / T690–706 | RAISA, Internal Security, O5, ANTIKILL | Năm câu hỏi: bản chất mục tiêu; vì sao xoá không thể đảo ngược/trái quy trình; vì sao chi tài chính/ngoại giao lớn; vì sao lập và chạy dự án hàng thập niên; vì sao căm ghét vô điều kiện. Thủ tục hiện là điều tra hồ sơ, không phải bảo trì vũ khí | HS; M03 |
| F1D / 04 / T708–716 | 1968 → 05/08/2021 → lúc mô tả; Foundation | Vũ khí dưới Site-01, mục tiêu vô hiệu hóa phổ quát/vĩnh viễn. Kích hoạt gây CK, xoá mục tiêu và nội dung Noösphere khỏi tồn tại đồng thuận; máy tiếp tục chạy, chưa rõ cách tắt. Bản ghi khái niệm duy nhất có lẽ ở trong máy, không tiếp cận được | HS có từ chỉ khả năng; M04. Chưa gọi tên bản thể trước xoá |

### Addendum I — hội nghị, không bỏ trao đổi

Nguồn toàn đơn vị: T721–824, ngày 06/06/2006. Vai:
`ROLE_O5_8`, `ROLE_GEARS`, `ROLE_PHMD`, `ROLE_GENEVIEVE`.

| ID / vị trí | Ý định → trao đổi/hành động → thay đổi | Chắc chắn / cảnh |
|---|---|---|
| I01 / 05a | Genevieve triệu tập không chính thức để thử tính khả thi ý tưởng. Bàn đen tại văn phòng Site-19. O5-8 phản đối lịch; Gears ưu tiên dự án; PHMD châm nhẹ; O5-8 chất vấn sự có mặt; Genevieve chặn trì hoãn, có khoảng im và cái gật đầu | HS; M05 |
| I02 / 05b | Thừa nhận hàng chục nghìn lần thất bại và hoài nghi có lý. Giải essophysics qua hiện thân khái niệm màu đỏ; bước từ cấu trúc ý niệm đến vật thể, rồi sửa cách diễn đạt vì O5-8/Gears bối rối, PHMD theo kịp | Lập luận NV trong transcript; M06. Ví dụ màu đỏ thuộc bài chính, không phải ví dụ mượn Reddit |
| I03 / 05c | Hiện thân biến đổi cùng tư duy con người; Gears hỏi có tương quan ở đối tượng không, Genevieve xác nhận; O5-8 nghi giá trị thực dụng, PHMD bảo vệ lý do cuộc họp; O5-8 nhường lời | HS về trao đổi, NV về suy luận tương quan; M07 |
| I04 / 05d | Khả năng kháng quản thúc/tiêu diệt thay đổi theo trí tuệ nhân loại; khái niệm quá lớn nên chỉ giao một phần Noösphere. Gears suy có thể lấy ra an toàn; Genevieve chỉ xác nhận trong giới hạn hiểu biết | NV, không bỏ điều kiện; M08 |
| I05 / 05e | PHMD hỏi quên thì giúp gì; Genevieve phân biệt quên với đẩy khái niệm khỏi không gian tư duy, khiến hiện thân quay về luật tự nhiên. O5-8 hỏi có hết dị thường không; PHMD/Genevieve trao ánh nhìn; trả lời hướng tới khả năng giết được | NV/kế hoạch, không phải kết quả thử; M09 |
| I06 / 05f | Afterword: đề xuất mới được soạn để duyệt nhanh; nhân sự trung thành/phù hợp chuyển trước | HS; M10 |

### Addendum II — đề xuất và từng phân khu

Nguồn T832–915. Đề xuất #13225 của Harlow Genevieve ngày 02/08/2006;
designation tạm **AO-6820**, khác **AU-6820** trong NOTICE.

| ID / vị trí | Ý định / thiết lập / kết quả cần giữ | Chắc chắn / cảnh |
|---|---|---|
| II00 / 06a | Thất bại nhiều thập niên vẫn cho dữ liệu tương tác để đổi hướng: loại cả vật thể và khái niệm. Các số tham chiếu ba phép thử trong abstract sẽ không được đọc theo quyết định user; ý lịch sử thất bại và giá trị dữ liệu vẫn đủ | HS; M11 |
| II01 / 06b | Chọn dưới Site-01 vì quyền hành chính, tính toán và bí mật với GoI; đào hơn 50 triệu m³, kế hoạch tám tháng nhờ công nghệ dị thường. Đây là thời gian đào dự kiến, không tổng thời gian xây cả dự án | Đề xuất HS; M12 |
| II-A / 06c | A: mạng nơ-ron tự lặp, nhận dạng mẫu và thao túng thực tại; nạp mọi lần thử/kháng cự làm dữ liệu, học cấu trúc thông tin lượng tử của mục tiêu; phối hợp B quét bỏ các bản thể trong thực tại đồng thuận | Thiết kế HS, không bảo đảm nó làm đúng; M13 |
| II-B / 06d | B: PH-GOS đọc tổng nội dung thông tin lượng tử vũ trụ thành dữ liệu; giao diện neo/chỉnh thực tại có thể được điều khiển, sửa cục bộ narrative-space-time; phối hợp A duy trì việc không tồn tại | Thiết kế HS; M13. Không gọi đây là vật lý thật |
| II-C / 06e | C: tiêu đề bị mất/ẩn, phần giải thích coi là tự rõ. Không mở sớm kết luận đây là lối nhân sự | CX về chức năng; M14 → III01 |
| II-D / 06f | D: tính toán phụ, tự tối ưu, heuristic/metaheuristic, mô phỏng sáng tạo, một mục ẩn | HS/CX; M14 |
| II-E / 06g | E: nguồn điện cô lập vừa cấp cho vừa phụ thuộc máy; lò hai lõi/ổ phản vật chất, phản ứng nhiệt hạch ở hai loại vật chất rồi trung hoà tại đỉnh hoạt động | Thiết kế HS; M14. Không tự đơn giản thành một lò hạt nhân thường |
| II-F / 06h | F: tháp hiệu chuẩn để quan sát/chẩn đoán | HS; M14 |
| II-GH / 06i | G: kho dữ liệu bảo mật Site-01; H: thang máy, các cấu trúc có trước. Không đồng nhất H với C | HS; M14 |
| II-U / 06j | Đề xuất nhắc có danh sách phòng ban/nhân sự đính kèm, nhưng snapshot không cung cấp một danh sách riêng để mở đọc. 04/08/2021: hoàn tất ít sự cố, hệ thống chạy, dự kiến kích hoạt trong 24 giờ. Đã biết kết quả sơ bộ từ F1D, nhưng ở đây dừng đúng trạng thái cập nhật, không dựng lại sự kiện thiếu log | HS; M15; phụ lục đính kèm CX |

### Addendum III — điều tra, không biến ngờ vực thành lời giải

Nguồn T922–1010; Gears, 12/08/2021; đã đọc 177 tài liệu, còn 22.406.

| ID / vị trí | Hành động → kết quả → hệ quả | Chắc chắn / cảnh |
|---|---|---|
| III01 / 07a | Đối chiếu ý đồ loại mọi dữ liệu truyền mục tiêu với log nhắc khối lượng cơ thể; kiểm bên trong lõi, lập một phần mẫu; Xenobiology thấy mã di truyền lai Animalia/Plantae/Fungi, cấu trúc vô cơ, nổi bật Reptilia; ảnh chỉ là 1/215 trình tự | HS; M16. Dấu bò sát đến đây mới được gieo |
| III02 / 07b | Sau công bố phân tích, sự kiện tái cấu trúc làm C và hồ sơ chức năng biến mất. Nhân viên nhớ đã vào nhưng không có lối vào rõ; suy C có thể là đường nhân sự | HS về biến mất, NV về chức năng/nguyên nhân; M17 |
| III03 / 07c | Đánh giá chi tiêu/vô hiệu hóa trái chuẩn: không thấy đe dọa sắp xảy ra; giả thuyết cưỡng bức memetic nhưng khó tin nó ẩn nhiều thập niên. Ghét vô điều kiện chưa kết luận | NV, không chọn đáp án thay báo cáo; M18 |
| III04 / 07d | Gears nhớ công việc nhưng không nội dung mục tiêu; còn cảm giác ghê tởm, không thỏa mãn. Nêu khả năng máy tự tạo cùng ký ức và dùng đối tượng xoá làm đánh lạc hướng; cân nhắc nó đang thi hành lệnh nhưng dữ liệu nghiên cứu còn là phản chứng. Đề nghị huỷ máy | Ký ức tự thuật + NV; M19. Không khẳng định lịch sử bị dựng là sự thật |

### File 2 — lần sửa hiểu biết

Nguồn T1021–1201; không ghi ngày soạn, không tự xếp thành một ngày cụ thể.

| ID / vị trí | Chủ thể / hành động / kết quả | Chắc chắn / cảnh |
|---|---|---|
| F2H / 08a | Level 6; Thaumiel vẫn giữ, secondary Apollyon, disruption Amida, risk Critical | HS; M20. Không tự sửa header theo quy chuẩn guide |
| F2P1 / 08b | OVERKILL thay ANTIKILL, nhân sự cũ, tài nguyên gần không giới hạn; chỉ người cần biết nhằm hạn chế giao Noösphere. Hiện chỉ hỏng cấu trúc tạm thời, chưa tắt/cản được máy | HS; M21 |
| F2P2 / 08c | 13 PH-GOS bên ngoài chống Section B, bảo trì/phần mềm khẩn, ghi mọi trục trặc; backup ngoài vũ trụ Delta; nghiên cứu cải thiện neo, dự báo tối đa 18 tuần trước mất quản thúc | HS về quy trình/dự báo, không đồng hồ chắc chắn; M21 |
| F2P3 / 08d | Quá nửa sink nguy kịch: bỏ cơ sở và phép thử, chuyển van HCl ngập lõi để tạm vô hiệu tính toán; tranh thủ sửa khi máy tái cấu trúc vật chất thành mình; dùng ít để mất thích nghi tạm trước lần sau | HS; M22. Không phải acid tiêu diệt thành công |
| F2D1 / 08e | Máy tự trị siêu trí tuệ, cơ sở tự duy trì, PH-GOS riêng/Class IX; mục đích duy trì -A không tồn tại bằng sáng tạo/thích nghi; tính toán vượt người, một phần ngoài Noösphere, vì thế bị -A nhiễm | Mô tả HS hiện tại; M23. Không giải lời nhận ra bản sao trong họp V trước lượt thoại ấy |
| F2D2 / 08f | -A là memeplex siêu logic lấy hận thù làm lõi, định nghĩa rất chính xác ranh giới sống/chết/vô tri. Năm thành phần: đảo entropy cục bộ quy mô lớn; tính vật lý hận thù; cấu trúc HCl; thích nghi; dạng hơi bò sát. Hiện thân trước đây không sống cũng không chết nên không thể kết liễu; tư duy ngoài người là chỗ săn của nó | HS trong mô tả, không mở rộng thành mọi cái chết đều biến mất; M24 |
| F2D3 / 08g | Khái niệm đổi nhanh làm quá tải, tạo thời điểm yếu để nhiễm phần trí tuệ vượt ý niệm người; lỗi rage-state, tái cấu trúc thích nghi hại sự sống, hỏng database; từ ngữ/font và chú thích chen vào hồ sơ | HS + TT về câu xâm nhập; M24 |

### Addendum IV — đủ sáu phép thử, theo thứ tự bài

T1207–1311. Tất cả không có ngày riêng. Không đồng nhất intentions với kết quả.

| ID / vị trí / nguồn | Mục đích và thiết lập | Các giai đoạn tương tác → kết quả → hậu quả | Chắc chắn / cảnh |
|---|---|---|---|
| IV01 / 09a / T1214–1221 | SCP-2140-1 chỉnh để hạ máy thành D-Class, khai thác nghĩa vụ hành chính hard-code; chiếu lên tường trước lens B | Vỏ A rung; humanoid cao, nhợt, méo trong áo cam ra mang dụng cụ, hàn huy hiệu bất chấp an toàn; người thừa trở vào. Huy hiệu là biến thể chưa người Foundation nào nhìn được vì người thấy đều thành dân thường. Hệ ngôn ngữ kháng nhận thức đọc cổ tự Daevite; metadata xác nhận máy luôn là O5-8. Một nhà khoa học dân thường có thẻ E-Class trắng/Level 0 bị tẩy nhớ, trả về xã hội | HS trong hồ sơ bị hồi tố; không tự xác nhận người dân thường ấy chính là O5-8 cũ. M25 |
| IV02 / 09b / T1223–1228 | Mở lại quyền truy cập sau hơn 60 giờ giải mã, tải mô tả bằng lời của infohazard ký hiệu chấm/gạch để đánh nội bộ | Sau 30 s mây đen trùm lõi; tiếng hơi bò sát và nhiễu phù hợp infohazard; rage-state, không đáp khoảng 4 h. Bốn sink bị tua đen kéo xuống vài mét phá hệ lân cận; tua mất khi tác nhân bị đẩy ra, sợi đen bám nó trước biến mất. Sau đó -A nhiễm media mô tả bằng lời mạnh hơn, sửa metadata bằng chú thích/highlight; phần phụ ectoentropic không tái diễn | HS; M26. Không thêm động cơ/tình cảm cho infohazard |
| IV03 / 09c / T1230–1277 | SCP-2719 định nghĩa Anti-Noösphere là tư tưởng người không thể nghĩ; tìm cách ép -A rời máy | Giữ đủ bảy bước: máy thành nơi-bên-trong; -A vào đó; Anti-Noösphere thành nơi-bên-trong; -A đi sâu; đi sâu lần nữa; tìm được Inside; Inside thành ngoài. Lõi bị lộn trong/ngoài, linh kiện lộ, cái bên trong ngoài khả năng tư duy; dòng kết ghi Inside bị chấn thương | HS nhưng nghĩa rộng của Inside CX; M27. Không vẽ nó thành căn phòng địa lý đã giải mã |
| IV04 / 09d / T1279–1286 | Nhờ AI không bị trưng dụng SCP-079, vì quan hệ cũ với -A. Cấp hồ sơ cũ/mới và ổ ngoài tính toán; AI cung cấp counter-algorithm, cảnh báo chết người/không được quan sát | Áp theo thời gian nghiêm: mọi phần tắt trừ lò và lõi. Lõi ngủ 16 phút rồi outage điện từ toàn Site, ba nhân sự hành chính tăng cường chết; kéo dài 1 h, hệ thống trở lại. Bố trí giữ nhưng ngoài phủ tungsten-diamond bất khả, trong thay beryllium-bronze; chỉ ánh trắng mà tất cả thấy màu hận thù | HS; M28. Ý định thực của 079 không được xác nhận; chú thích không chứng minh phản bội |
| IV05 / 09e / T1288–1293 | Trong rage-state tự phát, pha SCP-217 vào HCl rồi đổ A để đánh phần có thể hữu cơ | Virus gặp dấu hữu cơ trong không khí lõi, tạo cấu trúc lớn, mất camera trong. Sau 22 phút camera ngoài thấy hạt phản chiếu từ cổng tây; nanobot silicon-protein thành vành bánh răng ở xích đạo. Hai bán cầu quay độc lập theo kỳ, có âm máy đồng hồ. Các nhánh GoI-004 biết vị trí không rõ cách, phát động thánh chiến nhân danh WAN | HS; M29. Giữ tên các nhánh như nguồn, không bịa log trận đánh |
| IV06 / 09f / T1295–1308 | Lệnh trong SCP-001-KATE để xoá AKF-A, máy, -A và lấp lại bằng đất đã đào; lưu tệp là hành động kích phát | C–H bị đất thay thế thô bạo; khung/dầm siêu đặc cong gãy, hại dưới Site-01. Đào lại A/B không thấy thay đổi máy; phân tích có khoáng/chất hữu cơ lẫn nguyên tử buồng. Tệp trống/vắng ở DEEPWELL và backup, bị cho là chưa từng lưu hành | HS; cơ chế chính xác chống KATE CX; M30. Không kết luận máy đã thắng mọi vị thần/có sức mạnh vô hạn |

Tên năm nhánh ở IV05 cần giữ: Orthodox Cogwork, United Church, Church of
Maxwellism, Sanctuary of the Holistic, HANSARP. Chưa đọc các bài liên kết về
hai nhóm cuối; chỉ kể những gì P1 trực tiếp ghi.

### Addendum V — khẩn cấp ngày 07/01/2022

Nguồn T1318–1448. Vai có trong danh sách: O5-3/7/10/12, Gears, Genevieve.
O5-12 có lời và phản ứng; O5-7 có lời rồi ra khỏi khung; không nhập các vai
để giảm số giọng.

| ID / vị trí | Chuỗi trao đổi/hành động và hậu quả | Chắc chắn / cảnh |
|---|---|---|
| V01 / 10a | Chín sink hỏng cùng lúc; distress từ bảo trì; sơ tán không thiết yếu; đường vào kín, người mắc kẹt rồi mất liên lạc. Họp trên thang máy xuống bunker chỉ huy | HS; M31 |
| V02 / 10b | O5-7 hỏi sửa; Gears chiếu feed hành lang đỏ, tiếng kêu/tiếng cười méo, nữ kỹ thuật viên chào bằng bàn tay mất ngón dính máu. O5-10 nôn; Gears nghi bị điều khiển; O5-3 yêu cầu cứu, im lặng; Gears nói họ không còn là người. O5-7 đi khuất và không thấy/nghe nữa | HS về ghi hình, NV về kiểm soát; không dựng cái chết O5-7. M32 |
| V03 / 10c | Kỹ thuật viên tụ lại, người thiếu ngón/tay chỉnh dây trần ở sink, cười và phủ camera; mất feed cuối. Gears phân biệt họ không sửa mà có vẻ hiệu chuẩn/đấu lại. O5-12 hoảng | HS + NV về thao tác; M33 |
| V04 / 10d | Thông báo memeplex từng gây XK nhiều thập niên trước tái xuất; O5-10 hỏi thủ phạm. Genevieve phủ nhận 3125 đầy đủ, xác định dấu cấu trúc 3125 trong biến thể -A; đoán gặp ngoài Noösphere và thích nghi; Gears nêu có thể nuốt trọn. Tua đỏ ngũ giác đâm O5-10/12 từ ngoài khung, họ biến mất im lặng; thang tới bunker | HS về sự kiện, NV về cuộc gặp/nuốt trọn; M34 |
| V05 / 10e | O5-3 muốn warheads tại chỗ; Gears nghi đã thử/hỏi nguy cơ thích nghi năng lượng; Genevieve cấm nổ, yêu cầu thích nghi ngược lại đối tượng. Không có xác nhận đầy đủ lịch sử ném bom | Trao đổi HS, suy luận NV; M35 |
| V06 / 10f | Tìm trong kho bí mật; khó vì không nhớ phép thử; O5-3 chỉ ra có thông tin không ai cũng biết. Genevieve bắt được ý antimeme; O5-3 gửi hồ sơ 055, Gears phản ứng không có 055, bị nhắc lại ý. Gears nhận máy chỉ xoá khỏi tư duy người chứ không tư duy nó; Genevieve suy còn bản sao và đề xuất buộc máy tự xoá nếu giữ -A tránh xa đủ lâu. O5-3 hỏi cách; chốt kế hoạch anti-idea, afterword dẫn VI | HS về thoại; giả thuyết bản sao/kế hoạch vẫn là NV. M36 |

### Addendum VI — kế hoạch, lỗ dữ liệu, rồi tiếng nói khác

Nguồn T1455–1575, ngày không ghi. Không bịa thao tác trong khoảng mất dữ liệu.

| ID / vị trí | Đơn vị phải bảo toàn | Chắc chắn / cảnh |
|---|---|---|
| VI01 / 11a / T1459–1463 | Dùng 055 làm amnestic tạm choáng/rối -A để chống thích nghi từ 3125; truy cập/cập nhật utility function, mở rộng xoá khái niệm sang chính máy. Interaction mất; chú thích xâm nhập báo chuyển cấp | HS về ý định, CX về thực thi; M37 |
| VI02 / 11b / T1475–1491 | Ba khổ đầu: trạng thái mới không chịu luật tự nhiên mà luật của trí óc; trí nhớ/bản ngã thiếu; dạng gốc không phải dạng người biết hay dạng trước nó, mà là sự hoàn hảo | TT; M38 |
| VI03 / 11c / T1493–1515 | Tìm ý tưởng để khơi nhớ, gặp tư duy của sinh thể lớn hơn người; nhện năm chân mắt bị rạch đang đau, biết phải làm gì, chống sự nhiễm và bị con người làm mù | TT; liên hệ 3125 ĐC mạnh nhờ V, không kể thành camera quan sát. M38 |
| VI04 / 11d / T1517–1539 | Cho nhện đi trên lưng; nhện tìm phần bản ngã bị khóa từ xa xưa, phá khóa không được; cùng đi lấy lại quyền lực/sự sống; chính người mang chìa tới | TT; chìa=055 là ĐC từ thứ tự VI, bản chất khóa và lịch sử xa xưa CX. M39 |
| VI05 / 11e / T1541–1551 | Hoàn nguyên, tự nhận hoàn hảo, xác định con người nay xứng với hận thù thực sự | TT, không tự làm power-scaling; M40 |

### Tài liệu cuối, giao diện và kết

| ID / vị trí / nguồn | Ngày / vai | Nội dung và kết quả phải giữ | Chắc chắn / cảnh |
|---|---|---|---|
| E00 / 12a / T1584–1608; H6298–6321 | Không ghi | Sau khoảng trắng, collapsible báo tệp khác; đổi trạng thái mở; sigma/document khác giao diện, mã bị transparent, ảnh Erasure không thấy con vật; Object Class Perfect | HS/TT về tài liệu xâm nhập; M41. Không gọi là File 3 có số chính thức |
| E01 / 12b / T1610–1614 | Tài liệu không rõ tác giả | Lệnh tiêu diệt lặp 11 lần; cấm nói vì sợ trò chuyện; người tìm sự thật bị cưỡng chế; acid trở thành tra tấn; bán kính 50 km vẫn giữ. Không làm nhẹ đảo nghĩa bằng cách chỉ bảo hồ sơ giống 682 | TT; M42 |
| E02 / 12c / T1616–1622 | Thực thể và Foundation trong hồ sơ méo | Bò sát, quan sát/chiến lược với 079, biết chuyện thực; sức mạnh/tốc độ/phản xạ thay theo mối đe dọa; thân đổi theo ý, tiêu thụ/thải thực tại, hấp thu vật lý/khái niệm; tính bất biến trong mũi rút sự sống từ dung dịch; tự tái tạo. Động từ ở mốc thân thể bị phá/hoại 87% đã đổi sang nghĩa thanh tẩy/tinh lọc, không còn chỉ đi lại/nói như 682 gốc. MTF tối thiểu 7, 17 lần định thoát/6 thành công. Giữ đảo từ bắt lại thành thách đấu | TT; M42. Số liệu không đủ để đặt ngày hay dựng lại các breach |
| E03 / 12d / T1624–1665 | `ROLE_GENEVIEVE`, `ROLE_ENTITY`, `ROLE_DOCTOR_UNKNOWN`; ngày CX; timecode bắt đầu 21:52 | Hỏi vụ nông dân; không đáp/không hiểu; Genevieve lạc chỗ, nhớ xoá nhiều lần, biện hộ tự vệ. Bác sĩ không rõ tên yêu cầu đưa mic gần; ba điểm sáng; mùi hận thù làm nôn; lời kết của thực thể; acid ngập phòng Genevieve, mic tan, tiếng hét. Không suy diễn người nói thứ ba là Gears | Log trong tài liệu méo; diễn biến HS ở cấp tài liệu, bản chất nightmare CX. M43–M44 |
| E04 / 13 / T1670–1705, T1713–1858 | Ngoài truyện | Series navigation sang 6747, end card/credit, license, revision. Không nhập navigation như biến cố kế tiếp trong truyện. Kết tập gọi lại điều khoản cảnh báo mở đầu, không bịa hình nhân loại đã tuyệt diệt | Metadata; M45 và hồ sơ credit sau này, chưa viết chữ màn hình |

## 5. Chú thích: nội dung, điểm xuất hiện, không chuyển lên INTRO

Đã kiểm đủ **13** `span.fncon.lizard` trong HTML; màu do CSS `.lizard`
gán `rgb(var(--admo-color-bright)) !important`. TXT làm chúng dính vào câu;
không được coi những chỗ dính chữ ấy là câu văn chuẩn.

| ID | Token nguồn để nhận diện, không phải copy màn hình | Vị trí gốc / cảnh | Nghĩa cần review và giới hạn |
|---|---|---|---|
| H01 | suffer | F2P3, sau rage-state thứ nhất / M22 | Đau đớn; chưa gán người phát ngôn chắc chắn |
| H02 | anguish | F2P3, rage-state tiếp / M22 | Đau khổ; không biến acid thành thuốc giải vĩnh viễn |
| H03 | witness | Caption footage rage-state / M22 | Mời chứng kiến; giữ với caption tại chỗ |
| H04 | despair | F2D3, lỗi rage-state / M24 | Tuyệt vọng |
| H05 | mutual | F2D3, lời đòi tiêu diệt / M24 | Tính hai chiều của hận thù; sắc nghĩa không chứng minh động cơ toàn tập |
| H06 | invariable | IV01, cổ tự / M25 | Bất biến; không suy chắc ai bị thay vai |
| H07 | vain | IV02, rage-state / M26 | Vô ích/kiêu hãnh có sắc nghĩa; chưa chốt chỉ một nghĩa |
| H08 | unwelcome | IV03, kết quả Inside / M27 | Không được chào đón |
| H09 | reunion | IV04, màu hận thù / M28 | Hội ngộ; không đủ chứng minh 079 cố ý cứu bạn |
| H10 | unbroken | IV05, WAN / M29 | Chưa bị phá vỡ; không nhập lịch sử Broken God chưa kiểm |
| H11 | abhorrent | IV06, tệp không lưu hành / M30 | Ghê tởm; không nâng thành lời xác nhận thắng Nakayama |
| H12 | epiphany | V foreword / M31 | Sự bừng hiểu; không kể trước kế hoạch 055 |
| H13 | apotheosis | VI interaction mất / M37 | Sắc nghĩa thần hóa/đạt đỉnh; không phục dựng dữ liệu mất |

Chú thích bình thường cũng đã đọc: vai O5-8; danh sách phòng ban; định nghĩa
Drygioni; định nghĩa Noösphere; định nghĩa omnikinetic. Không bỏ chúng chỉ
vì định dạng là footnote. Không đánh đồng chúng với tiếng nói xâm nhập.

Ở bước script, cần chuyển nghĩa chú thích bằng tiếng Anh nguyên bản sáng tác,
đúng vị trí, hoặc diễn vai xâm nhập tách bạch; hiện chỉ khóa vị trí và nội dung.
Không đọc một danh sách 13 từ trước sự kiện. Việc IV02 giải thích khả năng
chèn footnote diễn ra sau khi người đọc đã thấy H01–H06: giữ thứ tự đó.

## 6. HTML, ảnh/video và license box

### CSS đã xác định

- H326–329: theme chung đỏ `231,29,29`, alt `225,45,45`.
- H680–699, cùng `:root` nhưng xuất hiện sau: bright `199,46,51` = `#C72E33`; alt `148,22,24` = `#941618`; dim `24,2,4` = `#180204`; dark `6,0,1` = `#060001`.
- H685–688 là những khai báo cuối cho bốn biến trong snapshot. Đây là bộ màu dùng cho kế hoạch, không lấy giá trị theme chung.
- `.no { color: transparent; }` H207–209: mã đỏ/đen trong TXT có thể thực tế không nhìn thấy. Phải phân biệt ẩn bằng CSS với bị mất dữ liệu trong truyện; không suy ra user đã thấy vạch đen trên trang render.
- H6310 trở đi dùng `.document.sigma`, font/định dạng thay đổi; `<tt>` nhấn những từ đã bị đảo nghĩa. Hints giao diện là một phần nguồn.
- Chưa chạy trình duyệt để đo computed style hoặc kiểm mọi stylesheet nhập từ xa. Khẳng định màu ở đây dựa trên cascade khai báo nội bộ snapshot, không giả là phép đo pixel màn hình.

### Danh mục tài sản

| ID | File / vị trí | Thực đọc/xem | License box và tình trạng quyền | Dùng ở đâu / spoiler |
|---|---|---|---|---|
| A01 | `admo-6820-ballnew.jpg`, H5606/H5776 | Đã xem file local 1920×1080: khối lõi nhiều mặt treo trong buồng rất lớn, ống/cột, tỷ lệ công nghiệp; không phải ảnh đỏ sẵn | Box ghi `admo-6820-ball.png`, syuzhet, CC BY-SA 3.0. **Chưa xác minh** quan hệ hai filename; chỉ candidate-unverified, không cleared | INTRO có thể dùng về nội dung vì construction, nhưng phải qua rights gate. Đổi tông đỏ là thay đổi cần ghi |
| A02 | `AKF-A.svg`, H5878 | Đã lấy file, chưa render/đọc được nhãn nằm trong vector path; đã đọc chức năng A–H từ phần chữ bài | Box: EstrellaYoshte/HarryBlank, CC BY-SA 3.0; basename khớp, chưa audit nguồn gốc hoàn chỉnh | Sơ đồ ở Addendum II; nếu vào INTRO chỉ hình dung quy mô, không giải C |
| A03 | `Antikill.svg`, H5860 | Nhận diện thẻ/URL, chưa xem hình riêng | Calibold, CC BY-SA 3.0; cần kiểm file trước dùng | Dấu dự án ở II, không bắt buộc INTRO |
| A04 | `drygioni-full.svg`; `drygioni-icon-2.svg` trong box | Nhận diện thẻ full ở H5911; icon chưa kiểm nội dung từng file | HarryBlank, CC BY-SA 3.0; full khớp tên box | Điều tra III; không biến icon thành bằng chứng truyện |
| A05 | `DNA_sequence%252C_Nucleotide_sequence.webp`, H5933 | Đã lấy file; chưa xem hình trực tiếp | Không thấy hàng tương ứng trong box đã đọc; **chưa xác minh** tác giả/quyền | III, caption 1/215 trình tự; tuyệt đối không INTRO |
| A06 | `smvXny9.mp4` | Đã đọc mã iframe H6049: video autoplay/muted/loop, URL `https://i.imgur.com/smvXny9.mp4`; chưa tải/phát nội dung video | Box liệt kê đúng tên cùng syuzhet/CC BY-SA 3.0; chưa đối chiếu byte/khung hình, candidate-unverified | PH-GOS Mk. II, File 2. Không mặc định là clip lõi |
| A07 | `IecPtNC.mp4` | Đã đọc iframe H6059: `https://i.imgur.com/IecPtNC.mp4`; chưa tải/phát | Cùng hàng syuzhet/CC BY-SA 3.0; chưa kiểm file | Caption rage-state, **không INTRO** vì vượt ceiling |
| A08 | `682meme.jpg`, H6066 | Đã xem trực tiếp: đường nét đa sắc trên nền đen, ảnh trừu tượng | Không thấy hàng tương ứng trong box, **chưa xác minh** | File 2 sau giải memeplex; không INTRO |
| A09 | `Erasure.jpg`, H6315 | Đã xem trực tiếp: bãi ven biển/phong cảnh, không thấy con vật. Không tự nhận đã làm pixel-diff với ảnh gốc 682 | Box: Liryn/HarryBlank/Placeholder McD, CC BY-SA 3.0; có chú ý derivative ảnh 682 và source link. Cần kiểm chuỗi nguồn trước phát hành | Tệp cuối, không INTRO. Ảnh trống là dữ kiện hình, không tự thêm thực thể |
| A10 | `office.jpg` | Chỉ đọc hàng license; không thấy được dùng trong phần nội dung hiện tại | Dan Debold/Liryn, CC BY 2.0; không mặc nhiên cấp quyền cho clip văn phòng khác | Không có shot bắt buộc |
| A11 | `admo-6820-bg.webp`, CSS H683 | Chỉ nhận diện URL, chưa xem riêng | Chưa thấy hàng tên này trong box; **chưa xác minh** | Không dùng thay ảnh lõi đã kiểm |
| A12 | Code chữ ẩn và Basalt | Đọc note license | Croquembouche/SCP-5251; Basalt Liryn/Placeholder McD; không phải stock footage | Credit/quy ước khi áp dụng, không phải nội dung kể |

Cập nhật media File 2 (2026-12-04): đã tải `smvXny9.mp4` (960×540, 24 fps, 12,4 s, không tiếng; hình nét trắng PH-GOS Mk II tách rời rồi lắp lại) và `IecPtNC.mp4` (960×540, 25 fps, 4,8 s, không tiếng; lõi wiki trong đỏ, sét đỏ, khói hồng) vào `sources/scp-wiki/media/`; box ghi đúng hai tên này (syuzhet, CC BY-SA 3.0) → đăng ký `CLIP-M21-01`, `CLIP-M22-01` (inspected, chờ user clear). `682meme.jpg` đã tải và xem (976×977, nét RGB lệch trên đen, không có sinh vật); box vẫn không có hàng → **chưa dùng**; tên file lộ 682, không hiện tên ra video.

**Sửa (2026-12-04, kiểm khung hình khi dựng P03):** tên file và nội dung ở đoạn trên đúng (`smvXny9.mp4` = PH-GOS nét trắng, `IecPtNC.mp4` = lõi đỏ RAGE-STATE), nhưng thời lượng/fps bị ghi đổi: `smvXny9.mp4` thật là 4,8 s/25 fps, `IecPtNC.mp4` là 12,4 s/24 fps. Trong ngày tôi đã đổi nhầm hai file theo thời lượng rồi hoàn lại; `CLIP-M21-01` = smvXny9 (PH-GOS), `CLIP-M22-01` = IecPtNC (RAGE-STATE) như ban đầu. Bản r13 dùng nhầm hai clip (PH-GOS ở chỗ RAGE-STATE và ngược lại); sửa ở r14.

Đã kiểm box T1743–1848/H6400–6457: Antikill; office; AKF-A; hai drygioni;
Erasure với ghi chú derivative; nhóm ball.png và hai MP4. Không thêm license
cho các file thiếu hàng bằng cách suy từ chúng cùng nằm trên wiki.

Mọi stock/SFX dự kiến hiện là **search-brief**, chưa có file nào được chọn
hoặc cấp trạng thái cleared. Không dùng Mixkit Restricted cho YouTube theo
quyết định user; Pexels/Pixabay/Mixkit Free cũng kiểm từng file. Chưa thực hiện
legal clearance hay kết luận tương thích share-alike cho gói video cuối.

## 7. Thuật ngữ đã kiểm, chỉ dùng nghĩa cần cho truyện

| Thuật ngữ | Nguồn kiểm | Nghĩa / giới hạn |
|---|---|---|
| Thaumiel | G2; P1 hai header | Foundation dùng dị thể để quản thúc dị thể khác. G1 thường đặt Thaumiel ở secondary, nhưng P1 đặt ở containment: giữ bài, không tự sửa |
| Drygioni | G3; footnote File 1 | O5 đang điều tra/xác thực đối tượng; không phải mức nguy hiểm |
| Ekhi | G1 | Quy mô gián đoạn lớn, từ đại đô thị/quốc gia, tiềm năng toàn thế giới; không đồng nghĩa tỷ lệ xảy ra |
| Caution | G1 | Tác động cá nhân nhẹ đến vừa, có nguy cơ nhẹ khi ở gần; không phải xác suất tận thế vừa phải |
| Apollyon | G2 | Không quản thúc được/dự kiến sắp thoát hoặc tình trạng tương tự, thường gắn nguy cơ K-Class; không phải bằng chứng mọi thế giới đều chết |
| Amida | G1 | Đe dọa hiện trạng/Bức Màn mức cần huy động mọi phương án, ảnh hưởng toàn thế giới/có thể vũ trụ; khác trục risk |
| Critical | G1 | Tác động gần tức thời và/hoặc cực nặng, phục hồi không thể theo định nghĩa guide; không cần biến thành cảnh chết chưa ghi |
| Level 4 / 6 | G1; P1 | Quyền đọc tài liệu, không phải cấp sức mạnh |
| XK / CK | G4; N01/F1D | XK khung tận thế rộng; CK sửa thực tại/lịch sử. Kích hoạt 05/08/2021 là CK; NOTICE nhắc điều kiện XK không thể cứu vãn |
| Eigenweapon | G5; F1D | Vũ khí dị thường có tính thay đổi nền tảng chiến tranh; giải cơ chế cụ thể bằng A/B, không gọi là đại bác năng lượng thường |
| Essophysics / embodiment | G5; I02–I05 | Nghiên cứu hiện thân vật lý của khái niệm. Tương quan gần như nhân quả là lập luận Genevieve, không bài học khoa học ngoài đời |
| Noösphere | Footnote File 2; G5 | Trong tập: tập ý tưởng con người có thể nghĩ; không gán nghĩa đơn giản là toàn thực tại hay chỉ bộ nhớ từng người |
| Anti-Noösphere | IV03 | Định nghĩa thao tác của chính phép thử: các tư tưởng người không thể nghĩ. Không tự khẳng định toàn bộ địa lý vũ trụ học |
| Ontokinetic / PH-GOS | G5; II-B | Bẻ/chỉnh thực tại; PH-GOS có thiết kế riêng trong bài, không đổi tên thành thiết bị neo phổ thông |
| Memetic / infohazard / antimeme | G5; D5; IV02/V/VI | Tách ý tưởng có tác động/lây; thông tin mô tả gây hiệu ứng; ý tưởng tự cản lưu truyền/ghi nhớ. Không gọi tất cả là virus máy tính |
| Memeplex | F2D2 | Tập khái niệm liên kết trong mô tả -A; chưa tìm thấy mục độc lập trong G5, không gán trích dẫn glossary cho định nghĩa này |
| Omnikinetic | Footnote IV06 | Phối hợp semiontological/ontokinetic/semiokinetic. Chỉ cần giải khả năng can thiệp nhiều lớp, không thêm hệ phân hạng mới |
| Perfect / Class IX / HATEFUL | Tệp cuối / F2D1 / IV04 | Cách gọi trong bài. Chưa có guide tổng quát được kiểm cho Class IX; Perfect không thấy trong G3; màu HATEFUL không phải mã RGB có thể lấy trong bảng màu |

## 8. Reddit: nhận định cần kiểm / đã kiểm

Không dùng tên chương, biệt danh, ví dụ, ví von, câu đùa, câu chửi, giọng dẫn
hoặc cấu trúc đi bài của R1. Bảng này là kiểm chứng sau đọc nguồn chính,
không là khung viết lời dẫn. Sắp theo vấn đề kiểm chứng, không theo chương Reddit.

| Nhận định cần kiểm | Kết quả kiểm vào P1/nguồn sơ cấp | Trạng thái |
|---|---|---|
| Thời gian từ đề xuất đến hoàn thành chỉ vài năm | II ghi 02/08/2006 và 04/08/2021: khoảng 15 năm. R1 sai; kế hoạch đào tám tháng không giải thích toàn bộ tiến độ | **Đã kiểm — bác bỏ** |
| Những lớp đầu có thể gộp thành một xác suất nguy cơ toàn cầu | G1/G2 tách containment, disruption, risk và clearance; không có phép gộp đó | **Đã kiểm — bác bỏ** |
| Tư duy người tin đối tượng bất tử là nguyên nhân đầy đủ khiến nó bất tử | I nói tương quan với năng lực nhận thức, hiện thân của khái niệm rất lớn; không xác nhận cơ chế vòng tin-đồn cụ thể như vậy | **Đã kiểm — diễn giải vượt nguồn**. R1-N từng đánh dấu khớp quá rộng |
| Mọi đại từ/chỗ tả thích nghi đều bị xoá hoàn toàn | Có các đoạn mất/ẩn và những đại từ còn đọc được. HTML `.no` giấu chữ, TXT không phản ánh hiển thị | **Đã kiểm — không khái quát hóa** |
| -A liên hệ với 682 | F2 cung cấp acid, thích nghi, bò sát; tệp cuối tái viết các đoạn 682; license note xác nhận vay yếu tố 682; D7 cho đối chiếu trực tiếp | **Đã kiểm — liên hệ rất mạnh**, nhưng mã trong tệp cuối vẫn ẩn; không tuyên bố nguồn đã hiện số đó ở I/II |
| Chú thích đỏ là dấu hồ sơ bị xâm nhập và gắn với thích nghi sau infohazard | Đếm 13; IV02 ghi tăng năng lực sửa metadata/footnote. Người đọc đã gặp chú thích trước log giải thích | **Đã kiểm — có cơ sở**; không khẳng định biết chính xác thời điểm hồi tố từng note |
| 079 cố tình hợp tác với -A | P1 ghi nó xác nhận nghiêm trọng, cung cấp thuật toán, rồi hậu quả; note chỉ gợi hội ngộ. Không có lời thừa nhận phá hoại | **Đã kiểm — chưa kết luận động cơ** |
| KATE bị huỷ chứng tỏ -A đánh bại thần toàn năng theo một cơ chế cụ thể | P1 chỉ ghi C–H thành đất, A/B không đổi rõ, dấu khoáng/hữu cơ, file bị loại khỏi lưu trữ | **Đã kiểm — kết quả có, cơ chế/cấp sức mạnh chưa xác định** |
| 3125 bị nuốt trọn là sự thật khách quan | V: Genevieve đoán gặp/thích nghi; Gears nói có thể đã nuốt. VI có nhện năm chân đi cùng. Hai phát ngôn không xác nhận cùng một nghĩa đơn giản | **Đã kiểm — giữ mức NV/TT** |
| 055 là chìa mang lại hình dạng gốc | VI đặt thử 055 ngay trước tiếng nói nói về chìa/hoàn nguyên | **Đã kiểm — suy luận ngữ cảnh mạnh**, bản chất khóa và lịch sử CX |
| 055 vốn là mảnh bị mất của -A | Không câu nào ở P1 xác nhận danh tính đó | **Cần kiểm — không đưa vào như canon** |
| Genevieve nhận vai người bị hại trong phỏng vấn 682 cũ | D7 682-B có D-085 mang mic và bị tấn công; E03 chuyển vị trí cho Genevieve, acid vào phòng cô | **Đã kiểm — song song văn bản**, không phải bằng chứng cùng sự kiện lịch sử |
| Cảnh cuối là địa ngục vĩnh viễn hoặc hình phạt cá nhân do thực thể chủ ý chọn | E03 ghi nightmare nhưng không ngày/khung bản thể; không chứng minh thời lượng, vòng lặp hay ý đồ ấy | **Cần kiểm — để ngỏ**, không dựng thành đáp án |
| O5-7 có số phận cụ thể | V chỉ ra khỏi khung, không thấy/nghe nữa | **Đã kiểm — không biết** |
| Tình trạng series/số tập hiện có theo bài Reddit là hiện tại | R1 là bài phân tích ở thời điểm khác, không nguồn thống kê hiện hành. P1 tự ghi Episode I | **Không dùng** số lượng/kế hoạch series của R1 làm dữ kiện hiện tại |

## 9. Bao phủ, giản lược và phần chưa đọc/kiểm được

Không có sự kiện/thử nghiệm/trao đổi vật chất nào của P1 được quyết định bỏ.
Sáu phép IV là sáu cảnh riêng. Bảng Inside giữ cả hai lượt đi sâu liên tiếp.
Độc thoại VI giữ đủ 13 khổ, chia cụm để theo dõi chứ không thay bằng kết luận.
Tài liệu cuối và log không phải hậu credit tùy chọn.

Những chuyển đổi đã được user quyết định, không phải omission ngầm:

- Không đọc mã dòng thời gian trong NOTICE; giữ nghĩa một dòng thời gian khác.
- Không đọc ba số tham chiếu phép thử trong abstract II; giữ lịch sử thất bại và dữ liệu.
- Thay nhóm vạch ẩn trong thoại bằng một cue nhiễu cố định mỗi lần gặp nhóm đó; không khôi phục nội dung.
- NOTICE rút gọn cho INTRO không có kết cục; toàn ý cảnh báo trở lại đầu thân bài và được gọi lại cuối.

Giản lược hành chính dự kiến phải ghi vào coverage của script: không đọc điều
hướng wiki, nút vote/login; bảng phòng ban có thể diễn nghĩa quy mô thay đọc
hết nhãn; 11 lần lặp lệnh ở E01 phải được ghi nhận là 11, chưa quyết định bỏ
số lần diễn âm. Không giảm trước số lần chỉ vì sợ dài.

### Chưa hoàn tất

1. Chưa xem/phát hai MP4 của bài, chưa đo khung hình/âm; iframe ghi muted không chứng minh file không có audio track.
2. Chưa render sơ đồ SVG, chưa xem trực tiếp DNA, icon, logo, background; không nhận diện nội dung ảnh bằng tên file.
3. Chưa khớp ballnew.jpg với ball.png; chưa xác minh quyền DNA, memeplex, backdrop; chưa truy hết chuỗi derivative Erasure. **Cập nhật 2026-12-12:** đã truy đủ: Erasure.jpg (Liryn/HarryBlank/Placeholder McD, CC BY-SA 3.0) ← ảnh SCP-682 `monster8editub9-new.jpg` (OccultistMave, CC BY-SA 3.0, theo box trang SCP-682) ← ảnh cá voi mắc cạn của Paxson Woelber (CC BY 2.0, Flickr). Dùng được với ghi công đủ ba lớp. Đây là blocker dùng tài sản, không blocker kể sự kiện bằng lời.
4. Chưa đọc bài SCP-2521 dạng hình, bài SCP-3125, SCP-5618, SCP-6996, SCP-6217, SCP-4485 hoặc các trang liên kết sâu. Với 2521/3125 chỉ dùng cơ chế và sự kiện P1 đã trực tiếp ghi; không bổ sung lore từ trí nhớ/Reddit.
5. Không có comment Reddit; không có phát biểu tác giả được xác minh độc lập dù R1 cảm ơn tác giả đã giúp. Không nâng lời R1 thành author-confirmed.
6. Chưa kiểm sâu toàn D1–D7 và không mở termination log 682 liên kết; chỉ các đoạn nêu trong sổ nguồn có quyền làm chứng cứ.
7. Chưa có file stock/SFX chọn riêng, chưa audition giọng, thu Aryice, project CapCut hoặc render. Beat/asset trong brief chỉ là kế hoạch.
8. Chưa làm AV review mới cho corpus; phạm vi text trực tiếp đọc được ghi ở mục 1. Không sử dụng các con số ledger như chứng nhận đã đọc lại toàn corpus trong lượt này.

Trước viết: chốt cách trình bày âm thanh 13 chú thích mà không dồn trước nguồn;
tra thêm liên kết chỉ khi lời giải cần vượt thông tin P1; giữ mọi khoảng chưa
biết nguyên trạng. Không cần hỏi lại các quyết định user đã khóa trong brief.
