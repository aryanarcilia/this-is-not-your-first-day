# 📌 DECISIONS LOG
> STATUS CORRECTION 2026-11-27: Entries below mix user decisions and assistant proposals. For the accurate decision state, use `progress/CURRENT_STATE.md`. In particular, no channel name, narrator persona, voice casting, intro duration, monetization outcome or finalized roadmap has been approved.
## Các quyết định đã được xác nhận bởi chủ kênh
## Updated: 2026-11-27 (Session 2)

---

## DECISION 1: TÊN KÊNH
**Confirmed direction:** Giữ tinh thần câu "This Is Not Your First Day"
**Vấn đề:** 6-7 từ = quá dài cho channel handle, khó nhớ, khó type
**Yêu cầu:** Phải:
- Gợi lên cảm giác của "Your Last First Day" (SCP story)
- Easter egg cho SCP fan mà không lock kênh vào chỉ SCP
- Mở ra được nhiều series khác
- Ngắn + súc tích + memorable
→ **Xem analysis/CHANNEL_NAME_ANALYSIS.md** để ra quyết định

---

## DECISION 2: CONTENT STRATEGY
**Confirmed:**
- Mở đầu bằng **Admonition series** (không phải Antimemetics)
- Xen kẽ **standalone SCP seeders** (giới thiệu Foundation concepts/departments)
- Seeders phải serve double purpose: standalone enjoyable + prep cho Admonition/series sau
- Mục tiêu: audience không bị lost, luôn cảm thấy "mọi thứ có liên quan"

---

## DECISION 3: VOICE
**Confirmed:** ChatGPT TTS voices (orbit, fable, onyx, jupiter, etc.)
**Free download từ ChatGPT interface**
**Strategy cần thiết:**
- Voice nào cho narrator chính?
- Voice nào cho nhân vật?
- Cách tránh monotone khi dùng AI voice?
→ **Xem production/VOICE_STRATEGY.md**

---

## DECISION 4: VIDEO PRODUCTION
**Confirmed:** Semi-auto + manual balance
**Lý do:** Phải đủ "human touch" để pass content review nếu làm re-use/repurposed content
**Strategy:**
- Automation: script → TTS → music layering → auto-subtitle
- Manual: visual timing, key moments, thumbnail, intro/outro
→ **Xem production/PRODUCTION_PIPELINE_V2.md**


---

## SESSION 3 — 2026-11-27

| # | Quyết định | Status |
|---|---|---|
| 7 | Dialogue handling: Method A/B/C (narrate / single-voice / multi-voice) | ✅ Built |
| 8 | Intro sequence: 5-beat system, 30–60s, 4 type variations | ✅ Built |
| 9 | Originality: không dịch — research tiếng Anh gốc → outline mới → script mới | ✅ Confirmed |
| 10 | Channel name: "You've Been Here Before" / "File Not Found" / "Still Classified" | ⏳ Pending |
| 11 | Narrator persona: "The Archivist" hoặc unnamed | ⏳ Pending |
| 12 | Upload frequency: 1 video/week (pending time assessment) | ✅ Confirmed |
| 13 | Video editor: CapCut | ✅ Confirmed |
| 14 | Phase hiện tại: Building system — chưa bắt đầu full scripts | ✅ Confirmed |

## Continuation correction - 2026-11-27

Confirmed: preserve the full-sentence force in naming; CapCut; original English
scripts rather than Vietnamese translations; ADMONITION with accessible
interleaves; build systems before another full script; target one/week subject
to a measured time budget.

Proposed, not confirmed: `analysis/CHANNEL_NAME_V3.md` naming shortlist;
`.agents/skills/scp-teaser-director/SKILL.md` teaser workflow;
`production/DIALOGUE_HANDLING.md` dialogue modes; episode timing/casting.

Blocked pending rights/product verification: downloaded ChatGPT Voice
conversation audio as narration. See `research/POLICY_AND_RIGHTS_CHECK.md`.

## User confirmation - 2026-11-27: name and narration source

- CONFIRMED display name: **This Is Not Your First Day**.
- Counted locally: 26 characters including spaces; compact handle
  `ThisIsNotYourFirstDay` is 21 characters excluding `@`.
- Official Google channel API documentation lists a 30-character limit for
  `brandingSettings.channel.title`; YouTube Help allows 3-30 characters for
  a Latin-script handle. The proposed strings fit those limits. This is not
  a claim that the Studio UI has the same maximum as the API field.
- No handle availability check or channel/account mutation performed.
- User reports downloading audio from ChatGPT conversations. Voice Conversations
  output remains unsuitable for commercial narration under section 8 without
  separate permission. Distinguish this from a generated audio attachment.
- User asked about consequences and detection. No enforcement/detection
  probability is established; do not promise an automatic strike or invisibility.

## Confirmed production choice - 2026-11-27: Read Aloud

- User explicitly elects to continue using ChatGPT Read Aloud for narration.
- User reports their previous channel obtained monetization using this voice;
  recorded as user-reported experience, not independently verified evidence.
- This supersedes earlier treatment of source selection as blocked. Continue
  system design with Read Aloud; exact voice/role casting is not yet selected.
- Commercial-use permission remains unresolved; monetization history is not
  recorded as a license or a guarantee for the new channel.
- Do not switch to paid/API narration without user approval.

## Superseding tool clarification - 2026-11-27: Aryice Voice

- User corrects the active tool name from Read Aloud to **Aryice Voice**,
  software they wrote to generate voice audio.
- Aryice Voice is the current production tool. Keep previous entries as
  history, not active configuration.
- Backend, model, voice inventory and rights are not inferred from this name.
- Current operational reference: production/VOICE_WORKFLOW.md.

## Workflow kickoff - 2026-11-27: SCP-6820

- USER REQUEST: begin the workflow for the linked SCP-6820 article.
- Selected source is confirmed; this is not approval of an assistant-written
  title, thesis, outline, duration or casting.
- Started pre-production: primary-source notes, episode brief, English
  outline, teaser direction and clean narration input.
- No full script, media generation, paid operation, upload or publication.
- Production remains Aryice Voice + CapCut; rights and live tests unresolved.
- See progress/CURRENT_STATE.md for active files and next gates.

## Intro direction and reference clarification - 2026-11-27

- Call the in-video opening INTRO, not teaser. Clear Vietnamese scene
  descriptions, English audience-facing dialogue, original adaptation allowed
  when labeled as such. Reject a universal paperwork/diagram aesthetic.
- SCP-6820 direction: machine and red; existing INTRO_v2 is a proposal, not
  approval of duration, dialogue or sound design.
- User supplied the SCP-6747 introduction file and explained its construction:
  dense/heavy mysterious ambient, glass-breaking SFX, image appearances on
  bass, green/numbers/7/spiral, meaningful shattering and fast reverse loops.
  This intro is music-only.
- User supplied a SCP-6659 dialogue example: same source voice in human and
  dark processed layers, gradually changing balance until the dark layer
  nearly dominates the last line. Preserve pauses, silence and intelligibility.
- Record the user's account as reference intent, not independently heard audio
  or wiki canon. Direct checks so far are metadata, sampled frames and limited
  script reading. Full detail: analysis/INTRO_REFERENCE_REVIEW.md.
- Transfer topic-specific audiovisual storytelling, not identical motifs,
  music, footage or effect chains into every episode.

## Persistent INTRO skill requirements - 2026-11-27

- User explicitly requests skill persistence: research a suitable approach for
  every SCP, beyond the two old examples, without repeated reminders.
- Default two genuinely distinct options, both fully described in Vietnamese
  so the viewing experience can be imagined; not a detailed favorite plus a
  one-line alternative. INTRO must introduce and plant clues for the SCP.
- Prefer suitable wiki imagery; find additional candidates or give precise
  acquisition briefs for the user. Keep individual asset rights verification.
- Updated skill entrypoint, playbook, output contract and rights gates.
- Next discussion: research-source enhancement; not specified or implemented yet.

## Research-source enhancement and Reddit reader - 2026-11-27

- User requests relevant Reddit explanations as research references, with a
  reading list, and permits additional user-supplied links over time.
- User supplies SCPDeclassified post `18uc3h4` for SCP-6820.
- Implemented local CLI reader, saved JSON/HTML import, machine-readable output,
  Markdown research copies and explicit secondary-source labels. No MCP
  registration, sign-in, token acquisition or AI summarizer implied.
- Validation: 15 tests passed. Live public access did not yield article text:
  JSON 403; HTML no body / old-domain sign-in redirect. Browser host unavailable;
  plugin search returned no Reddit integration.
- Link recorded as unread, not summarized. Primary evidence map unchanged.
- Workflow and skill now require finding/listing community sources, accepting
  additions and verifying interpretations against primary text.

## Manual research intake - 2026-11-28

- User chooses a practical text-copy route; requests a location and simple
  organization for multiple research sources rather than more API debugging.
- Created `research/inbox/README.md`, reusable `_MAU_NGUON.md` and source-linked
  `research/inbox/SCP-6820/01-reddit-18uc3h4.md` as an EMPTY paste target.
- One source per `.md`/`.txt` file under each SCP folder. Link and copied body
  are sufficient to start; optional author/date/user notes need not be filled.
- Assistant preserves original copies and maintains the source list, reading
  status and comparisons separately. Templates are not received source bodies.
- Research workflow and intro skill check the inbox when starting/resuming;
  no automatic watcher, new research reading or script drafting performed.

## Detailed narrative retelling - 2026-11-28

- User confirms the episode should recount the dossier's unfolding in detail,
  introduce ANTIKILL/weapon after INTRO, explain entities when relevant, and
  retain material events without a runtime cap. This replaces the essay-first
  selection default; it does not approve a specific INTRO or scene draft.
- Added editorial contract/root instructions and corrected active workflow,
  writing prompts, templates, originality/dialogue rules and SCP-6820 brief.
- Old prompts/workflow/brief retained in labeled archive paths. Old outlines
  and PT01 preserved; v2 is a planning scaffold, not completed spoken prose.
- Research requires a per-unit coverage/reveal map. Full detailed script,
  complete dependency checks and all media production remain pending.
