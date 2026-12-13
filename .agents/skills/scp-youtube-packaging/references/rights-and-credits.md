# Rights and credits for a YouTube upload

Read before writing, editing or checking a credit block. The rules below are
what `youtube_tool.py check/gate` enforces; the parts in *italics* are judgment
the tool cannot do for you.

## 1. Sources of truth

- `data/assets.json` is the only home of an asset's creator, licence, evidence
  and parent. A credit problem caused by missing data is fixed **there**
  (`studio.py asset --existing --creator/--site/--page-url/--credit`), using a
  recorded source (licence evidence file, `CREDITS.md`, sidecar). Never invent
  a creator.
- `CREDITS.md` keeps the Vietnamese per-source licence table and the rejected
  list for the user; its English block is history. The publishable block lives
  in `youtube.json` (`credits_block`, `pinned_comment`).

## 2. Which assets are credited

`assets_in_video()`: every asset not `rejected`/`candidate`/`missing` that has a
`use` or is detected in the build (asset id or file name in
`tools/capcut/scpXXXX_*.py`, `cards.py`, `rednote.py`; same bytes or id-prefixed
name in the CapCut draft named by `spans.json`), plus every parent of an
included derived asset, minus user-confirmed exclusions. Over-crediting is
safe; under-crediting is not. *Things the edit uses that were never registered
(e.g. a wiki diagram rebuilt as cards) stay in the block from `CREDITS.md`; the
checker does not remove extras.*

## 3. Rules by licence

| Kind (tool) | Applies to | Required in the description block |
|---|---|---|
| Source work | the SCP article | title, every author, article URL, `CC BY-SA 3.0`, licence URL, and the share-alike line `This video and its narration script are released under CC BY-SA 3.0 (third-party music and sound effects remain under their own licenses).` |
| `by-sa` | SCP Wiki images/clips, logo | each creator's name (from `source.creator`, parents followed) and `CC BY-SA x.x`; if the creator is only "SCP Wiki", the page id (`scp-5382`) instead. *Say it was modified (cropped, recoloured, animated, composited).* |
| `by` | e.g. Commons CC BY 4.0 | creator, `CC BY x.x`, licence link, and that it was modified |
| `generated` | AI images | the sentence `Some illustrations are AI-generated…` |
| voice cast exists | AI voices | a line saying narration/voices are synthetic (AI) |
| `site-credit` / `unverified` | TiengDong.com and similar | site named (warning if missing); an **unverified** licence needs the user's risk acceptance (`risk --user-said`), else the gate waits |
| `free` | Pexels, Mixkit, YouTube Audio Library, CC0, public domain | nothing required; credit anyway in short form |

Chains: a derivative of a derivative credits every layer (e.g. `Erasure.jpg`:
three authors ← OccultistMave CC BY-SA ← Paxson Woelber CC BY 2.0 with the
photo title).

*Spoilers: attribution needs author, licence and link, not the title of every
work. When a work's title would reveal what the brief hides (e.g. "the SCP-682
image"), credit its author and licence without the title, and list it as a
creator decision.*

## 4. Placement and limits (user decision 2026-12-13, option A)

- Description: compact block grouped by source, holding every required
  attribution. Description total ≤5,000 characters including chapters; no
  `<` or `>`; no placeholders (`TODO`, `[LINK]`).
- Pinned comment: full per-file list (≤10,000 characters). It is a courtesy
  copy; nothing required may live only there.
- Do not shorten an author list or drop a licence to save space; shorten the
  descriptive words instead.

## 5. Monetized channel

- CC BY-SA 3.0 allows commercial use; the share-alike line is the condition.
- Mixkit SFX licence: free in YouTube videos; never register Mixkit sounds in
  Content ID.
- YouTube Audio Library tracks: as recorded per track in `CREDITS.md`.
- TiengDong.com has no explicit licence: user accepted the risk for SCP-6820
  V01 on 2026-12-13 ("3. Có (Chấp nhận rủi ro)"). Fallback on a Content ID
  claim: replace with Mixkit, as `CREDITS.md` notes. *Acceptance is per video;
  ask again for a new video unless the user makes it a standing rule.*
- CapCut effects: export from a CapCut plan without watermark/Pro locks; check
  the exported frames, not the editor.

## 6. YouTube "altered or synthetic content"

Disclosure is required for realistic content a viewer could mistake for real
(real people saying things, altered real events/places, realistic scenes that
did not happen). This channel's photoreal AI illustrations and synthetic voices
of fictional characters are fiction, but photoreal. Propose **Yes** unless the
user decides otherwise; record their words. Official help (read 2026-11-29 for
the sister project): https://support.google.com/youtube/answer/14328491
