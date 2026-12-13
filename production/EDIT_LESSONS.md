# Edit lessons: what the user kept, changed or rejected in picture, sound and timing

Cross-project log for the CapCut stage, the edit-side twin of
`.agents/skills/scp-english-narration/references/EXEMPLARS.md`. Read it before
writing a part's edit plan (`templates/CAPCUT_EDIT_TEMPLATE.md`) and before
proposing review variants. Technical build rules (how to place, measure,
harvest CapCut effects) stay in `.agents/skills/scp-capcut-builder/SKILL.md`;
effect values stay in `tools/capcut/templates.json` and
`production/character_voice_fx.json`.

**Status:** `rule` = the user stated it as a rule, or the same choice came up
in two or more parts. `observed` = one decision in one place; use it as the
default proposal, not as a fixed rule. Promote or narrow with evidence, as in
the narration skill's learning loop (§4).

**When to add:** after each part's edit plan is approved and after each
draft the user reviews. Record the user's decision with date and where it
came from (chat, review page verdict). Then run
`python3 tools/learning/learning_audit.py record --phase edit …`.

## 1. Pictures

| Lesson | Status | Evidence |
|---|---|---|
| The body follows the P01 look: dark cinematic images with slow motion, little text on screen. Avoid repeating P01 images in later parts. | rule | SCP-6820 P02, user 2026-12-03 (dropped the v7 concept of images as backgrounds for text cards) |
| No "academic" pictures full of labels and text. Diagrams only when they carry a story point, and simple. | observed | P02 M12–M14 v7, user 2026-12-03: "không thích ảnh có chữ kiểu học thuật" |
| A still background must move (e.g. Zoom In), even behind a red note. | observed | P03 r15 → r16, user 2026-12-04 (H01/H02/H04 backgrounds) |
| When a named thing is revealed (project name, protocol), cut to a full-screen title card at the spoken word, not before it. | observed | P01 ANTIKILL card moved from "neutralize" (241.55 s) to the word "ANTIKILL" (242.92 s); P03 OVERKILL card, user 2026-12-04 |
| A diagram that has done its job is simplified to what the line needs (P01 C6: only SCP-6820 → SCP-6820-A), then cut to the card. | observed | P01 C6, user 2026-12-04 |
| Clear footage of the subject beats an illustration when it exists and is licensed. | observed | P03 OVERKILL picture: user chose A (RAGE-STATE footage), 2026-12-04 |
| Check a clip's identity by looking at frames, never by metadata such as a recorded duration. | rule (my error) | P03 r13 placed the two wiki clips swapped; fixed in r14 |
| An AI image shows exactly the number of people the script says (8 marchers; 4 welders + 3 carrying supplies), not a crowd. | observed | P04 M25-03/04, user 2026-12-06 ("cần số lượng nhân sự đúng theo kịch bản") |
| A picture composited into a frame (projector light, screen) follows that frame's perspective and edges. | observed | P04 glyph V1 misaligned → V1b perspective warp, user OK 2026-12-06 |
| A found emblem placed as-is looks "too normal": give it a stronger treatment, one variant per beat (red signal, welded relief, corrupted, projected). | observed | P04 SCP-2140 glyph, user 2026-12-06 ("hiện tại nhìn bình thường quá"; "mỗi nhịp dùng 1 bản") |
| When the narration introduces another SCP, show that SCP as a picture (licensed art first, else an AI illustration from its file), not a text card of definitions; drop the explanatory on-screen text the picture replaces and keep only a small name caption. | observed | P05 M34-008/011, user r26 2026-12-12 ("tìm thêm ảnh cho SCP-3125 … bỏ chữ trên màn hình nếu có hình"); IMG-M34-04/05 kept |
| Camera feeds composited into the in-scene projection of the carriage wall, cut to full screen only when a line describes the feed in detail, with VHS Glitch: kept as planned. | observed | P05 M32–M33, V01-r28 approved 2026-12-12 |
| A gesture the plan wanted revealed with a CapCut mask can be done by reframing one still (empty hall → close body → full frame at the word). | observed | P05 M32-005, r26–r28, user did not object |
| A hidden or foreign document gets its own interface (the 682 file: light grey old page, black text) so the change of document is seen, not said. | observed | P06 M42–M43, kept through V01-r33 approved 2026-12-13 |
| A small photo set inside a document page stays still (no Zoom In); the "still background must move" rule is for full-frame pictures. | observed | P06 M42-002 Erasure inset, user r31 2026-12-13 ("bỏ hiệu ứng zoom ảnh") |
| Lights in the dark ("three points of light"): white points that give off a soft glow fading out red, no hard coloured ring; not plain dots, not reptile eyes. | observed | P06 M44-019, r30 dots → r31 red ring ("nhìn không đẹp") → r32 white glow → r33 red glow, user OK 2026-12-13 |
| AI image: streaks that read as blood are a defect in a scene that has none; ask for rust-brown/grey stains. | observed | IMG-M44-01 a01 → a02, 2026-12-12 |

## 2. Text on screen

| Lesson | Status | Evidence |
|---|---|---|
| A word the user may restyle or animate is a CapCut text layer, not a PNG. | rule | P03 r15, user 2026-12-04 ("RAGE STATE", Typewriter) |
| Display text drops the hyphen ("RAGE STATE"); a caption quoted from the source keeps the source form ("RAGE-STATE"). | observed | P03 r17 → r18, user 2026-12-04 |
| Labels the narration no longer reads (protocol names, file numbers) belong on a card. | rule | P02 M16, user 2026-12-03; narration rule E1.9 |
| SCP name captions (SCP-079, SCP-217, SCP-2140) are large enough to read at a glance: 76 px on 1080p, not 46 px. | observed | P04 r21, user 2026-12-06 ("chữ tên của SCP-079 … khá nhỏ") |
| Speaker name labels (D4) at 52 px on 1080p; 34 px was too small. | observed | P05 r26, user 2026-12-12 ("tên của các nhân vật khi nói hiện lên fontsize to thêm") |
| Names that are hidden in the source (invisible text) are red, torn/distorted lettering, never plain white; when the narrator reads them on a list, they flicker on the empty lines. | observed | P05 O5-7/10/12, user r26 2026-12-12; flicker 0.9 s alpha keyframes, `scp6820_p05.py` FLICKER_KF |
| A source machine-term shown alone on screen is in capitals ("RAGE-STATE"), like the other RAGE-STATE displays. | observed | P05 M34-005, user r26 2026-12-12 ("chữ rage-stage … nên là chữ in hoa") |
| **Every word SCP-6820-A inserts (red notes H01–H13, the poem, its spoken words on screen) is a CapCut text layer in JetBrainsMonoNL Bold II, size 9, bold, #C72E33.** A red word inside a caption picture is drawn in the same font. A stanza with a line too wide at 9 drops to 8 as a whole; "true"/"hatred" larger (28/34) to fill the screen. | rule | user r30 2026-12-13 ("các text màu đỏ nơi 6820-A chèn vào cũng dùng chung font size đó"); `tools/capcut/rednote.py`, font in `templates.json` |
| **CapCut text does not wrap: split a long line into separate layers before it reaches the frame edge (≈ 11 px per size unit on 1080p; keep ≤ 1780 px).** Two side-by-side columns at size 7 do not fit; stack them. The P06 builder stops on any wider line. | rule (my error) | P06 r30: caption, Addendum B card and the 682-B column ran off screen, user 2026-12-13 |
| A text that a new text replaces at the same place ends when the new one appears (no overlap). | observed | P06 "INTERACTION: [DATA LOST]" under "apotheosis", user r30 2026-12-13 |
| Dark text on a light card is hidden while a cutaway photo covers the card, then returns. | observed | P06 M43-004 acid photo, user r31 2026-12-13 ("chữ màu đen trùng với ảnh") |
| An animated pointer must land on the text as it is finally laid out (after a line break moves it). | observed (my error) | P06 cursor, user r31 2026-12-13 |

## 3. Sound and music

| Lesson | Status | Evidence |
|---|---|---|
| Music under narration sits well below the voice: about 6 dB lower while words play. A hit must not mask the voice. | observed | P03 OVERKILL X2, user 2026-12-04; music then lowered another 15 % after r15 |
| Quiet stretches still need a sound bed; a near-silent bed is no bed. | observed | P01 ANTIKILL card: "không/ít nhạc nhưng phải có âm" (user 2026-12-04); P03 M22 ARC rejected after r13 because it was nearly silent in the gaps; bed C14 chosen |
| A riser or sting must decay naturally; one that stops abruptly at its peak is rejected. | observed | INTRO #790 dropped, user 2026-12-02 ("bị cắt") |
| Role dialogue framed as a recording, log or transcript gets CapCut Lo-Fi 40; the narrator stays clean. | rule | user 2026-12-04 (r11 → r12), `character_voice_fx.json` |
| Intrusive red notes: narrator voice with CapCut Glitchy 100, red glitch text, short sting. When a red note cuts a phrase, both words of the cut phrase must stay audible. | observed | P03 r16–r17 (Glitchy), M22-009 W1 note "nghe rõ cả RAGE và STATE", user 2026-12-04 |
| Levels are set in the CapCut clip Volume, not baked into the file, so the editor sees and adjusts them; a file is only trimmed, looped, faded (peak-limited only when needed and said). | rule | user r22, 2026-12-06 ("Cách ghi mức: đưa ra ô Volume") |
| "Nhỏ X %" means perceived loudness: 50 % ≈ −10 dB, 30 % ≈ −5 dB, 20 % ≈ −3 dB. | rule | P04 SFX v1 → v2: RATTLE/DRAG −10 dB OK, then WELD −5, EARTH −3, CLOCKWORK −5, user 2026-12-06 |
| Background work sounds sit at about a third of the narrator's loudness (WELD −29 dB on file at review level). Literal foley for every action is not needed (march footsteps dropped). | observed | P04 M25, user 2026-12-06 |
| A literal sound (typing) can be replaced by a dark, dangerous low bed when the moment is about threat. | observed | P04 TYPE-SAVE → KATE-DREAD C41, user 2026-12-06 |
| A drone bed auditioned alone at a good level was still too present in the full mix: the user took it 4 dB down in CapCut. Propose dread beds about 4 dB under their audition level. | observed | P04 KATE-DREAD, V01-r21 → r22, user 2026-12-06 |
| A "giant machine" sound must carry scale: heavy, slow, deep rotation (a mill's wooden gear train), not small clockwork. | observed | P04 CLOCKWORK C69, user 2026-12-06 |
| Where SFX and voice peaks meet (0 dBFS), the user prefers the SFX 3 dB lower over keeping the level. | observed | P04 r22: RATTLE, DRAG, EARTH −3 dB, user 2026-12-06 |
| Shakes are chosen per moment: Ramdom Shake = mechanical jolt, Camera Shake = eerie tremble, Subtle Shake = heavy drag, Nervous Shaking = biggest hit; Chromatic (intensity 0.70) for reality reversed; Dark Fade to close a part. | observed | P04, user draft `EffectP04` 2026-12-06; values in `templates.json` |
| **Long beds under dialogue end up too loud at their solo-audition level: set a bed that runs past ~30 s under talk 4–12 dB below the audition level (about −40 LUFS against a −14 LUFS voice) and say so in the plan.** | rule (2 parts) | P04 KATE-DREAD −4 dB (r21 → r22); P05 elevator bed "vẫn còn khá to và phiền" −12 dB (r26 → r27), user 2026-12-12 |
| Swear bleeps: a short pure tone looped to fill the gap the take leaves, at the auditioned level (louder than the voice), no Lo-Fi. | observed | P05 M32-007, M36-004, v6 → r28 approved 2026-12-12 |
| A bed is looped only over the stretch that was auditioned; the rest of a long found file can be much louder. | rule (my error) | P05 r25: elevator file looped whole, peak 0.5 dBFS; fixed r26 (22 s excerpt) |
| A creature's non-verbal sounds ("(Incomprehensible)", "(No verbal communication)") are a real roar SFX, not TTS breathing: the INTRO roar, −8 dB, pitched down, human voice cut out, Lo-Fi 40 + Glitchy in CapCut, with a 0.3 s Misaligned Glitch on screen. | observed | P06 M44, user "roar A… chỉ giữ lại tiếng gầm… thêm effect glitch" and "log ok", 2026-12-12 |
| SCP-6820-A speaking in words: CapCut Distorted (pitch 60, timbre 40), not a baked rasp. | observed | P06 M44-015 + poem, user set it in r30 2026-12-13; `character_voice_fx.json` capcut-distorted-60-40 |
| A scream in a recording: short (~2 s), through a band-limited "dying mic" filter + Lo-Fi, 6 dB under its audition level so the viewer is not startled; cut hard with the picture going black. | observed | P06 M44-016, user 2026-12-12, kept in r33 |
| A climax under a spoken poem: music only (from a chosen point of the track), low under the voice, building to the last stanza and cut hard just before the final words; one hit on the last word left to ring. A heartbeat/knock layer was rejected as noise. | observed | P06 M39, user v4 ("không thích tiếng gõ, nó rất ồn"), v5 "cao trào 3b", r33 approved 2026-12-13 |
| A short bed (~40 s) in a quiet narrated stretch right after a shock must be heard: −35 dB on file was "quá nhỏ", the user chose −21 dB (≈ 10 dB under the voice). The long-bed rule (−4…−12 dB under audition) is for beds that run long under talk. | observed | P06 M45 Q1, rounds v4–v5 2026-12-12 |
| A repeated error SFX filling a silent gap was too loud at its audition level: −6 dB ("nhỏ lại khoảng 50 %"), approved. | observed | P06 G1, user r30 → r33 2026-12-13 |
| When voice + a high bed or music sum over 0 dBFS, hold the bed/music peaks down (limiter, ~5 dB) instead of lowering the chosen level. | rule (my error) | P06 r29 mix measured +0.7 dBFS; fixed in r30, levels unchanged |

## 4. Timing and silence

| Lesson | Status | Evidence |
|---|---|---|
| A pause is kept only when something happens in it (a card, a sting, a held image). A pause after a line that only repeats the picture is cut. | observed | P03 W1: 2.5 s after "Witness." removed with its line; 1.8 s after "OVERKILL." kept with the title card, user 2026-12-04 |
| Opening cards appear just before the voice (about 1.2 s), and on-screen lines follow the words they show. | observed | P01 NOTICE card, r5, user 2026-12-02 |
| A number or name the TTS swallowed can surface only in the draft: listen to SCP designations at voice review (TTS rule 5). | observed | P04 M30-002 "SCP zero one KATE", found at r21 46:07, user 2026-12-06 |
| Silences the script asks for ("goes silent", "no one speaks") are real inserted gaps of 0.5–1.2 s with the picture held, plus a 1.5 s tail after a part's last word for the closing fade. | observed | P05 Q1–Q3 approved 2026-12-10, kept in r28 2026-12-12 |
| A count the script used to say ("eleven times") is shown in an inserted gap: the line copies appear faster and faster with a loop-error sound, then the last one holds 1 s. | observed | P06 G1 4.5 s, user QĐ4 2026-12-12, kept in r33 |
| A planned pause the voice cannot make is cut into the take at its own silences (G3: +0.5 s before "true", +0.8 s before "hatred"), subtitles split with it. | observed | P06 M39-014, r33 approved 2026-12-13 |
| A video's end: black 2.5 s under the last hit, the series card 3 s, 1.5 s black with Dark Fade. | observed | P06, r33 approved 2026-12-13 |

## 5. Review process

| Lesson | Status | Evidence |
|---|---|---|
| A review page only for comparing variants; a single file is linked in chat with what to check. | rule | user 2026-12-03 (AGENTS.md) |
| A sample-level "OK" approves only what that sample showed, not the whole edit plan. | rule | P02 v1–v2, 2026-12-03 (`scp-media-review` scoped verdicts) |
| Times given to the user are on the full video timeline of the draft (hh:mm:ss), never part-relative. | rule | user 2026-12-06 ("mốc thời gian trên thời gian tổng … capcut là full") |
| When the user must pick CapCut effects, give per moment: the line, the picture, length, feeling, and search keywords. | observed | P04 effects, user 2026-12-06 asked for this summary instead of choosing blind |
| Levels in a plan are quoted from the auditioned mix (measured relative to the voice), not estimated by converting mean dB to LUFS; my estimates for P05 were off by up to 15 LU. | rule (my error) | P05 plan vs r26 measurement, recorded in P05_CAPCUT_EDIT.md 2026-12-10 |
