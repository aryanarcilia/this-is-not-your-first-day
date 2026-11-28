# Supplied corpus register

Status: 2026-11-28. Inventory boundary is the supplied `NotThatThing/SCP`
root, not all of `NotThatThing`. Archive contains 43 text-bearing files:
34 DOCX, 6 TXT, 2 MD and 1 HTML. The source index has paths, IDs and extracted
unit counts. See `READ_LEDGER.json` for per-file read ranges and `episodes/`
for source-specific analysis.

## Read and media status

Ledger totals: **41 full-text read, 1 partial, 1 empty**.
These are file counts, not video or unique-episode counts. No rendered video
or audio has been fully watched/listened to in this audit. Exception (2026-11-28): the INTRO segments of four rendered videos (SCP-6747, Department of Deletions 0:00-0:35, SCP-6659 0:00-0:50, SCP-6488 1:13-2:05) were measured (frames, cuts, loudness, spectrum, phrase timing) and their CapCut drafts read; see `../analysis/INTRO_REFERENCE_REVIEW.md`. This is segment-level signal analysis, not a full watch/listen of any episode. Media inventory
contains 1,322 MP3, 107 MP4, 33 MOV and 33 ZIP files; this is inventory only,
not playback, rights review, or completeness validation.

Statuses: `not_fully_read` = inventory/extraction only; `partial` = selected
ranges; `read_full_text` = all extracted source text covered, independently
or through exact-match plus review of every changed span; `empty` = no
substantive body; `av_reviewed` = full rendered work actually inspected.
Text read never implies AV review or that a draft is final.

## Presentation families (working classifications)

Classification axes are independent: presentation form, continuity, and
production/source version. “Individual” does not mean canonically isolated.

| Family/title | Archived text sources | Read status / evidence route |
|---|---|---|
| Antimemetics intro / SCP-055 | `Introductory Antimemetics/Script.docx`; `SCP-055/Mã vật thể.docx` | See `episodes/ANTIMEMETICS.md`; check ledger per-file |
| SCP-3125 / CASE COLOURLESS GREEN | 3 DOCX, 2 TXT, 1 HTML | Multiple script/reading/translation/source layers; HTML only partial. See Antimemetics dossier and ledger |
| Wild Light; Ojai; Fresh Hell | 2 DOCX; 1 DOCX; 1 DOCX | Connected-story hypothesis; dependency/order verification remains separate from script read. Antimemetics dossier |
| Your Last First Day | 1 DOCX; intro, source and 2 translation TXT | English source and supplied translations read; translation variants are not canon. Antimemetics dossier |
| SCP-6768 / Department of Deletion | 3 DOCX including reading and article | Standalone presentation hypothesis; dossier in `episodes/INDIVIDUAL_AND_SPECIAL_FORMS.md` |
| SCP-3211 | 3 DOCX, one nested under Voice/source path | Special-form candidate; distinguish nested source from adaptations |
| SCP-3393; SCP-6061 | 1 DOCX each | Individual presentation candidates; see individual dossier |
| SCP-5555 | 2 DOCX (main and reading) | Multi-part narrative/version differences; see individual dossier |
| SCP-6183 | 2 house-script DOCX + 1 community explanation DOCX | Admonition candidate; explanation explicitly secondary, see `episodes/ADMONITION.md` |
| SCP-6488 | 2 house-script DOCX + EN/VI community explanations (2 files) | Distinguish scripts, translation duplicates and community analysis; Admonition dossier |
| SCP-6659 | 1 DOCX | Admonition candidate; user-supplied dialogue/voice example is production direction |
| SCP-6747 | intro + main, backup and reading DOCX | Admonition candidate; main/backup near-identical, reading materially reorders a reveal |
| “Unforgettable, That's What You Are” | 1 DOCX | Form/continuity not yet resolved |
| SCP-BLANK-J | No loose text found; media/ZIP inventory only | Gap: no claim about episode content/style |

The family labels above are useful routing hypotheses, not a completed canon
dependency graph or publication chronology. Consult the source dossiers before
transferring a technique between families.

## Other roots and exclusions

`NotThatThing/Don't looking at the sky/` has a rendered video, subtitle image
and named/numbered MP3s but no script found in filename inventory.
`NotThatThing/Story/` has a separate horror-story MP4. Neither is confirmed
in scope for the SCP channel audit. The rest of the parent tree is not
certified exhaustively inventoried.

## Archive caveats

- Originals are copied under `originals/`; `units/` and `source-text/` are
  extraction derivatives, not layout-faithful. Tables, text boxes, tracked
  changes and embedded media may need independent inspection.
- One CASE COLOURLESS GREEN `Script.docx` is empty/placeholder; do not treat
  it as a missing chapter recovered from other variants.
- Comparison reports in `comparisons/` are generated diffs. Only explicitly
  documented semantic review establishes what a change means.
- Read status, version identity and final-cut identity are separate facts.
- Community explainers aid research but are not channel-style evidence or
  primary canon. Check attributed author comments against their actual source.
