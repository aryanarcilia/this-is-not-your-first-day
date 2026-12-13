---
name: scp-voice-caster
description: Cast and produce voices for an SCP episode through the local Aryice Voice API - narrator defaulting to `orbit` (recastable), every speaking role assigned a STABLE Aryice voice chosen from the character as the source and script present them, with scene contrast, cross-episode consistency, auditions, a data/voice_cast.json the user approves; rendering and take review are handed to scp-voice-producer. Use when the user asks to "chọn giọng", "cast voice", "gán giọng cho nhân vật", "tạo voice", "đọc kịch bản", "render narration", retake a line, or when the workflow reaches stage 4 (dry voice). Not for writing the script, sound effects or music.
---

# SCP Voice Caster

Decisions (user, 2026-11-28, narrator rule revised 2026-11-29):
- **NARRATOR defaults to `orbit`** but is not locked. Audition and recast it like
  any role when the user wants; never change it without the user asking.
- Aryice roles use only **stable** Aryice voices (`supported: true`); the tool
  rejects everything else. ElevenLabs roles (2026-12-06): see "Second provider". Two roles (narrator included) never share a voice
  unless the user approves `allow_shared_voices`.
- The AI proposes each character's voice from the character itself. The user
  approves each audition batch before sample rendering, and the casting before production rendering.
  These are separate approvals; a preferred sample never approves casting or a take.

Tool: `tools/voice/voice_tool.py` (README in `tools/voice/`). Voice traits and
reliability: `references/voice-catalog.md`. Listening notes and the recurring-
character registry: `production/VOICE_LIBRARY.md`. Read that first.
Connection updated 2026-11-29: use voice-gateway (default port 8800).
Configure `VOICE_GATEWAY_API_KEY` and optional `VOICE_GATEWAY_URL` in
`tools/voice/.env` or the environment; use the gateway key, not a node key.

## Read first

`production/DIALOGUE_HANDLING.md` (role IDs, distinct entity voice, no
identity spoilers), `production/VOICE_WORKFLOW.md`, the episode brief (locked
casting decisions, such as "do not merge O5-7/10/12 into one voice"), and the
review script.

## 1. Role inventory

Run `python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/partNN-review.md --episode SCP-XXXX`.
An existing draft may be synced/indexed for downstream casting review only.
Do not change or approve its prose, upstream workflow, or narrative status.
Production synthesis still requires explicit narrative approval in episode.json. The sync prints the lines and
characters for each role and writes the line spine `data/script/partNN.json`
(data contract: `scp-studio-data`). In that file, the scene notes (`notes_vi`)
and the Vietnamese meaning (`text_vi`) help with the character profile. For each role, list:
- the scenes it appears in;
- who it speaks with;
- its share of the lines.

## 2. Character profile (from the source and script, not invention)

For each role, write:

| Field | Rule |
|---|---|
| Gender presentation | Use pronouns/titles in the primary source or approved script. If unknown, say so. The voice choice is then a labelled creative choice for the user to confirm. |
| Function/rank | e.g. Overseer, director, researcher, entity, document voice |
| Temperament on the page | Take this from the lines and the scene notes ("khó chịu", "châm nhẹ", "muốn được nghe nghiêm túc"), not from genre clichés. |
| Arc | Does the delivery need to change across the episode? |
| Accent cue | Only if the source states nationality or origin. Otherwise keep accents neutral. |
| Spoiler limits | The voice must not hint at a hidden identity or a later reveal. An entity never sounds like the narrator unless the source supports it (DIALOGUE_HANDLING). |

Recurring Foundation characters (O5s, recurring directors, entities) are
checked in the `VOICE_LIBRARY.md` registry first. **Reuse** a voice already
approved in an earlier episode unless the continuity is different. If you
change it, give the reason.

## 2b. Emotional peak scan, whole episode, before any provider choice (user, 2026-12-13)

Aryice voices cannot carry strong emotion (screaming, breakdown, panic,
sobbing, rage, desperate pleading, terrified whisper, manic laughter). A role
cast on Aryice that later hits such a peak forces a recast **and a re-render
of every part already voiced**. So the provider is decided once per role,
from the role's **whole-episode arc**, not from the current part's lines.

1. When a role is first cast (normally the first part it speaks in), read
   every scene it appears in across the **whole episode**: approved parts'
   scripts, `scripts-en/SCP-XXXX/outline.md` (including its dialogue table),
   `research/SCP-XXXX/SOURCE_DIGEST.md` and the primary spans of its exchanges.
   Later parts not yet written still count: judge from the source.
2. Write or update `production/SCP-XXXX/voice/EMOTION_MAP.md`: one block per
   role with each emotional moment (part/scene or source span, what happens,
   intensity **thấp / vừa / cao / đỉnh**, the delivery it needs, e.g. hét,
   khóc, run giọng, cười điên, thì thầm sợ hãi).
3. Provider rule:
   - Any **cao/đỉnh** moment anywhere in the episode → **ElevenLabs for that
     role from its first line**, kept for the whole episode.
   - Uncertain whether a moment is high → treat it as high (ElevenLabs).
   - Aryice only for roles whose whole arc stays thấp/vừa (calm, clinical,
     bureaucratic, document voices).
   - **Quality before credits** (user, 2026-12-13): credit cost is never a
     reason to choose Aryice, a weaker voice or to skip tags. Report the cost;
     do not optimise against it.
4. NARRATOR: if the scan finds narrator peaks that `orbit` cannot carry, tell
   the user and propose an audition; never change the narrator without them.
5. Show the map's summary (vai → đỉnh cảm xúc → nhà cung cấp đề xuất) in the
   casting table. Rescan when a later outline/script change adds a peak to an
   Aryice role, and say so before that role renders more lines.

## 3. Match voices

The pool is every stable voice; the narrator's current voice may be auditioned
by others but not assigned to them. Score each candidate:
1. **Fit to profile.** Use the catalog plus *our own listening notes*. Notes
   override press impressions.
2. **Contrast in the scene.** Every pair of roles that talk to each other must
   be easy to tell apart by ear: a different gender, or a clearly different
   pitch/energy. Each role must also be easy to tell apart from the
   narrator's voice (watch same-gender roles next to the narrator).
3. **Reliability for the load.** The role with the most lines gets a voice
   that has been auditioned and that handles long lines well.
4. **Accent side effects.** Local provider docs report British colouring for
   `fathom`/`vale`, Australian for `reef`; these are not verified listening notes. Use them only when that meaning is intended and explained.
5. **Voices with no description** (`harp`, `glimmer`, `ridge`): never pick one
   blind. Propose an audition first.

## 4. Proposal → audition → approval

The cast lives in `production/SCP-XXXX/data/voice_cast.json`. Write it only
through the tool. The tool validates every rule above and refuses a cast
that breaks one. NARRATOR (default `orbit`, approved) is added automatically.

```sh
python3 tools/voice/voice_tool.py cast --episode SCP-XXXX --role ROLE_X --voice <id> \
  --alternates <id> <id> --profile-vi "..." --rationale-vi "..."
```

A role set this way stays `proposed`. Show the user, in Vietnamese, a table with
these columns: vai, hồ sơ ngắn, đỉnh cảm xúc trong cả tập (§2b), nhà cung cấp,
giọng đề xuất, lý do, giọng dự phòng, cảnh đối thoại, độ tương phản. Offer an audition for any role that is uncertain. Use the
role's most characteristic line, and state the number of jobs:

```sh
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part N --role ROLE_X \
  --voices <a>,<b>,<c> --line <P01-M05-004> --confirm
```

The audio files go to `voice/auditions/<ROLE>/`. The audition is recorded in
`voice_cast.json` (`auditions[]`), where each result has a `verdict` field. Studio records sample verdicts via the tool, never hand-edit JSON.
You cannot hear the files, so ask the user which voice wins. Approve only on
the user's word:

```sh
python3 tools/voice/voice_tool.py cast --episode SCP-XXXX --role ROLE_X --voice <winner> --approve
```

Record the user's listening impressions in `production/VOICE_LIBRARY.md`, and
add recurring characters to its registry.

## Second provider: ElevenLabs (user, 2026-12-06)

Each role is `provider: aryice` (default; every legacy entry) or
`provider: elevenlabs` (voice = ElevenLabs voice ID, model pinned per role,
default `eleven_v4`). Plan and reasons: `production/ELEVENLABS_INTEGRATION_PLAN.md`.

- **Roles already voiced keep their provider and voice** (SCP-6820: NARRATOR
  orbit, O5-8, Gears, Genevieve, PHMD). The tool refuses a provider change for
  a role with rendered takes unless the user asks (`--force-recast`, then every
  part with that role is re-rendered).
- New roles from P05 on: the provider follows the §2b emotional peak scan
  (any high/peak moment in the episode → ElevenLabs for the whole episode;
  quality before credits). Also prefer ElevenLabs when Aryice cannot give
  enough contrast; say why. Audition the
  ElevenLabs voice **next to the narrator's orbit** (provider colour can clash).
- **Audio tags only for ElevenLabs roles.** Aryice cannot perform them. Tags
  live in `production/SCP-XXXX/voice/delivery/partNN.md`, never in the script;
  table and rules: `references/ELEVENLABS_TAGS.md`.
- Rights: the user's ElevenLabs plan is Creator (commercial use, user
  2026-12-06). This does not settle the Aryice question.

### Finding voices for a role (the user cannot browse the library per character)

1. Write the character profile (§2), then turn it into **2-4 Voice Library
   searches** with different filters, e.g. `--gender male --age old --accent
   american --descriptive deep --use-case narrative_story`, a looser one, and a
   `--search` keyword one. Free:
   ```sh
   python3 tools/voice/voice_tool.py el search --episode SCP-XXXX --role ROLE_X \
     --gender male --age middle_aged --descriptive authoritative --previews 12
   ```
   Each run saves `voice/el_search/ROLE_X-<stamp>.json` (ranked: proven usage,
   penalties for custom `rate`, short `notice_period`, live moderation, voices
   already cast) and downloads free sample MP3s to `voice/el_search/previews/`.
2. **You** pick 4-6 from the merged results, against the profile and scene
   contrast (the ranking only orders; it does not choose). Reject voices with a
   custom rate unless justified, a `notice_period` < 30 days (may disappear
   mid-series), or a style that hints at a later reveal.
3. Save them with reasons (no audio, no credits):
   ```sh
   python3 tools/voice/voice_tool.py el shortlist --episode SCP-XXXX --role ROLE_X \
     --search voice/el_search/...json [more files] --pick ID1,ID2,ID3 \
     --why "ID1=lý do" --why "ID2=lý do" --propose ID1
   ```
4. Comparison page with the **free library samples** (`scp-media-review`, one
   player per candidate, note gender/age/accent/descriptive). The user
   narrows to 2-3. A library sample is the voice's generic demo, not our line.
5. Finalists into the account (`el add --confirm`, uses a voice slot, no
   credits; only on the user's word), then a **paid audition on the role's real
   line**, with tags when the role needs them:
   ```sh
   python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part N --role ROLE_X \
     --line P05-M33-004 --provider elevenlabs --voices ID1,ID2 --delivery "[nervous] ..."
   ```
   This only writes a preview (`data/voice_runs/auditions/`). Show its code;
   the **user approves in chat** (`duyệt <CODE>`), you record it with
   `el approve --preview ... --code <CODE> --user-said "<their message>"`
   (producer skill §3b); then, on their request, `audition --preview ... --confirm`.
6. Verdicts and casting approval as for Aryice (`cast --approve` only on the
   user's word). Record impressions in `VOICE_LIBRARY.md` with provider + name + ID.

`el preflight --episode SCP-XXXX` (free) checks the model, its character limit
and credit multiplier, the quota and every cast ElevenLabs voice.

## CapCut voice presets (user, 2026-11-29)

When distinct voices run out, a role may be told apart with CapCut's Voice
changer (CapCut Pro), applied to that role's timeline stem. A character's
identity is then **Aryice voice + CapCut preset + slider values**.

- Before casting, read the preset table in `VOICE_LIBRARY.md`. A recurring
  character keeps the same voice and preset unless the continuity differs.
- When roles share a voice (`allow_shared_voices`), propose that at least one
  of them gets a preset, and flag pairs that talk to each other.
- Record a preset only from what the **user reports** after listening: exact
  preset name as shown in the app, group, slider values, sample/line used,
  date and verdict. Never invent preset names or values; leave unknown fields
  blank and ask. Include rejected presets so they are not retried.
- A preset must fit the character as the source presents them and must not
  hint at a hidden identity or later reveal.
- Presets live only in `VOICE_LIBRARY.md`. `voice_cast.json` has no preset
  field, and no tool applies presets; the user applies them in CapCut.
- Remind the user to export and keep the processed audio (a preset may change
  or disappear after an app update) and to check the preset's usage terms
  before monetised use.

## 5. Hand off to production

Once the roles in a part are approved, the `scp-voice-producer` skill renders
the takes and tracks their review in `data/voice/partNN.json`. If listening
shows that a voice is wrong for a character, come back here and change the
cast (the role returns to `proposed` until it is approved again). The producer
then re-renders that role.

## Rights (state once per episode, do not resolve silently)

Aryice's own guide says it drives ChatGPT's private Read Aloud endpoints
against OpenAI's terms, and that the voices belong to OpenAI. Monetised use is
the user's decision. Record it in `progress/CURRENT_STATE.md` when made.
Output is mono 24 kHz AAC (measured 2026-11-28).

## Studio-first casting review (2026-11-29)

The writing pipeline ends at the existing `scripts-en` review file unchanged.
Only downstream: inventory from every synced part → character profile → proposed
voice + candidates with rationale → optional audition → user-approved casting
→ explicitly requested production batch → per-take review.

- Assets → Voice shows planned voice/status even before any audio, separately
  from the actual voice of each historical take; link to the role's Audition card.
- Assets → Audition derives **all active script roles**, not just roles with
  samples. Include scene/part coverage, line count, EN/VI sample choices.
- Save candidate proposals with Studio or `studio.py --json voice-casting`.
  Payload: `revision`, `script_revisions` (part → revision), `role`, `action`.
  `propose`: `voice`, `profile_vi`, `rationale_vi`, `candidates` objects
  (`voice`, `rationale_vi`). `approve`: the already-saved `voice`.
- `plan`: a role-owned `line_id` and distinct `voices` → proposed batch.
  `approve-plan`: `plan_id`, only on the user's consent to that exact text/job
  list. **No API call happens on saving/approving a plan.** Execute later:
  `python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --plan AP-...`.
  Changed sample text/pronunciation invalidates permission; make a new plan.
  A completed/rendering/failed batch cannot be replayed; inspect kept results
  and explicitly approve a new batch for missing voices.
- `audition-verdict`: `audition_id`, `voice`, `verdict`, `listened: true`, `note`.
  Verdicts do not select/approve the production assignment automatically.
- Narrator defaults to orbit and is recastable; candidate overlap is allowed;
  **assigned** voices must differ unless user permits sharing. Keep legacy smoke
  tests as history; they are not a proposed shortlist.
- Cast/history, candidates, samples and plans live in voice_cast.json. The
  tool preserves old data and uses cast + script revision conflicts.
- Check every new part for new roles; do not claim P01's cast covers the whole
  episode. A change to voice or effective spoken text invalidates old takes;
  profile/rationale-only edits do not. No invented listening impressions.
