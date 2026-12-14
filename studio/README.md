# SCP Studio

App quản lý chạy local cho kênh **NO, THIS IS NOT YOUR FIRST DAY**.
Stack: NestJS (`server/`), React + Vite (`web/`) và type dùng chung (`shared/`), tất cả viết bằng TypeScript.

## Chạy

```sh
cd studio
npm install            # lần đầu
npm run dev            # server :4810 + web :5173 (mở http://127.0.0.1:5173)

npm run build && npm start   # một process, mở http://127.0.0.1:4810
npm test                     # test server (vitest)
npm run typecheck
```

Cần Node 22+ và `python3`. Có thể đặt `STUDIO_PYTHON` nếu Python nằm ở chỗ khác.
Server chỉ nghe ở `127.0.0.1`.

## Nguyên tắc

- **Không có database.** Nguồn dữ liệu chuẩn là các file trong repo:
  `production/SCP-XXXX/data/*.json` cho dữ liệu cấu trúc, Markdown cho tài liệu.
  Server đọc file và cache theo mtime. Khi có thay đổi (AI hoặc CLI vừa sửa),
  server phát sự kiện qua `GET /api/events` (SSE) và UI tự tải lại.
- **Python là đường ghi duy nhất.** Mọi thao tác sửa data đều gọi
  `tools/studio/studio.py --json … --revision N`. Python kiểm schema, khoá
  optimistic và build lại `index.json`. Nếu sửa trên một revision cũ, API trả
  409 và UI tải lại dữ liệu mới nhất.
- **"Việc cần làm tiếp" được suy ra, không lưu.** Danh sách tính lại từ data
  mỗi lần gọi ([server/src/projects/derive.ts](server/src/projects/derive.ts)).
- **Thuật ngữ:** Project là một SCP (gồm `research/`, `production/`,
  `scripts-en/`). Mỗi project có một hoặc nhiều video (`V01`…), mỗi video gồm
  các part. Chi tiết: `.agents/skills/scp-studio-data/SKILL.md`.
- Danh sách trạng thái (stage, part, video) đọc từ
  `tools/studio/schemas/*.schema.json` qua `/api/meta`, nên UI không bao giờ
  lệch với Python.

## API

| Method | Path | |
|---|---|---|
| GET | `/api/meta` | gốc repo, stage và các danh sách trạng thái |
| GET | `/api/projects` | tóm tắt mọi project |
| GET | `/api/projects/:id` | chi tiết: stage, video, part, tài liệu, việc cần làm, validate |
| POST | `/api/projects/:id/validate` | chạy lại `studio.py validate` |
| PUT | `/api/projects/:id/stages/:stage` | `{status, note_vi?, revision}` |
| PUT | `/api/projects/:id/parts/:part` | `{status, note_vi?, revision}` |
| GET | `/api/projects/:id/assets` | thư viện asset: đã đăng ký, ảnh AI, cue âm thanh, voice theo line, audition, timeline/SRT, tài liệu, file media chưa đăng ký |
| PUT | `/api/projects/:id/assets/bulk-clear` | `{revision, ids}` xác nhận quyền cho các asset được chọn trong một lần ghi |
| PUT | `/api/projects/:id/assets/:assetId` | `{revision, status?, license_class?, license?, credit?, note?}` qua `studio.py asset --existing` |
| PUT | `/api/projects/:id/voice/:part/:line/review` | `{revision, script_revision, status, choose?, note?}` qua `studio.py voice-review`; part dạng `P01` |
| PUT | `/api/projects/:id/casting` | `{action, role, revision, script_revisions, ...}` qua `studio.py voice-casting` |
| GET | `/api/projects/:id/youtube` | gói YouTube từng video: bản ghi `youtube.json` + kiểm tra tính lại (`youtube_tool.py report --json`): mô tả ghép chương + credit, luật credit, gate |
| PUT | `/api/projects/:id/youtube` | `{action, video, revision, ...}` qua `studio.py youtube`: select, settings, risk, thumbnail-qa, schedule-record, record-upload, approve-publication, gate, handoff. Không gọi YouTube |
| GET | `/api/projects/:id/youtube/handoff/:video` | trang bàn giao `production/SCP-XXXX/handoff/V01/index.html` |
| GET | `/api/projects/:id/youtube/handoff/:video/zip` | tải `handoff/SCP-XXXX-V01-handoff.zip` (tạo bằng action `handoff-zip`) |
| GET | `/api/projects/:id/media?path=` | stream file của project (hỗ trợ Range để tua audio/video); chỉ file nằm trong `production/`, `scripts-en/`, `research/` của project đó |
| GET | `/api/handbook` | skills, quy tắc, workflow, knowledge, templates, README của tools |
| GET | `/api/files?path=` | đọc file văn bản trong repo (.md/.json/.txt/.csv/.yml); chặn `.env`, `.git`, `node_modules` và đường dẫn ra ngoài repo |
| GET | `/api/events` | SSE `change {paths, projects}` |

## Asset "chưa đăng ký"

Server quét các thư mục `production/SCP-XXXX/{assets,voice,subtitles,capcut}`
và báo mọi file media mà không file data nào nhắc tới (`assets.json`, các
attempt trong `images.json`, take/WAV trong `voice/`, audition, timeline).
Các file này vẫn được sync lên Drive, nhưng chưa gắn với cảnh nào và chưa ghi
quyền sử dụng.

## Đồng bộ Google Drive (trang Đồng bộ)

Phần code được port từ `youtube-philosophy-ai/tools/review-studio/server/sync`
sang [server/src/sync/](server/src/sync/).

- **Cài đặt:** copy `env.example` thành `studio/.env`, rồi đặt
  `GOOGLE_OAUTH_CLIENT_FILE` trỏ tới JSON của OAuth client loại *Desktop app*.
  File JSON phải nằm **ngoài repo**, và mỗi máy cần một bản sao. Hiện đang
  dùng lại client của review-studio.
- **Đăng nhập:** OAuth loopback + PKCE, scope `drive.file` (app chỉ thấy file
  do chính nó tạo). Khi app OAuth ở chế độ *Testing*, Google chỉ giữ đăng nhập
  7 ngày, hết hạn thì đăng nhập lại.
- **Phạm vi:** mỗi project `production/SCP-XXXX` là một phạm vi. Mọi file media
  (ảnh/video/audio, zip/psd/pdf) mà git không theo dõi đều được sync, dù đã
  đăng ký hay chưa.
- **Loại trừ (không đồng bộ):** `studio/media-sync.json` → `exclude`, sửa ở
  thẻ *Không đồng bộ* trên trang Đồng bộ. File khớp mẫu hiện trạng thái
  `Loại trừ`, không bao giờ được upload hay tải về, kể cả khi bấm theo từng file
  hoặc khi job chạy tiếp. Mặc định (user 2026-12-02): video hoàn chỉnh/export
  không lên Drive: `*.production.*`, `production/*/exports/`,
  `production/*/capcut/`. Cú pháp giống gitignore: không có `/` thì so theo tên
  file ở mọi thư mục; `/` ở cuối là cả thư mục; có `/` thì so cả đường dẫn;
  `*` trong một thư mục, `**` qua nhiều thư mục; không phân biệt hoa thường. File
  đã upload trước khi thêm mẫu vẫn nằm trên Drive, Studio không xoá.
- **Video export (cả video hoặc một đoạn hoàn chỉnh) không lên Drive** (user
  2026-12-02). Video `.mp4/.mov/.m4v/.webm` dài từ 10 s, không đăng ký trong
  `assets.json`, chưa bị loại trừ thì hiện là `Nghi là export` và **bị chặn
  upload**, kể cả khi bấm theo từng file. Nút *Đưa vào exports/* chạy
  `tools/exports/exports_tool.py sweep --apply`: **chuyển** (không xoá, không
  ghi đè) vào `production/SCP-XXXX/exports/<VIDEO>[-ĐOẠN].production.<ext>`.
  Nhãn đoạn lấy từ `exports/spans.json` do builder CapCut ghi. Mỗi lần chuyển
  được ghi vào `exports/EXPORTS.json`. Muốn đưa một file lên Drive: đổi tên bỏ
  `.production.` hoặc chuyển ra ngoài `exports/`. Lần quét sau ghi md5 của file
  đó vào `studio/media-sync.json` → `export_released` (commit file này), và từ
  đó không gom lại file đó nữa. Nếu không chạy được Python thì Studio chặn mọi
  video chưa đăng ký.
- **Lưu trên Drive:** thư mục gốc "NO, THIS IS NOT YOUR FIRST DAY (media)".
  Bên dưới giữ nguyên đường dẫn của repo, và mỗi file mang `appProperties`
  `{rp: sha1(path), repo: no-this-is-not-your-first-day}`, nên không lẫn với
  project khác dùng chung client.
- **Lưu trong git:** `production/SCP-XXXX/media.lock.json` (đường dẫn → `drive_id`,
  md5, size). File này nằm ngoài `data/`, chỉ studio được ghi, và
  `studio.py validate` có đọc nó. Kèm theo là `studio/media-sync.json` (id thư
  mục gốc, project đã chọn). **Commit cả hai sau mỗi lần upload.**
- **Lưu trên máy (ngoài repo):** `~/.config/no-first-day-studio/` gồm token,
  và trong `repos/<hash>/` là cache md5, id thư mục, phiên upload, job.
- **Trạng thái file:**

  | Trạng thái | Ý nghĩa |
  |---|---|
  | `synced` | Đã đồng bộ |
  | `local` | Chỉ trên máy |
  | `modified` | Đã sửa sau khi upload |
  | `remote` | Chỉ trên Drive (tải về, hoặc xem/nghe qua stream) |
  | `unchecked` | Chưa tính md5 |
  | `lost` | Data nhắc tới, nhưng không có trên máy, cũng không có trên Drive |

- **Thao tác:**
  - **Upload:** upload có thể tiếp tục sau khi bị ngắt; md5 trên Drive phải
    khớp với bản trên máy.
  - **Tải về:** tải vào file `.part` rồi kiểm md5; kiểm cả dung lượng trống
    (luôn chừa thêm 2 GB).
  - **Giải phóng:** chỉ xoá bản trên máy sau khi Drive xác nhận cùng md5 và
    cùng kích thước.
  - Job chạy nền. Nếu server tắt giữa chừng, job hiện "Bị gián đoạn" và bấm
    "Tiếp tục" được.
- **Sang máy khác:** `git pull`, đặt `studio/.env` và file client, mở trang
  Đồng bộ, đăng nhập, rồi bấm **Tải về**. Nên đặt repo ở cùng đường dẫn trên
  mọi máy, vì CapCut link media bằng đường dẫn tuyệt đối.

## Duyệt voice (bước 3b — voice)

Vào **Assets → Voice**, lọc theo trạng thái/vai. Mỗi line là một dòng gọn; bấm
để mở EN, nghĩa VI, mọi take (kể cả take cũ/bị loại), player, thời lượng, text match.

- Chọn take, bấm nghe (nút duyệt chỉ mở sau khi phát), rồi **Duyệt take**.
  Take sai text, failed hoặc thiếu cả bản local/Drive không được duyệt trên UI.
- **Cần thu lại** yêu cầu ghi lý do; chỉ lưu verdict, không gọi gateway.
  Render lại bằng `voice_tool.py synth` sau đó quay lại nghe/duyệt take mới.
- **Lưu ghi chú / bỏ duyệt** ghi chú và đưa line về `pending`.
- Mỗi lần ghi đi qua tool Python, lưu `actor: user` và thêm snapshot vào
  `review_history`; không xoá takes.
- UI gửi revision của voice part, script part và casting. Nếu đang nhập/chọn mà
  dữ liệu đổi, tải bản mới trước khi duyệt; không tự ghi đè. Các line chưa
  thao tác tự cập nhật theo SSE. Sau khi đổi take, rebuild timeline để cập nhật
  assembled WAV/SRT.

Audition vẫn là mẫu casting riêng, không phải production take.
Chưa có nút render hàng loạt hoặc tự phê duyệt.

## Chưa làm

- Phần còn lại của bước 3b: duyệt prompt ảnh và chọn SFX. Casting/audition đã có review.
  Voice đã dùng JSON bridge `studio.py voice-review` gọi chung domain tool.
- Tách video từ UI. Hiện chỉ làm được bằng `studio.py video`, và chỉ khi user yêu cầu.

## Casting / Audition sau kịch bản

Không đổi nội dung hay quy trình viết script. Assets → Voice hiện giọng dự kiến
và trạng thái casting trước khi có audio; có link sang vai tại Audition. Giọng
trên take là giọng thực đã render, không phải assignment dự kiến.

Audition: cột trái là mọi vai trong các part đã index (kể cả chưa gán giọng/chưa
có mẫu), bên phải làm việc với một vai theo ba bước: **① Tạo mẫu nghe thử** (một
nút, vừa lập batch vừa cho phép; audio vẫn do trợ lý/CLI tạo) → **② Nghe và chọn
giọng** (đánh giá mẫu, “Dùng giọng này” chỉ đổi đề xuất) → **③ Chốt giọng** (bấm
hai lần, cảnh báo nếu chưa nghe thử). Hồ sơ/lý do nằm trong mục “Sửa …” thu gọn.
Nút đánh giá mẫu chỉ mở sau khi phát mẫu. Narrator mặc định orbit, đổi được. Chọn giọng vai khác đang
dùng cần bấm hai lần (bật `allow_shared_voices` cho cả tập). Giới tính/mô tả voice lấy từ
`tools/studio/voice_catalog.json`. API label/trait chưa phải kết quả nghe thực tế.

Có thể lập batch mẫu theo câu/voices cụ thể, rồi xác nhận cho phép batch đó.
Không nút nào tự gọi TTS; sau duyệt, copy lệnh CLI hiển thị hoặc nhờ trợ lý chạy.
Mẫu render xong xuất hiện ở card để nghe/ghi verdict. Sample verdict không tự
chốt casting. Các smoke test cũ vẫn giữ, kể cả voice không hợp lệ cho vai.

API `PUT /api/projects/:id/casting` gọi bridge Python `voice-casting` và gửi
revision casting + tất cả script part revisions. Form đang sửa không tự rebase;
conflict 409 yêu cầu tải lại. Take cũ sai giọng/phát âm không được duyệt lại.
Production synth còn yêu cầu script approved, casting approved và yêu cầu render
cụ thể; duyệt casting không tự tạo production voice.
