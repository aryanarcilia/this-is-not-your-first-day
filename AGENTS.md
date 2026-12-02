# Project instructions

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
  `.agents/skills/scp-script-writer/SKILL.md`. `.claude/skills` is a link to
  `.agents/skills`; edit skills in `.agents/skills`.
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
  role. All roles use stable Aryice voices, user-approved before rendering.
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
- Active workflow: `production/WORKFLOW.md`. Aryice Voice, then whole-episode
  visual/VFX/SFX preparation, then CapCut. Never imply media has been made.
- `progress/CURRENT_STATE.md` records decisions and actual completion.
  Preserve superseded scripts and experiments as history, not recording inputs.
