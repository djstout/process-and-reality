#!/usr/bin/env python3
"""Rank the scan's pages by how much the two free readings disagree, to choose which pages need paid OCR.

    python3 scripts/rank_pages.py [threshold]

Compares proofreading/readings/ia/NNN.txt (the Internet Archive's OCR) with proofreading/readings/vision/NNN.txt
(Apple Vision) word by word, after normalising quotation marks, dashes, hyphenation at line ends and the running head.
Writes proofreading/page-agreement.md: every text page with its count of disputed words, worst first.
"""
import difflib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "proofreading" / "readings"
OFFSET = 14                      # PDF page = printed page + 14 in the body
BODY = range(17, 548)            # pp. 3–533
INDEX = range(549, 560)          # pp. 535–545
FRONT = range(8, 16)             # preface and contents


def words(text):
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"[—–]", "-", text)
    lines = [l for l in text.splitlines() if l.strip()]
    if lines and re.search(r"PROCESS|REALITY|^\W*\d+\W*$|^[A-Z .,'’-]{8,}\s*\d*\W*$", lines[0]):
        lines = lines[1:]                                     # running head
    text = "\n".join(lines)
    text = re.sub(r"-\n(?=[a-z])", "", text)                  # rejoin words broken at line ends
    return re.findall(r"[A-Za-z0-9]+(?:'[a-z]+)?|[^\sA-Za-z0-9]", text)


def disputes(p):
    a, b = (R / k / f"{p:03d}.txt" for k in ("ia", "vision"))
    if not (a.exists() and b.exists()):
        return None, []
    x, y = words(a.read_text(encoding="utf-8")), words(b.read_text(encoding="utf-8"))
    sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
    bad = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            bad.append((" ".join(x[i1:i2]), " ".join(y[j1:j2])))
    n = sum(max(len(p.split()), len(q.split())) for p, q in bad)
    return n, bad


def main():
    rows = []
    for p in list(FRONT) + list(BODY) + list(INDEX) + [561]:
        n, bad = disputes(p)
        if n is not None:
            rows.append((n, p, bad))
    rows.sort(key=lambda r: (-r[0], r[1]))
    out = ["# How far the free readings agree, page by page", "",
           "Disputed words between the Internet Archive OCR and Apple Vision (`scripts/rank_pages.py`).", "",
           "| PDF | printed | disputed | examples (IA → Vision) |", "|---|---|---|---|"]
    for n, p, bad in rows:
        ex = "; ".join(f"{a} → {b}" for a, b in bad[:4]).replace("|", "\\|")
        out.append(f"| {p} | {p - OFFSET} | {n} | {ex} |")
    (ROOT / "proofreading" / "page-agreement.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    ns = [r[0] for r in rows]
    for t in (0, 2, 5, 10, 20, 40):
        print(f"pages with more than {t:>2} disputed words: {sum(1 for n in ns if n > t)} of {len(ns)}")


if __name__ == "__main__":
    main()
