---
name: scp-voice-caster
description: Cast and produce voices for an SCP episode through the local Aryice Voice API - narrator fixed to `orbit`, every other speaking role assigned a STABLE Aryice voice chosen from the character as the source and script present them, with scene contrast, cross-episode consistency, auditions, a data/voice_cast.json the user approves; rendering and take review are handed to scp-voice-producer. Use when the user asks to "chọn giọng", "cast voice", "gán giọng cho nhân vật", "tạo voice", "đọc kịch bản", "render narration", retake a line, or when the workflow reaches stage 4 (dry voice). Not for writing the script, sound effects or music.
---

# SCP Voice Caster

Fixed decisions (user, 2026-11-28). Do not reopen these:
- **NARRATOR = `orbit`**, in every episode.
- Other roles use only **stable** Aryice voices (`supported: true`). The tool
  rejects everything else. No role uses `orbit`. Two roles never share a voice
  unless the user approves `allow_shared_voices`.
- The AI proposes each character's voice from the character itself. The user
  approves before anything is rendered.

Tool: `tools/voice/voice_tool.py` (README in `tools/voice/`). Voice traits and
reliability: `references/voice-catalog.md`. Listening notes and the recurring-
character registry: `production/VOICE_LIBRARY.md`. Read that first.

## Read first

`production/DIALOGUE_HANDLING.md` (role IDs, distinct entity voice, no
identity spoilers), `production/VOICE_WORKFLOW.md`, the episode brief (locked
casting decisions, such as "do not merge O5-7/10/12 into one voice"), and the
review script.

## 1. Role inventory

Run `python3 tools/studio/studio.py sync-script scripts-en/SCP-XXXX/partNN-review.md --episode SCP-XXXX`.
Sync only a script the user has approved. The sync prints the lines and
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

## 3. Match voices

The pool is every stable voice except `orbit`. Score each candidate:
1. **Fit to profile.** Use the catalog plus *our own listening notes*. Notes
   override press impressions.
2. **Contrast in the scene.** Every pair of roles that talk to each other must
   be easy to tell apart by ear: a different gender, or a clearly different
   pitch/energy. Each role must also be easy to tell apart from `orbit`
   (watch male roles next to the narrator).
3. **Reliability for the load.** The role with the most lines gets a voice
   that has been auditioned and that handles long lines well.
4. **Accent side effects.** `fathom`/`vale` sound British and `reef` sounds
   Australian. Use them only when that meaning is intended and explained.
5. **Voices with no description** (`harp`, `glimmer`, `ridge`): never pick one
   blind. Propose an audition first.

## 4. Proposal → audition → approval

The cast lives in `production/SCP-XXXX/data/voice_cast.json`. Write it only
through the tool. The tool validates every rule above and refuses a cast
that breaks one. NARRATOR (`orbit`, approved) is added automatically.

```sh
python3 tools/voice/voice_tool.py cast --episode SCP-XXXX --role ROLE_X --voice <id> \
  --alternates <id> <id> --profile-vi "..." --rationale-vi "..."
```

A role set this way stays `proposed`. Show the user, in Vietnamese, a table with
these columns: vai, hồ sơ ngắn, giọng đề xuất, lý do, giọng dự phòng, cảnh đối
thoại, độ tương phản. Offer an audition for any role that is uncertain. Use the
role's most characteristic line, and state the number of jobs:

```sh
python3 tools/voice/voice_tool.py audition --episode SCP-XXXX --part N --role ROLE_X \
  --voices <a>,<b>,<c> --line <P01-M05-004>
```

The audio files go to `voice/auditions/<ROLE>/`. The audition is recorded in
`voice_cast.json` (`auditions[]`), where each result has a `verdict` field.
You cannot hear the files, so ask the user which voice wins. Approve only on
the user's word:

```sh
python3 tools/voice/voice_tool.py cast --episode SCP-XXXX --role ROLE_X --voice <winner> --approve
```

Record the user's listening impressions in `production/VOICE_LIBRARY.md`, and
add recurring characters to its registry.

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
