# Series identity kits (user, 2026-12-13)

Every SCP that belongs to a series (canon, hub, department, tale series) carries
that series' **identity kit**: a fixed set of marks that appear in every video
of the series (title, thumbnail, opening). A standalone SCP has no kit and uses
the plain default.

**When:** the kit is asked for and confirmed at **step 0 of a new SCP**
(decisions block, `templates/NEW_SCP_SESSION_PROMPTS.md`), before research.
If the series already has a kit below, reuse it and only confirm. If it has
none, propose one from the series' own documents (hub page, its in-universe
headers, stamps, logos) and the user approves it. Record the result in the
episode's `EPISODE_BRIEF.md` and here.

Consumers: `scp-teaser-director` (opening ident/line before the INTRO),
`scp-capcut-builder` (`scpXXXX_intro.py`: ident + preamble), `scp-youtube-packaging`
(title prefix, thumbnail mark), `scp-image-prompter` (series palette in the
Visual Bible).

## Fields of a kit

| Field | Meaning |
|---|---|
| Title prefix | Bracket tag that opens every title, e.g. `[ADMONITION]` |
| Title form | How the SCP's name is written after the prefix (official name, letter-spaced, redaction style…) |
| Opening line / card | The fixed line or card every video of the series opens with |
| Logo / emblem | The series' mark (with licence/source evidence) |
| Thumbnail mark | How the kit shows on the thumbnail (tag, stamp, logo corner, typography) |
| Palette / type | Colours and lettering the kit owns |
| Sound ident | Fixed sting/ident sound, if any |
| Preamble | Spoken series introduction, if any (spoiler-controlled) |

## Default: standalone SCP

- Title: `SCP-XXXX: <Official name>` (e.g. `SCP-5555: <name>`), no prefix.
- Thumbnail: `SCP-XXXX` large + official name label; no series mark.
- Opening: no series ident; the episode INTRO only.

## Registry

### ADMONITION (approved; first used SCP-6820 V01)

| Field | Value |
|---|---|
| Title prefix | `[ADMONITION]` |
| Title form | Official name: `[ADMONITION] SCP-6820: Termination Attempt` |
| Opening card | Black; **ADMONITION** card on the hit (`INTRO_v2.md` S00 IDENT) |
| Logo / emblem | Card text only; SCP logo `IMG-P00-SCP-LOGO` (far2, CC BY-SA) in the preamble |
| Thumbnail mark | `SCP-XXXX` large + official name label; series name as a small tag (confirm per video) |
| Palette | Red-black (RAGE-STATE red `#C72E33` on black) for 6820; check per episode |
| Sound ident | `SFX-INTRO-IDENT` (Mixkit 488) |
| Preamble | "ADMONITION is also the name of a series of SCP files…" (`INTRO_v2.md`), episode number stated |

### Department of Deletions (user's example, 2026-12-13; confirm details at step 0)

| Field | Value |
|---|---|
| Title prefix | `[DELETED]` |
| Title form | Letter-spaced name, e.g. `[DELETED] B L A C K B O X` |
| Opening card | "THIS DOCUMENT HAS BEEN MARKED FOR DELETION" + the Deletions logo |
| Logo / emblem | Department of Deletions logo: find source and licence before use |
| Thumbnail mark | Deletion stamp/logo + letter-spaced name |
| Palette / sound / preamble | To decide when the first episode starts |
