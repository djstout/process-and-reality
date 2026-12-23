# Process and Reality (1929): plan

## The book

Alfred North Whitehead, *Process and Reality: An Essay in Cosmology*. The Gifford Lectures delivered in the University
of Edinburgh during the session 1927–28. Published October 1929 by Macmillan, New York, and in the same year by the
Cambridge University Press in England, from separate typesettings with different pagination (Macmillan xii + 547 pp.;
Cambridge xxiii + 509 pp.).

The 1929 printings are notoriously faulty. The 1978 "corrected edition" (Free Press, ed. David Ray Griffin and Donald
W. Sherburne) lists over 700 corrections, about 350 of them places where the two 1929 editions disagree. That edition
is in copyright as an edition (1978) and is **not** used as a source. Its editorial apparatus, pagination and wording
are not copied. The Reader's Edition corrects obvious misprints on its own authority, listing each one, and prints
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

Five Parts, each opening with an "Abstract" of its chapters' sections. Chapters divided into numbered Sections. Only
about 40 footnotes (mostly "Cf." references), marked with asterisks and figures. Many italic words and phrases;
single quotation marks throughout. Part IV (the theory of extension) uses lettered conditions and a few symbols but no
figures or tables.

## OCR

ScanRead.AI bills per page. To use as few pages as possible, every page is first read twice for free: the Archive's
OCR (`proofreading/readings/ia/`) and Apple Vision (`proofreading/readings/vision/`, from `scripts/read_scan.py`).
Paid OCR is used only where those readings are not enough (see the OCR section below once decided).

### Free readings (2026-12-23)

- Apple Vision on every page of the primary scan (`scripts/read_scan.py`), beside the Archive's OCR.
- The Archive's OCR of six further copies from the same plates (`original/witnesses/`, not committed): two of the
  October 1929 first printing (`processrealityes0000alfr_y3t3`, `_z8u0`), January 1930 (`processreality0000alfr_b1l4`),
  1960 (`processrealityes0000unse`) and two of 1967 (`processrealityes0000alfr_e4b0`, `_m9u7`). Word-for-word
  comparison of the 1929, 1930, 1960 and 1967 texts shows only misreadings, no change to the plates.
- `scripts/vote.py`: of 3,385 places where the scan's two readings disagree, 2,832 are settled by majority of the eight
  readings; 553 stay open on 238 pages (`proofreading/vote.md`), mostly quotation marks, roman numerals and note
  marks, where the seven Archive OCRs share one engine's habits. Those are settled on the scan.
