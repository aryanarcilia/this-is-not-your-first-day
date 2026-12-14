# Subtitle translation protocol

## 0. What a subtitle is here

The viewer hears English narration and dialogue and reads the subtitle at the
same time. The subtitle is the story told again, briefly, in their language. It
is not a transcript to be decoded. Three consequences:

- **Meaning before words.** Render what the sentence does in the scene (warns,
  defines, mocks, threatens), then its words.
- **One read.** The cue disappears in 1–5 s. Anything the reader must reread
  (an unclear subject, a calque, a word split across lines) is an error.
- **Sync.** A name, number or speaker's line appears while it is heard. Within a
  sentence spanning cues, word order may move; across sentences it does not.

## 1. Preparation (once per episode and language)

1. **The SCP's own branch translation first (user, 2026-12-14).** Open the
   English article on scp-wiki and follow its "In other languages" list (or the
   branch URL `<branch>/scp-XXXX`) for each target language. If the branch has
   translated this SCP, it is the reference: take its title, terms, footnote
   tokens, document lines (e.g. on-screen texts like SCP-001-KATE), forms of
   address and how the Foundation is named and referred to, so our subtitle
   reads close to the page the viewer can find. Record the URL and translator
   in GLOSSARY.md. Exceptions, each noted in GLOSSARY.md: code names spoken in
   English in the audio and shown on screen (ANTIKILL, OVERKILL, PH-GOS) stay
   as heard; a branch register that does not suit the audience (es-ES
   *vosotros* for a Latin American reader) is replaced by ours; a branch
   mistranslation is not copied. Our narration lines are still translated from
   our English, not copied from the branch (CC BY-SA, own credit).
2. **Branch terminology.** For terms the article does not cover, check the
   branch's core pages (SCP-682, SCP-055, the branch glossary):
   vi `scp-vn.wikidot.com`, es `lafundacionscp.wikidot.com`, fr
   `fondationscp.wikidot.com`, pt-BR `scp-pt-br.wikidot.com`. Take terms
   (names of departments, sites, classes, devices).
3. **Decide and record in GLOSSARY.md** for each language:
   - terms (branch term if it exists and is clear to a general viewer; otherwise
     a plain rendering, noted);
   - what stays English: object classes (Keter, Thaumiel…), code names shown on
     screen (ANTIKILL, OVERKILL, AKF-A, PH-GOS), SCP numbers, `███`;
   - **form-of-address table**: every speaking pair, who uses which pronoun or
     title (vi: ngài/cô/anh/bà/tôi/mày/ta–các ngươi; es: usted/tú; fr: vous/tu;
     pt-BR: o senhor/a senhora/você). Decide from rank and relationship in the
     source; keep it for the whole episode;
   - narrator stance: how the narrator addresses the viewer (vi `ta`, es/pt/fr
     impersonal or `nosotros/nós/nous` as the English `we`).

## 2. Drafting from meaning

For every English sentence (not cue):

1. Read it in its scene. Ask: what happens, who acts, what does the narrator
   want the viewer to notice?
2. Close the English. Write the sentence the way a native narrator of a horror
   documentary would say it to a listener.
3. Back-translation test: if a phrase only makes sense to someone who can guess
   the English (`điều bất khả` ← *the impossible*; `sau đó` ← *after one*;
   `sự tồn tại đồng thuận` ← *consensus existence*), rewrite it.
4. Fit it onto the cues: split at a natural pause; keep a speaker's name, a
   number, a date and a quoted word in the cue where it is heard.

Calque families to hunt in every language:

- elliptical English referents kept elliptical (`or after one`, `the one we
  know`, `that`/`it` pointing two sentences back): name the thing;
- English abstract subject that acts (`the description identifies`, `the file
  takes us back`): keep it only when the document really is the actor in the
  scene; otherwise use the natural target pattern;
- `the impossible`, `the unknown`, adjective-as-noun: say what is meant (the
  thing that cannot be contained);
- passive where the target language names the actor;
- English punctuation rhythm (semicolon chains, `—` asides) copied into a
  language that uses commas or a new sentence;
- set phrases word by word (`keep in mind`, `in its own right`, `at all`);
- false friends (fr `éventuellement`, es `eventualmente`, pt `pretender`).

## 3. Condensation and reading speed

- Target 17 characters per second (Netflix interlingual adult, all four
  languages). The English narration of this channel is dense (about half of
  its cues exceed 17 cps), so the working rule is: **a translated cue is not
  longer than its English cue**, and never more than 20 % longer.
- Cut in this order: fillers and discourse markers that the voice already
  carries (`well`, `so`, `now`), repeated subjects, redundant qualifiers,
  restated names the viewer just heard. Never cut: a plot fact, a number, a
  term, the speaker's attitude, a type 1 line's force.
- Shorter synonyms and verbs over noun phrases (vi `xóa` over `thực hiện việc
  xóa bỏ`; fr `pour` over `afin de`).

## 4. Segmentation and line breaks

- One line when it fits (≤ 42). Two lines at most; bottom-heavy when possible.
- Break after punctuation, before a conjunction or preposition. Never between
  article and noun, noun and adjective, auxiliary/negation and verb,
  preposition and its object, first and last name, or inside a Vietnamese
  multi-syllable word (`quản | thúc`).
- Mark the break with `|` in the translation. The tool's fallback break avoids
  the commonest errors but cannot see Vietnamese words.
- Across cues: end a cue at a clause or phrase boundary where the English does;
  no ellipsis when a sentence simply continues into the next cue
  (ellipsis `…` only for a real pause or interruption).

## 5. FAR review (Pedersen 2017, adapted)

Score errors per cue on the sample; total points ÷ cues in the sample.

| Area | Error | Minor | Standard | Serious |
|---|---|---|---|---|
| F – functional equivalence | semantic (meaning) | 0.5 lexical/term slip, no plot effect | 1 wrong meaning in the cue, plot still followable | 2 cue meaning lost or reversed, or misleads beyond the cue |
| | stylistic (register, address, tone) | 0.25 | 0.5 | 1 |
| A – acceptability | grammar | 0.25 | 0.5 | 1 |
| | spelling/punctuation norm | 0.25 | 0.5 | 1 |
| | idiomaticity (translationese, unnatural collocation, garden path) | 0.25 | 0.5 | 1 |
| R – readability | segmentation (break inside a phrase: line 0.25, across cues 0.5) | 0.25 | 0.5 | 1 |
| | reading speed (17–20 cps 0.25; > 20 cps and longer than the English 0.5) | 0.25 | 0.5 | 1 |
| | line length / > 2 lines | – | 0.5 | 1 |

House threshold (ours, not from the paper): **≤ 0.15 points per cue and no
serious error** for `ready`; > 0.4 per cue means the track must be redone, not
patched. The penalty values follow Pedersen's defaults (0.25 / 0.5 / 1, semantic
0.5 / 1 / 2).

## 6. Audit file (`<VIDEO>.<lang>.review.md`)

- Files read; branch pages used for terms.
- Form-of-address table and narrator stance used.
- One row per pass (§2 back-translation, referent test, terminology/register,
  §3 condensation, §4 segmentation) with the count of changes and 2 before →
  after examples, or "không thấy lỗi" with what was checked.
- FAR table: sample cues, errors by area and severity, points per cue, before
  and after.
- Tool stats before/after (`check` → stats).
- Known limits (e.g. not reviewed by a native speaker).

## 7. First-read referent test

For every pronoun or broad noun (`it`, `this`, `the thing`, vi `nó`, `điều đó`,
es `esto`, fr `cela`): can a reader seeing this cue once tell what it points
to? If the answer needs the previous cue's text, which is already gone, name
the thing (`the Foundation`, `the weapon`, `6820-A`).
