# TTS notes: how the narrator voice handles real lines

Voice: NARRATOR `orbit` (stable Aryice/voice-gateway voice; see
`production/SCP-XXXX/data/voice_cast.json`). Add an entry after every voice
review (skill §4.5). Observations, not guesses.

| Date | Line (as written) | What happened | Fix | Worked? |
|---|---|---|---|---|
| 2026-12-02 | "SCP-6820: Termination Attempt." (SCP-6820 P00, its own short sentence) | Takes t01–t03 dropped the number "6820" | Per-phrase pronunciation "SCP sixty-eight twenty. Termination Attempt." in voice_cast.json; longer pause before the line (1.34 s instead of 0.83 s) | Yes, take t04 read the number; user confirmed |
| 2026-12-02 | "Reptiles." (SCP-6820 P02 M16-010, a one-word line) | t01 came back **silent** (0.64 s, −55.6 dB) while the gateway reported text_match 1.0; user heard nothing | Retake (t02) | Yes: t02 has audio (0.44 s voiced, −25.5 dB); user approved 2026-12-02 |

| 2026-12-02 | Colons inside narrator lines, e.g. "Its first job: read the universe." (P02 M13-003/004/005/006/011) | orbit paused naturally at the colon | None needed | Yes; user approved all five |
| 2026-12-02 | "The master paratechnician, Placeholder, M.D., Ph.D." (P01 M05-002) | User: titles are for reading, not speaking | Phrase pronunciation "…, Placeholder." (written form kept in script/subtitles) | Yes, t03 approved |

| 2026-12-04 | "Anguish." and "Despair." (SCP-6820 P03 M22-007, M24-009, one-word note lines) | t01 **and** t02 came back silent (max −47 dB) while text_match was 1.0; "Suffer.", "Witness.", "Mutual." rendered fine on t01 | Spoken-only override in voice_cast.json pronunciations: "Anguish."→"Anguish...", "Despair."→"Despair..." (script and subtitle unchanged) | Yes: t03 both voiced (peak −3/−4 dB); user approved 2026-12-04 |
| 2026-12-04 | "RAGE-STATE" in caps (P03, several lines) | Pre-emptive: pronunciation "RAGE-STATE"→"rage state", "RAGE-STATE EVENT"→"rage state event" | — | Yes: user approved all P03 takes 2026-12-04 |
| 2026-12-04 | "PH-GOS" (P03, the Pan-Human GOC designation) | Pre-emptive: pronunciation "PH-GOS"→"P.H. Goss" so the letters are not read as one word | — | Yes: takes approved 2026-12-04 (recorded in the catch-up run 2026-12-05) |
| 2026-12-05 | "Invariable." and "Unbroken." (SCP-6820 P04 M25-011, M29-010, one-word note lines) | t01 of both **silent** (QC, text_match 1.0); "Invariable." voiced on t02; "Unbroken." silent again on t02. "Vain.", "Unwelcome.", "Reunion.", "Abhorrent." voiced on t01 | Retake; then the spoken-only ellipsis override "Unbroken."→"Unbroken..." (rule 3) | Yes: user approved (2026-12-05) |
| 2026-12-05 | "Count them. Two. Five. Two. One. SCP-2521." (P04 M26-002, a counted list at the end of a line) | t01 dropped "Two. One" and rushed; t02 (override "Two... Five... Two... One...") dropped "Count them" | t03 same override; t04 override "Count them... Two... Five..." on the whole phrase. Note: overlapping pronunciation keys apply in insertion order, so a shorter older key blocks a longer new one (neutralised by mapping it to itself) | t04 words OK (user), but no pause before "SCP-2521": t05 (extra "......") gave 0.17 s, t06 (line break) rushed the numbers. Punctuation does not control that pause → user chose to split "SCP-2521." into its own line (timeline gap 0.42 s). The lone "SCP-2521." line dropped the number twice (0.55 s, 0.3 s voiced) → spoken override "SCP twenty-five twenty-one." (t03, 1.34 s voiced) | Yes: user approved t07 + t03 ("M26 ok", 2026-12-05) |
| 2026-12-05 | P04 M27-011, one 16 s line of five short sentences ("They aim again. Further still. …") | User: rushed, words run together | Script split into 4 lines (user approved); the timeline gap between lines gives the breath | Yes: user approved all 4 (2026-12-05) |
| 2026-12-03 | P02 M15-003 "Eight months were planned for the digging. The whole project took fifteen years. …" | t01 failed at the gateway: `422 TEXT_MISMATCH` (similarity 0.00), no audio kept | Plain retake, same text | Yes: t02 text_match 1.0, user approved. A gateway failure is not a text problem; retry before editing the line |

## Rules learned (user, 2026-12-02)

1. **The gateway's `text_match` is not an audio check.** It said 1.0 for a silent
   take. `voice_tool.py synth` now runs `audio_qc` on every WAV (voiced time vs
   the time the words need, overall level) and prints `QC SILENT/SHORT … retake`;
   `voice_tool.py qc` re-checks existing takes; `report` lists them; bulk
   approval refuses them.
2. **Very short lines (≤ 3 words) and lines with numbers are listen-first.**
   P00 dropped "6820" in a short line; P02 "Reptiles." came back silent. After
   every batch: retake any `silent`/`short` take at once, and put every
   `very_short` and `number` line at the top of the user's listening list.
3. **If a one-word or very short line fails twice**, first try a spoken-only trailing ellipsis override ("Word."→"Word...", worked on P03, 2026-12-04); if that also fails, propose to the user (script
   edit) attaching it to the previous sentence in the same line, so the TTS gets
   context ("…one class of animal. Reptiles."); keep the dramatic pause with the
   full stop.
4. Thresholds (from SCP-6820 approved takes, voiced/expected 0.43–1.0, median
   ~0.7): `short` < 0.35. A number dropped inside a long line is NOT caught by
   the check; numbers still need ears.

## Test items (not yet observed on orbit)

These come from S6 and vendor advice. Test them before relying on them, and
record the result above.

- ~~Colons inside a sentence~~: tested 2026-12-02 on orbit, fine (see table).
  Keep using them sparingly; S6's warning stays for other voices.
- **Long dashes** (— in narration). Same check.
- **One-word sentences** ("Reptiles.", "Hatred."). Check that orbit gives them
  weight rather than clipping them.
- **Quoted words** ("Self-explanatory.") in narration. Check that the voice
  does not read them flatter than the surrounding line.
