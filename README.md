<p align="center">
  <img src="artwork/cover.jpg" alt="Cover of the Anamnesis Edition: Process and Reality, by Alfred North Whitehead, 1929" width="260">
</p>

<h1 align="center">Process and Reality</h1>

<p align="center">
  <em>An Essay in Cosmology, by Alfred North Whitehead<br>
  Gifford Lectures delivered in the University of Edinburgh during the session 1927–28 · first edition (1929)</em><br>
  An Anamnesis Edition for phones, e-readers and print
</p>

<p align="center">
  <a href="https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.epub"><b>Anamnesis Edition EPUB</b></a> ·
  <a href="https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.pdf"><b>Anamnesis Edition PDF</b></a> ·
  <a href="https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.mobi"><b>Kindle MOBI</b></a><br>
  <a href="https://archive.org/download/processrealityes00whit_1/processrealityes00whit_1.pdf">Original book (PDF)</a> ·
  <a href="https://github.com/djstout/process-and-reality/releases">All releases</a>
</p>

---

*Process and Reality* is Alfred North Whitehead's metaphysics, the fullest statement of the "philosophy of
organism". In place of a world of enduring substances it describes one made of "actual entities", momentary
occasions of experience, each of which becomes by taking up, or "prehending", the ones before it, and then
perishes into the data of those that follow. Part I sets out the scheme of categories; Part II tries it against the
philosophers from Descartes and Locke to Hume and Kant, and against the physics of his day; Part III is the theory of
prehensions, or feelings; Part IV is a theory of extension, of regions and their connections; and Part V, the
shortest, turns to the ideal opposites and to God and the world. Each Part opens with an Abstract of its chapters,
section by section. This Anamnesis Edition rebuilds the first edition, published by Macmillan in New York in 1929,
from a scan, so you can read it comfortably on a phone or e-reader, or print it.

## Downloads

### The Anamnesis Edition

| File | Description |
|---|---|
| [**EPUB**](https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.epub) | For a phone, tablet or e-reader: Apple Books, KOReader, Kobo, Moon+ Reader, ReadEra, Thorium and others. This is the edition at its best: the notes pop up, and every page number in the indexes is a link. |
| [**PDF**](https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.pdf) | For a computer, or for printing: 547 pages at 6 × 9 inches, with every link working. |
| [**MOBI**](https://github.com/djstout/process-and-reality/releases/latest/download/Process.and.Reality.mobi) | For a Kindle: its web browser downloads this file straight to the Kindle (a Kindle's browser will not download an EPUB). It reads like the EPUB, with the same links and notes. |

### The original book

| File | Description |
|---|---|
| [**PDF**](https://archive.org/download/processrealityes00whit_1/processrealityes00whit_1.pdf) | The book as scanned, page by page. Use it to check anything in this edition. |

It comes from the [Internet Archive's copy](https://archive.org/details/processrealityes00whit_1), from the library of
Princeton Theological Seminary.

## Why this edition

The text in print is the corrected edition of 1978, edited by David Ray Griffin and Donald W. Sherburne. It is still
in copyright, and its ebooks follow that edition's pages, not Whitehead's. The 1929 text, whose page numbers the
literature cited for fifty years, is in the public domain. But it is not on Project Gutenberg, Standard Ebooks or
Wikisource: there are only scans and their raw OCR, with no italics, the notes run into the text, and the Abstracts,
the indexes and the two diagrams garbled.

Whitehead's vocabulary is technical and his sentences long. A reader needs the italics that mark his terms and
Latin phrases, the notes, and the page numbers that the literature cites.

The 1929 printings are known to be faulty: the 1978 editors list over 700 corrections. This edition corrects only the
obvious misprints, on its own authority, and lists each one. It does not take the 1978 corrections, which belong to
that edition. Where a passage seems wrong, the corrected edition is the place to compare.

## What the edition adds

- **Notes that pop up.** All 112, linked both ways and numbered through each chapter as the book numbers them. Each
  gives the page it is printed on.
- **The Abstracts.** Each Part's synopsis of its chapters, section by section, set as the book sets it.
- **The indexes, linked.** The Index of Proper Names and the Index of Terms: all 2,724 page numbers are links to their
  pages.
- **The italics.** None of the readings keeps them. They were recovered by measuring the slant of every word on the
  scan and checked by eye: Whitehead's terms and emphasis, titles, and the Latin of *res vera* and *causa sui*. In
  Part IV the regions *A*, *B* and *C* and the labels of the definitions and assumptions are set in italic, as
  printed.
- **The diagrams.** Diagrams I and II of Part IV, Chapter II, as pictures from the scan, described for screen readers.
- **The 1929 page numbers.** Each original page is marked, so "go to page" in your reader uses the printed numbers,
  and the indexes, the Abstracts and the Corrigenda match them.
- **A layout that adapts.** Your reader's font, size and day, sepia and dark modes are respected.

## How accurate is it?

No paid OCR was used. The text was read from the scan by eight free readings: the Internet Archive's OCR of this copy
and of six other scanned copies printed from the same plates, and Apple Vision. Where they differ, the reading most of
them share was taken, and every place that did not settle it was checked on the scan.

- The corrections live in [`scripts/proofreading.py`](scripts/proofreading.py), each checked against the scan:
  misreadings all the readings shared (the small capitals of chapter openings, Greek, words with accents) and the
  book's own misprints.
- Obvious misprints are corrected: *Philosopners*, *Monodology* (four times), *Sinnlickkert*, *mascroscopic*,
  *precipient*, a section misnumbered VI, and others. They are listed in
  [`proofreading/book-errors.md`](proofreading/book-errors.md) with the word as printed, so the book as printed can be
  recovered. Whitehead's spellings are kept, and so are the book's few oddities of numbering.
- Paragraphs, notes, quotations and verse were laid out from the position and size of every printed line, and the
  doubtful places checked on the scan.

A misreading that all the readings share can still slip through. Before you quote the book, check the scan: every
page is marked.

### Found a mistake?

[Open an issue](https://github.com/djstout/process-and-reality/issues) with the page number, what the edition says,
and what the scan says. Corrections confirmed against the scan go into the next release.

## Building it yourself

Everything is built from the readings of the scan in `proofreading/readings/` and `original/`, which are never
edited. All corrections live in the scripts and the lists in `proofreading/`, so every change to the text can be
traced.

You'll need Python 3 and Pillow. The PDF needs [WeasyPrint](https://weasyprint.org), and checking needs
[EPUBCheck](https://www.w3.org/publishing/epubcheck/). Remaking the readings of the scan needs macOS (for Apple
Vision), OpenJPEG and the scan's page images (see `scripts/read_scan.py`).

```sh
python3 scripts/layout.py        # the text laid out from the settled readings and the line geometry
python3 scripts/notes.py         # the notes, numbered by chapter and tied to their marks
python3 scripts/find_italics.py  # the italics, from the slant of each word
python3 scripts/build_epub.py    # the EPUB, in a few seconds
python3 scripts/check_epub.py    # XML errors, broken links and leftovers
python3 scripts/build_pdf.py     # the PDF (brew install weasyprint)
epubcheck "build/Process and Reality.epub"   # the official validator (brew install epubcheck)
```

### What's where

```
original/        the scan's OCR (the Internet Archive's hOCR), and its page numbers
artwork/         the cover, and the two diagrams (figures/)
scripts/
  read_scan.py         the Apple Vision reading of every page
  vote.py, reconcile.py  the eight readings compared and settled, word by word
  proofreading.py      every correction, checked against the scan
  text.py              the settled text with those corrections, which the other scripts read
  layout.py            paragraphs, headings, small type and notes, from the position of each line
  notes.py             numbers the notes by chapter and ties each to its mark
  read_slant.py        measures how much every word on the scan leans
  find_italics.py      turns that into the italics (italics_mark.py records each check)
  index_fix.py         the two indexes, read column by column (index_check.py checks them)
  figures.py           crops the two diagrams from the scan
  build_epub.py        turns all that into the EPUB
  build_pdf.py         typesets the EPUB as a PDF
  check_epub.py        checks a build and counts known problems
  make_release.py      builds, checks and publishes a GitHub release
  tools/               the Apple Vision helpers the scripts compile
proofreading/    the readings, the settled text, the Abstracts and indexes as read, the italics, the book's own
                 mistakes, and the note on the text
docs/            the plan
build/           the EPUB (the PDF is attached to releases instead)
```

## Copyright and sources

**This edition is in the public domain in the United States and in countries where copyright lasts for the author's
life plus seventy years or less.** The book was published in 1929; works published in the United States in 1929
entered the public domain on 1 January 2025. Alfred North Whitehead died in 1947.

The scan comes from the [Internet Archive](https://archive.org/details/processrealityes00whit_1).
