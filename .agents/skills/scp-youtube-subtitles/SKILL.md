---
name: scp-youtube-subtitles
description: Translate a finished SCP video's English subtitles, title and description into the channel's extra YouTube languages (default es, pt-BR, fr, vi) - one translation file per language bound to the English SRT's sha256, same cues and timings, wrapped to two lines of at most 42 characters, an episode glossary for Foundation terms, translated title, intro and chapter names with the English credit block kept verbatim, then checks shown on the Studio YouTube page and copied into the uploader handoff. Runs automatically for every video once its title pair is selected and its English SRT is final (between scp-youtube-packaging and scp-youtube-upload-handoff); also when the user says "phụ đề", "sub", "dịch sub", "ngôn ngữ khác", "dịch title", "dịch mô tả", "localize". The assistant translates the full text itself, with the craft and FAR review of scp-subtitle-translation; no user review gate. Never uploads.
---

# SCP YouTube Subtitles and Localized Metadata

User decisions 2026-12-13:
- Extra languages, **default for every video**: `es`, `pt-BR`, `fr`, `vi`.
  Add or remove a language only when the user asks.
- The assistant translates **everything in full** (subtitles, title,
  description). The user does not review translations ("dịch ngược ra tiếng
  việt thì cũng k có ý nghĩa"), so do not ask for a review and do not make a
  back-translation.
- Title and description are translated. The **credit block stays in English**,
  verbatim: licence attribution is not translated.
- Do it automatically for each new video. It is not an approval gate.

User decision 2026-12-14: the v1 Vietnamese track was rejected as "thô"
(word-for-word). **How to translate and how to check quality is owned by
`../scp-subtitle-translation/SKILL.md`** (read it and its `references/`
before step 3): sentence-by-sentence translation from meaning, condensation
to 17 cps, manual line breaks (vi), branch-wiki terminology, FAR review and a
`<VIDEO>.<lang>.review.md` audit per language. This skill owns the files,
tools, metadata and handoff. If the user sends corrected lines, record them in
that skill's language file, then fix every similar cue.

Read `../scp-youtube-packaging/SKILL.md` first. Packaging owns the English
title, description, credits and the gate. The handoff skill copies this
skill's output into the uploader's package.

## When

1. Start once **both** of these hold:
   - the English SRT `production/SCP-XXXX/subtitles/<VIDEO>.en.srt` is final
     (built from the approved CapCut draft);
   - the user has selected a title + thumbnail pair (`package.status` is
     `selected`).
2. Finish before `youtube_tool.py handoff`.
3. If the handoff was already written, regenerate it afterwards.

If the English SRT changes later:
- `build` refuses, because the sha no longer matches;
- re-extract, re-translate only the cues that changed, then set the new sha.

If the English title or description changes, update every language's
`localize` file.

## Files (`production/SCP-XXXX/subtitles/`)

| File | Content |
|---|---|
| `<VIDEO>.cues.json` | `extract`: English cues (n, start_s, end_s, text) to translate from |
| `GLOSSARY.md` | Per episode: Foundation terms per language, plus terms kept as they are |
| `<VIDEO>.<lang>.json` | `{"lang", "source_sha256", "glossary", "method_vi", "cues": [text, …]}`, one text per English cue, in order |
| `<VIDEO>.<lang>.srt` | `build`: same cue numbers and timings as English, text wrapped by the tool |

Localized title and description live in `data/youtube.json` →
`videos.<VIDEO>.localizations.<lang>`. They are written only with
`youtube_tool.py localize`.

## Steps

1. **Extract** the English cues:
   `python3 tools/youtube/subtitles_tool.py extract --episode SCP-XXXX --video V01`
2. **Glossary.**
   - Write `GLOSSARY.md` before translating. Reuse the previous episode's
     glossary for shared terms: Foundation, Site-NN, containment, O5 Council,
     Overseer, MTF, amnestic, Keter/Euclid/Safe, antimeme, the Noosphere…
   - Keep these unchanged: object classes, SCP numbers, code names (OVERKILL,
     ANTIKILL…), speaker labels (`GEARS:`, `O5-3:`), `███`.
   - Keep the series mark `[SERIES]` and the event names the file shows in
     English (e.g. RAGE-STATE EVENT).
3. **Translate** per `../scp-subtitle-translation/SKILL.md` (process,
   quality gate, FAR, audit file) in chunks of about 150 cues per language
   (TSV `n<TAB>text` in the scratchpad), then merge into `<VIDEO>.<lang>.json`,
   with the English SRT's sha in `source_sha256`. Minimum rules:
   - one translated text per English cue. A sentence split across cues stays
     split at the same point, so the text stays in sync with the voice;
   - meaning and tone first. Keep the file's dry document register, the
     narrator's rhythm, and the type 1 dialogue's force and form of address;
   - keep profanity censored as in the English (`f***` → `j***r`, `p*****`,
     `đ*t`…);
   - write years and dates as digits in the target language
     (`7 de enero de 2022`);
   - red footnote words and on-screen file words are translated;
   - a translated cue is not longer than its English cue (at most +20 %);
     target 17 characters per second. The tool wraps to at most 2 lines of
     42 characters; `|` in the text is a manual line break (required for vi).
   - after build, score FAR: `subtitles_tool.py far --episode SCP-XXXX --video V01 --lang vi --label v1`
     (sample and manual errors in `<VIDEO>.<lang>.far.json`).
4. **Build and check**:
   - `subtitles_tool.py build --episode SCP-XXXX --lang es --lang pt-BR --lang fr --lang vi`
   - then `check`;
   - required: no problems (cue count, timing, sha, lines over 42 characters);
   - "đọc nhanh > 20 ký tự/giây" is a **warning only**. The English master
     already has some, and translations run longer. Shorten only the
     extreme cues;
   - record the count in the report.
5. **Title and description.** Write one JSON per language:
   `{"title", "description_intro", "chapters_heading", "chapter_labels", "credits_heading", "method_vi"}`.
   - **Title.** Same form as English. Keep `[SERIES] SCP-XXXX:` and translate
     only the official name, using the glossary.
     - Example: `[ADMONITION] SCP-6820: Intento de Terminación`.
     - French puts a space before the colon.
   - **description_intro.** Translate the English description. Mention the
     English name in quotation marks once. Add one line saying the audio is
     in English and the subtitles were translated with AI help. Keep the
     "fiction, nothing is real" line.
   - **chapter_labels.** Same count and order as the English chapters. The
     tool fills in the same times.
   - **credits_heading.** One line saying the credits stay in English. The
     tool appends the English credit block verbatim.
   - Record each language:
     `youtube_tool.py localize --episode SCP-XXXX --video V01 --lang es --file es.json --status ready`
6. **Check.**
   - `youtube_tool.py check` shows a `lang-<code>` line per language: title
     ≤100, description ≤5000, no `< >`, chapter count, subtitle check.
   - Failures must be fixed. Reading-speed warnings may stay.
   - Run `studio.py validate`.
7. **Handoff.** `youtube_tool.py handoff`:
   - copies `SCP-XXXX-V01.<lang>.srt`;
   - adds a title box and a description box per language;
   - adds the "Phụ đề → Thêm ngôn ngữ" step.

   If a ZIP was made earlier, it is now stale: tell the user to compress again.

## What the uploader does (written in the handoff)

YouTube Studio → the video → **Phụ đề** → **Thêm ngôn ngữ** (Spanish,
French, Portuguese (Brazil), Vietnamese). On each language row:
- "Tiêu đề và nội dung mô tả" → paste that language's title and
  description → Xuất bản.
- "Phụ đề" → Tải tệp lên → "Có thời gian" → the `.<lang>.srt` file.

Tags are not localized. The thumbnail is shared by all languages.

## Report to the user (Vietnamese)

- languages done;
- subtitle cue count;
- reading-speed warnings: count, with the English baseline for comparison;
- clickable paths to each SRT and to `GLOSSARY.md`;
- whether the handoff was regenerated (and the ZIP stale);
- what the uploader does.

Do not paste translated text into chat. Studio's YouTube page has a
"Ngôn ngữ khác" card with copy boxes.

## Limits

- The translation is machine-assisted and self-reviewed (FAR). Terms come
  from the SCP branch wikis, but no native speaker has checked es/fr/pt-BR.
  Say so once in the report; the description line already discloses it.
- Never upload, publish, or call a translation gateway or API without the
  user's approval. The assistant translates in the conversation.
