"""Number the notes and tie each to its reference mark in the text.

The book numbers its notes with superior figures, afresh in each chapter (the Preface has its own). The readings
garble the small figures, often into *, °, ® or •, and set them off from the word as a separate token. So, in
proofreading/text.md (from scripts/layout.py):

  - the notes of each chapter are numbered in order, and each figure read is checked against that number;
  - on each page, the marks in the text are found in order: a symbol, or a figure equal to the number of a note on the
    page, standing after a word or a closing mark; there must be as many as the page has notes. MARKS (below), checked
    on the scan, gives the mark's exact text where this finds the wrong one or none.

Writes proofreading/text-notes.md: the text with each mark as [^n] and each note as "[^n]: text".
Reports problems in proofreading/notes-check.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = ROOT / "proofreading" / "text.md"
OUT = ROOT / "proofreading" / "text-notes.md"
REPORT = ROOT / "proofreading" / "notes-check.md"

SYMBOL = r"[*°®•]"
# Marks settled on the scan, where the search finds the wrong ones or none: PDF page -> [(text as read, text with ⟨⟩
# where the mark stands)], one for each note on the page, in order. The readings often take a superior figure for a
# closing quotation mark, or drop it.
MARKS = {
    11: [("that term;’", "that term;⟨⟩"), ("Timaeus, *", "Timaeus,⟨⟩")],
    20: [("unknown’;", "unknown⟨⟩;")],
    25: [("elsewhere,’", "elsewhere,⟨⟩")],
    26: [("insuperable.”", "insuperable.⟨⟩")],
    83: [("doctrine 8—", "doctrine⟨⟩—")],
    90: [("quite,’", "quite,⟨⟩")],
    130: [("present.””", "present.”⟨⟩")],
    150: [("universe,”", "universe,⟨⟩"), ("this section. °", "this section.⟨⟩")],
    157: [("elsewhere 6", "elsewhere⟨⟩"), ('Deity;... \\" 7', "Deity;...”⟨⟩")],
    178: [("such persons. “There", "such persons.⟨⟩ There")],
    199: [("undertaken. *", "undertaken.⟨⟩"), ("perception.”", "perception.⟨⟩")],
    210: [("immediacy.’", "immediacy.⟨⟩")],
    215: [('themselves.... \\" 7', "themselves....”⟨⟩")],
    221: [('succession. \\" 10', "succession.”⟨⟩"), ("exist...\nWe", "exist....”⟨⟩\nWe")],
    226: [("which *” is", "which⟨⟩ is"), ("entire.” * *", "entire.”⟨⟩")],
    234: [('do with;... \\" 1', "do with;...”⟨⟩")],
    236: [('beings:... \\" 2', "beings:...”⟨⟩")],
    318: [("explosion.”", "explosion.⟨⟩"), ("Union. 4", "Union.⟨⟩")],
    386: [("nature.’ Also", "nature.⟨⟩ Also")],
    395: [("alternatives. “There", "alternatives.⟨⟩ There")],
    405: [("conceptual feeling.”", "conceptual feeling.⟨⟩")],
    467: [("starting point,’ ‘extensive whole", "starting point,⟨⟩ ‘extensive whole")],
    521: [("import.”", "import.⟨⟩")],
}


def candidates(body, numbers):
    """(start, end) of each likely mark in a page's text, in order."""
    found = []
    for m in re.finditer(rf"(?<=[\w.,;:’”)\]])\s?(\d\s?{SYMBOL}|{SYMBOL}(?: ?{SYMBOL})?|\d{{1,2}})(?=[\s.,;:’”)]|$)", body):
        tok = m.group(1)
        if re.fullmatch(rf"\d\s?{SYMBOL}", tok) and int(tok[0] + "0") // 10 not in {n // 10 for n in numbers if n >= 10}:
            continue
        if re.fullmatch(r"\d{1,2}", tok):
            if int(tok) not in numbers:
                continue
            before = body[max(0, m.start() - 12):m.start()]
            # a figure in a reference (Part I, 52; Ch. II, 15) or a date is not a mark
            if re.search(r"(?:Part|Ch|Sect|Bk|Book|[IVX]+|\d)[.,]?\s?$", before):
                continue
        found.append((m.start(), m.end()))
    return found


def printed_style(s):
    """As the book sets them: ellipses spaced (". . .", after a sentence ". . . ."); i.e. and e.g. closed up."""
    s = re.sub(r"(?<=\w)\.\.\.\.", ". . . .", s)
    s = re.sub(r"“\s?\.\.\.\s?", "“. . . ", s)
    s = re.sub(r"\s?\.\.\.(?=\S)(?![”’.])", " . . . ", s)
    s = re.sub(r"\s?\.\.\.", " . . .", s)
    s = re.sub(r"\bi\. e\.", "i.e.", s)
    s = re.sub(r"\be\. g\.", "e.g.", s)
    return s


def main():
    lines = TEXT.read_text(encoding="utf-8").split("\n")
    # pass 1: number the notes
    seq, chapter, page = 0, "Preface", None
    notes = {}        # line index -> (page, number, text)
    report = []
    for i, l in enumerate(lines):
        m = re.match(r"<!-- Page (\d+)", l)
        if m:
            page = int(m.group(1))
        elif l.startswith("## "):
            chapter, seq = l[3:], 0
        elif re.match(r"\[[^\]]*\] ", l):
            seq += 1
            mark, body = re.match(r"\[([^\]]*)\] (.*)", l).groups()
            body = re.sub(rf"^(?:{SYMBOL}\s?)+", "", body)   # a mark read twice ("1 ° Cf.")
            if mark.isdigit() and int(mark) != seq and not (mark == "1" and l[len(mark) + 3:].startswith("°")):
                report.append(f"| {page} | {chapter} | note {seq} | figure read as {mark} |")
            notes[i] = (page, seq, chapter, body)
    # pass 2: the marks, page by page
    by_page = {}
    for i, (p, n, ch, _) in notes.items():
        by_page.setdefault(p, []).append(n)
    out, page, cur_chapter = [], None, "Preface"
    unmatched = 0
    page_lines = []

    def emit_page():
        nonlocal unmatched
        if page is None:
            return
        nums = by_page.get(page, [])
        body_idx = [j for j, l in enumerate(page_lines) if l and not l.startswith(("<!--", "#", "[", "{"))]
        joined = "\n".join(page_lines[j] for j in body_idx)
        if page in MARKS:
            fixes = MARKS[page]
            if len(fixes) != len(nums):
                sys.exit(f"MARKS[{page}]: {len(fixes)} marks for notes {nums}")
            for (old, new), n in zip(fixes, nums):
                if joined.count(old) != 1:
                    sys.exit(f"MARKS[{page}]: {old!r} occurs {joined.count(old)} times")
                joined = joined.replace(old, new.replace("⟨⟩", f"[^{n}]"))
            spans = []
        else:
            spans = candidates(joined, set(nums)) if nums else []
        if nums and page not in MARKS and len(spans) != len(nums):
            unmatched += 1
            report.append(f"| {page} | {cur_chapter} | notes {', '.join(map(str, nums))} | "
                          f"{len(spans)} marks found: {'; '.join(repr(joined[max(0, a - 15):b]) for a, b in spans)} |")
            spans = []
        for (a, b), n in sorted(zip(spans, nums), reverse=True):
            joined = joined[:a] + f"[^{n}]" + joined[b:]
        new = joined.split("\n") if body_idx else []
        for j, k in enumerate(body_idx):
            page_lines[k] = new[j]
        out.extend(page_lines)

    for i, l in enumerate(lines):
        if l.startswith("<!-- Page"):
            emit_page()
            page = int(re.match(r"<!-- Page (\d+)", l).group(1))
            page_lines = [l]
            continue
        if l.startswith("## "):
            cur_chapter = l[3:]
        if i in notes:
            _, n, _, body = notes[i]
            l = f"[^{n}]: {body}"
        page_lines.append(l)
    emit_page()
    OUT.write_text(printed_style("\n".join(out)), encoding="utf-8")
    REPORT.write_text("# Notes to check on the scan\n\n| PDF | chapter | notes | problem |\n|---|---|---|---|\n"
                      + "\n".join(report) + "\n", encoding="utf-8")
    print(f"{len(notes)} notes; {unmatched} pages with marks to settle; {len(report)} lines in {REPORT.name}")


if __name__ == "__main__":
    main()
