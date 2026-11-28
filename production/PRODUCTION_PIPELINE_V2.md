> 2026-11-28: Historical pipeline audit, NOT active workflow or authority for runtime, vendor, throughput or narrative scope.
> Read `production/EDITORIAL_CONTRACT.md` and `production/WORKFLOW.md`; use
> `templates/NARRATIVE_RETELLING.md` for current main-story writing.

> AUDIT 2026-11-27: Historical draft: manual percentages, ten-hour turnaround, commercial ChatGPT downloads and review-pass implications below are NOT validated. They are not YouTube criteria. See research/POLICY_AND_RIGHTS_CHECK.md. Capacity must be measured; CapCut is confirmed.

# 🎬 PRODUCTION PIPELINE V2
## Semi-Auto + Manual Balance Strategy
## Goal: Quality enough to pass content review; efficient enough to scale
## Updated: 2026-11-27

---

# TRIẾT LÝ: "Human Hand, Machine Speed"

## Vấn đề cần cân bằng:
- **Quá auto:** YouTube flagging rủi ro, chất lượng thấp, không có "soul"
- **Quá manual:** Không thể ra đều video, burnout

## Giải pháp: **"Human checkpoint at every 20%"**
Mỗi 20% tiến trình sản xuất phải có một điểm quyết định của người thật.
Máy làm nhanh, người quyết định đúng.

---

# PIPELINE CHI TIẾT

## PHASE 1: RESEARCH (30-40% manual)
```
[AUTO] AI research assistant (Claude/GPT) → tóm tắt SCP lore
[AUTO] Find real-world concept parallel (AI suggest 3 options)
[MANUAL ✋] Bạn chọn angle, theme, hook concept
[MANUAL ✋] Viết outline 10 bullet points
[AUTO] AI expand outline → draft structure
[MANUAL ✋] Review structure trước khi viết script
```
**Time:** ~1-2 giờ (giảm từ 3-4 giờ nhờ AI research)

---

## PHASE 2: SCRIPT WRITING (50% manual)
```
[AUTO] AI viết draft dựa trên template + outline
[MANUAL ✋] Edit toàn bộ — especially:
  - Hook paragraph (phải là giọng bạn)
  - Final line (phải do bạn viết)
  - Transition sentences giữa các section
  - Bất kỳ chỗ nào AI "generic"
[AUTO] AI check: SCP numbers phonetic? Language consistent?
[MANUAL ✋] Final read-through đọc to — cảm giác tự nhiên?
[SAVE] script-vFINAL.md
```
**Time:** ~2-3 giờ (giảm từ 4-6 giờ)
**Minimum manual edit:** Phải đọc lại TOÀN BỘ bằng miệng ít nhất 1 lần

---

## PHASE 3: TTS AUDIO (90% auto)
```
[AUTO] Split script by voice → separate text files:
  - narrator-onyx.txt
  - character-nova.txt (nếu có)
  - document-alloy.txt
  
[AUTO] Generate via ChatGPT TTS → download mp3
  Cách dùng ChatGPT TTS:
  - Dùng ChatGPT Plus hoặc API
  - Prompt: "Read the following in [voice name] voice: [text]"
  - Download audio response
  
[MANUAL ✋] Listen to each segment:
  - SCP numbers đọc đúng không?
  - Proper nouns phát âm đúng không?
  - Có chỗ nào cần re-generate không?
  
[AUTO] Re-generate các segment lỗi với phonetic fixes
```
**Time:** ~1-1.5 giờ
**Key checkpoint:** Nghe qua 100% audio trước khi sang video edit

---

## PHASE 4: MUSIC (70% manual)
```
[AUTO] AI suggest mood mapping từ script sections
[MANUAL ✋] Bạn nghe và chọn tracks thực tế:
  - Opening: [track name]
  - Document section: [track name]  
  - Story/tension: [track name]
  - Closing: [track name]
  
[MANUAL ✋] Set volume levels:
  - Music under narration: 15-25%
  - Music only (between sections): 40-60%
  - Dramatic moments: 50-70%
```
**Time:** ~45 phút
**Sources:** Pixabay Music (free), YouTube Audio Library (free)

---

## PHASE 5: VISUAL ASSETS (60% auto)
```
[AUTO] Generate background images via ChatGPT/DALL-E:
  Prompt template: "Dark atmospheric [setting]. No text. 
  Horror/sci-fi aesthetic. Muted colors. Cinematic lighting."
  
[AUTO] Generate document mockups:
  - Create SCP document template once → reuse
  - Fill in SCP numbers/text per video
  
[MANUAL ✋] Title card design (do once, template for all videos)
[MANUAL ✋] Thumbnail design (most important manual task)
[AUTO] Resize/format assets for 1920x1080
```
**Time:** ~1-1.5 giờ
**Key manual:** Thumbnail = highest ROI manual time (30-45 min per video)

---

## PHASE 6: VIDEO EDITING (40% auto, 60% manual)
```
LAYER STRUCTURE (DaVinci Resolve hoặc CapCut):

Layer 5: Subtitles (auto-generated → manual review)
Layer 4: Text overlays (SCP numbers, key terms — manual timing)
Layer 3: Images/visuals (manual timing to audio)
Layer 2: Narration audio segments (arranged manually)
Layer 1: Music bed (manual fade in/out)

WORKFLOW:
[MANUAL ✋] Import all assets, arrange audio segments in order
[MANUAL ✋] Time key visual changes to audio beats
[AUTO] Auto-generate subtitles (Whisper/built-in auto-caption)
[MANUAL ✋] Review subtitles — fix SCP numbers, proper nouns
[AUTO] Color grade (use preset — create once)
[MANUAL ✋] First full watch — timing feels right?
[MANUAL ✋] Export settings check
[AUTO] Export
```
**Time:** ~2-3 giờ
**Most time-intensive manual:** Subtitle review, visual timing to audio

---

## PHASE 7: PUBLISH (80% auto)
```
[AUTO] Upload to YouTube (scheduled)
[MANUAL ✋] Title, description, tags (use template → fill in)
[MANUAL ✋] Thumbnail upload
[AUTO] End screen template (configure once → apply)
[MANUAL ✋] First comment pinned (brief guide for newcomers)
```
**Time:** ~30 phút

---

# TOTAL TIME ESTIMATE PER VIDEO

| Phase | Auto time | Manual time | Total |
|---|---|---|---|
| Research | 15 min | 45 min | 1 hr |
| Script | 30 min | 2 hr | 2.5 hr |
| TTS | 20 min | 40 min | 1 hr |
| Music | 10 min | 45 min | 55 min |
| Visuals | 30 min | 45 min | 1.25 hr |
| Editing | 30 min | 2 hr | 2.5 hr |
| Publish | 5 min | 25 min | 30 min |
| **TOTAL** | **~2.5 hr** | **~7.5 hr** | **~10 hr** |

**Target:** 1 video per week = 10 hours/week của bạn

---

# YOUTUBE CONTENT REVIEW — PASS STRATEGY

## Rủi ro của AI-heavy content:
YouTube có thể flag: "reused content," "low effort," "auto-generated"

## Cách đảm bảo pass:

### ✅ Proof of human involvement:
1. **Script is original** — không copy-paste wiki text, luôn rewrite
2. **Narration is consistent** — same voice + style builds channel identity
3. **Visuals are created** — không dùng stock footage loop đơn giản
4. **Analysis sections** — human-level insight không thể auto-generate
5. **Thumbnails are designed** — not auto-generated appearance

### ✅ Content signals:
- Minimum 10 minutes per video (longer = more engagement signals)
- Subtitles present (accessibility = YouTube rewards)
- Description with timestamps (channel effort signal)
- Consistent upload schedule (algorithmic trust)
- Original commentary, not just reading wiki

### ✅ Nếu bị kháng nghị (Content Appeal):
**Evidence to submit:**
- Script file với timestamps (proof of original writing)
- Audio có voice variation (không monotone single AI voice)
- Visual assets list (proof của việc tạo ra từng element)
- Description của value-added analysis
- Transcript showing original commentary, not copying source

**Key argument:** "This channel provides original literary analysis and adaptation of public domain creative works, with original narration, original visual design, and original analytical commentary."

---

# SOFTWARE STACK KHUYẾN NGHỊ

## Option A: Beginner-Friendly Stack
```
Script: Claude/ChatGPT (free tier ok)
TTS: ChatGPT Plus ($20/mo) — download audio
Music: YouTube Audio Library (free)  
Images: ChatGPT DALL-E (free tier)
Editing: CapCut Desktop (free)
Subtitles: CapCut auto-caption (free)
Thumbnails: Canva (free tier)
```
**Monthly cost:** ~$20
**Learning curve:** Low — CapCut rất intuitive

## Option B: Quality-First Stack
```
Script: Claude Pro ($20/mo)
TTS: ChatGPT Plus ($20/mo)
Music: Pixabay Music (free) + Epidemic Sound ($15/mo)
Images: Midjourney ($10/mo) + ChatGPT DALL-E
Editing: DaVinci Resolve (free)
Subtitles: Whisper API (free) + manual review
Thumbnails: Photoshop ($10/mo) or Canva Pro ($15/mo)
```
**Monthly cost:** ~$70-90
**Learning curve:** Medium — DaVinci more powerful

## Option C: Scale Stack (after 10k subs)
```
Everything in Option B +
VoiceOver: ElevenLabs ($22/mo) → more voice options
Automation: Zapier to auto-schedule uploads
Analytics: TubeBuddy Pro ($9/mo)
```
**Monthly cost:** ~$100-120

**RECOMMENDATION: Start with Option A, upgrade to B after first 5 videos**

---

# TEMPLATE FILES TO CREATE ONCE, REUSE FOREVER

## 1. DaVinci Resolve Project Template
- Track layout (5 layers)
- Color grade preset
- Intro/outro 5-second animated logo
- End screen (10 sec with 2 video slots)

## 2. Document Mockup Template (Canva/Photoshop)
- SCP Foundation header
- Object class field
- Containment procedures field
- Description field
- [REDACTED] blocks
→ Change text per video, visual stays identical

## 3. Thumbnail Template (Canva)
- Channel logo position
- Title text position + font
- SCP number position
- Color palette defined (dark base + accent)
→ Change image + text per video

## 4. YouTube Description Template
```
[2-3 sentence video summary]

This video covers [SCP name], part of [canon/series] by [author].

📚 SERIES PLAYLIST: [link]
⬅️ Previous: [link]
➡️ Next: [link when available]

📖 Original article: [SCP wiki link]

⏱ TIMESTAMPS
0:00 — [Section]
...

#scp #scpfoundation #[scpnumber] #horror #scifi #[canonname]
```

