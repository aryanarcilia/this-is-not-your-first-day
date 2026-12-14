# Project instructions

## Skill check for each request

Before doing the work, identify any applicable skills from the current
catalog. If no clear match appears for a project workflow, check
`.agents/skills/` on disk rather than assuming no skill exists. Read the
matching `SKILL.md` before proceeding; reread the file if it was edited in
the current thread. Follow only the relevant skills and keep their approval
gates. In the first substantive update or final reply for the request,
briefly name the skill(s) actually applied. If no skill fits, proceed
normally without inventing one.

Read `production/EDITORIAL_CONTRACT.md` before researching, outlining, writing
or reviewing an episode. It governs narrative scope; older essay templates
and sample scripts do not override it.

- Default product: detailed, source-grounded narrative retelling, not a plot
  summary or a thesis-led selection of examples. No runtime or word-count cap.
- Preserve material events, experiments, exchanges, decisions and consequences.
  Track source coverage and omissions; never silently compress to fit resources.
- Separate in-universe chronology from document/reveal order. Explain time jumps;
  do not spoil a later discovery simply by sorting dates.
- Audience language: English. Narration is newly written in the channel voice.
  Source dialogue follows `production/EDITORIAL_CONTRACT.md` "Source dialogue:
  two types": type 1 (significant clue, conflict or setting) keeps the primary
  article's exact lines and form of address; type 2 (information-only format)
  may be retold by the narrator. The outline classifies every exchange and the
  user approves it before drafting. User-facing scene explanations and review
  guidance: clear Vietnamese.
- Character naming decisions apply project-wide (user, 2026-12-02): SCP-6820's
  "Place H. MD. PhD." / "PHMD" is **Placeholder**. Spoken: just
  "Placeholder" (titles like M.D., Ph.D. are not read). Written (script,
  subtitles, on-screen cards) may give the full form, e.g. "Placeholder,
  M.D., Ph.D."; use a `voice_cast.json` pronunciation for the spoken form.
  Role ID stays `ROLE_PHMD`.
- **Every reply to the user is in clear Vietnamese** (user, 2026-12-02): chat
  answers, progress updates, build/check reports, summaries and questions,
  even in English-heavy technical work. English stays only where the content
  itself is English: spoken script lines, quoted source text, code, commands,
  file names and technical terms (explain a term in Vietnamese when needed).
- **Continue before handing off.** After an approval or a “what next?” request,
  apply `.agents/skills/scp-workflow-handoff/SKILL.md`. Carry out the next
  authorized step in the same turn whenever it belongs to the assistant.
  **Make the next step explicit in progress reports and handoffs.** Do the
  remaining in-scope work that does not need the user's input, then say what
  the user needs to do (if anything), where to do it, and what will follow.
  Give a concrete reply format when a decision is needed. If the user can
  do nothing for now, say so; never imply background follow-up is active
  unless it has actually been set up. Keep existing approval gates.
- When handing off a local file in chat, give its own clickable inline-code
  path, not just its name or the folder that contains it. For audio/video
  review, prefer a verified Studio playback link per file; see
  `.agents/skills/scp-studio-data/SKILL.md`.
- For a media comparison or a revised comparison after feedback, use
  `.agents/skills/scp-media-review/SKILL.md`: hand off one local HTML page
  with a player per variant, and append rounds to that same page.
  A single file (one video, audio or image) gets no review page: link it in
  chat and say what to review (user, 2026-12-03).
- Preserve the old channel's narrator craft as well as detail. Before drafting,
  follow `knowledge/README.md` → `knowledge/STYLE_SYNTHESIS.md` →
  `knowledge/CORPUS_REGISTER.md` and the relevant episode dossiers. Inspect
  cited source passages and state the actual text/AV scope read.
  Independent English writing does not mean abandoning familiar craft.
- Do not treat one narrative format as the universal channel style. Identify
  the episode's presentation form, continuity, and source/version separately.
  The evolving evidence library is `knowledge/`; only promote a style rule to
  project-wide guidance when it is supported across the corpus and exceptions
  are recorded.
- Main-body script (write or revise): use
  `.agents/skills/scp-script-writer/SKILL.md`. Every writing session first
  knows the whole SCP (full primary read, or `research/SCP-XXXX/SOURCE_DIGEST.md`
  + the part's primary spans) and designs the part's structure per
  `production/STRUCTURE_DESIGN.md` (not automatically document order); both are
  gates (user, 2026-12-02; from SCP-6820 P02 on). English narration craft:
  `.agents/skills/scp-english-narration/SKILL.md` (house exemplars, TTS notes,
  cited sources); it is upgraded after every approved part and voice review. `.claude/skills` is a link to
  `.agents/skills`; edit skills in `.agents/skills`.
- **Learning loop, automatic trigger (user, 2026-12-05).** Lessons only carry
  over through files. **Trigger: when the user approves the CapCut draft that
  contains a part** (e.g. "r18 ok", "duyệt draft"), run the full learning pass
  for that part in the same turn, without being asked: script + voice per
  `.agents/skills/scp-english-narration/SKILL.md` §4, edit taste in
  `production/EDIT_LESSONS.md` (`scp-capcut-builder` §8). Start from
  `python3 tools/learning/learning_audit.py digest`, finish with one `record`
  per phase (script, voice, edit), then show `audit` and report in Vietnamese
  what was added or promoted. This is the only scheduled learning point; do not
  run separate passes at script or voice approval. Safety net: when starting a
  new part, run `learning_audit.py audit`; if a part shows `CHƯA HỌC`, say so
  and run its pass before drafting.
- INTRO: atmospheric, topic-specific and spoiler-controlled; use
  `.agents/skills/scp-teaser-director/SKILL.md`. It does not write the main story.
- One folder per SCP (episode file layout, 2026-11-28):
  `research/SCP-XXXX/` (notes.md, inbox/ for user-pasted sources, sources/scp-wiki/, sources/reddit/);
  `production/SCP-XXXX/` (EPISODE_BRIEF.md, INTRO_vN.md, data/, voice/, assets/ — layout
  and IDs per `production/ASSET_LAYOUT.md`);
  `scripts-en/SCP-XXXX/` (outline.md, partNN-review.md, partNN-overlap-report.txt, partNN-dialogue-check*.md, archive/).
  Never write episode files loose in `scripts-en/` or `production/`.
  New SCP: start from `templates/NEW_SCP_SESSION_PROMPTS.md` (3 clean sessions).
- Structured production data (script spine, voice, images, sounds, assets,
  stages) lives in `production/SCP-XXXX/data/*.json`, schema-validated and
  written only through tools, per `.agents/skills/scp-studio-data/SKILL.md`
  (future web app). Read it before building or changing any tool. Run
  `python3 tools/studio/studio.py validate` after data changes.
- AI images fill visual gaps only after search: use
  `.agents/skills/scp-image-prompter/SKILL.md`; user approves each new prompt
  batch before any gateway call. A revision that only fixes defects of a
  rejected image (same job, subject and scene) is regenerated without prompt
  approval; the user reviews the image (user, 2026-11-30).
  Generated images are illustrations, not evidence.
  Named characters and SCPs: search their existing look first (dossier, canon
  pages, the channel's earlier episodes) and record it in
  `knowledge/CHARACTER_VISUALS.md`. Use a licensed image if it fits;
  otherwise generate from that reference (skill §1b; user, 2026-11-30).
- Voice: cast with `.agents/skills/scp-voice-caster/SKILL.md`, produce with
  `.agents/skills/scp-voice-producer/SKILL.md` (JSON per part). NARRATOR defaults to `orbit`
  but is not locked (user, 2026-11-29): it can be auditioned and recast like any
  role. Aryice roles use stable Aryice voices, user-approved before rendering.
  **Second provider ElevenLabs `eleven_v4` (user, 2026-12-06):** per role, for
  new roles from SCP-6820 P05 on; roles already voiced keep their voice. Audio
  tags only for ElevenLabs roles (Aryice cannot perform them). Spending needs a
  preview the user approves in chat by quoting its code (`duyệt <CODE>`;
  user, 2026-12-06), recorded verbatim with `el approve --code --user-said`;
  ceiling 10,000 credits per part. Voice search/shortlist: caster skill "Second provider".
  **Provider by emotional range, whole episode (user, 2026-12-13):** before
  casting a role, scan every moment it has across the whole episode (caster
  skill §2b, `voice/EMOTION_MAP.md`). Any high/peak emotion (scream, breakdown,
  panic, sobbing, rage...) → ElevenLabs for that role from its first line, so
  finished parts never need re-rendering. **Quality before credits:** cost is
  never a reason to choose Aryice or cut tags; propose a higher part ceiling
  instead (the approval-by-code gate stays).
- Timeline is a default step (user, 2026-11-29): once every line of a part has
  a take, or the timeline is `STALE`, run `tools/timeline/timeline_tool.py
  build` without being asked (producer skill, step 6). CapCut voice presets per
  character are recorded in `production/VOICE_LIBRARY.md` (caster skill).
- SFX/ambience for INTRO or body: `.agents/skills/scp-sound-finder/SKILL.md`;
  user selects candidates before download. Music is manual (brief only).
- CapCut build and full-video assembly: `.agents/skills/scp-capcut-builder/SKILL.md`
  (one draft per video, parts appended; subtitles = separate SRT for YouTube, not
  burned in; `production/SCP-XXXX/CREDITS.md` updated whenever an asset is used,
  user 2026-12-02).
  A production build requires the approved per-part edit handoff first
  (`templates/CAPCUT_EDIT_TEMPLATE.md`); check actual picture/video, voice,
  SFX, music and effects against it before saving. An unresolved placeholder
  is not coverage (user, 2026-12-03).
- **YouTube package and upload handoff (user, 2026-12-13):** when the user
  approves the CapCut draft containing a video's last part, after the learning
  pass, build the package with `.agents/skills/scp-youtube-packaging/SKILL.md`
  (titles, thumbnail pairs, description, chapters, credit block checked against
  `assets.json`; copyright and credits are the critical part), then the
  uploader handoff with `.agents/skills/scp-youtube-upload-handoff/SKILL.md`
  (another person uploads; the handoff page is the video's final result).
  **Extra languages, automatic for every video (user, 2026-12-13):** once the
  title pair is selected and the English SRT is final, translate subtitles,
  title and description into es, pt-BR, fr, vi with
  `.agents/skills/scp-youtube-subtitles/SKILL.md` (assistant translates in
  full, no user review; credit block stays English) before the handoff.
  **Translation craft and quality (user, 2026-12-14: vi v1 "thô"):**
  `.agents/skills/scp-subtitle-translation/SKILL.md` — translate from meaning,
  condense to reading speed, branch-wiki terms, FAR review + audit file.
  Data `data/youtube.json` via `tools/youtube/youtube_tool.py`; Studio page
  `/projects/SCP-XXXX/youtube`. Thumbnail bases are AI-generated after prompt
  approval; required attributions stay in the description, per-file credits in
  the pinned comment. Never upload, schedule or publish.
  **Title and thumbnail taste (user, 2026-12-13):** title is the file's own
  name in its series form (`[ADMONITION] SCP-6820: Termination Attempt`,
  `[DELETED] B L A C K B O X`; standalone `SCP-XXXX: <Name>`), never a
  story-hook title. Thumbnail is file key art: the SCP's own image in its most
  threatening state, ghost double-exposure of related entities, `SCP-XXXX`
  large + name + series mark.
- **Series identity kit, step 0 of every new SCP (user, 2026-12-13):** ask
  standalone or series and confirm the kit in `production/SERIES_IDENTITY.md`
  (title prefix/form, opening line or card, logo, thumbnail mark, ident) before
  research; every video of that series uses it.
- Active workflow: `production/WORKFLOW.md`. Aryice Voice, then whole-episode
  visual/VFX/SFX preparation, then CapCut. Never imply media has been made.
- `progress/CURRENT_STATE.md` records decisions and actual completion.
  Preserve superseded scripts and experiments as history, not recording inputs.
