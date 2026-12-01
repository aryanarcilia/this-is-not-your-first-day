# Prompt anatomy for SCP episode images

Applies to the local 9router gateway: `ag/gemini-3.1-flash-image` until 2026-11-30, then `cx/gpt-image-2.6-sunburst` (OpenAI gpt-image upstream per embedded C2PA; 16:9 → 1672×941).
Observations below come from one smoke test on 2026-11-28; extend this file
when more batches are reviewed (record what failed, not only what worked).

## Order of parts

1. **Medium/style** - "Cinematic photoreal film still", "Painterly digital
   concept art", "Grainy 1990s surveillance photograph" ... from the Bible.
2. **Hero anchor** - pasted verbatim from `VISUAL_BIBLE.md`.
3. **State/action in this beat** - dormant / waking / damaged / sealed;
   what changed since the previous shot of this hero.
4. **Setting** - materials, scale cues (catwalk, door, ladder, a cable),
   era. Physical facts, not mood words.
5. **Composition** - shot size (extreme wide, wide, medium, close detail,
   POV), camera height/angle, lens feel (24 mm wide, 85 mm compressed),
   where the subject sits, where negative space is left for captions.
6. **Light and palette** - light sources and direction, hex colours from
   the Bible ("deep red light (#C72E33) leaking from seams; near-black
   (#180204) shadows").
7. **Atmosphere/texture** - haze, dust, film grain, condensation, wear.
8. **Constraints** - "No people, no text, no letters, no logos, no signage,
   no numbers, no watermark." Add episode-specific forbidden items as plain
   negatives ("no creatures, no reptilian shapes").
9. **Style tail** - the Bible's fixed closing sentence.

The tool appends the aspect-ratio sentence itself.

## Wording rules

- Describe what a camera would see. "Terrifying" or "eldritch" adds noise;
  "a seam glowing red from inside, steam venting" adds a picture.
- One subject, one idea. Two heroes in one frame drift in design; build
  combined shots in CapCut from separate plates where possible.
- Name scale explicitly with a familiar object; models shrink "colossal"
  things unless something human-sized is in frame.
- Say "empty", "abandoned" or "no people" if no figure is wanted; models
  like to add a lone silhouette.
- Never name living artists, franchises, game/film titles, copyrighted
  characters, SCP wiki illustrators or "SCP Foundation logo".
- Do not request readable text. If a placard is unavoidable in the scene,
  ask for "blank plate" and add text later in CapCut.
- Keep the spoiler line: describe only what the audience may see at that
  moment of the episode.

## Consistency without seeds

The gateway exposes no seed or reference-image input in our tool, so
consistency comes from text discipline:

- verbatim hero anchors and style tail across the batch;
- generate and approve the hero's establishing wide **first**, then write
  derivative views against what was actually produced (update the anchor
  to describe the kept image, as a new anchor version);
- change one variable per derivative (view, or state, or light) - not all.

## Observed gateway behaviour

| Date | Observation |
|---|---|
| 2026-11-28 | Requested `.png`, returned JPEG; tool renamed to `.jpg`. |
| 2026-11-28 | 16:9 returned 1376×768 (below 1920×1080): plan holds/light zoom, not deep crops. |
| 2026-11-28 | Industrial machine + catwalk + hex red prompt honoured palette, scale cue and "no people/no text". |
| 2026-11-30 | SCP-6820 IMG-M04-01: "centre hidden in dense fog, no machine shape, faint red glow far below" was honoured; a wall-catwalk 24 mm framing produced a vertical-shaft view. Kept. |
| 2026-11-30 | SCP-6820 IMG-M05-01: "faces lost in darkness / no visible faces" made the model **blur the heads** (reads as a censoring artifact). The style-tail phrase "red light only from in-scene sources" invited an unrequested red EXIT sign (text) and a red indicator lamp. Fix: ask for solid black head silhouettes, sharp, not blurred; light that stops at chest height; and explicitly "no red light source of any kind, no exit sign, no indicator lamps" when a scene must have no red. |

## Worked example (SCP-6820 smoke test, not an approved episode asset)

Job: establish the dormant machine's scale before any activation (INTRO,
pre-reveal state; no -A identity, no activation result).

> Cinematic wide shot, eye level, of a colossal dormant industrial machine
> filling a deep subterranean concrete chamber; massive riveted housings,
> pipes and cables descending into darkness; a single narrow catwalk in the
> foreground for scale; dim deep red light (#C72E33) glowing from seams
> inside the machine, near-black background (#180204); thin haze, film
> grain, muted contrast. Illustration for a horror narration video. No
> people, no text, no logos, no signage, no watermark-like lettering.

Result: usable composition, palette held, no stray text. It lacked a fixed
anchor and style tail because no Visual Bible existed yet - for production,
write the Bible first.
