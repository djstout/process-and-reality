"""Draft of the Abstract pages (the chapter summaries that open each Part), for checking by eye.

The vote keeps the words but loses the hanging section numerals, garbles the chapter heads and, where the
Archive's OCR ran lines together, the line structure. Apple Vision reads the structure well. So Vision's lines
are the skeleton; each word comes from the reconciled text where the two align; words only Vision has (numerals,
heads) are taken from Vision; words only the vote has are kept and marked ⟦…⟧ for checking.

Output: proofreading/abstracts-draft.md, one section entry to a line, line-end hyphens resolved against the
book's own words. It is checked on the scan and corrected by hand into proofreading/abstracts.md.
"""
import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
ABSTRACT_PAGES = [17, 18, 71, 72, 73, 74, 75, 76, 345, 346, 347, 348, 445, 446, 447, 525]
NUM = re.compile(r"^(?:[IVXL]+|\d+)\.$")
HEAD = re.compile(r"^CHAPTER [IVXL]+\.")
BODY = re.compile(r"^CHAPTER [IVXL]+$")
FURNITURE = re.compile(r"^(?:\d+|PROCESS AND REALITY|ABSTRACT \d+|\d+ ABSTRACT|ABSTRACT \d+ SECTION|SECTION \d+)$")
JUNK = re.compile(r"^(?:[IVXLivxl1|]+\.?|tif|\W+)$")


def vision(p):
    path = ROOT / "proofreading" / "readings" / "vision-boxes" / f"{p:03d}.tsv"
    return [l.split("\t", 1)[1].strip() for l in path.read_text(encoding="utf-8").splitlines() if "\t" in l]


def k(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def small_caps(head):
    """CHAPTER II. THE CATEGOREAL SCHEME -> Chapter II. The Categoreal Scheme (the book sets heads in small caps)."""
    small = {"and", "of", "the", "to", "in", "a"}
    out = []
    for i, w in enumerate(head.split()):
        if re.fullmatch(r"[IVXL]+\.?", w):
            out.append(w)
        elif i > 2 and w.lower() in small:
            out.append(w.lower())
        else:
            out.append(w[:1] + w[1:].lower())
    return " ".join(out)


def page_lines(p, reconciled):
    vis = []
    for v in vision(p):
        if BODY.match(v):
            break  # the chapter proper begins: the rest of the page is running text
        if not FURNITURE.match(v):
            vis.append(v)
    rec = []
    for line in reconciled.splitlines():
        if re.fullmatch(r"CHAPTER [IVXL]+( [A-Z ]+)?", line.strip()):
            break
        rec += line.split()
    vt = [(i, w) for i, l in enumerate(vis) for w in l.split()]
    sm = difflib.SequenceMatcher(None, [k(w) for w in rec], [k(w) for _, w in vt], autojunk=False)
    lines = [[] for _ in vis]
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal":
            for a, b in zip(range(a1, a2), range(b1, b2)):
                lines[vt[b][0]].append(rec[a])
        elif op == "insert":
            for b in range(b1, b2):
                lines[vt[b][0]].append(vt[b][1])
        elif op == "delete":
            extra = [w for w in rec[a1:a2] if not JUNK.match(w)]
            if extra:
                where = vt[b1 - 1][0] if b1 else 0
                lines[where].append("⟦" + " ".join(extra) + "⟧")
        else:  # replace: the vote's words, unless Vision's are a head or numerals
            vw = [vt[b] for b in range(b1, b2)]
            rw = rec[a1:a2]
            if all(HEAD.match(vis[i]) for i, _ in vw) or all(NUM.match(w) for _, w in vw):
                for i, w in vw:
                    lines[i].append(w)
            elif len(rw) == len(vw):
                for (i, _), w in zip(vw, rw):
                    lines[i].append(w)
            else:
                lines[vw[0][0]].append("⟦" + " ".join(rw) + " | " + " ".join(w for _, w in vw) + "⟧")
    out = []
    for i, ws in enumerate(lines):
        s = " ".join(ws)
        if HEAD.match(vis[i]):
            out.append("## " + small_caps(vis[i]))
        elif s:
            out.append(s)
    return out


def join_entries(lines, voc):
    """One section entry to a line; a line-end hyphen is dropped when the joined word occurs unbroken in the book."""
    out = []
    for line in lines:
        start = (not out or line.startswith(("## ", "ABSTRACT", "SECTION")) or NUM.match(line.split()[0])
                 or out[-1].startswith(("## ", "ABSTRACT", "SECTION")))
        if start:
            out.append(line)
        elif out[-1].endswith("-"):
            w1 = re.search(r"([\w’]+)-$", out[-1]).group(1)
            m = re.match(r"[\w’]+", line)
            w2 = m.group(0) if m else ""
            joined = (w1 + w2).lower() in voc and not w2[:1].isupper()
            out[-1] = (out[-1][:-1] if joined else out[-1]) + line
        else:
            out[-1] += " " + line
    return out


def main():
    pages = text.load()
    voc = {w.lower() for x in pages.values() for w in re.findall(r"(?<![-\w])[\w’]+(?![-\w])", x)}
    out = []
    for p in ABSTRACT_PAGES:
        out.append(f"<!-- Page {p} -->\n")
        out += join_entries(page_lines(p, pages[p]), voc)
        out.append("\n---\n")
    (ROOT / "proofreading" / "abstracts-draft.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("marked for checking:", sum(s.count("⟦") for s in out))


if __name__ == "__main__":
    main()
