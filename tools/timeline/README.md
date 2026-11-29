# Timeline, assembled voice and subtitles (`timeline_tool.py`)

Added 2026-11-28. Data contract: `.agents/skills/scp-studio-data/SKILL.md`.
Workflow: `scp-voice-producer` skill, step 6.

```sh
python3 tools/timeline/timeline_tool.py build --episode SCP-XXXX --part 1             # needs a WAV take for every line
python3 tools/timeline/timeline_tool.py build --episode SCP-XXXX --part 1 --estimate  # provisional, before/while rendering
python3 tools/timeline/timeline_tool.py show  --episode SCP-XXXX --part 1             # says STALE when takes changed
```

## Outputs

| File | Use |
|---|---|
| `voice/assembled/partNN.wav` | One continuous voice track for the part. It contains the chosen (else latest current) take of every line, trimmed of the take's own leading/trailing silence, joined with the planned gaps. It is not written with `--estimate`. |
| `subtitles/partNN.en.srt` | English subtitles in the same timebase as the assembled WAV |
| `subtitles/partNN.map.md` | Time-coded table: scene, line ID, role, text, and the images/sounds/assets linked to that line. Use it to place pictures against the voice. |
| `data/timeline/partNN.json` | Everything above as data: line start/end, speech span, gaps, cues, settings, `inputs_hash` |

## Timing method (decided 2026-11-28: no extra software)

1. **Line level (exact).** Each take's real duration comes from its WAV.
   The take's leading and trailing silence is trimmed (pads of 0.05 s and
   0.12 s are kept; Aryice adds about 0.8 s at the end). The gaps are then
   added:

   | Gap | Length |
   |---|---|
   | Same speaker | 0.30 s |
   | Speaker change | 0.45 s |
   | Scene change | 1.20 s |
   | `[AUDIO_SCENE ID: … N s …]` | N s, reserved before the scene's first line |

2. **Inside a line ("proportional+pauses").** The text is split into cues:
   - sentences first, then near-equal parts at good break points (after
     punctuation, before "which/and/as…");
   - never after "the/of/to…", never inside a spoken number.

   Cue times are spread by spoken-character weight. Each boundary then
   snaps to the centre of a real pause found in the take audio, if one lies
   within 0.7 s.

3. **Cue rules:**
   - at most 2 lines of 42 characters;
   - at least 0.8 s on screen, and a 0.08 s gap between cues;
   - a warning when a cue reads faster than 21 chars/s or lasts longer than 7 s.

Display rules (user decisions 2026-11-28):
- English only.
- Redactions show as `█████`.
- On a speaker change, a dialogue role's first cue is prefixed with
  `NAME: `. The name comes from `display_name` in the cast
  (`voice_tool.py cast --display-name`), otherwise from the role ID. The
  narrator gets no label.

Possible upgrade (not installed): word-level timing with whisper.cpp
(`brew install whisper-cpp` plus the `base.en` model, about 140 MB, offline).
It would replace step 2 only. The text always comes from the script, never
from speech recognition.

## Editing notes

- Import the assembled WAV and the SRT together, starting at the same point
  of the timeline, and they stay in sync. If you move or cut voice clips, the
  SRT no longer matches. Rebuild it instead: change the gaps with the
  `--gap-*` options, or change the takes.
- The redaction sting should be **laid over** the pause at the `█████` point,
  not inserted. Inserting it shifts everything after it.
- **Not verified:** whether the installed CapCut (9.8) can import an `.srt`
  file under Captions. Check it in the app. YouTube Studio accepts the SRT
  directly at upload, either as a captions track or as the source for burnt-in
  text.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_timeline_tool.py'`.
