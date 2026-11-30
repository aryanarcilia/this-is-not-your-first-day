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
| `voice/assembled/stems/partNN/partNN.<ROLE>.wav` | One track per speaking role, as long as the assembled WAV and silent elsewhere. Stacked at the same start point they equal the assembled WAV. Used to apply a CapCut voice effect to one role. Written on every non-estimate build. |
| `voice/assembled/lines/partNN/<LINE>.wav` | Each redacted line as it sounds in the assembled track, played by Studio during review. Not written with `--estimate`. |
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

## Redaction noise (`redaction.py`, added 2026-11-30)

1. `studio.py sync-script` turns `[REDACTION SFX]` into the spoken placeholder
   "redacted" (suffixes stay attached: "redacted's"). The voice therefore
   leaves a natural slot. `text_marked` and the subtitles keep the redaction.
2. At build time whisper.cpp finds each placeholder in the take, the cut points
   move to the nearest quiet dip in the audio, and the cut is replaced by
   0.08 s silence + the fixed noise + 0.08 s silence. Raw takes are not changed.
3. The noise is in the assembled WAV and in its own stem
   `partNN.REDACTION.wav`; role stems are silent there, so a CapCut voice
   effect never changes it. Subtitle times include the new lengths.
4. `data/timeline/partNN.json` records each position (`lines[].redactions`).
   A cut with no quiet dip, or on a hyphenated word, is reported as
   `CHECK BY EAR`. A take where whisper hears a different number of
   placeholders stops the build. The cut rules were tuned on three sample takes
   (five redactions): listen to every redaction after a build.

**A wrong cut** (a "re" or "ted" left audible) happens when the voice runs the
placeholder into the next word. Fix it by hand, then rebuild; the setting
belongs to that take only:

```sh
python3 tools/timeline/redaction.py set-cuts --episode SCP-XXXX --line P01-M05-012 --cuts 5.94-7.00
```

The noise is the derived asset `SFX-REDACTION-CUT`, one per episode:

```sh
python3 tools/timeline/redaction.py prepare-noise --episode SCP-XXXX [--source SFX-REDACTION] [--length 0.5]
python3 tools/timeline/redaction.py apply --episode SCP-XXXX --in take.wav --out preview.wav
```

whisper.cpp v1.9.6 is built from source (Homebrew would have compiled 35
dependencies on this Intel Mac) in `~/.local/share/scp-tools/whisper/`: binary
`build/bin/whisper-cli`, model `models/ggml-base.en.bin` (offline).
`SCP_WHISPER_DIR` overrides the folder. It only locates the placeholder; text
always comes from the script.

## Editing notes

- Use **either** the assembled WAV (no per-role effects) **or** all the stems
  (one track each, all starting at 00:00), never both, or the voice doubles.
- A rebuild overwrites the stems in place. A CapCut effect or processed export
  made from an older stem does not update itself: re-check the changed role.
- Import the assembled WAV and the SRT together, starting at the same point
  of the timeline, and they stay in sync. If you move or cut voice clips, the
  SRT no longer matches. Rebuild it instead: change the gaps with the
  `--gap-*` options, or change the takes.
- The redaction noise is already in the audio. Do not add a second sting.
- **Not verified:** whether the installed CapCut (9.8) can import an `.srt`
  file under Captions. Check it in the app. YouTube Studio accepts the SRT
  directly at upload, either as a captions track or as the source for burnt-in
  text.

Tests: `python3 -m unittest discover -s tools/tests -p 'test_timeline_tool.py'`.
