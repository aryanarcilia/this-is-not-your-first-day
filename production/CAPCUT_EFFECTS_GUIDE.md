# CapCut effect handoff

Updated: 2026-11-28. Installed app metadata: CapCut 9.8.0, build 298 (macOS).
Reading app metadata does NOT verify its effect catalog. Native UI inspection
timed out; catalog names, availability and Free/Pro status remain unverified.

## Expanded reference catalog

Read `research/CAPCUT_EFFECTS_CATALOG.md` for the complete user-supplied
five-part keyword catalog (video, body, AI, transitions, filters), source
access status and an SCP-6820 trial shortlist. ForkFree direct retrieval
returned HTTP 403; its content has NOT been independently read. Do not
attribute the pasted catalog to a successful ForkFree crawl.
Prefer these more specific user-supplied terms when selecting search
candidates, but do not treat their categories as verified app menu paths.

## User requirement

Give a name/search term to find in CapCut, not just an abstract VFX intention.
For each scene, specify: effect or operation name, intended result, scene and
clip/layer, duration, starting strength if controls are known, stacking order,
and an alternative when unavailable. Explain in clear Vietnamese.

Use these evidence labels:

- VERIFIED IN APP: exact displayed name, category, app version/language,
  inspection date and Free/Pro status if visible.
- SEARCH CANDIDATE: search term, not a guaranteed installed effect.
- USER-SUPPLIED SEARCH CANDIDATE: preserved from the user's reference list;
  useful for discovery but not independently verified in the app or website.
- MANUAL OPERATION: editable construction, not a preset name.
- SEEN IN USER DRAFT: the name appears in one of the user's own old CapCut
  drafts (list in `knowledge/VISUAL_SOUND_CORPUS.md`). Stronger than a search
  candidate: the user has applied it before. Free/Pro status and presence in
  the current app version are still unverified.

Do not present marketing examples or guessed translations as verified UI.
Once an effect is found, update its exact displayed name and availability.
Ask for a screenshot of the relevant catalog if UI access is unavailable;
continue with manual alternatives rather than blocking the whole episode.

## Practical starting palette

All names in the following table are SEARCH CANDIDATES, not verified presets.
Search the English term if the local-language result is unclear.
Suggested timings are creative starting points, not measured final timings.

| Search term / operation | Desired result and use | Starting treatment | Manual fallback |
|---|---|---|---|
| Shake / Camera Shake | A brief image jolt at an impact or machine shock | One restrained pulse, about 0.15-0.3 s; not continuous shaking | Position/rotation keyframes around the impact, return to rest |
| Glitch | A localized signal failure when the scene's meaning changes | About 0.1-0.3 s; avoid rapid high-contrast flashes | Offset/cut a narrow duplicate image region for a short interval |
| Chromatic Aberration / RGB Split | Colored edge separation suggesting instability | Brief, subtle; keep text and faces readable | Optional layered color-offset construction if supported; otherwise omit |
| Blur | Loss of detail or a controlled change of focus | Short transition, about 0.3-0.6 s; not over essential diagrams | Crossfade to a prepared blurred image |
| Motion Blur | Smoother impression of a fast move | Only if movement benefits; test before keeping | Reduce the speed/amplitude of the move; omit the effect |
| Flash | A single motivated burst of light | Optional very short, non-full-white light pulse; no repeated strobe | Local light overlay with opacity animation; omit if unnecessary |
| Vignette | Darkened periphery drawing attention to the center | Very subtle; do not crush diagram labels or hide evidence | Prepared dark-edge overlay or masked layer where supported |
| Fade (transition/opacity, not necessarily an effect preset) | Deliberate appearance/disappearance | About 0.3-0.8 s where the story benefits | Opacity keyframes; hard cut if the beat calls for it |

Separate effect types: video effects, transitions, adjustments and manual
operations are not interchangeable catalog sections. Motion blur and color
controls might be located outside the effects search; do not invent a path.

## SCP-6820: illustrative application, not approved final cues

- Machine receives power: MANUAL OPERATION, red-light overlay/mask with
  opacity changes. Keep the machine visible; this is not a named "red machine"
  effect. Apply to light layers, not a full-screen red flash.
- A physical shock: SEARCH CANDIDATE Shake, one small pulse aligned with a
  mechanical impact, never a constant camera wobble.
- A meaningful system deviation: SEARCH CANDIDATE Glitch, very brief and
  localized; use RGB Split only if it improves that moment, not by default.
- Closing entity line: hold the picture or reduce the light manually. Let
  voice and room decay carry the scene; a visual effect is not obligatory.

Do not use all effects in every episode. First choose the scene's purpose,
then the smallest effect that communicates it. Preview at phone size,
watch in context and avoid distracting or painful flashes.

## Sound effects versus audio processing

SFX assets (steps, gunshots, metal impacts) are separate recordings referenced
by asset ID/filename in the sound cue sheet. They are not guaranteed CapCut
presets. Reverb, pitch shifting and other voice processing require their own
verified UI names or an external rendered audio file; do not guess a
"monster voice" preset and claim it implements the layered voice design.
