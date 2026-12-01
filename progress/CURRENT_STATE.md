# BÀN GIAO — đọc mục này trước, 2026-11-30 tối

User tạm dừng để tiếp tục ở chat khác.

## SCP-6820 đang ở đâu

- **P01** (Addendum I, M01–M10): script `approved`; voice 55/55 take user đã
  duyệt (25 câu qua duyệt nhanh); timeline bản chính thức 09:58.76, 192 phụ đề,
  không STALE; `studio.py validate` OK.
- File dựng: `production/SCP-6820/voice/assembled/part01.wav` hoặc toàn bộ
  `voice/assembled/stems/part01/` (chỉ dùng một trong hai),
  `subtitles/part01.en.srt`, `subtitles/part01.map.md`.
- **P02 trở đi:** chưa viết. Outline `scripts-en/SCP-6820/outline.md`; mới phân
  loại thoại cho Addendum I, đoạn sau phải phân loại và user duyệt trước khi
  viết (skill `scp-script-writer`).
- **INTRO:** `INTRO_v1.md` là đề xuất, chưa thấy ghi nhận duyệt.
- **Hình, VFX, SFX khác, dựng CapCut:** chưa làm. Chỉ có tiếng nhiễu vạch ẩn.

## Quyết định hình ảnh, 2026-11-30

- Đã đo hình, hiệu ứng và nhạc của thân bài kênh cũ: `knowledge/VISUAL_SOUND_CORPUS.md`.
- User duyệt: hiệu ứng 3 lớp (`production/VISUAL_AND_SOUND_PREPARATION.md`).
- Định dạng phát hành và khung cố định quyết riêng cho từng tập, khi bắt đầu
  (`templates/NEW_SCP_SESSION_PROMPTS.md`). SCP-6820: FULL, không khung cố định.
- User duyệt (2026-11-30, cùng ngày):
  - Visual Bible và motif làm một lần cho cả tập; lấy hình theo từng part sau
    voice, P01 làm bản thử.
  - Nhạc: nền ambience nhỏ; nhạc chỉ ở 4–6 cao trào (ứng viên M21, M26–M30,
    M31–M36, M38–M40, M41–M45). Music brief cả tập trước; chọn bài sau voice
    từng part; đặt và cân âm lượng khi dựng và QA.
- `production/SCP-6820/VISUAL_BIBLE.md` v1 đã duyệt: phong cách A (ảnh điện
  ảnh thật); lõi = ảnh wiki `admo-6820-ballnew.jpg` (chờ kiểm quyền); nhân vật
  không lộ mặt; tên vai trên màn hình khi nói lần đầu; M11–M14 dùng sơ đồ wiki
  `AKF-A.svg` (đã tải, che khu C tới M17). Chưa gọi gateway ảnh.
- `production/SCP-6820/SCENE_ASSET_MAP.md`: bản đồ hình P01 v1 **đã duyệt**.
  Gồm 23 slot: 8 CARD, 1–2 WIKI, 4 search-brief STOCK, 5 request AI.
  - User chấp nhận ảnh lõi wiki và bộ icon phân loại về quyền.
  - Đợt 1 AI, đã gọi gateway 2 lần (2026-11-30):
    - IMG-M04-01 (buồng ngầm) **đã giữ** và đăng ký trong `assets.json`;
      anchor H1 đã lên v2 theo ảnh thật.
    - IMG-M05-01: **đã giữ a07** (sau 7 lần thử); anchor H5 lên v2.
  - Đợt 2 (2026-11-30, khoảng 22h):
    - IMG-M05-02 tạo được a01, chờ user quyết; đề xuất làm lại vì ghế
      trống, điện thoại bàn có màn hình đỏ, lộ chút má.
    - IMG-M05-03 thất bại: HTTP 403, upstream `antigravity/gemini-3.1-flash-image`
      báo "This service has been disabled in this account for violation of
      Terms of Service".
    - IMG-M07-01 thất bại: HTTP 429, hết quota, "reset after 4h34m".
    - Đã dừng gọi gateway Gemini.
- Đổi model (user cung cấp, 2026-11-30): `cx/gpt-image-2.6-sunburst`, mặc
  định mới; `cx/gpt-6-sol-image` cũng chạy được.
  - Cùng endpoint 9router, trả JSON b64 PNG, 16:9 → 1672×941.
  - Ảnh nhúng C2PA ghi OpenAI gpt-image.
  - Tool sửa: `watermark`/`prompt_extend` mặc định tắt; nhận ảnh lệch tỉ lệ
    theo profile model; `approve` chạy lại được request `failed`.
  - 107 test đạt. 3 lần thử nhanh (ảnh cái cốc) chỉ để trong scratchpad.
  - Đợt 2 đã giữ: IMG-M05-02 a02, IMG-M07-01 a02, IMG-M05-03 a03 (còn 2 ghế
    trống ở nền mờ; khi dựng zoom về bàn tay).
- **P01: đủ 5/5 ảnh AI đã giữ** (IMG-M04-01, IMG-M05-01, -02, -03,
  IMG-M07-01).
- **P01: đủ 4 ảnh stock** (Pexels License, đã tải, `inspected`; bằng chứng ở
  `assets/license-evidence/`):
  - IMG-M02-01: toà nhà về đêm (Mathias Reding);
  - IMG-M03-01: ngăn kéo lưu trữ (Tima Miroshnichenko); ảnh sáng, làm tối khi
    dựng;
  - IMG-M04-02: hạt bụi trên nền đen (cottonbro studio);
  - IMG-M06-01: mực đỏ trong nước (cottonbro studio).
- **P01: đủ file wiki** (2026-12-01, CC BY-SA 3.0, `sharealike`, `inspected`;
  bằng chứng và credit ở `assets/license-evidence/`):
  - IMG-M04-03: ảnh lõi (syuzhet), trùng byte với bản research. Cắt cận S11
    làm trong CapCut. Tên file ballnew/ball.png vẫn chưa đối chiếu; user đã
    chấp nhận.
  - IMG-M02-02…05: icon Thaumiel (trang SCP-5382), Drygioni (HarryBlank),
    Ekhi, Caution (component ACS, Woedenaz tổng hợp). Thaumiel, Ekhi, Caution
    không có hàng license riêng, nên áp mặc định CC BY-SA 3.0 của wiki.
  - Bản dẫn xuất trong `visuals/derived/`: `-PNG` (1024², nền trong suốt) và
    `-LIGHT` (đảo màu cho thẻ tối; Thaumiel giữ nguyên vì có nền xanh).
- Còn lại cho P01:
  - **hướng dẫn dựng CapCut xong** (2026-12-01): `production/SCP-6820/P01_CAPCUT_EDIT.md`
    (thứ tự hình, thời gian, L1/L3, chữ và mốc của thẻ C1–C9, checklist).
    Chờ user dựng.
  - P01-TEST bỏ qua (user, 2026-12-01): chọn L2 khi dựng, user báo lại tên
    hiệu ứng để ghi vào VISUAL_BIBLE §2.
  - S23: IMG-M10-01 (hồ sơ đã đóng) tạo và giữ 2026-12-01. P01 có 6 ảnh AI đã giữ.
- Quy tắc mới (user, 2026-11-30):
  - Sửa lỗi ảnh mà cùng nội dung thì tạo lại ngay, không duyệt prompt.
  - Nhân vật/SCP có tên: tìm hình đã có trước (bài, trang canon, tập cũ của
    kênh); ghi vào `knowledge/CHARACTER_VISUALS.md`.
  - Phát hiện: Genevieve đã được dựng ở 6183 (tóc nâu sáng, blazer be), khác
    a04 (tóc tối búi, blazer xám), nên a04 cần tạo lại cho đúng hình mẫu.
    Gears, PHMD, O5-8 chưa có hình mẫu.

## Chờ user quyết

- Viết P02 trước hay chuẩn bị hình/âm thanh cho P01 (đã hỏi, chưa trả lời).
  `production/WORKFLOW.md` đặt chuẩn bị hình/SFX cho cả tập trước khi dựng.
- Preset CapCut Voice changer theo vai (chưa gửi; ghi vào `VOICE_LIBRARY.md`).
- Xác nhận "Sound Effects Free License" của Mixkit trên trình duyệt trước khi đăng.

## Lưu ý kỹ thuật

- Vạch ẩn ở part sau: cắt tự động từng sai 3/9 chỗ trên take mới. Sau khi
  build, kiểm và nghe mọi chỗ; sửa bằng `tools/timeline/redaction.py set-cuts`
  (xem `tools/timeline/README.md`). whisper.cpp ở `~/.local/share/scp-tools/whisper/`.
- Studio: http://127.0.0.1:4810, đang chạy nền (không gắn terminal). Nếu tắt:
  `npm start` trong `studio/`. Sửa web/server thì `npm run build` rồi khởi động lại.
- Kiểm tra lần cuối: 103 test Python, 31 test Studio đạt.
- Git: user đã commit và push (`69ed26e`, 20:46). Các cập nhật bàn giao sau đó
  chưa commit.

# Tiếng nhiễu cho vạch ẩn, 2026-11-30

- User chọn ghép tiếng nhiễu thẳng vào voice thay vì chừa khoảng trống.
- Cài whisper.cpp v1.9.6 (build từ nguồn, `~/.local/share/scp-tools/whisper/`).
- `[REDACTION SFX]` nay được đọc là "redacted"; `tools/timeline/redaction.py`
  thay bằng tiếng nhiễu lúc build, xuất thêm stem `REDACTION`.
- User chọn tiếng nhiễu: Mixkit C10 "Digital signal interference" do user thêm
  filter (`SFX-REDACTION-CUT`, 0,49 s, `inspected`). C07 bỏ. License Mixkit chưa
  được user xác nhận trên trình duyệt.
- Đã sync, render lại 7 câu có vạch ẩn (match 1.0, lúc đó chưa duyệt) và build
  lại timeline P01: 09:58.76. WAV/stem/SRT cũ đã bị ghi đè.
- Điểm cắt tự động sai ở M05-012, M08-002, M09-006 (và hơi trễ ở M08-001);
  đã đặt tay bằng `redaction.py set-cuts`.
- User nghe bản ghép 7 câu và xác nhận ổn (2026-11-30). Sau đó user duyệt toàn bộ take trong Studio.
- Studio: thêm "Duyệt nhanh" nhiều câu thường (không gồm câu có vạch ẩn, khớp
  chữ < 100% hoặc có ghi chú).
- Dọn dữ liệu thử: xóa mẫu nghe tiếng nhiễu, 3 sample render thử, file `0`,
  file build trung gian của whisper.cpp.
- Studio (tab voice): dòng có vạch ẩn hiện/chép `█████` và có thêm bản nghe đã
  ghép tiếng nhiễu cạnh take gốc.

# Quy tắc thoại hai loại, 2026-11-29

- User phát hiện thoại cuộc họp (M05–M09) bị viết lại so với P1. Nguyên nhân:
  quy tắc "original English" / "thoại nguyên bản sáng tác" / cho chuyển thể.
- User chốt: loại 1 (manh mối đáng kể, mâu thuẫn, hoặc giới thiệu bối cảnh) giữ
  nguyên văn, thái độ, xưng hô; loại 2 được tóm lược theo giọng kênh. Không
  chắc thì loại 1; outline có bảng phân loại user duyệt; đoạn tách loại vẫn
  phải mạch lạc. Quy tắc gốc: EDITORIAL_CONTRACT "Source dialogue: two types".
- Tạo skill `scp-script-writer`, công cụ `check_dialogue.py`; `.claude/skills`
  liên kết tới `.agents/skills`.
- (Trạng thái lúc đó, đã được thay bằng mục 2026-11-30 ở đầu file.)
- SCP-6820 P01: đã áp thoại nguyên văn M05–M09, bỏ M06-005/M08-005 (18/18,
  exit 0). P01 về `draft`, chờ user duyệt. Chưa sync, chưa render lại; take và
  timeline hiện tại theo bản cũ. Overlap còn 4 cụm trùng nguồn Reddit.

# PHMD dùng orbit (chung với Narrator), 2026-11-29

- User chọn thử orbit cho PHMD dù trùng Narrator; bật dùng chung giọng cho
  SCP-6820. Studio cho chọn giọng đang dùng sau hai lần bấm. PHMD ở trạng thái
  đề xuất, user tự chốt.

# Quyết định giọng narrator, 2026-11-29

- User: narrator **mặc định `orbit` nhưng không khoá**; thử và đổi như vai
  thường. Thay quy tắc "luôn orbit" ngày 2026-11-28. Vẫn không cho hai vai
  (kể cả narrator) trùng giọng đã gán, trừ khi user cho phép. Chưa đổi casting.
- Studio hiện giới tính + mô tả ngắn từng voice (`tools/studio/voice_catalog.json`).

# SCP-6820 — mẫu casting đã tạo, 2026-11-29

- User yêu cầu chạy 9 mẫu: Genevieve (maple/juniper/shimmer), O5-8
  (fathom/cove), Gears (cove/fable, câu P01-M08-003), PHMD (ember/breeze).
  Cả 9 đã có audio; user đang nghe/đánh giá trong Studio. Chưa chốt casting,
  chưa render production take.
- Lỗi đã sửa: tool audition ghi đè xung đột khi user đánh giá cùng lúc; nay
  `record_audition` gộp vào bản mới nhất. Mẫu O5-8/cove được đăng ký lại từ
  file đã tạo, không có text match. 81 test Python qua.
- Không chạy batch trùng Gears `AP-65344749fed4` và Narrator
  `AP-242eed27df8f` (vẫn nằm trong danh sách chờ).
- UI Audition: ba bước (tạo mẫu một nút → nghe/chọn → chốt, cảnh báo nếu
  chưa nghe).

# Studio — casting/audition sau kịch bản, cập nhật 2026-11-29

- Phạm vi user chốt: quy trình đến `scripts-en` giữ nguyên, không sửa kịch
  bản; casting bổ sung phía sau.
- Assets → Voice hiện giọng dự kiến + trạng thái casting trên từng line;
  Assets → Audition liệt kê mọi vai trong script, ứng viên + lý do, batch
  mẫu (duyệt riêng, không tự gọi TTS), verdict mẫu, duyệt casting.
- Catalog 15 voice khớp Aryice docs (thêm `fable`, `nova`; `ridge`, `reef`
  nhãn female). Synth chặn khi script chưa approved, còn vai chưa duyệt hoặc
  thiếu `--confirm`; đổi voice/phát âm làm take cũ thành stale.
- SCP-6820: 4 vai mới ở trạng thái `proposed` (Genevieve maple, Gears cove,
  O5-8 fathom, PHMD ember), chưa nghe, chưa duyệt. P01 vẫn `draft`. Chưa
  render audio mới.
- Kiểm tra: 80 test Python, 30 test server, typecheck/build, validate qua.
  UI casting đã thử trên repo tạm đến bước duyệt batch audition.
- Chưa làm trong 3b: duyệt prompt ảnh, chọn SFX.
- UI/UX làm lại theo feedback user (flow, API, data giữ nguyên): Audition dạng
  chọn vai bên trái/chi tiết bên phải; Voice dạng danh sách gọn mở từng line;
  checkbox xác nhận thay bằng bấm hai lần / phải phát audio. Đã thử flow trên
  repo tạm và chụp desktop + 390 px; chờ user nhận xét.

# Studio — bước 3b voice, cập nhật 2026-11-29

- User xác nhận đã test Google Drive thật và chạy ổn (2026-11-29).
  Đây là xác nhận của user; không phải một lượt kiểm Drive mới của assistant.
- Đã thêm duyệt voice tại Assets → Voice: chọn/nghe mọi take, EN/VI,
  thời lượng/text match, ghi chú, xác nhận đã nghe → duyệt take; cần retake;
  lưu ghi chú/bỏ duyệt. Audition riêng, không phải production take.
- API gọi `studio.py --json voice-review` → `voice_tool.py cmd_review`;
  kiểm revision của voice + script, chặn take cũ/failed, giữ audio và lịch sử
  verdict `review_history[]`. Không tự render khi yêu cầu retake.
- Sửa luồng synth: take mới thành công về pending và không bị take chosen
  cũ che mất hoặc kế thừa approval.
- Đã kiểm UI trong Chrome bằng project SCP-0000 ở repo tạm: chọn/nghe,
  duyệt → approved, ghi chú/retake → needs_retake. Không duyệt hoặc render
  production voice SCP-6820. Phần còn lại 3b: ảnh/SFX/casting.
- Sidebar thu gọn trên mobile; đã xem layout 390 px và desktop. Các form
  chưa thao tác tự theo revision mới; form đang sửa không tự rebase verdict.
- Kiểm tra: 74 test Python, 29 test server qua; typecheck/build qua;
  `studio.py validate`: SCP-6820 OK. Build có warning bundle >500 KB,
  không phải lỗi build.

# Voice gateway — cập nhật 2026-11-29

- `tools/voice/voice_tool.py` chuyển sang gateway cổng 8800. Key client đặt
  trong `tools/voice/.env`: `VOICE_GATEWAY_API_KEY`; URL tuỳ chọn
  `VOICE_GATEWAY_URL`. Biến môi trường ưu tiên hơn file. Không còn đọc key
  từ config Aryice hoặc biến `ARYICE_*`.
- Đã tạo `.env` git-ignored với key trống, quyền 0600; user điền key của
  gateway, không phải key node. Mẫu: `tools/voice/.env.example`.
- Đã kiểm read-only với gateway thật: health/status/voices, 2 node healthy.
  Key chỉ đọc vào bộ nhớ cho lần kiểm, không chép vào `.env`. Không render
  audio hay sửa production JSON. 69 test Python qua (gồm 6 test gateway mới).

# Studio web app — quyết định 2026-11-28

- Thuật ngữ: **Project** = một SCP (`SCP-6820`), trải trên `research/`,
  `production/` và `scripts-en/`. Field JSON `episode` chính là ID project,
  giữ nguyên tên. Một project gồm một hoặc nhiều **video** (`V01`…), mặc định
  là 1 video ngầm định; chỉ tách khi user yêu cầu (`studio.py video`).
- Stack: NestJS + React (TypeScript) trong `studio/` ở gốc repo. Không dùng
  database: file JSON vẫn là nguồn chuẩn. Python (`studio.py --json`) vẫn là
  đường ghi dữ liệu duy nhất.
- Sync media: Google Drive API (OAuth Desktop + PKCE, `drive.file`), port từ
  review-studio cũ. Lock file theo git; token và cache để ngoài repo.
- Đã làm: `videos` (tuỳ chọn) trong schema, index và validate; lệnh `video`;
  `--revision` cho stage/part/video (file chưa có revision tính là 0); chế độ
  `--json`; test qua.
- Bước 2 xong: `studio/` (NestJS 12 + React 19 + Vite 8), có page Projects,
  chi tiết project (stage/part sửa được, việc cần làm suy ra từ data,
  validate, tài liệu, link VS Code), Skills & thiết lập và trình xem file.
  Có SSE tự tải lại. Đã kiểm trên bản sao repo: ghi 200, revision cũ 409, chặn
  đường dẫn 400. 16 test vitest qua, `npm audit` 0. Chưa xem UI trong trình
  duyệt. User đã chạy thử UI bước 2, thấy ổn (2026-11-29).
- Bước 3 xong (2026-11-29): page Assets theo project, gồm các tab Đã đăng ký
  (sửa trạng thái và loại license qua `studio.py asset --existing
  --revision`), Ảnh AI, Cue âm thanh, Voice theo line, Audition, Timeline &
  phụ đề, Script & tài liệu, và Chưa đăng ký. Có nghe/xem media qua stream
  Range. Đã sửa lỗ hổng `..` trong đường dẫn media (test bắt được). Đã kiểm
  trên bản sao repo: 206 Range, 409 khi revision cũ, 422 với asset lạ, 400/404
  khi chặn đường dẫn. 21 test vitest và test Python qua. Chưa có nút duyệt
  ảnh/SFX/voice trên UI (bước 3b).
- Bước 4, code xong (2026-11-29): trang Đồng bộ Google Drive, port từ
  review-studio và dùng lại OAuth client cũ (`studio/.env` trỏ tới
  /Volumes/PLExt/YOUTUBE/Credentials/…). Lock `production/SCP-XXXX/media.lock.json`
  có schema; `studio.py validate` coi file có trong lock là an toàn trên Drive.
  File không có trên máy thì Assets stream từ Drive.
  - Đã kiểm: 27 test vitest (có kịch bản máy A push → máy B pull với Drive
    giả, sửa file, free, lock bị mất, tải về bị hỏng), test Python, URL đăng
    nhập trên repo thật (drive.file, PKCE S256, loopback).
  - **Chưa kiểm với Google Drive thật:** cần user đăng nhập rồi upload thử
    SCP-6820 (4 file audition, khoảng 340 KB).

---

# SCP-6820 INTRO v1 — cập nhật mới nhất 2026-11-28

- Đã viết `production/SCP-6820/INTRO_v1.md` theo skill project: lời dẫn
  ADMONITION EN + dịch VI sát đoạn, dẫn P số corpus; hai treatment khác nhau;
  khuyến nghị A đi qua các khu, tim máy, đỏ CSS cuối, không lời trong INTRO.
- Handoff A 40 s có sound-first beat map, 13 chu kỳ tim, shotlist/cue số,
  CapCut, sổ asset/quyền, A-lite và A-short 32 s; QA chia ba nhóm.
  Kiểm Python: A 16 khoảng liên tục/1.200 frame, short 12 khoảng/960 frame
  ở 30 fps tạm tính. Chưa xác nhận FPS project chính.
- Chỉ đọc nguồn trong ranh giới user cho phép. Không mở inbox SCP-6820
  hoặc thư mục nguồn Reddit; chỉ công cụ overlap đọc file inbox được chỉ định.
  Kết quả thực: exit 0, 140 English tokens trích, 0 secondary-only 5-grams.
  Không nhận kết quả lexical là chứng nhận độc lập ý tưởng.
- Scouting còn một phần: đã xem ảnh khối cầu và một số khung stock/trang
  quyền; nhiều Mixkit Restricted bị loại. Hai clip Free đã xem không hợp
  framing. Hero ballnew.jpg/ball.png vẫn chưa xác minh; chưa có media kit cleared.
- Mới là tài liệu để review, chưa duyệt; chưa tạo voice Aryice, cue tim
  đã mix, asset production, project CapCut hoặc render. Không có full body
  script mới; chỉ có câu NOTICE bàn giao sau INTRO. Workflow vẫn Aryice dry
  voice → chuẩn bị hình/VFX/SFX toàn tập → CapCut.

---

# SCP-6820 restart — checkpoint trước thiết kế INTRO, 2026-11-28

User yêu cầu bắt đầu lại, output cũ đã xoá: không tìm/phục hồi chúng.
Các mục lịch sử bên dưới không phải đầu vào thu âm/dựng hoặc trạng thái hoàn
thành của lượt khởi động lại này.

- Đã đọc trọn TXT nguồn SCP-6820 snapshot 28/11/2026, kiểm HTML/CSS/ảnh/license, sau đó mới đọc Reddit inbox và hai tệp nguồn Reddit được chỉ định.
- Đã lập mới ba đầu ra ghi chú/kế hoạch: `research/SCP-6820.md`, `production/SCP-6820/EPISODE_BRIEF.md`, `scripts-en/SCP-6820-outline.md`.
- Quyết định user được khóa trong brief: retelling không cap, EN nguyên bản/dịch nghĩa VI sát từng đoạn ở review sau này, diễn từng vai, giữ thứ tự nguồn và báo nhảy thời gian; lời dẫn series trên đen trước INTRO, im khoảng 2 s, INTRO không giọng/tim máy/đỏ CSS cuối, ceiling trước kết quả kích hoạt.
- Bao phủ đã lập kế hoạch: NOTICE, hai file, I–VI, đủ sáu test IV, 13 note xâm nhập, 13 khổ kết quả VI, tài liệu cuối/log và media/license. Đây chưa phải script hoàn chỉnh hay script đã duyệt.
- Đã kiểm chọn lọc thuật ngữ trên guide wiki và một số linked articles; phạm vi đọc/gap có trong research. Hai MP4 chưa phát, SVG chưa render; quyền ballnew.jpg/ball.png chưa khớp, các file thiếu hàng license chưa xác minh.
- Không có lời kể/thoại/copy màn hình mới, dry voice, asset production, CapCut project hoặc render. Bước sau là viết review đầy đủ theo kế hoạch, không dùng output lịch sử làm recording input.

---

# Current state - authoritative project checkpoint
Updated: 2026-11-28, Asia/Ho_Chi_Minh.

## Latest SCP-6820 checkpoint — part 1 review

2026-11-28: Wrote `scripts-en/SCP-6820-script-part01-review.md` from the first
body line after INTRO through the complete Addendum I afterword (M01–M10).
The current outline has no explicit numbered part01; used A+B, the first
outline source boundary after approximately ten minutes at 150 words/minute.
Each English paragraph has an immediate Vietnamese meaning gloss; conference
roles are separate and all nine redaction positions use the same planned cue.
Read the entire locked primary TXT (L1–2023) before drafting, plus the required
contract/knowledge/brief/outline/template and directly cited corpus passages.
Checked relevant wiki term sections directly. No new audiovisual review.
Ran `check_overlap.py` against the locked primary and the permitted research
notes/narrator-moves document; final result zero secondary-only 5-grams in
those comparisons. Did NOT open or feed the prohibited Reddit/inbox files
to any checker; no new direct R1 lexical or idea comparison is claimed.
See the review file and `scripts-en/SCP-6820-part01-overlap-report.txt` for
counts, running times, coverage, gate limits, and the exact comparison scope.
Review draft only: no approval, clean voice exports, dry voice, media,
CapCut project or render. Addendum II onward and the final NOTICE callback
remain unwritten in this deliverable. Older completion statements below are
history and do not change this scope.

If older drafts or appended session summaries conflict with this checkpoint,
use the explicit user decisions here. Preserve history, but do not treat an
assistant proposal as user approval.

## Confirmed user direction

- 2026-11-28: User confirmed the current setup ("chốt"): per-SCP folder layout, 3-session
  workflow (`templates/NEW_SCP_SESSION_PROMPTS.md`), rerun rules (part N → session 3 only; INTRO
  change → session 2; new sources/major decision → session 1). SCP-6820 part01 has 3 generic
  secondary-only 5-grams (class/XK wording); optional minor fix prompt was given, not run.
- 2026-11-28: Folder clean-up (user request). Everything per-SCP now lives in one folder per
  area; paths in older entries below are historical:
  `research/SCP-6820/` = notes.md (was research/SCP-6820.md), inbox/ (was research/inbox/SCP-6820/),
  sources/scp-wiki/ (was research/sources/scp-wiki/SCP-6820/), sources/reddit/18uc3h4-retrieval-log.md
  and R1-notes.md (were research/sources/reddit/SCP-6820_*). Session prompts moved from progress/ to
  `production/SCP-6820/prompts/`. Inbox guide → `research/INBOX_GUIDE.md`; paste template →
  `templates/RESEARCH_SOURCE_PASTE_TEMPLATE.md`. DoD pilot → `scripts-en/Department-of-Deletion/pilot.md`.
  `progress/` now holds only project-wide logs.
- 2026-11-28: Episode folder convention adopted (AGENTS.md): one folder per SCP in
  `scripts-en/SCP-XXXX/` (outline.md, partNN-review.md, partNN-overlap-report.txt, archive/),
  `production/SCP-XXXX/`, `research/SCP-XXXX.md`. SCP-6820 clean-run outputs moved accordingly:
  `scripts-en/SCP-6820/{outline.md, part01-review.md, part01-overlap-report.txt}`,
  `production/SCP-6820/{EPISODE_BRIEF.md, INTRO_v1.md}`, `research/SCP-6820.md`. Not yet reviewed by user.
- **2026-11-28 RESET of SCP-6820 (user request).** All SCP-6820 outputs were deleted:
  `production/SCP-6820/` (INTRO v2–v5, teaser, brief, voice, intro_assets, reports, prompts),
  `experiments/SCP-6820/`, `production/archive/SCP-6820_BRIEF_v2.md`, `research/SCP-6820.md`,
  all `scripts-en/SCP-6820-*` drafts. Kept only originals and Reddit research:
  `research/sources/scp-wiki/SCP-6820/` (article snapshot html/txt, RETRIEVAL.md, article image),
  `research/inbox/SCP-6820/01-reddit-18uc3h4.md`, `research/sources/reddit/SCP-6820_*`.
  Backup zip outside the project: `~/Projects/SCP-6820-outputs-backup-2026-11-28.zip` (not an input).
  Entries below that cite deleted SCP-6820 paths are history only. Restart from
  `progress/SCP-6820_FRESH_START_PROMPT.md`.
- 2026-11-28: INTRO_v4 sound v2: the machine as a living creature (metal "lub-dub"
  heartbeat per level, quickening; slow sleeping heartbeat at the reveal; breathing drone).
  Heartbeat SFX added to `production/SCP-6820/intro_assets/sfx/`. Created
  `knowledge/NARRATOR_MOVES_EN.md` (13 corpus-evidenced moves, English frames, ear rules from
  NPR/CBC/RNZ); linked from template, knowledge README and the INTRO skill.
- 2026-11-28: Clean-context runs produced `production/SCP-6820/INTRO_v5_clean.md`,
  `SKILL_TEST_REPORT_v1.md`, `scripts-en/SCP-6820-script-part01-review-v2.md` (~2,690 words,
  ~17.5 min, NOTICE → Add. II update) and `scripts-en/SCP-6820-part01-PROCESS_REPORT.md`.
  Fixes applied to skill (bounded-source exception, CSS cascade, exact-filename licence match,
  asset statuses, voice-like SFX note, 3-group QA), templates and overlap tool. Decisions:
  redaction = fixed SFX; dialogue = perform each role; XK line kept as first body line with
  callback at the end; keep INTRO v4 and v5 for comparison. Pending: NARRATOR_MOVES_EN.md.
- 2026-11-28 (clean-context session): Review draft v2 written:
  `scripts-en/SCP-6820-script-part01-review-v2.md` (NOTICE → File 1 → Add. I → Add. II;
  ~2,600 spoken words ≈ 17 min machine estimate; proposed ~10–12 min stop at end of Add. I,
  Add. II kept as written continuation). check_overlap: 0 secondary-only 5-grams.
  Process self-review: `scripts-en/SCP-6820-part01-PROCESS_REPORT.md`. Open user decision:
  keep or defer the "irreparable XK-Class Event" clause in the body (S1). Not approved; not TTS input.

- 2026-11-28: User flagged Reddit (R1) influence and weak series-preamble voice.
  Root causes were process/skill gaps (no secondary-source quarantine, no channel-voice
  step for spoken copy, no originality check, terms not verified on wiki guides). Fixed in
  the INTRO skill, research-workflow, NARRATIVE_RETELLING template; added
  `tools/originality/check_overlap.py`. Contaminated drafts quarantined:
  `scripts-en/archive/SCP-6820-script-part01-review_QUARANTINED-2026-11-28.md`,
  `production/SCP-6820/archive/INTRO_v4_S0_preamble_QUARANTINED-2026-11-28.md`;
  R1 notes moved to `research/sources/reddit/SCP-6820_R1_notes.md`. Rewrite and skill
  validation to run in fresh sessions: `production/SCP-6820/CLEAN_CONTEXT_PROMPT.md`.
- 2026-11-28 (QUARANTINED later same day): Review draft of the first ~13 min after INTRO written:
  `scripts-en/SCP-6820-script-part01-review.md` (NOTICE → File 1 → Add. I–II →
  first half of Add. III), English narration with Vietnamese meaning translation.
  Not approved; not TTS input. User is test-building INTRO A-lite meanwhile.
- 2026-11-28: User is a solo, non-professional CapCut editor and prefers found
  images/sound/video, cutting and preset effects over custom production. Skill
  updated (difficulty tiers, asset scouting, build-size summary). SCP-6820
  INTRO rewritten as `production/SCP-6820/INTRO_v4.md`; v3 kept as history.
- 2026-11-28: SCP-6820 INTRO_v3 written with the rebuilt skill
  (`production/SCP-6820/INTRO_v3.md`): A Descent H→A (recommended) and B Waking.
  User decisions: abridged AU-6820 notice card (no 'irreparable XK-Class Event');
  red hidden footnotes reserved for the body. Reddit R1 read from user paste.
  Not approved; no assets, recording or render exist.
- 2026-11-28: User supplied four reference intros (SCP-6747, Department of
  Deletions 0:00-0:35, SCP-6659 0:00-0:50, SCP-6488 1:13-2:05), confirmed four
  are enough, and asked for an INTRO skill that gives each SCP its own identity.
  Intro segments were measured and CapCut drafts read (not full episodes);
  findings: `analysis/INTRO_REFERENCE_REVIEW.md`; tools: `tools/intro_analysis/`.
  Skill rebuilt: `.agents/skills/scp-teaser-director/` (intro-dna, reference
  library, capcut-recipes); prior version archived in `.agents/skill-archive/`.
  User confirmed the SCP-6659 pre-final-line 'silence' is relative, not absolute.
  The rebuilt skill has not yet been tested on a new intro; SCP-6820 INTRO_v2
  predates it and remains an unapproved proposal.
- 2026-11-28: User explicitly requested a full-corpus read of every supplied
  previous video, classification of connected long narratives, individual SCP
  presentations and Admonition episodes, and a durable evidence-backed core
  library. Audit continuation updated 2026-11-28: `knowledge/STYLE_SYNTHESIS.md`
  and three episode dossiers now hold cross-corpus findings and counterexamples.
  The ledger reports 41/43 text files fully read, one partial, one empty;
  **zero rendered videos/audio fully reviewed**. File count is
  not video count. This is a substantial text audit, not a complete AV/canon
  audit; outside-root materials and dependencies remain open.

- 2026-11-28: User says the review lacks the previous videos' style. Rechecked
  selected opening/body passages directly in original SCP-6488 and SCP-6659
  DOCX scripts, not full video playback. Findings and exact text-read scope:
  `analysis/NARRATION_REFERENCE_CHECK.md`. Correcting narrative depth alone
  does not recover narrator voice. Preserve audience companionship, accessible
  inline explanation, detail-led commentary and flexible scene/dialogue modes;
  independent English prose must not mean abandoning that craft. No revised
  spoken script or audiovisual match claimed yet.

- 2026-11-28: Main episodes must be detailed narrative retellings, NOT condensed
  summaries or thesis-led selections. After INTRO, orient ANTIKILL and the
  weapon/target, then develop the dossier's events, entities, timeline and
  consequences. Preserve material detail; no runtime/word cap. Analysis
  supports the story. `production/EDITORIAL_CONTRACT.md` governs; root
  `AGENTS.md`, workflow, prompts and templates now route to it. Audit:
  `progress/NARRATIVE_DIRECTION_AUDIT.md`. SCP-6820 outline v2 is a coverage
  scaffold, not a completed script. PT01 is historical and not representative
  of the requested main-story depth. Full source mapping and full recordable
  English prose remain to be written; no media production claimed.

- 2026-11-28: User rejected PT01's INTRO about continued operation after
  erasure: it reveals outcome information, lacks pressure and substitutes
  flat explanatory dialogue for mystery/impact. INTRO should first create
  awe, dread and oppressive presence; music/SFX-only is often preferable,
  speech must be justified and suggestive. Updated director skill and
  playbook. Replacement treatments: `INTRO_OPTIONS_v02.md` in PT01,
  unapproved. Earlier script/voice/cue files are historical and on hold,
  not the current recording/editing handoff.

- 2026-11-28: User could not review the short technical SCRIPT_MASTER table
  as a complete screenplay. Added `SCRIPT_REVIEW.md` inside Production Test 01
  as the reader-facing sample, with continuous scene descriptions, complete
  English lines and Vietnamese meaning. Explicitly corrected scope: the
  2:45 sample is NOT a full-episode script; no whole-episode approval can be
  requested from it. Technical tables are supporting documents, not a
  substitute for a readable complete script.

- 2026-11-28: Started the isolated SCP-6820 Production Test 01 under
  `experiments/SCP-6820/production-test-01/`, tracked in `experiments/README.md`.
  Includes two INTRO treatments, a 230-word English sample, clean Aryice
  input, provisional visual/SFX/VFX plans and cleanup boundaries.
  This is a written 2:45 prototype, NOT an approved full episode or rendered
  test. No media acquired, voice generated, CapCut project or playback QA.
  Actual stage 5 acquisition/timing remains after dry voice production.

- 2026-11-28: User supplied a five-part CapCut keyword catalog and a
  ForkFree link. Preserved/normalized all supplied categories and names in
  `research/CAPCUT_EFFECTS_CATALOG.md`; linked it from effect guide and skill.
  Direct website access returned 403, web returned no readable content,
  browser host unavailable. The saved catalog is USER-SUPPLIED, not a crawl
  or app verification. SCP-6820 shortlist is an untested creative proposal.

- 2026-11-28: CapCut handoff must include effect names/search terms and
  intended result, not only abstract VFX descriptions. Exact preset names
  must be verified or explicitly labeled candidates with manual fallbacks.
  See `production/CAPCUT_EFFECTS_GUIDE.md`. Installed metadata is 9.8.0
  build 298; the catalog has NOT been inspected (UI access timed out).
- Imported the image-generation utility pair and README from the user's
  external philosophy project into `tools/image-generation/`, without
  credentials. They generate images and make simple still-to-motion clips;
  neither is an image-search tool. No standalone image-search script found
  in the inspected source tools tree. No live generation run; FFmpeg absent
  from PATH at import time.

- 2026-11-28: Voice timeline + subtitles. New domain `data/timeline/partNN.json`
  and `tools/timeline/timeline_tool.py` (build/show): assembles chosen takes
  (head/tail silence trimmed; Aryice adds ~0.8 s tail) with planned gaps
  (0.30 same speaker / 0.45 speaker change / 1.20 scene / AUDIO_SCENE N s)
  into `voice/assembled/partNN.wav`, writes `subtitles/partNN.en.srt` and a
  time-coded line/asset map `subtitles/partNN.map.md`; stale detection via
  inputs_hash. User decisions: no whisper install for now (proportional cue
  split snapped to detected pauses; line start/end exact), English SRT only,
  redaction shown as █████, speaker name on speaker change (cast
  display_name). SCP-6820 P01 provisional (--estimate) build: 200 cues,
  ~11:20 estimated at 15 chars/s, no WAV (no takes yet). CapCut SRT import
  NOT verified; YouTube Studio accepts SRT. Tests: 54 passing.

- 2026-11-28: CENTRAL DATA CONTRACT (user request: everything must later be
  manageable from one web app). Skill `.agents/skills/scp-studio-data/` is
  authoritative; supersedes the CSV/voice-only layouts below.
  - Decision: file-based JSON document store per episode under
    `production/SCP-XXXX/data/` (episode, script/partNN spine, voice_cast,
    voice/partNN, images, sounds, assets, derived index), schemas in
    `tools/studio/schemas/`, writes only via `tools/studio/studio_store.py`
    (validation, atomic write, optimistic `revision` lock, index rebuild).
    SQLite deferred: files stay source of truth; a web app wraps the library
    or indexes the files.
  - Stable line IDs: `studio.py sync-script` keeps IDs through edits, inserts,
    deletions and moves (tested); removed IDs reserved. All domains link by
    scene/line ID; staleness derived from `text_hash`.
  - Refactored: voice_tool (cast/audition/synth/review/report on the spine),
    new image_tool (replaces CSV generate_batch.py), sfx_tool (cue/search/
    select/reject/fetch/list on sounds.json + assets.json; music cues manual
    with --add-asset). CSV templates archived in `templates/archive/`.
  - SCP-6820 migrated: data/episode.json, data/script/part01.json (57 lines,
    10 scenes), data/voice_cast.json (NARRATOR=orbit approved; 2026-11-28
    orbit/fathom audition recorded, not listened to). `studio.py validate`: OK.
    No images, sound cues, assets or production takes exist yet.
  - Offline tests: 47 passing. Live read-only checks: SFX search (3 sources),
    Aryice status, voice dry-run.
  - Script Markdown format is now part of the contract (see skill).

- 2026-11-28: Voice data moved to JSON for a future review-studio UI:
  `voice/parts/partNN.json` (scenes with notes/coverage; segments with EN
  spoken text, `text_marked` redaction positions, VI meaning; takes; review
  state; orphans) + derived `voice/manifest.json`; schemas in
  `tools/voice/schema/`. Commands now sync/synth/review/report (CSV export and
  VOICE_TAKES.csv retired before any take existed). Skill
  `.agents/skills/scp-voice-producer/` runs extract → assign → render → review;
  re-sync after script edits keeps unchanged takes, marks revised lines stale,
  archives removed ones. SCP-6820 part01 synced (57 segments, 10 scenes, all
  with VI); no cast, no production takes.

- 2026-11-28: Voice production tooling added. NARRATOR fixed to `orbit`;
  other roles: stable Aryice voices only (12-voice pool), cast per character
  by skill `.agents/skills/scp-voice-caster/`, approved by user in
  `voice/VOICE_CAST.json` before rendering. Tool `tools/voice/voice_tool.py`
  (status/export/audition/synth, offline tests); API key read at runtime from
  Aryice config (not stored in project). `production/VOICE_LIBRARY.md` holds
  listening notes + recurring-character registry. Live test: SCP-6820 part01
  exported (57 segments: NARRATOR 33, GENEVIEVE 13, O5_8 5, GEARS 3, PHMD 3;
  9,771 chars) and a 2-voice audition (orbit, fathom; match 1.000; mono
  24 kHz) — not listened to, not a casting decision. No VOICE_CAST.json, no
  production takes yet. OPEN: rights for monetised use of Aryice/ChatGPT voices.

- 2026-11-28: SFX search/download added. Sources: TiếngĐộng.com (primary,
  Vietnamese queries, rights unverified), Mixkit SFX (backup, English 1-2 word
  tags, WAV), Wikimedia Commons (backup, per-file CC license, MP3 transcode for
  Ogg). Rejected: Pixabay (403, no audio API), Freesound API (non-commercial
  free tier), BBC SFX (non-commercial). Tool `tools/audio-library/sfx_tool.py`
  (search/fetch, offline tests), skill `.agents/skills/scp-sound-finder/`.
  User selects candidates before download. Music: manual, brief + MUS
  placeholders only. Live-tested: search on all 3 sources and one fetch per
  source into the session scratchpad (not the project). OPEN: user to confirm
  Mixkit Sound Effects Free License text once in a browser (not machine-readable).
  No SCP-6820 sounds selected or downloaded yet.

- 2026-11-28: Media layout fixed for all types in `production/ASSET_LAYOUT.md`:
  `production/SCP-XXXX/assets/<visuals|sfx|ambience|music>/<found|generated|derived>/`,
  `voice/{scripts,raw,edited}/`, typed IDs (IMG/CLIP/SFX/AMB/MUS/VO) as
  filenames, one ASSET_MANIFEST.csv for all media
  (`templates/ASSET_MANIFEST_TEMPLATE.csv`). Media binaries git-ignored;
  git is not a media backup. Both disks ~98% full at decision time.

- 2026-11-28: AI image generation added for visual gaps. Decisions: search
  found media first; style chosen per episode via `VISUAL_BIBLE.md`; user
  approves each prompt batch before generation; default model
  `ag/gemini-3.1-flash-image` via local 9router. Added skill
  `.agents/skills/scp-image-prompter/`, `tools/image-generation/generate_batch.py`
  (+ offline tests), `templates/IMAGE_PROMPTS_TEMPLATE.csv`, `.gitignore`,
  `.env` (key copied from philosophy project, ignored) and `.env.example`.
  One smoke-test image generated (scratchpad only). No SCP-6820 Visual Bible,
  prompts or production images exist yet.

- 2026-11-28: Add whole-episode visual/footage, VFX and SFX preparation
  AFTER Aryice Voice production (step 4), before CapCut assembly.
  Cover INTRO and main body; favor economical, topic-specific scene kits,
  track reuse, and include brief sound-led action passages where appropriate.
  Plan narration gaps at script stage; prepare/time the sound sequences
  after voice. See `production/VISUAL_AND_SOUND_PREPARATION.md` and the
  current-order notice in `production/WORKFLOW.md`. No actual assets or
  audio sequences have been acquired/generated for this addition.

- Channel display name: **This Is Not Your First Day** (confirmed 2026-11-27).
- Independent English channel; old corpus supplies craft principles, not translations.
- ADMONITION first, with accessible department/concept videos connecting episodes.
- CapCut.
- Aim for one video per week, conditional on measured production time.
- Build the system first; no new full episode script requested yet.
- Topic-specific cinematic INTRO inside the video, using images/clips, music
  and effects; not a universal teaser style. Explain the experience in clear
  Vietnamese; audience-facing dialogue remains English.
- SCP-6820: colossal machine and dominant red. Each episode needs its own
  visual motifs, palette, musical rhythm and meaningful transitions.
- User's SCP-6747 reference: dense, heavy mysterious ambient; images land on
  bass; glass-breaking SFX; green/numbers/7/spiral and shattered glass carry
  topic meaning; repeated fast reverse ending suggests a loop. No dialogue.
- User's SCP-6659 voice example: two layers of the SAME voice, human and
  dark processed; human gradually recedes as dark layer takes over through
  the lines. Glitch/stacked-voice impression, pauses and silence serve the
  narrative. This is an example, not mandatory casting for every intro.
- Reference observations versus user-described intent are separated in
  `analysis/INTRO_REFERENCE_REVIEW.md`; audio has not been directly auditioned.
- INTRO skill now automatically researches a topic-specific approach and
  defaults to two distinct, fully imaginable Vietnamese treatments with
  introduction/foreshadowing intent. Old intros are not the available-style
  limit. Prefer checked wiki imagery, then external candidates or precise
  user acquisition briefs. User need not repeat these requirements.
- Separate public identity from the old channel; no guarantee of unlinkability.
- Voice production tool: **Aryice Voice**, software written by the user
  (clarified 2026-11-27). This supersedes Read Aloud as the active tool name.
  Do not substitute another tool without user approval. Backend, models and
  voice rights are not established by this naming clarification.

## Unconfirmed or unresolved

- Handle availability/selection and visual identity; display name is confirmed.
- Narrator persona and voice casting.
- Aryice Voice backend, model/voice rights and exact voice casting remain
  undocumented. Do not inherit ChatGPT-specific permissions or restrictions
  solely from the earlier Read Aloud discussion.
- Production budget and realistic turnaround.
- Final canonical mapping, dependency graph and publication order.
- Final intro duration and dialogue casting; these are proposals to test.

## Work completed in this continuation

- Checked existing project paths and source directory accessibility.
- Read existing naming, progress, voice, roadmap and production drafts.
- Created a reusable scp-teaser-director skill with playbook, output contract
  and rights gates.
- Created/revised intro, originality and dialogue guides.
- Added revised naming recommendations and an episode production brief.
- Added `research/ROADMAP_REVIEW.md`: official hub-to-article mapping and a
  case-first, dependency-based publication proposal, not a completed lore audit.
- Verified official OpenAI, YouTube, SCP and Creative Commons references.
- Marked voice/pipeline/roadmap drafts with warnings rather than silently
  presenting their assumptions as approved facts.

## Important corrections

- Downloadable ChatGPT conversation audio is not established as commercial TTS.
- CC BY-SA permits commercial use subject to its conditions.
- No edit percentage or workflow guarantees monetization or a successful appeal.
- Earlier permanent voice assignments and 30-60 second intro were not user-approved.
- Earlier canonical episode numbers/finale labels in roadmap V2 are unreliable.
- Earlier claims of analyzing every source are inherited claims, not independently
  revalidated by this continuation. Do not claim a new comprehensive source audit.
- The existing pilot is an unapproved draft, not a production-ready release.

## Active episode workflow - SCP-6820

User selected SCP-6820 on 2026-11-27 and requested workflow kickoff.
Pre-production is now active; no full episode script requested or written.

- Read the selected primary article's two files, Addenda I-VI, final document
  and license box; checked the ADMONITION hub and licensing guide.
- Research/evidence boundaries: `research/SCP-6820.md`.
- Proposed episode brief: `production/SCP-6820/EPISODE_BRIEF.md`.
- Original English outline: `scripts-en/SCP-6820-outline-v1.md`.
- Initial 24-second document-card treatment was rejected; retained as history:
  `production/SCP-6820/TEASER_v1.md`.
- Current machine/red proposal: `production/SCP-6820/INTRO_v2.md`, with clean
  `production/SCP-6820/voice/intro-narrator-v2.txt` and
  `production/SCP-6820/voice/intro-entity-v2.txt`.
- INTRO_v2 predates the detailed SCP-6747 rhythm/ending and SCP-6659 layered
  voice explanation. It is not approved and has not yet been revised against
  that full explanation; 36 seconds and its entity line are only proposals.
- Title, thesis, timing, visual direction and casting remain proposals.
- Linked-source audit, old-treatment comparison, audience/coverage research,
  actual voice test, asset clearance and rendered QA remain incomplete.
- Next: review the angle/outline, finish selected dependency checks, then run
  revise the INTRO against the detailed reference direction, then run a
  measured Aryice Voice / CapCut intro test. Do not mark production ready.

## Continuing system work, no full script needed

Latest direction (2026-11-28): use a manual text inbox instead of blocking
research on Reddit downloads. User copies source content into one `.md`/`.txt`
file per source under `research/inbox/SCP-XXXX/`, then asks for processing.
Instructions: `research/inbox/README.md`; template:
`research/inbox/_MAU_NGUON.md`. Empty paste target created for the supplied
SCP-6820 Reddit link: `research/inbox/SCP-6820/01-reddit-18uc3h4.md`.
No actual source body has been added to that file yet. Preserve raw copies;
assistant handles source indexing, summaries and primary-text comparison in
the episode research notes. Check the inbox on research start/resume; no
background watcher or further API troubleshooting requested.

Latest user request: include Reddit/community explanations in research,
provide an annotated reading list, accept user-added links, and make a reusable
code reader. See `research/RESEARCH_SOURCE_WORKFLOW.md`.

- Added CLI `tools/reddit_reader.py` and usage `tools/REDDIT_READER.md`; standard
  library only, public JSON/HTML or local saved JSON/HTML, optional existing
  authorized OAuth token from the environment. Not a registered MCP tool.
- Added 15 passing tests covering parsing, comment scope, invalid/blocked
  responses, redirects, local output and overwrite protection.
- Live test of user-supplied SCPDeclassified post `18uc3h4`: unavailable;
  JSON HTTP 403, HTML no matching body. Actual analysis NOT read. The parser's
  offline success is not proof of live access. No credentials configured.
- Added that link as an unread secondary-source candidate to
  `research/SCP-6820.md`; updated intro skill to search/list these sources and
  distinguish interpretations from primary evidence.
- Correction 2026-11-28: the earlier claim that web confirmed this Reddit
  post's content was unsupported. No readable body was retrieved; the source
  file records unavailability. It is NOT research evidence. Manual paste
  target: `research/inbox/SCP-6820/01-reddit-18uc3h4.md`.
- Reddit source retrieval is now a fixed 3-step workflow in skill and REDDIT_READER.md:
  Step 1 Python CLI → Step 2 web tool → Step 3 báo user + chỉ file paste.

Latest tool clarification (2026-11-27): use Aryice Voice, the user's own
voice-generation software. Earlier Read Aloud screenshot notes are historical,
not the active production configuration. See production/VOICE_WORKFLOW.md.

1. Design the narration workflow around the confirmed Aryice Voice tool;
   retain the unresolved rights note and keep narration replaceable.
2. Audit the ADMONITION hub and linked articles against the old roadmap;
   separate official episode order, related works and thematic seeder links.
3. Make a source-backed knowledge dependency graph, not a fixed alternation rule.
4. Prepare a short intro/dialogue production test using the selected source;
   do not present the production choice as rights clearance.
5. Measure research/writing/voice/edit/QA time, then choose a sustainable cadence.

## What has not been done

No production media downloaded/generated, paid service purchased, CapCut project tested,
intro rendered, voice auditioned or video published during this continuation.
One archived text source is partial and one is empty; no full rendered
video/audio has been reviewed. See `knowledge/READ_LEDGER.json`.
This is why the knowledge base is a strong but still incomplete text-first
reference, not a claim of having consumed every supplied video.
