"""Lay out the settled text: headings, paragraphs, block quotations and each page's notes.

Every line of proofreading/reconciled.md (with the corrections of scripts/proofreading.py, via scripts/text.py) has the
box and type size of the printed line it came from (proofreading/geometry.tsv, written by scripts/reconcile.py). The
book sets its body at an x_size of about 68, its block quotations and notes at about 52–58. So, page by page:

  headings    CHAPTER n, the chapter title, SECTION n (and PART n on the part titles), set centred
  notes       the run of small type at the foot of the page, each note beginning with its mark, set in
  quotations  small type within the body
  paragraphs  begin where a line is set in from the left edge (the edge is fitted per page: the scan is skewed), or
              after a line that ends a sentence well short of the right edge (the text is justified, so only a
              paragraph's last line stops short; this catches openings whose box a pencil mark in the margin widened)

Lines are joined into paragraphs; a word broken at a line end is joined, keeping the hyphen only if the book never
prints the word unbroken. A paragraph that runs on from the page before starts with "+ ".

Output: proofreading/text.md (one block to a line, `<!-- Page N -->` between pages):

  # Part I: The Speculative Scheme           a part title
  ## Chapter I: Speculative Philosophy       a chapter
  ### Section I                              a section
  text…                                      a paragraph ("+ text…" continues the paragraph before)
  > text…                                    a block quotation (in small type)
  [n] text…                                  a note at the foot of the page, n its mark as read
"""
import csv
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
GEOMETRY = ROOT / "proofreading" / "geometry.tsv"
OUT = ROOT / "proofreading" / "text.md"

SMALL = 62.0           # x_size below this: the smaller type of quotations and notes
SHORT = 150            # pixels short of the right edge: a paragraph's last line
INDENT = 38            # pixels in from the fitted left edge: a paragraph's first line (the indent is about 70)
ABSTRACT_PAGES = {17, 71, 72, 73, 74, 75, 345, 346, 347, 445, 446, 525}   # wholly Abstract: from abstracts.md
PART_PAGES = {15: "I", 69: "II", 343: "III", 443: "IV", 523: "V"}
FIRST, LAST = 7, 547   # the preface to the last page of text
SKIP = {13, 14, 16, 70, 344, 444, 524}
# The figures (scripts/figures.py): PDF page -> (image, how many of the page's first lines are the readings of it)
FIGURES = {464: ("diagrams-1", 0), 465: ("diagrams-2", 5)}                                    # contents, blank versos
# Lines that carry on their paragraph though the line above seems to end one: its box is wrong (a pencil underline,
# a box merged with the next). Each checked on the scan.
CARRY_ON = [(263, "This word ‘feeling’"), (408, "Thus the proposition is in fact"), (409, "That question concerns"),
            (409, "Such an actual entity")]
# Lines that begin a paragraph though their indent reads too small. Checked on the scan.
NEW_PARAGRAPH = [(47, "(i) That the actual world is a process")]
MARK = r"(?:[*°®•†‡§¶]|\d{1,2})"
NOTE_START = re.compile(rf"^{MARK}(?:\s+(?=\S)|(?=[A-Z“‘(]))")


def geometry():
    g = {}
    with GEOMETRY.open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            g[int(r["pdf"]), int(r["line"])] = (int(r["x0"]), int(r["y0"]), int(r["x1"]), int(r["y1"]), float(r["size"]))
    return g


def left_edge(rows):
    """The left edge of the text as a line x = a + b*y, fitted to the lines that are not set in."""
    pts = [(y, x) for x, y in rows]
    for _ in range(3):
        if len(pts) < 3:
            break
        ys, xs = zip(*pts)
        my, mx = statistics.mean(ys), statistics.mean(xs)
        vy = sum((y - my) ** 2 for y in ys) or 1
        b = sum((y - my) * (x - mx) for y, x in pts) / vy
        a = mx - b * my
        res = [x - (a + b * y) for y, x in pts]
        keep = [(y, x) for (y, x), r in zip(pts, res) if r < 20]
        if len(keep) == len(pts):
            break
        pts = keep
    ys, xs = zip(*pts) if pts else ((0,), (0,))
    my, mx = statistics.mean(ys), statistics.mean(xs)
    vy = sum((y - my) ** 2 for y in ys) or 1
    b = sum((y - my) * (x - mx) for y, x in pts) / vy
    return lambda y: mx + b * (y - my)


def heading(line, nxt):
    s = line.strip()
    if re.fullmatch(r"PART [IVX]+", s):
        return "part"
    if re.fullmatch(r"CHAPTER [IVXL]+", s):
        return "chapter"
    if re.fullmatch(r"SECTION [IVXL]+\.?", s):
        return "section"
    if s == "PREFACE":
        return "preface"
    return None


def is_small(rows, j):
    """A line read in the smaller type is set in it only if its height and its distance from a neighbour fit too:
    the readings' size is unreliable for short lines and for boxes they merged or split."""
    x, l = rows[j][2], rows[j][1]
    if not 40 <= x[3] - x[1] <= 75 or len(l.strip()) < 12:
        return False
    pitches = [abs(x[1] - rows[k][2][1]) for k in (j - 1, j + 1) if 0 <= k < len(rows) and rows[k][2]]
    return any(50 <= d <= 72 for d in pitches)


def classify(p, lines, g):
    """[(kind, text, line geometry)] for a page; kinds: part, chapter, title, section, body, small, note."""
    rows = [(i, l, g.get((p, i))) for i, l in enumerate(lines)]
    body = [(r[2][0], r[2][1]) for r in rows if r[2] and r[2][4] >= SMALL and not heading(r[1], "")]
    edge = left_edge(body or [(r[2][0], r[2][1]) for r in rows if r[2]])
    widths = sorted(r[2][2] for r in rows if r[2] and r[2][4] >= SMALL)
    right = widths[len(widths) * 3 // 4] if widths else 0
    out, prev, prev_line, prev_short = [], None, "", False
    # the notes: the trailing run of small type
    n = len(rows)
    while n > 0 and rows[n - 1][2] and (rows[n - 1][2][4] < SMALL or NOTE_START.match(rows[n - 1][1])
                                         and rows[n - 1][2][0] - edge(rows[n - 1][2][1]) > 20):
        n -= 1
    notes_from = n
    # within that run, the notes start at the first line that begins with a mark and is set in
    for j in range(n, len(rows)):
        x = rows[j][2]
        if NOTE_START.match(rows[j][1]) and x[0] - edge(x[1]) > 20:
            notes_from = j
            break
    else:   # no line of the run is set in (a box the reading merged): the first that begins with a mark
        notes_from = next((j for j in range(n, len(rows)) if NOTE_START.match(rows[j][1])), len(rows))
        # or a run set in at its first line whose figure the readings lost
        if notes_from == len(rows) and n < len(rows) and rows[n][2] and rows[n][2][0] - edge(rows[n][2][1]) > 20 \
                and rows[n][1][:3] in ("Cf.", "Cf,"):
            notes_from = n
    for j, (i, l, x) in enumerate(rows):
        if j == 0 and re.fullmatch(r"PREFACE [ivxl]+|[ivxl]+ PREFACE", l.strip()):   # the preface's running heads
            continue
        h = heading(l, "")
        if h:
            out.append((h, l.strip(), x))
            prev = h
            continue
        if prev in ("chapter", "part", "section") and l.strip().isupper() and len(l.strip()) > 3:
            out.append(("title", l.strip(), x))
            prev = "title"
            continue
        if j >= notes_from:
            kind = "note"
        elif x and x[4] < SMALL and is_small(rows, j):
            kind = "small"
        else:
            kind = "body"
        ind = (x[0] - edge(x[1])) if x else 0
        short = bool(x) and right - x[2] > SHORT
        ends = short and re.search(r"[.?!:’”)]\W*$", l) is not None
        # a line set in after a full line that breaks off mid-sentence is a hanging indent, not a new paragraph
        if kind != "note" and prev_line and not prev_short and re.search(r"[A-Za-zà-ž,;-]$", prev_line):
            ind = 0
        prev_line, prev_short = l, short
        out.append((kind, l, x, ind, ends))
        prev = kind
    out = [o if len(o) == 5 else (*o, 0, False) for o in out]
    # verse: its first line stands at the body's spacing from the text above, so the test misses it; a short line set in
    # just above a line of the smaller type belongs to it
    for j in range(len(out) - 2, -1, -1):
        k, l, x, ind, ends = out[j]
        if k == "body" and out[j + 1][0] == "small" and x and (ind > INDENT or x[4] < SMALL) and (right - x[2] > SHORT or ind > 100):
            out[j] = ("small", l, x, ind, ends)
    return out


def unbroken_words(pages):
    """The words the book prints whole, and the compounds it prints with a hyphen within a line."""
    whole = {w.lower() for x in pages.values() for w in re.findall(r"(?<![-\w’])[A-Za-zÀ-žāēīōū]+(?![-\w’])", x)}
    compounds = {c.lower() for x in pages.values() for c in re.findall(r"[A-Za-zÀ-žāēīōū]+-[A-Za-zÀ-žāēīōū]+", x)}
    return whole, compounds


_DICT = None
SUFFIXES = ("s", "es", "ed", "d", "ing", "ly", "al", "ally", "ness", "ity", "ities", "ism", "ist", "ists", "ion", "ions",
            "ive", "ively", "ies", "ied", "er", "ers", "ment", "ments", "ical", "ically", "ize", "izes", "ized", "ization",
            "able", "ability", "ibility", "ous", "ously")


LOOKUPS = ROOT / "proofreading" / "dictionary.tsv"   # every answer the word list gave, so a build needs no word list
_SEEN = None


def in_dictionary(w):
    """The system's word list, with the common endings. Each answer is kept in proofreading/dictionary.tsv, which
    is all a machine without the word list (the CI) has to go on."""
    global _DICT, _SEEN
    w = w.lower()
    if _SEEN is None:
        _SEEN = {}
        if LOOKUPS.exists():
            for line in LOOKUPS.read_text(encoding="utf-8").splitlines()[1:]:
                k, v = line.split("\t")
                _SEEN[k] = v == "yes"
    if w in _SEEN:
        return _SEEN[w]
    words = Path("/usr/share/dict/words")
    if not words.exists():
        sys.exit(f"{w!r} is not in {LOOKUPS.name}, and there is no word list here: run the scripts on macOS and "
                 "commit what they write")
    if _DICT is None:
        _DICT = {x.strip().lower() for x in open(words, encoding="utf-8")}
    found = False
    for v in {w, w.replace("our", "or"), w.replace("ll", "l")}:      # British spellings
        if v in _DICT or any(v.endswith(x) and (v[:-len(x)] in _DICT or v[:-len(x)] + "e" in _DICT
                                                or v[:-len(x)] + "y" in _DICT) for x in SUFFIXES):
            found = True
            break
    _SEEN[w] = found
    LOOKUPS.write_text("word\tin the word list\n" + "".join(f"{k}\t{'yes' if v else 'no'}\n" for k, v in sorted(_SEEN.items())),
                       encoding="utf-8")
    return found


def join_lines(a, b, words):
    """Join a printed line to the next; a word broken at the line end loses its hyphen unless the book prints it
    with one within a line (co-ordination), or neither the book nor the dictionary has it whole."""
    if not a:
        return b
    if a.endswith("-") and not a.endswith("--"):
        whole, compounds = words
        m1 = re.search(r"([A-Za-zÀ-žāēīōū]+)-$", a)
        m2 = re.match(r"([A-Za-zÀ-žāēīōū]+)", b)
        if m1 and m2:
            w1, w2 = m1.group(1).lower(), m2.group(1).lower()
            if f"{w1}-{w2}" not in compounds and (w1 + w2 in whole or in_dictionary(w1 + w2)):
                return a[:-1] + b
        return a + b
    if a.endswith("—"):
        return a + b
    return a + " " + b


def title_case(s):
    small = {"and", "of", "the", "to", "in", "a", "an", "on", "for"}
    ws = s.split()
    return " ".join(w if re.fullmatch(r"[IVXL]+", w) else (w.lower() if i and w.lower() in small else w.capitalize())
                    for i, w in enumerate(ws))


def main():
    pages = text.load()
    g = geometry()
    words = unbroken_words(pages)
    out = []
    cur = None   # the open block: [kind, text]
    pending_title = None
    ended = False   # the last body line ended a paragraph short of the right edge

    def flush():
        nonlocal cur
        if cur:
            k, t = cur
            out.append({"body": "", "small": "> ", "note": "", "cont": "+ ", "smallcont": "> + "}[k] + t)
        cur = None

    for p in range(FIRST, LAST + 1):
        if p in SKIP or p not in pages:
            continue
        out.append(f"\n<!-- Page {p} -->\n")
        if p in ABSTRACT_PAGES:
            flush()
            out.append("{abstract}")
            continue
        lines = pages[p].splitlines()
        if p in (18, 76, 348, 447):        # the Abstract ends on this page: the chapter begins at CHAPTER I
            k = next(i for i, l in enumerate(lines) if re.fullmatch(r"CHAPTER [IVXL]+", l.strip()))
            flush()
            out.append("{abstract}")
            lines = [""] * k + lines[k:]
        if p in FIGURES:
            name, k = FIGURES[p]
            flush()
            out.append("{figure " + name + "}")
            lines = [""] * k + lines[k:]
        first_on_page = True
        for kind, l, x, ind, ends in classify(p, lines, g):
            if not l.strip():
                continue
            if kind in ("part", "chapter", "section", "preface"):
                flush()
                pending_title = None
                if kind == "part":
                    pending_title = ("#", "Part " + l.split()[1])
                elif kind == "chapter":
                    pending_title = ("##", "Chapter " + l.split()[1])
                elif kind == "section":
                    out.append("### Section " + l.split()[1].rstrip("."))
                else:
                    out.append("## Preface")
                first_on_page = False
                continue
            if kind == "title" and not pending_title:      # a section's title (only "The Categories", p. 30)
                out[-1] += ": " + title_case(l)
                continue
            if kind == "title":
                h, label = pending_title
                out.append(f"{h} {label}: {title_case(l)}")
                pending_title = None
                continue
            if pending_title:
                out.append(f"{pending_title[0]} {pending_title[1]}")
                pending_title = None
            if kind == "note":
                if NOTE_START.match(l) and (ind > 20 or not (cur and cur[0] == "note")):
                    flush()
                    m = NOTE_START.match(l)
                    cur = ["note", f"[{m.group(0).strip()}] {l[m.end():]}"]
                elif cur and cur[0] == "note":
                    cur[1] = join_lines(cur[1], l, words)
                else:
                    flush()
                    cur = ["note", "[?] " + l]
                continue
            # a line beginning in lower case carries on its paragraph, whatever its box says
            starts = (ind > INDENT or ended or any(p == q and l.startswith(w) for q, w in NEW_PARAGRAPH)) and \
                not re.match(r"[a-z]", l) and not any(p == q and l.startswith(w) for q, w in CARRY_ON)
            ended = ends
            block = "small" if kind == "small" else "body"
            if cur and cur[0] in ("body", "cont") and block == "body" and not starts:
                cur[1] = join_lines(cur[1], l, words)
            elif cur and cur[0] in ("small", "smallcont") and block == "small" and not starts:
                cur[1] = join_lines(cur[1], l, words)
            else:
                cont = first_on_page and not starts and out and not out[-1].startswith("#")
                flush()
                if block == "body":
                    cur = ["cont" if cont else "body", l]
                else:
                    cur = ["smallcont" if cont else "small", l]
            first_on_page = False
        # a note never runs on to the next page's text, nor does a page's text join its notes
        if cur and cur[0] == "note":
            flush()
        elif cur:
            flush()
    flush()
    OUT.write_text("\n".join(out).lstrip() + "\n", encoding="utf-8")
    print(OUT.relative_to(ROOT), sum(1 for o in out if o and not o.startswith(("<!--", "\n"))), "blocks")


if __name__ == "__main__":
    main()
