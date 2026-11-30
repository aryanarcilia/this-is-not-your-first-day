# Aryice stable voice catalog

Source: `/Volumes/PLExt/Projects/YOUTUBE-TOOL/my-general-tool/aryice/docs/VOICES.md`
(read 2026-11-29). The stable list was confirmed live from `GET /voices` on
2026-11-28. Trait columns are press/community impressions and the docs warn
that sources disagree. **No source gives an age.** Our own listening notes in
`production/VOICE_LIBRARY.md` take precedence.

The narrator defaults to `orbit` (recastable, user 2026-11-29). Studio shows the
short descriptions in `tools/studio/voice_catalog.json`; keep both in step.

## Voice pool (15)

| Voice | Gender (API) | Official / reported character | Accent | Casting notes |
|---|---|---|---|---|
| `cove` | male | Composed, direct (official) | neutral | Calm authority: directors, measured researchers. Check contrast with the narrator. |
| `orbit` | male | No public description | ? | Default narrator. |
| `ember` | male | Confident, optimistic (official) | neutral | Forceful or energetic speakers. Can sound upbeat; check it in tense scenes. |
| `ridge` | female | No public description | ? | Audition before use. |
| `reef` | female | Reported Australian | Australian | Only when the accent is intended. |
| `fathom` | male | Reported British, "posh" | British | Formal, aristocratic or old-guard figures, when a British colour is acceptable. |
| `juniper` | female | Open, upbeat (official) | neutral | Earnest or friendly speakers. May be too bright for menace. |
| `maple` | female | Cheerful, candid (official) | neutral | Warm, candid speakers. Check its gravity in serious scenes. |
| `vale` | female | Bright, inquisitive (official); reported British | British | Curious and questioning; a sharp intellect. Carries a British colour. |
| `shimmer` | female | Reported clear, soft | neutral | Quiet, soft or clinical voices. |
| `breeze` | female (API); press often says male or androgynous | Animated, earnest (official) | neutral | Gender presentation is ambiguous. Audition before use; it may suit roles where gender is unknown. |
| `harp` | female | No public description | ? | Audition before use. |
| `glimmer` | female | No public description | ? | Audition before use. |

| `fable` | male (API assumption) | No verified description; name matches a British API voice | unverified | Listen first; do not assume it is the same voice. |
| `nova` | female (API assumption) | No verified description | unverified | Listen first. |

The local Aryice docs list 15 supported voices.
Fallback/schema updated 2026-11-29 to include fable/nova and correct ridge/reef
API labels. Experimental: `echo`, `rainbow`; unknown IDs such as `sol`,
`spruce`, `arbor` are not accepted. API gender labels are not listening findings.

## Technical facts (measured 2026-11-28)

- Output is ADTS AAC, mono, 24 kHz. The tool adds a 16-bit WAV copy using `afconvert`.
- A 53-character line took one job and matched 1.000 in `orbit` and `fathom`.
- Voices take no style or emotion instructions. Delivery depends on the text
  (punctuation, sentence length).
- OpenAI may change or retire voices without notice. Re-audition after any
  ChatGPT change. The docs mention a voice-mode transition on 2026-12-11; it is
  not yet known whether Read Aloud is affected.
