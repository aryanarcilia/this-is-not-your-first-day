> CURRENT TOOL 2026-11-27: Aryice Voice, the user's own software. See production/VOICE_WORKFLOW.md. ChatGPT naming and casting below are historical, not the active configuration.

> AUDIT 2026-11-27: Historical draft: voice availability, free-download rights, permanent casting and character examples below are NOT verified or approved. Do not execute its ChatGPT-download workflow. See research/POLICY_AND_RIGHTS_CHECK.md and production/DIALOGUE_HANDLING.md. CapCut, not DaVinci, is the selected editor.

# 🎙️ VOICE STRATEGY
## ChatGPT TTS — Free Download Voices
## Updated: 2026-11-27

---

# CHATGPT TTS VOICES — FULL BREAKDOWN

## Available voices (as of 2025-2026):
| Voice | Gender | Character | Best For |
|---|---|---|---|
| **onyx** | Male | Deep, authoritative, calm | Main narrator — RECOMMENDED |
| **fable** | Male | Warm, storytelling, expressive | Character voices, emotional scenes |
| **echo** | Male | Warm, slightly younger | Supporting characters |
| **alloy** | Neutral | Balanced, clean | In-universe documents, clinical text |
| **nova** | Female | Warm, confident | Female characters (Marion Wheeler) |
| **shimmer** | Female | Soft, gentle | Softer female characters |
| **orbit** | Male | (Newer — test) | Experiment for narrator alt |
| **jupiter** | Male | (Newer — test) | Deeper/older characters |

---

# VOICE ASSIGNMENT — CHANNEL STANDARD

## 🎙️ Main Narrator
**Voice: onyx**
- Reason: Deep + authoritative + calm = exact tone of the channel
- Stability: Maximum (most consistent across long passages)
- Character: The narrator who has read every file, remembers everything, and is sharing it carefully

**Fallback:** orbit (if onyx sounds too serious for a particular passage)

---

## 👩 Marion Wheeler
**Voice: nova**
- Reason: Confident, warm — matches Marion's characterization
- Use: Any direct dialogue, internal monologue sections
- Consistency: MUST be nova for Marion across ALL videos in the series

---

## 🏢 Foundation Bureaucrat / O5 / Official Documents
**Voice: alloy**
- Reason: Clinical, neutral — perfect for in-universe document voice
- Use: Reading SCP document sections, official comms, O5 orders
- Effect: Creates clear audio distinction between "document" and "narrative"

---

## 🧓 Elder/Authority Characters (El Marness, senior Foundation figures)
**Voice: jupiter** (or echo if jupiter unavailable)
- Reason: Slight gravitas, age quality
- Use: Lyn Marness in "Unforgettable TYWY", senior Foundation directors

---

## 👨 Adam Wheeler / Supporting Male Characters
**Voice: fable**
- Reason: Warmer than onyx, good for emotional scenes
- Use: Adam Wheeler dialogue, any empathetic male characters

---

## 🤖 AI Characters / Entities (Department of Deletion voice, SCP-6488 LOTUS)
**Voice: alloy** (slightly modified — slower pace)
- Reason: Neutral + slightly uncanny when slowed
- Special instruction for script: Mark [AI VOICE] sections
- Effect: Same voice as documents but different pacing = subtly wrong

---

## 👥 Department of Deletion Orientation Speaker
**Voice: alloy** (slightly warmer pace)  
- The opening orientation speech should feel: official but slightly off
- Not warm, not cold — professionally inhuman

---

# HOW TO GET BEST RESULTS FROM CHATGPT TTS

## Script Formatting for TTS:
```
[For PAUSE: use "..." or period + new paragraph]
[For EMPHASIS: ALL CAPS sparingly, or comma before key word]
[For SLOW DOWN: break one sentence into multiple lines]
[For INHUMAN/DOCUMENT: flat declarative sentences, no contractions]
[For EMOTIONAL: shorter sentences, more fragments]
```

## Practical Workflow:
1. Write script in full
2. Mark voice assignments: `[NARRATOR/onyx]`, `[MARION/nova]`, `[DOCUMENT/alloy]`
3. Split script by voice into separate TTS requests
4. Generate via ChatGPT interface → download audio
5. Import all segments into DaVinci Resolve
6. Arrange on timeline in order
7. Add music bed underneath

## Common TTS Problems + Solutions:
| Problem | Solution |
|---|---|
| Number read wrong (e.g., "3125" as "three thousand...") | Spell out: "three-one-two-five" |
| SCP read as "scoop" | Write "S-C-P" with hyphens |
| Name mispronounced | Use phonetic spelling: "Vee-iss" for Veiss |
| Too fast in long sentences | Break sentence at comma with line break |
| Too monotone in action | Write shorter, punchier sentences |
| Wrong pause length | Use "..." (short) vs paragraph break (long) |

---

# MULTI-VOICE STRUCTURE EXAMPLE

```
[Script excerpt — Department of Deletion opening]

[DOCUMENT VOICE / alloy]
"Welcome to Deletion.

Mind your head on the door."

[pause — 2 seconds in editing]

[NARRATOR / onyx]
"That was the Department of Deletion speaking.

And what you just heard — that isn't horror narration. That's the actual text."

[NARRATOR / onyx]  
"The Department of Deletion is an SCP Foundation organization.

But it's unlike any other department in the Foundation..."

[DOCUMENT VOICE / alloy — orientation continues]
"You're probably feeling disoriented right now. That's normal."
```

**Audio timeline layout:**
```
|--[alloy: welcome]--|--2s silence--|--[onyx: explanation]--|--[onyx: continues]--|--[alloy: continues]--|
|================MUSIC BED (low, constant)===============================================|
```

---

# VOICE CONSISTENCY RULES

1. **Never switch narrator voice mid-channel** — onyx is ALWAYS the narrator
2. **Marion is ALWAYS nova** — even brief mentions in narration stay same voice
3. **Documents are ALWAYS alloy** — trains audience to notice when voice shifts
4. **No voice should be used for both narrator AND a major character** — creates confusion
5. **Keep a voice casting log** (see below) — update per video

---

# VOICE CASTING LOG

| Character | Voice | First appearance | Notes |
|---|---|---|---|
| Main Narrator | onyx | Video 1 | Never changes |
| Marion Wheeler | nova | Video 3 (Fresh Hell) | Consistent across all Antimemetics |
| Adam Wheeler | fable | Video 3 (Fresh Hell) | |
| Department of Deletion | alloy | Video 3 | Same as documents but slower |
| O5 Council / Documents | alloy | Video 1 | Faster, more clinical than DoD |
| VictorJohnDunneSmith | echo | Video 14 (SCP-6488) | Slightly younger sound |
| George Barsin | echo | Ojai video | |
| Lyn Marness | jupiter | Unforgettable TYWY | |
| SCP-3125 (the entity "speaking") | onyx with longer pauses | YLFFD | Same as narrator — intentionally unsettling |

---

# SPECIAL CASE: SCP-3125 VOICE

In "Your Last First Day," SCP-3125 "speaks" to Marion.

**Key narrative detail:** Marion explicitly notes this is an auditory hallucination — SCP-3125 cannot actually speak.

**Voice choice:** Use **onyx** (same as narrator) — but with noticeably longer pauses between sentences.

**Effect:** Audience unconsciously feels something wrong — the entity sounds like our trusted narrator. This IS the horror.

**Script marker:** `[SCP-3125 / onyx — slow]`

