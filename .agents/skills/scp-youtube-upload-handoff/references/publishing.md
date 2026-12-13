# Lịch đăng, dữ liệu học và hướng dẫn người upload

Phỏng theo `youtube-philosophy-ai/skills/youtube-upload-handoff/references/publishing.md`
(đối chiếu YouTube Help ngày 29/11/2026 ở dự án đó). Dự án này đọc lại cùng các
trang khi đổi hướng dẫn.

## Nguồn chính thức

- Khai báo AI (Altered or synthetic content): https://support.google.com/youtube/answer/14328491
- Đối tượng người xem / Made for Kids: https://support.google.com/youtube/answer/9527654
- Lên lịch video: https://support.google.com/youtube/answer/1270709
- Thời điểm đăng và hiệu suất: https://support.google.com/youtube/answer/141805
  (YouTube không xác nhận giờ đăng có tác động dài hạn; giờ khán giả online có
  thể giúp lượt xem đầu, không bảo đảm đề xuất).
- Khán giả online: https://support.google.com/youtube/answer/9314416 (chỉ dùng
  báo cáo user đưa; không bịa heatmap).

## Dữ liệu

Không có file lịch chung: mỗi video giữ lịch của mình trong
`production/SCP-XXXX/data/youtube.json` → `videos.<V>.schedule[]`;
`schedule list` gom mọi project để tránh trùng giờ.

- Mục lịch: `id` (S01…), `publish_at` ISO có offset (hiển thị giờ Việt Nam),
  `timezone`, `status`, `reason_vi`, `evidence`, `history[]`,
  `actual_published_at`.
- `status`: `proposed` (trợ lý đề xuất) → `confirmed` (user chốt) →
  `scheduled` (user/người upload báo đã đặt lịch trên YouTube) → `published`
  (đã public, kèm giờ thật); `cancelled`.
- Không sửa `publish_at` của mục cũ. Đổi lịch = `schedule plan --reschedule`:
  huỷ mục đang dùng (ghi lý do), thêm mục mới. Không tự dời lịch đã quá hạn;
  không đổi lịch video đã public. Không lùi trạng thái.
- `upload.recorded_at` không phải giờ public.

## Nhịp đăng ban đầu (đề xuất thử nghiệm)

User 2026-12-13: khán giả tiếng Anh, chưa xác định vùng (châu Âu, châu Mỹ, các
nước nói tiếng Anh). Chưa có Analytics. `POLICY` trong `youtube_tool.py`:

- 15:00 UTC = 10:00 New York, 15:00 London, 16:00 Berlin, 22:00 Việt Nam;
  rơi vào buổi sáng/chiều ở cả Bắc Mỹ và châu Âu.
- Thứ Bảy/Chủ nhật (video dài ~1 giờ, hợp xem cuối tuần).
- Cách video khác ≥3 ngày; ngày sớm nhất = hôm nay + 3 (thumbnail, export, bàn giao).

Đây là thử nghiệm, không phải tối ưu. Khi có Analytics, đổi `POLICY` kèm lý do.

## Lệnh

Không lệnh nào gọi YouTube.

```sh
python3 tools/youtube/youtube_tool.py schedule list
python3 tools/youtube/youtube_tool.py schedule plan --episode SCP-XXXX --video V01 \
  --reason "Lý do chọn nhịp/thứ tự, giới hạn dữ liệu" --source "Yêu cầu user / đường dẫn Analytics"
python3 tools/youtube/youtube_tool.py schedule plan ... --at 2026-12-20T22:00+07:00   # giờ user chỉ định
python3 tools/youtube/youtube_tool.py schedule record --episode SCP-XXXX --status confirmed \
  --source "User chốt trong chat: '<lời user>'" --reason "Chốt ngày đề xuất"
python3 tools/youtube/youtube_tool.py schedule record --episode SCP-XXXX --status scheduled \
  --source "Người upload xác nhận" --reason "Đã đặt đúng ngày giờ, múi giờ"
python3 tools/youtube/youtube_tool.py schedule record --episode SCP-XXXX --status published \
  --actual-published-at 2026-12-19T22:00+07:00 --source "User xác nhận" --reason "Đã public"
python3 tools/youtube/youtube_tool.py schedule plan --episode SCP-XXXX --reschedule \
  --reason "User yêu cầu hoãn" --source "Chat"
```

Studio (trang YouTube) có nút: chốt lịch, đã đặt lịch trên YouTube, ghi đã public.

## Analytics cho lần sau

Chỉ khi user đưa số liệu thật. Lưu snapshot theo đúng cửa sổ 24 giờ (24),
7 ngày (168) hoặc 28 ngày (672):

```json
{"window_hours": 168, "observed_at": "2026-12-26T22:00:00+07:00",
 "source": "Ảnh/CSV Analytics user gửi",
 "metrics": {"views": 0, "impressions": 0, "impressions_ctr_percent": 0,
             "average_view_duration_seconds": 0, "average_percentage_viewed": 0,
             "watch_time_hours": 0, "browse_views": 0, "suggested_views": 0}}
```

(Số 0 ở đây chỉ là khuôn; chỉ ghi chỉ số có thật, thiếu thì bỏ, không thay bằng 0.)

`youtube_tool.py observe --episode SCP-XXXX --file snapshot.json`.
So sánh cùng cửa sổ, cùng định nghĩa; một video không chứng minh khung giờ gây
ra lượt xem; không tối ưu riêng CTR bỏ qua thời gian xem và nguồn truy cập.
