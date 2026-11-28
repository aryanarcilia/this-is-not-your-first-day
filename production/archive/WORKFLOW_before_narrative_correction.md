> CURRENT WORKFLOW UPDATE — 2026-11-28: The current episode order is
> research → approved angle/outline/INTRO → full script → Aryice Voice →
> visual/footage + VFX + sound preparation → CapCut assembly → full QA.
> Read `production/VISUAL_AND_SOUND_PREPARATION.md` for the new mandatory
> preparation stage covering BOTH INTRO and main body. Plan sound-led gaps
> during scripting; acquire/design/time them after voice production.
> The vendor suggestions and fixed visual rules below are historical, not
> overrides of Aryice Voice, CapCut or episode-specific art direction.

# 🎬 PRODUCTION WORKFLOW
## End-to-End Video Creation Pipeline
## Version 1.0 | 2026-11-27

---

# PHASE 1: PRE-PRODUCTION (Research & Script)

## Step 1.1 — SCP Selection
- [ ] Check selection criteria (see Style Guide Section 6)
- [ ] Confirm SCP is not over-covered by major English channels
- [ ] Identify canon/series connections
- [ ] Rate complexity: Simple / Medium / Complex / Requires series

## Step 1.2 — Research
- [ ] Read full original SCP wiki article (English)
- [ ] Read any community analysis (Reddit, fan wikis, YouTube comments)
- [ ] Identify: real-world concept parallel
- [ ] Identify: 3 themes
- [ ] Identify: main characters and their arcs
- [ ] Note: any special format requirements (2nd person, meta elements)
- [ ] Note: connections to previous/future videos
- [ ] Save notes to: `research/[SCP-NAME].md`

**Research AI Prompt:** Use PROMPT 6 from tools/PROMPTS.md

## Step 1.3 — Script Outline
Choose video type (A/B/C/D) from Style Guide Section 5
Write outline:
```
Hook type: [A/B/C/D]
Hook concept: [1 sentence]
Prerequisites: [none / list]
Document sections to include: [list]
Story beats: [5-7 bullet points]
Analysis focus: [theme statement]
Final line draft: [draft the closing line FIRST]
```

## Step 1.4 — Script Writing
- [ ] Write using appropriate template from `templates/`
- [ ] Use PROMPT 3 for narrative sections if adapting from Vietnamese
- [ ] Check: Long-Short sentence rhythm (read aloud)
- [ ] Check: SCP numbers phonetic throughout
- [ ] Check: No sensationalist language
- [ ] Check: Emotional arc complete (all 6 beats present)
- [ ] Check: Final line is strong
- [ ] Save to: `scripts-en/[SCP-NAME]-script-v1.md`

## Step 1.5 — Script Review Checklist
- [ ] Opens with hook that earns attention in 15 seconds?
- [ ] Real-world concept explained clearly?
- [ ] At least one character we care about by minute 5?
- [ ] Thematic analysis present?
- [ ] Strong closing?
- [ ] No CTA mid-video?
- [ ] Phonetic SCP numbers throughout?
- [ ] Previous videos mentioned (if series)?

---

# PHASE 2: AUDIO PRODUCTION

## Step 2.1 — Script Preparation for TTS
- [ ] Convert all numbers to spelled-out form
- [ ] Add pronunciation guide for unusual names
- [ ] Mark pause points: [pause 1s], [pause 2s], [pause 3s]
- [ ] Mark emphasis: [emphasis: THIS WORD]
- [ ] Split script into segments by scene/speaker
- [ ] Save TTS-ready version to: `scripts-en/[SCP-NAME]-tts-ready.md`

## Step 2.2 — ElevenLabs Voice Production
**Recommended Voice Setup:**
- Main Narrator: Use a consistent voice across all videos
  - Suggested style: Male, authoritative-but-warm, slightly formal
  - ElevenLabs suggestions: "Daniel", "Adam", "Antoni", or custom clone
  - Stability: 0.5-0.6 | Clarity: 0.7-0.8 | Style: 0.3-0.4
  
- Character Voices (assign per series, stay consistent):
  - Marion Wheeler: Female, determined, slight fatigue
  - Male Foundation bureaucrat: Formal, slightly distant
  - Threatening/antagonist: Deeper, colder
  
**Production Process:**
- [ ] Generate narrator audio segments
- [ ] Generate any character voice segments (if used)
- [ ] Review each segment for pronunciation errors
- [ ] Re-generate segments with errors (adjust phonetics if needed)
- [ ] Save raw audio to: `production/[SCP-NAME]/voice/`

## Step 2.3 — Music Selection
Reference Style Guide Section 8 for mood map.

**Sources (royalty-free):**
- Epidemic Sound (subscription)
- Artlist (subscription)
- Free Music Archive (free)
- Pixabay Music (free)
- YouTube Audio Library (free)

**Music Cue Sheet Template:**
```
[0:00 - 1:30] INTRO: [Track name] - Volume: 30%
[1:30 - 4:00] DOCUMENT: [Track name] - Volume: 15%
[4:00 - 8:00] STORY CALM: [Track name] - Volume: 25%
[8:00 - 12:00] STORY TENSION: [Track name] - Volume: 40%
[12:00 - 13:00] STORY PEAK: [Track name] - Volume: 55%
[13:00 - 15:00] CLOSE: [Track name] - Volume: 20% → fade
```

- [ ] Select tracks for each mood
- [ ] Download and save to: `production/[SCP-NAME]/music/`
- [ ] Verify licensing (must be YouTube-safe)

---

# PHASE 3: VIDEO PRODUCTION

## Step 3.1 — Visual Assets
**Types needed per video:**
1. Title card (SCP number + title)
2. Foundation logo/badge (consistent across channel)
3. Document mockups (if reading SCP document on screen)
4. Atmospheric backgrounds (5-10 per video)
5. Character art (optional — use only if high quality)
6. Thumbnail

**Where to source:**
- SCP Foundation official wiki art (check license)
- AI image generation (Midjourney, DALL-E) for atmospheric shots
- Existing fan art (ask permission or commission)
- Black/dark backgrounds with text overlays (simplest and effective)

**Visual Style Guide:**
- Color palette: Deep blacks, dark blues, muted greens, pale whites
- Typography: Courier New or similar monospace for document sections
- Typography: Clean serif for narrative sections
- Avoid: bright colors, busy backgrounds, too much text on screen

## Step 3.2 — Video Editing Structure

**Software:** DaVinci Resolve (free) or Final Cut Pro

**Standard Layer Stack:**
```
Layer 5: Text overlays / subtitles
Layer 4: Transition effects (minimal — this is literary, not flashy)
Layer 3: Visual assets (images, documents)
Layer 2: Narrator audio + character audio
Layer 1: Music bed
```

**Editing Rules:**
- Cut visual every 20-40 seconds minimum
- Document text should appear on screen when being read
- Action scenes: faster cuts, more visual movement
- Quiet/emotional moments: hold on single image longer
- Never cut music abruptly — always fade
- Subtitles: recommended for accessibility

## Step 3.3 — Export Settings
- Resolution: 1920x1080 (minimum), 2560x1440 (preferred)
- Frame rate: 24fps (cinematic feel) or 30fps
- Format: MP4, H.264
- Audio: AAC, 320kbps

---

# PHASE 4: POST-PRODUCTION & PUBLISHING

## Step 4.1 — Quality Review
Watch full video and check:
- [ ] All SCP numbers pronounced correctly
- [ ] Music doesn't overpower narration
- [ ] No dead air > 3 seconds (unless intentional)
- [ ] Visual changes feel natural
- [ ] Subtitles accurate (if added)
- [ ] Opening hook grabs by 15 seconds
- [ ] Closing lands emotionally

## Step 4.2 — YouTube Metadata

**Title Formula:**
- "[SCP NAME] — [Thematic Subtitle]" (preferred)
- "SCP-XXXX: [Dramatic One-Liner]"

**Description Template:**
```
[2-3 sentence video summary — literary, not clickbait]

This video covers [SCP name], part of the [canon/series name] by [author].

📚 SERIES PLAYLIST: [link]
📖 Previous: [link to previous video if applicable]

The original SCP article: [wiki link]

⏱ TIMESTAMPS
0:00 — Introduction
X:XX — [SCP Document]
X:XX — [Story begins]
X:XX — [Analysis]

Tags: scp foundation, scp explained, [scp number], [canon name], horror, sci-fi
```

**Tags (always include):**
scp foundation, scp, scp explained, scp analysis, scp story, [SCP number], [canon name], foundation tales, horror, philosophical horror, literary sci-fi

## Step 4.3 — Upload Checklist
- [ ] Title follows formula
- [ ] Description complete with timestamps
- [ ] Thumbnail uploaded (matches style guide)
- [ ] Tags added (20 max)
- [ ] End screen configured (links to series/playlist)
- [ ] Cards added (at key moments — link to prerequisite videos)
- [ ] Premiere scheduled OR publish immediately

---

# PHASE 5: SERIES MANAGEMENT

## For Multi-Part Series:
- [ ] Create series playlist on channel
- [ ] Add "Part X of Y" to titles
- [ ] Update description of previous videos to link to new one
- [ ] Create series-specific thumbnail template for visual consistency
- [ ] Track character/lore notes in: `research/[SERIES-NAME]-lore-bible.md`

---

# QUICK REFERENCE: TOOLS USED

| Task | Tool | Cost |
|---|---|---|
| Script writing | Claude / GPT-4 + PROMPTS.md | API |
| TTS narration | ElevenLabs | Subscription |
| Video editing | DaVinci Resolve | Free |
| Music | Epidemic Sound / Artlist | Subscription |
| Images | Midjourney / DALL-E | Subscription |
| Thumbnails | Canva / Photoshop | Free/Sub |
| Subtitles | Auto-generated + manual review | Free |

---

# PRODUCTION TIME ESTIMATES

| Phase | Time per Video |
|---|---|
| Research | 2-4 hours |
| Script writing | 3-6 hours |
| TTS generation | 1-2 hours |
| Music selection | 1 hour |
| Visual assets | 2-4 hours |
| Video editing | 3-6 hours |
| Review + fix | 1-2 hours |
| **Total** | **13-25 hours** |

**With AI assistance:** Research and scripting can be reduced to 3-5 hours total.

