# Process and Reality (1929): plan

## The book

Alfred North Whitehead, *Process and Reality: An Essay in Cosmology*. The Gifford Lectures delivered in the University
of Edinburgh during the session 1927–28. Published October 1929 by Macmillan, New York, and in the same year by the
Cambridge University Press in England, from separate typesettings with different pagination (Macmillan xii + 547 pp.;
Cambridge xxiii + 509 pp.).

The 1929 printings are notoriously faulty. The 1978 "corrected edition" (Free Press, ed. David Ray Griffin and Donald
W. Sherburne) lists over 700 corrections, about 350 of them places where the two 1929 editions disagree. That edition
is in copyright as an edition (1978) and is **not** used as a source. Its editorial apparatus, pagination and wording
are not copied. The Anamnesis Edition corrects obvious misprints on its own authority, listing each one, and prints
Whitehead's own corrigenda slip.

## Edition and scans

- **Primary scan:** Internet Archive `processrealityes00whit_1`, Princeton Theological Seminary Library. Macmillan,
  New York; "Cambridge, England: at the University Press", 1929; "Published October, 1929. Set up by Brown Brothers
  Linotypers. Printed … by the Cornwall Press": the first printing. Colour, 360 ppi, with the Archive's hOCR and full
  page images. `tools/check_scan_edges.py`: 1 of 1,050 page sides flagged (a front leaf): ok. Full left and right body
  pages (pp. 107–108) checked at reading size: margins complete.
- It includes the printed **Corrigenda** leaf (p. 547, listed in the contents): Whitehead's explanatory paragraph for
  p. 459 and the note on Condition vii, p. 463.
- **Second witnesses (OCR text in the scratch area, scans on IA if a reading is in doubt):**
  `processreality0000alfr_b1l4` (Macmillan 1930 printing), `processrealityes0000unse` (fifth printing, 1960),
  `processrealityes0000alfr_e4b0` (sixth printing, 1967). Same plates; Macmillan never reset them.
- No free scan of the Cambridge 1929 typesetting was found (IA, HathiTrust search). Not needed for a text built on the
  Macmillan edition.

## Existing free editions

- Not on Project Gutenberg, Standard Ebooks or Wikisource.
- Only scans (IA, HathiTrust) and unauthorised PDFs of the 1978 edition. No clean, linked, public domain ebook exists.

## Rights

- **United States:** published 1929 (copyright renewed 1957 by Evelyn Whitehead). Works published in 1929 entered the
  public domain on 1 January 2025.
- **UK, EU and life + 70 countries:** Whitehead died 30 December 1947; public domain since 1 January 2018.
- No other contributor (no translator, editor or introduction). Public domain everywhere.

## Scan map

The PDF has 566 pages; the hOCR and page images have 568 leaves (0 and 567 are colour cards the PDF leaves out), so
PDF page p is leaf p. In the body **PDF page = printed page + 14**.

| PDF | Printed | Contents |
|---|---|---|
| 1–4 | — | cover, endpapers, blanks |
| 5 | — | title page |
| 6 | — | copyright (Published October, 1929) |
| 7–12 | v–x | Preface |
| 13–14 | xi–xii | Contents |
| 15, 16 | 1, 2 | Part I title, blank |
| 17–547 | 3–533 | text (Parts I–V) |
| 549, 550 | 535, 536 | Index half-title, blank |
| 551–559 | 537–545 | Index of Proper Names; Index of Terms |
| 561 | 547 | Corrigenda |
| 562–566 | — | endpapers, date-due slip, cover |

## Structure

Five Parts, each opening with an "Abstract" of its chapters' sections. Chapters divided into numbered Sections. 112
footnotes (mostly "Cf." references), numbered through each chapter with superior figures. Many italic words and phrases;
single quotation marks throughout. Part IV (the theory of extension) uses Greek letters (α, β, γ, δ, μ, ν, π),
italic letters and subscripts (A₁, B₂, Q₁, M₃); Greek also appears in Part III (the headings (α)–(δ), pp. 397–403),
p. 51, φύσις (pp. 143–144) and ἴσος (p. 468). Two figures: DIAGRAMS I and II (pp. 450–451, PDF 464–465), to be
cropped as images. No tables.

## OCR

ScanRead.AI bills per page. To use as few pages as possible, every page is first read twice for free: the Archive's
OCR (`proofreading/readings/ia/`) and Apple Vision (`proofreading/readings/vision/`, from `scripts/read_scan.py`).
Paid OCR is used only where those readings are not enough. **Outcome: none was needed** (see below).

### Free readings (2026-12-23)

- Apple Vision on every page of the primary scan (`scripts/read_scan.py`), beside the Archive's OCR.
- The Archive's OCR of six further copies from the same plates (`original/witnesses/`, not committed): two of the
  October 1929 first printing (`processrealityes0000alfr_y3t3`, `_z8u0`), January 1930 (`processreality0000alfr_b1l4`),
  1960 (`processrealityes0000unse`) and two of 1967 (`processrealityes0000alfr_e4b0`, `_m9u7`). Word-for-word
  comparison of the 1929, 1930, 1960 and 1967 texts shows only misreadings, no change to the plates.
- `scripts/vote.py`: of 3,385 places where the scan's two readings disagree, 2,832 are settled by majority of the eight
  readings; 553 stay open on 238 pages (`proofreading/vote.md`), mostly quotation marks, roman numerals and note
  marks, where the seven Archive OCRs share one engine's habits. Those are settled on the scan.

### How the text was settled (2026-12-23)

- `scripts/reconcile.py` votes the eight readings token by token; a passage is settled at four votes and twice the
  runner-up, else by a decision made on the scan (`scripts/settled.py`, about 200), a rule (note mark, roman
  numeral) or the book's own vocabulary. Every passage of the running text is now settled
  (`proofreading/reconciled.md`); the two diagram labels on PDF 465 stay open (the diagrams will be images).
- `scripts/proofreading.py` (applied by `scripts/text.py`): 40 corrections checked on the scan where all eight
  readings agree on a wrong reading — Greek letters and subscripts, the italic *l* read as 1 or J.
- Abstracts (PDF 17–18, 71–76, 345–348, 445–447, 525): `scripts/abstracts_draft.py` takes Vision's line structure
  and the vote's words; `scripts/abstracts_fix.py` applies the fixes checked on the scan, one entry to a line, with
  italics, into `proofreading/abstracts.md`. On PDF 18, 76, 348 and 447 the chapter text that follows the Abstract
  comes from the reconciled text.
- Indexes (PDF 551–559): `scripts/index_draft.py` rebuilds each column from the hOCR's word boxes (the Archive's OCR
  runs lines across the gutter) and lays the vote's words over them; `scripts/index_support.py` counts how many of
  the eight readings carry each line (782 of 830 lines have four or more); the 48 weaker lines, the 104 short
  lines and the parser's complaints (`scripts/index_check.py`) were checked on the scan; `scripts/index_fix.py`
  writes `proofreading/index.md`. PDF 552 (a short page without a clear gutter) was transcribed from the scan.
- Contents (PDF 13–14) are not transcribed: the edition makes its own from the headings, checked against them.
- Misprints of the 1929 printing: `proofreading/book-errors.md`.

### Layout, notes, italics (2026-12-23)

- `scripts/layout.py` lays the reconciled text out from each line's box (`proofreading/geometry.tsv`): headings,
  paragraphs (an indent, or a short line above), the small type of notes, verse and the two "Note." paragraphs,
  and the joins over page turns (`+`). A broken word loses its hyphen unless the book prints the compound whole
  elsewhere, or neither the book nor the word list has it whole; the word list's answers are kept in
  `proofreading/dictionary.tsv`, so the CI needs no word list. A line in lower case never begins a paragraph; four
  lines whose boxes mislead (pencil underlining) are pinned in `CARRY_ON`, one in `NEW_PARAGRAPH`. All 51
  paragraph starts that rest only on a short line above were checked on the scan.
- `scripts/notes.py`: 112 notes, numbered by chapter, each tied to its mark (marks the readings garble settled on the
  scan in `MARKS`).
- `scripts/read_slant.py` and `scripts/find_italics.py`: 1,205 italic phrases from the slant of each word
  (`proofreading/italics.md`, with `drop`/`keep` marks checked on the scan). The 48 words in the doubtful band
  (1.02–1.10) were all checked by eye. Rules: roman numerals and W lean but are upright; the labels "Definition 3.",
  "Assumption 4." and "Category I." are italic whole; Part IV's lettered regions are italic, the article A not.
- Spelling sweep of the final text against the word list: the suspects among its 456 unknown words checked on the scan; misreadings
  corrected in `scripts/proofreading.py`, the book's misprints corrected and listed in `book-errors.md`.

## Build (2026-12-23)

- `scripts/build_epub.py` → `build/Process and Reality.epub`: title page, Contents (checked against the printed
  Contents; three headings differ and the headings are followed), Preface with its sign-off, each Part's title and
  Abstract, the 25 chapters with their notes, Diagrams I and II (`scripts/figures.py`, `artwork/figures/`), the two
  indexes with every page number linked (2,724 links), the Corrigenda as printed, About This Edition
  (`proofreading/about.html`). 548 page markers.
- `scripts/check_epub.py`: no XML errors, broken links or leftovers. EPUBCheck 5: no messages.
- `scripts/build_pdf.py`: 547 pages at 6 × 9 in.
- Cover: Antigravity (`tools/make_cover.py`), references in `build/cover-ref/` (the scan's cloth and title page); awaiting approval.
