# Kế hoạch tích hợp ElevenLabs (eleven_v4) vào hệ thống voice

Trạng thái (2026-12-06): **user đã chốt quyết định (mục 5); G1 code offline đã xong**
(test giả lập mạng, chưa gọi API, chưa tốn credit). Key đã có; `el preflight` OK 2026-12-06 (eleven_v4: 100.000 ký tự/request, hệ số 1.0; quota tài khoản 108.866/298.998 đã dùng).
Mục tiêu: có thêm nguồn giọng thứ hai trước khi cast/voice P05 của SCP-6820, khi
số vai và yêu cầu biểu cảm tăng. Aryice vẫn là mặc định, ElevenLabs là lựa chọn
thêm cho từng vai.

## 1. Hiện trạng (đã đọc)

| Thành phần | Hiện tại | Phụ thuộc Aryice ở đâu |
|---|---|---|
| `tools/voice/voice_tool.py` (852 dòng) | cast / audition / synth / review / report / qc qua voice-gateway :8800 | `call()`, `tts()`, `preflight()`, `stable_voices()`, `STABLE_FALLBACK`, AAC 24 kHz, retry 429/503/504 |
| `schemas/voice-cast.schema.json` | `roles.*.voice` và `candidates.voice` là **enum 15 giọng Aryice** | enum chặn mọi voice ID khác |
| `schemas/voice-part.schema.json` | take: voice, text_hash, spoken_text, file, wav, duration, text_match, chunks, qc | không có provider/model; `text_match` là của gateway |
| `tools/timeline/timeline_tool.py` | đọc `take.wav`, **bắt buộc cùng sample rate** trong một part | 24 kHz ngầm định |
| Studio (`studio/server`, `voice_catalog.json`) | nghe/duyệt take, audition plan; đã có MIME `.mp3` | catalog chỉ có Aryice |
| CapCut builders, SRT | dùng WAV/stem đã ghép | không phụ thuộc provider |

Áp lực của P05 (phần G, M31–M36): O5-3, O5-7, O5-10, O5-12 lần đầu xuất hiện
cùng Gears và Genevieve trong một cuộc họp; brief khoá "không nhập O5-7/10/12
thành một giọng". Đã dùng 4 giọng Aryice (orbit dùng chung NARRATOR/PHMD nhờ
CapCut David). Sau P05 còn ROLE_ENTITY, ROLE_DOCTOR_UNKNOWN. Pool 15 giọng ổn
định, trong đó vài giọng chưa có mô tả, sẽ không đủ tương phản nếu chỉ dựa vào
CapCut preset.

## 2. Bài học từ hai repo tham chiếu

`interactive-video/tools/elevenlabs` (đa vai, đã chuyển sang `eleven_v4` ngày
05/12/2026) và `youtube-philosophy-ai/tools/elevenlabs` (một người kể, có
manifest + Gate L).

Giữ lại (port, không import chéo repo):
- **Một request builder duy nhất** cho preview và execute; preview ghi đúng
  từng byte, có SHA256 + fingerprint (endpoint + body). Đổi bất kỳ đầu vào nào
  thì preview mất hiệu lực.
- **Duyệt chi phí bằng terminal tương tác** (`approve` gõ mã preview): AI không
  tự duyệt được. Trần credit theo preview.
- **Execute an toàn tiền**: lock chống chạy song song, ledger ghi trước/sau mỗi
  POST, đọc quota `GET /v1/user/subscription` (retry đọc 3/4/5 s), **không
  retry POST**; lần trước dừng giữa request thì chặn tới khi đối soát Usage.
- Endpoint `POST /v1/text-to-speech/{voice_id}/with-timestamps` (có alignment
  theo ký tự); lỗi HTTP ghi lý do, che key.
- Take cùng fingerprint được tái dùng (0 request); tạo lại = take mới.
- `voice_settings` để `null` thì không gửi (dùng cài đặt lưu sẵn của voice).
- **Ghim model** theo đơn vị (`model_pins`): không trộn v3/v4 trong cùng vai.
- Audio tag: lint chính tả, bảng tag có trạng thái (tài liệu / đề xuất / nghe
  đạt / không đạt); **request chỉ có tag bị ElevenLabs từ chối** (HTTP 400
  `input_text_empty`); không kết clip bằng `...`.
- Hậu kỳ v4: **clip v4 nhỏ hơn v3 và không đều** (thì thầm thấp tới 10 dB) →
  chuẩn hoá theo clip (gated RMS, target −17 dB, strength 0.75); ElevenLabs cắt
  đuôi sát chữ cuối → **fade 8 ms đầu / 40 ms cuối** để khỏi “bụp”.
- Thử nghiệm (variants/A-B) tách riêng khỏi take sản xuất.

Không mang sang: định dạng `emotion.md` theo node/route, Review Studio Node.js
riêng, ffmpeg (ở đây đã có `afconvert`/`afinfo`), cấu trúc `03_voice/<NODE>`.

Về eleven_v4 (nguồn ngoài, chưa phải tài liệu chính thức): ra mắt cuối 09/2026,
có v4 Turbo; tag nội dòng, xếp chồng được nhưng **không bảo đảm được tuân
thủ**; **không hỗ trợ SSML `<break>`** (ngắt bằng dấu câu/tag). Giới hạn ký tự
mỗi request mâu thuẫn giữa các nguồn (5.000 / 10.000; repo tham chiếu đo
100.000 qua `GET /v1/models`) → tool đọc giới hạn và hệ số credit từ
`/v1/models` lúc preflight, không ghi cứng.

## 3. Thiết kế đề xuất

**Nguyên tắc:** một pipeline, hai provider. Cùng spine `data/script/partNN.json`,
cùng `voice_cast.json`, cùng `voice/partNN.json`, cùng Studio review, timeline,
SRT, CapCut. Provider là thuộc tính **của vai**, không phải pipeline song song.

### 3.1 Dữ liệu (theo `scp-studio-data`, chỉ thêm trường tuỳ chọn, giữ schema_version 1)

`voice_cast.json`:
- `roles.*.provider`: `"aryice"` (mặc định khi thiếu) | `"elevenlabs"`.
- Với `elevenlabs`: `voice` = voice ID ElevenLabs (pattern thay enum, dùng
  `if/then` trong schema), thêm `voice_name`, `model_id` (ghim theo vai, mặc
  định `eleven_v4`), `voice_settings` (null = không gửi), `words_per_second`.
- `candidates[]` cũng có `provider` (+ `voice_name`) để Audition so được hai
  provider.
- Khối gốc mới `elevenlabs`: `output_format`, `language_code`, `seed`,
  `context_text` (mặc định false). Không bao giờ chứa key.
- Quy tắc “không hai vai chung giọng” so theo cặp `(provider, voice)`.

`voice/partNN.json` take thêm: `provider`, `model_id`, `delivery_text` (lời có
tag thực gửi), `fingerprint`, `request_id`, `characters`, `alignment` (đường dẫn
file JSON), `level_db`. Take cũ thiếu trường = Aryice.

Take “hiện hành” khi khớp: text_hash + provider + voice + model + spoken_text +
delivery_text. Đổi tag hoặc model → `stale`, take cũ giữ làm lịch sử.

Mới: `data/voice_runs/partNN/` (preview-vN.json, approval.json, ledger-vN.json)
có schema riêng `voice-run.schema.json`; audio vẫn ở `voice/raw/`.

### 3.2 Lớp biểu cảm (audio tag)

Tag là lớp **diễn xuất**, không phải kịch bản: script Markdown giữ nguyên,
subtitle vẫn lấy từ spine (không tag).

- File tác giả: `production/SCP-XXXX/voice/delivery/partNN.md`, một khối cho
  mỗi câu của vai ElevenLabs:

  ```markdown
  #### P05-M33-004 · ROLE_O5_12
  [panicked][fast] What is that? What is it doing?
  > Hoảng, phản ứng tablet. Chưa nghe thử.
  ```

- `voice_tool.py delivery lint`: bỏ tag rồi so **từng chữ** với spoken_text
  (đã áp `pronunciations`) → khác là lỗi (tag không được sửa thoại type 1);
  cảnh báo tag ngoài bảng/đề xuất, >4 tag, kết `...`, dòng chỉ có tag (chặn).
- NARRATOR mặc định không tag. Câu không có khối → gửi spoken_text trần.
- Bảng tag: `.agents/skills/scp-voice-caster/references/ELEVENLABS_TAGS.md`, tag
  khởi đầu ở trạng thái “tài liệu”, chỉ lên “nghe đạt” khi user nghe. Kết quả
  của repo tiếng Việt chỉ ghi làm gợi ý, không coi là đã kiểm cho giọng Anh.
- User duyệt delivery cùng lúc với casting/dry-run (không thêm cổng mới cho
  nội dung, nhưng preview hiện đủ lời có tag).

### 3.3 Code

```
tools/voice/
  voice_tool.py            CLI giữ nguyên lệnh; synth/audition rẽ nhánh theo provider của vai
  providers/aryice.py      tách call/tts/preflight/stable_voices hiện có (không đổi hành vi)
  providers/elevenlabs.py  api_call (che key), preflight, voices, quota, build_request, ledger
  delivery.py              parse/lint delivery Markdown, strip tags, speakable
  .env                     thêm ELEVENLABS_API_KEY (git-ignored)
```

Lệnh mới / thay đổi:
- `voice_tool.py el preflight [--voice ID]`: chỉ GET (`/v1/models`,
  `/v1/voices/{id}`, `/v1/user/subscription`); in model có TTS, giới hạn ký tự,
  hệ số credit, voice có tối ưu cho model không, quota.
- `voice_tool.py el voices --query ... [--gender --accent --age]`: tra Voice
  Library (`/v1/shared-voices`) và giọng trong tài khoản → shortlist cho caster.
  Không tốn credit. Giọng library có thể phải thêm vào tài khoản trước khi dùng:
  preflight kiểm.
- `synth --dry-run` cho vai ElevenLabs = **preview**: ghi
  `data/voice_runs/partNN/preview-vN.json` + `.md` (lời gửi, ký tự, credit ước
  tính, câu tái dùng). Không mạng.
- `voice_tool.py el approve --preview ...`: **chỉ chạy trong terminal của
  user**, gõ mã preview + trần credit.
- `synth --preview ... --confirm`: execute theo preview đã duyệt (lock,
  ledger, quota, trần, không retry POST). Ghi take như Aryice: `voice/raw/VO-<ROLE>-<ID>-tNN.mp3`
  + `.wav` + `.align.json`.
- `audition` cho candidate ElevenLabs đi cùng đường preview/approve (nhỏ, ≤15 câu).
- Một batch hỗn hợp: tool tách thành phần Aryice (`--confirm` như cũ) và phần
  ElevenLabs (cần preview đã duyệt); không chạy song song.

Audio:
- Yêu cầu `mp3_44100_128`; WAV làm việc chuyển về **24 kHz mono 16-bit**
  (`afconvert -d LEI16@24000 -c 1`) để timeline ghép chung với take Aryice.
  Bản mp3 gốc giữ nguyên để sau này nâng chuẩn.
- `audio_qc` giữ nguyên; `WORDS_PER_S` lấy theo `words_per_second` của vai.
- Timeline: thêm fade 8/40 ms cho mọi take (có lợi cho cả Aryice) và tuỳ chọn
  chuẩn hoá theo clip cho take ElevenLabs (thuật toán `voice_mix.normalize`),
  ghi `level_db`/`normalize_db` vào `timeline/partNN.json`. Stem theo vai và
  mức −13.5 LUFS của CapCut builder không đổi.
- Giai đoạn sau (không chặn P05): dùng alignment để chia cue SRT chính xác hơn
  thay cho chia tỉ lệ.

Studio: hiển thị provider/model/delivery_text/ký tự/credit trên Voice và
Audition; review y như cũ. **Studio không bao giờ gọi ElevenLabs.**

Kiểm thử (mạng giả lập, 0 credit): schema cũ vẫn validate; take Aryice không
đổi trạng thái sau migration; builder ổn định byte; preview mất hiệu lực khi đổi
cast/tag/script; approve từ chối khi không TTY; execute không retry, dừng khi
quota lỗi, chặn khi ledger có `request-starting`; delivery lint bắt sửa chữ.

### 3.4 Casting và quy tắc

- Vai đã duyệt của SCP-6820 (NARRATOR orbit, O5-8 fathom, Gears cove,
  Genevieve shimmer, PHMD orbit+David) **giữ Aryice** tới hết tập để liên tục
  với P01–P04. Đổi một vai sang ElevenLabs = render lại mọi part có vai đó;
  chỉ làm khi user yêu cầu.
- Vai mới từ P05 (O5-3, O5-7, O5-10, O5-12, sau đó ENTITY, DOCTOR_UNKNOWN):
  caster đề xuất từ **cả hai pool**, có lý do; ElevenLabs ưu tiên khi cần tương
  phản/biểu cảm mà Aryice không có.
- Phải audition **trong ngữ cảnh**: giọng ElevenLabs đặt cạnh narrator orbit
  (khác “màu” provider có thể lộ). Dùng trang `scp-media-review` để so.
- “Stable” cho ElevenLabs = preflight đạt + audition được user nghe đạt; giọng
  chưa nghe không được gán.
- Quyền: gói ElevenLabs trả phí có giấy phép thương mại cho output (cần user
  xác nhận gói hiện tại; gói free thì không). Đây là điểm khác Aryice (vấn đề
  điều khoản OpenAI vẫn mở); ghi quyết định vào `progress/CURRENT_STATE.md`.
- Corpus kênh cũ có file `ElevenLabs_Ojai.mp3` và
  `SCP-6488/Voices/ElevenLabs_SCP-6488/` → kênh cũ từng dùng ElevenLabs. Có thể
  nghe để định hướng màu giọng (lưu ý: `analysis/CHANNEL_DNA.md` gọi
  orbit/reef/fathom là giọng ElevenLabs, nhưng đó là tên giọng OpenAI/Aryice;
  cần sửa ghi chú này).

### 3.5 Tài liệu cần cập nhật khi làm

`scp-voice-caster` (pool hai provider, rights, tag bảng), `scp-voice-producer`
(preview → approve → execute, credit report), `scp-studio-data` (trường mới,
voice_runs), `tools/voice/README.md`, `production/VOICE_WORKFLOW.md`,
`production/WORKFLOW.md` §4, `production/VOICE_LIBRARY.md` (thêm cột provider,
model), `scp-english-narration/references/TTS_NOTES.md` (mục ElevenLabs),
dòng Voice trong `AGENTS.md`.

## 4. Lộ trình

| Giai đoạn | Việc | Tốn credit | Cần user |
|---|---|---|---|
| G0 | Quyết định mục 5; đặt `ELEVENLABS_API_KEY` vào `tools/voice/.env` | 0 | có |
| G1 | Code offline: providers/, schema, delivery lint, preview/approve/execute, timeline fade/normalize, Studio hiển thị, test giả lập, `studio.py validate` | 0 | không |
| G2 | `el preflight` + `el voices`: shortlist giọng cho vai mới P05 (sau khi P05 có bảng vai) | 0 (GET) | không |
| G3 | Caster đề xuất bảng vai hai pool → user duyệt batch audition → approve trong terminal → audition → trang so sánh | nhỏ (~vài nghìn ký tự) | duyệt + nghe |
| G4 | Duyệt casting + delivery P05 → dry-run/preview → approve → render → review → timeline | theo phần thoại | duyệt + nghe |
| G5 | Cập nhật skill/tài liệu; học từ P05 trong vòng học khi duyệt draft CapCut | 0 | không |

G1 làm song song được với việc viết kịch bản P05 (không phụ thuộc nhau). Chỉ
khâu cast/voice P05 cần G1–G3 xong. Ước lượng credit P05: chỉ phần thoại các vai
ElevenLabs (narrator vẫn Aryice); với hệ số 1.0 thì credit ≈ ký tự gửi, cộng
retake ×1.5–2; con số thật lấy từ preview.

## 5. Quyết định của user (2026-12-06)

1. Key **riêng cho dự án này**; gói **Creator** (có quyền thương mại).
2. ElevenLabs **chỉ áp cho vai mới từ P05**; vai đã voice giữ nguyên (tool chặn đổi provider khi vai đã có take).
3. Cổng chi phí: **xác nhận trong chat** (user, 2026-12-06): AI đưa bảng preview + mã; user trả lời `duyệt <MÃ>`; AI ghi nguyên văn lời user (`el approve --code --user-said`). Đổi preview là mất duyệt. Duyệt bằng terminal vẫn còn làm phương án phụ.
4. Trần **10.000 credit/part** (`voice_cast.json → elevenlabs.part_credit_ceiling`).
5. Giữ **24 kHz** (yêu cầu `pcm_24000`, không nén, khớp take Aryice).
6. Thêm (user): **phân biệt provider khi gắn tag**: tag chỉ cho vai ElevenLabs; vai Aryice có tag là lỗi; đường Aryice từ chối mọi `[tag]`.
7. Thêm (user): **cơ chế tìm và đề xuất giọng** vì user không tự duyệt thư viện cho từng nhân vật: `el search` (miễn phí, xếp hạng, tải mẫu nghe) → AI chọn 4–6 có lý do (`el shortlist`) → trang so sánh mẫu miễn phí → user chọn 2–3 → audition trả phí trên câu thật.

## 6. Đã làm (G1, 2026-12-06)

- `tools/voice/elevenlabs.py`, `tools/voice/delivery.py`; `voice_tool.py` thêm `delivery`, `el preflight|search|shortlist|add|approve|status`, nhánh ElevenLabs trong `cast`, `synth`, `audition`.
- Schema: `voice-cast` (provider, ID ElevenLabs, model, settings, candidates có provider, khối `elevenlabs`), `voice-part` (take provider/model/delivery/fingerprint/alignment, `lines.*.delivery`), `timeline` (`lines[].post`).
- `studio_store.take_matches` + `media.ts takeMatches` (Studio) biết provider/model/delivery; Studio hiện tên giọng ElevenLabs và lời có tag. Dữ liệu cũ không đổi trạng thái (P00–P04 vẫn approved, timeline P04 vẫn final).
- Timeline: chuẩn hoá theo clip + fade 8/40 ms chỉ cho take ElevenLabs.
- Bảng tag `.agents/skills/scp-voice-caster/references/ELEVENLABS_TAGS.md`; skill caster/producer, studio-data, README, AGENTS.md cập nhật.
- Test: `tools/tests/test_elevenlabs.py` (10 test) + toàn bộ 127 test Python, 37 test Studio, typecheck đều đạt.

Chưa làm (không chặn P05): Studio chưa propose/plan audition cho giọng ElevenLabs (làm qua CLI); chia cue SRT theo alignment.
