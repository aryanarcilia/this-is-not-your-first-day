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
| PUT | `/api/projects/:id/assets/:assetId` | `{revision, status?, license_class?, license?, credit?, note?}` qua `studio.py asset --existing` |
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

## Chưa làm

- Bước 3b: nút duyệt ngay trên UI (prompt ảnh, chọn SFX, nghe duyệt voice).
  Cần thêm `--json` cho `image_tool.py`, `sfx_tool.py` và `voice_tool.py`.
- Tách video từ UI. Hiện chỉ làm được bằng `studio.py video`, và chỉ khi user yêu cầu.
