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
| 2026-12-06 | "SCP-001-KATE" (SCP-6820 P04 M30-002, at the start of a line) | t01 read "SCP zero one KATE": one zero dropped; QC and text_match did not catch it; user heard it in the CapCut draft (V01-r21) | Spoken-only override "SCP-001-KATE"→"SCP zero zero one Kate" | t02 read the number, but the user wanted a breath after the name → override "SCP zero zero one Kate," (spoken comma only, script unchanged): t03 has a 0.56 s pause there | Yes: user approved t03 (2026-12-06) |
| 2026-12-08 | "Oh, fuck me." (P05 M32-007, O5-10, ElevenLabs) and "Wait, shit —" (P05 M36-004, Genevieve, Aryice) | Channel bleeps the swear; the TTS must leave a clean gap of the right length | Spoken-only override "Oh, fuck me."→"Oh... me.", "Wait, shit"→"Wait..." (script and subtitles keep the word, subtitles masked f***/s***); the gaps measured on the takes (0.40 s, 0.52 s) and filled with a looped tone | Yes: user approved takes 2026-12-10 and the bleeped draft V01-r28 2026-12-12 |
| 2026-12-08 | "SCP-055", "3125", "-A" (P05, several lines) | Pre-emptive under rule 5: "SCP zero five five", "thirty-one twenty-five", "A" | — | Yes: no drop, user approved all 72 takes 2026-12-10 |
| 2026-12-08 | O5-3/7/10/12 lines (P05, ElevenLabs eleven_v4, audio tags) | First takes used [panicked]/[urgent]/[nervous]; user asked whether Overseers that senior would panic; auditioned [urgent] vs [serious] | All O5 lines re-rendered with [serious] (the 7 "retake t2" lines in the digest are this restyle, not TTS faults) | Yes: user chose [serious] and approved ("P05 voice ok" 2026-12-10). Delivery lesson: rank sets composure; the fear goes into the words, not the tag |
| 2026-12-12 | "Apotheosis." (SCP-6820 P06 M38-002, one-word red note) | t01 silent (QC), as "Unbroken."/"Reptiles." | Retake (rules 1–3) | Yes: t02 voiced; user approved |
| 2026-12-12 | "(No verbal communication)", "(Incomprehensible)", "You are… (Incomprehensible)" (P06 M44, ROLE_ENTITY, ElevenLabs Branok) | Spoken-only overrides "Hhhhh...", "Hhrrhh... rrhh..." gave a human breathing and straining to growl; user: "như tiếng người thở và cố gầm gừ, nghe không có lực" | Takes replaced in the edit by a real creature roar cut from SFX-INTRO-TITLE-ROAR (−8 dB, pitched down, human voice cut out; "You are…" kept from Branok), Lo-Fi 40 + Glitchy in CapCut | Yes: user "log ok" (round v4) and V01-r33 approved 2026-12-13. A TTS voice does not make a non-verbal creature sound: use a sound effect |
| 2026-12-12 | Poem stanzas and "finally you have proven worthy of true hatred" (P06 M39, Branok [slowly]) | Pauses written as spoken-only ellipses ("finally... you have proven worthy of... true... hatred.") gave short breaks, not the long beats the user asked for | The long beats were made in the timeline: inserts cut at silences inside the take (+0.5 s before "true", +0.8 s before "hatred"); subtitles split into three cues | Yes: V01-r33 approved. Ellipses shape the delivery; length of a dramatic pause belongs to the edit |
| 2026-12-12 | "…after a long stretch of empty page, the page reports an error: another file is available, click to view." (P06 M41-004) | Voice review exposed a script fault: "page … page" heard as a slip; t02 also dropped "click to view" | Script changed (EXEMPLARS §14), t04 | Yes: user "duyệt M41-004". The spoken-only override "…available... click to view." added for t03 is now unused |
| 2026-12-13 | Pronunciation "SCP-079"→"SCP zero seven nine", added for P06 | The pronunciation table is project-wide: P04's approved takes saying "SCP-079" became STALE and the V01 build stopped | Key narrowed to "strategy with SCP-079" (only P06's line); P04 fresh again, no re-render | Yes (rule 6) |
| 2026-12-13 | "You are… disgusting…" and the poem (ROLE_ENTITY) in CapCut | Round v6 baked rasp A/B not chosen ("khàn: 0"); the user set CapCut **Distorted** (pitch 60, timbre 40) on them in r30 | `character_voice_fx.json` capcut-distorted-60-40, builder applies it | Yes: V01-r33 approved |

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
5. **SCP designations get a spoken spelling before the first render** when the
   number has leading zeros, stands alone, or opens a line: write the override
   in `voice_cast.json` (`SCP-001-KATE`→"SCP zero zero one Kate",
   `SCP-2521.`→"SCP twenty-five twenty-one."). Promoted 2026-12-06 from three
   drops in two parts: P00 "6820", P04 "SCP-2521." (alone), P04 "SCP-001-KATE"
   (one zero lost, found only in the CapCut draft). A pause right after a name
   can be made with a spoken-only comma ("Kate, is…": 0.56 s, user OK).
   Applied before rendering in P05 ("SCP-055", "3125"): no drops (2026-12-08).
6. **A pronunciation key is project-wide: check it against approved takes
   in every part before adding it** (my error, 2026-12-13). A key that matches
   text in an already approved part makes those takes STALE and stops every
   CapCut build. If the term appears elsewhere, make the key the longer phrase
   of the new line ("strategy with SCP-079"), or render the old parts with it
   only when the user asks. Check: `timeline_tool.py show` for every part
   after `cast --pronounce`.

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
