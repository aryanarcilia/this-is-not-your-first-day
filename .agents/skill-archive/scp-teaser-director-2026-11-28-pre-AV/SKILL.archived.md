---
name: scp-teaser-director
description: Design topic-specific cinematic INTROs (in-video opening sequences) for SCP narrative videos. Covers art direction, visual motif, color palette, music/SFX, voice treatment (including voice takeover and glitch-entity effects), English dialogue, foreshadowing, rights checks and CapCut handoff. Each SCP gets its own art direction; no universal series style. Use for opening sequences, not full episode scripts or logo animations.
---

# SCP Intro Director

Create a buildable opening that makes this SCP feel compelling before the
episode explains it. Curiosity can be sensory and implicit; no spoken
question or narrative contradiction is required. Do not
write a generic SCP montage, impose a fixed length, or imply a video was
rendered when only a plan exists.

The INTRO must introduce this SCP and plant meaningful clues (foreshadowing)
that gain meaning during the episode without prematurely revealing its payoff.
An atmospheric montage with no topic-specific introduction or planted meaning
does not satisfy the brief.

## Inputs and defaults

Use the episode's narrative scope, primary-source notes, spoiler ceiling,
available assets and any user-supplied constraints. A thesis and runtime cap
are not required. Ask only for missing information that changes the
concept; otherwise label assumptions.

For this channel: English audience-facing copy, Vietnamese production notes
when the user speaks Vietnamese, CapCut editing,
original English writing rather than translation. Branding and voice casting
remain provisional unless explicitly approved.

For INTROs, prioritize striking imagery, dread, mystery and oppressive presence,
not plot explanation. Evaluate a music/SFX-only version first; speech is optional
and must earn its place through implication, performance and sound design.
The main narrative's calm narration is not a default INTRO performance. Do not use
generic explanatory lines to compensate for weak visual direction. See the
2026-11-28 feedback in `references/director-playbook.md`.

Call the in-video opening INTRO in user-facing work; retain the installed
skill ID for compatibility. Explain the imagined viewing experience in plain
Vietnamese paragraphs before technical tables: what is visible, where the
camera is, what changes, what is heard, and what the viewer should feel.
English spoken text stays separate. Technical labels do not replace a scene.
Dialogue meant for the audience is written in English; production explanations
and option descriptions for the user are written in clear Vietnamese.
The user does not need to re-explain what INTRO means, what the references
looked like, what voice takeover means, or what the 3-step Reddit workflow is.
All of this is in references/intro-reference-library.md and this SKILL.md.

These requirements apply automatically on each intro request; do not wait for
the user to repeat them. The SCP-6747 and SCP-6659 references demonstrate
intentional audiovisual storytelling, not two templates to choose between.
Research and develop other approaches whenever the subject calls for them.
Music-only, dialogue-led and other structures remain available; no mandatory
glass, spiral, bass cut, layered voice or reverse-loop ending.

Design episode-specific art direction: visual motif, palette, materials,
scale, motion, sound motif and voice treatment. Do not turn one series theme
into a universal paperwork/glitch layout. For this user's current direction,
SCP-6820 centers on a colossal machine and red light; the user's SCP-6488
example centers on spider imagery and technological green. These examples
are creative cues, not universal rules or verified depictions of every source.

When previous intros are referenced, inspect available originals and report
what was actually checked: scripts, sampled frames, continuous video or audio.
Analysis notes alone are not evidence of having watched or heard the videos.
Transfer craft, not old branding, music, footage or distinctive lines.

Read `references/director-playbook.md` for design and CapCut decisions.
Read `references/intro-reference-library.md` FIRST for all reference intros,
terminology definitions, art direction rules and the pre-output checklist.
This file contains detailed descriptions of SCP-6747 and SCP-6659 reference
intros (music-driven editing, visual motif, voice takeover technique) and
confirmed art direction examples. Do not ask user to re-describe these.
Use `references/shotlist-template.md` for the output contract.
Read `references/rights-gates.md` before selecting real assets or voice sources.

## Workflow

1. Research each SCP before choosing its opening language: read the primary
   article and relevant linked context, inspect available article imagery,
   and investigate topic-relevant visual, musical or cinematic approaches
   beyond the old references where useful. Browse for missing evidence or
   references; disclose gaps rather than claim research not performed.
   Search for useful secondary explanations, including r/SCPDeclassified,
   and incorporate user-supplied links. Give an annotated reading list with
   source URLs, roles, usefulness and actual read/access status. Verify
   important interpretations against primary passages; community explanations
   are not canon. In this project, apply the 3-step source retrieval workflow
   for every Reddit/community link (see tools/REDDIT_READER.md):
   Step 1 - Python CLI: python3 tools/reddit_reader.py <URL> --out-dir research/sources/reddit.
     Success: file saved automatically. Fail: log error, go step 2.
   Step 2 - web tool: try built-in web tool.
     SUCCESS only if actual post body text is returned and readable.
     A cached summary, a login page, or assistant prior knowledge does NOT count as success.
     If successful: save the actual retrieved text to research/sources/reddit/<ID>.md,
     note 'retrieved via web tool', date and exact coverage scope.
     Fail or ambiguous: go step 3.
   Step 3 - manual: tell user both methods failed; give exact file path to paste:
     research/inbox/SCP-XXXX/XX-<id>.md, section NOI DUNG GOC.
   Do not treat blocked/login HTML as a read. Never omit coverage scope.
   First check research/inbox/SCP-XXXX/ for copied sources.
   Follow research/RESEARCH_SOURCE_WORKFLOW.md. Ignore empty templates,
   preserve raw copies, record provenance, read scope, and verification separately.
   Identify the video's promise, a concrete hook and a spoiler ceiling.
   Separate canon, interpretation and invention; never present invented
   dialogue as an SCP quotation.
2. Default to two genuinely distinct options, not palette swaps or different
   lengths of the same montage. Give BOTH a complete, easy-to-imagine Vietnamese
   treatment before recommending one: opening, scene progression, picture and
   motion, music/SFX and rhythm, dialogue or intentional absence of dialogue,
   voice development if any, ending and bridge into the episode. Explain each
   option's introduction, planted clues and later payoff without exceeding the
   spoiler ceiling. Include provisional duration and practical asset needs.
   If only one viable option can be supported, explain why rather than padding
   with a weak duplicate. Do not use a detailed recommendation to excuse an
   underdescribed second option. Unless selection is essential, develop the
   recommended option's technical handoff without treating it as approved.
3. Choose an integrated cinematic intro or a cold open followed by an intro.
   Let imagery, performance and narrative purpose determine duration; do
   not force the user's intros into the old 24-second test or one house style.
   A 15-25 or 30-45 second test can be proposed, not imposed.
4. Develop a topic-specific sensory progression and bridge into the narrative.
   A question, evidence fragments or a contradiction are optional, not a
   mandatory opening formula. Plant motifs without disclosing an experiment's
   result, aftermath, failure mechanism or retained-memory twist unless the
   user explicitly accepts that spoiler ceiling. Timing and order can change.
   Each shot must reveal information, orient the viewer or intensify meaning.
5. Deliver timed shots, narration, on-screen copy, motion instructions,
   music/SFX cue sheet, asset/rights ledger and CapCut assembly notes.
   In this project, read `production/VISUAL_AND_SOUND_PREPARATION.md` for
   the shared INTRO/body asset-preparation stage after Aryice Voice.
   Plan audio-led beats before recording; keep their instructions outside
   clean TTS input. Map INTRO needs into the episode-wide asset manifest,
   VFX and sound cue sheets; distinguish acquired files from suggestions.
   Provide findable CapCut effect names, or labeled search candidates when
   not verified, with purpose, duration/layer and a manual alternative.
   Read `production/CAPCUT_EFFECTS_GUIDE.md` for project-specific handoff.
   For effect selection, consult `research/CAPCUT_EFFECTS_CATALOG.md`:
   the user's five-part keyword library and topic-specific trial shortlist.
   Preserve source status; pasted names are not app-verified presets or
   evidence that the linked ForkFree catalog was successfully retrieved.
   For local image generation/motion utilities, read
   `tools/image-generation/README.md`; do not mistake them for image search.
   Favor a coherent scene kit and purposeful variants over bulk footage
   or repeated generic zoom/glitch effects. This skill still designs the
   opening, not the full episode script.
   Prefer suitable existing imagery from the SCP article and relevant wiki
   art resources, checking each asset's source, license and required credit.
   If insufficient, find external candidates or give the user a precise
   acquisition brief (subject, composition, mood/color, motion, intended use
   and acceptable alternative). Continue with labeled placeholders when
   possible; do not silently assume unavailable media exists.
6. Include a low-effort still-image alternative and a shorter cut. Estimate
   effort as an unmeasured planning range, not promised throughput.
7. QA timing sums, readability at phone size, audible speech, spoiler ceiling,
   factual boundaries, rights blockers and originality. Check that both
   options can be imagined without decoding tables, their differences are
   meaningful, and the introduction/foreshadowing belongs to this SCP.
   Flag unresolved
   checks explicitly. No paid generation, uploads or publishing by implication.

## Invariants

- Keep production tags outside TTS input. Exact pauses are timeline edits.
- Original adaptation dialogue and designed entity voices are welcome when
  useful; label them DRAMATIZATION, never recovered canon dialogue. Distinguish
  a weapon's voice from its inhabiting entity and disclose ambiguity.
- Specify the clean performance before reverb, doubling or distortion;
  preserve intelligibility and separate dry takes from processed versions.
- Use role IDs for voices until product and permissions are verified.
- Do not equate free download, stock-library presence or "no copyright" tags
  with permission.
- Do not enforce rapid flashes, black-screen delays, a recurring logo, fake
  clearance screens, or familiar film music when they add no story value.
- Use restrained cuts and purposeful motion; avoid repeated high-contrast
  strobing and illegible one-frame lore.
- Treat retention gains and one-video-per-week capacity as hypotheses to test.
- If only source notes are supplied, output a source-safe concept; mark missing
  canon checks instead of inventing characters, events, or quotations.
