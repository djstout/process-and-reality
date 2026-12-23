#!/usr/bin/env python3
"""Settle the free readings of each page by vote, to find the few pages that need paid OCR.

    python3 scripts/vote.py

Every copy of the Macmillan *Process and Reality* was printed from the same 1929 plates (1929, 1930, 1960 and 1967
printings: their OCR texts differ only by misreadings). So the Internet Archive's OCR of six further copies
(original/witnesses/, each with its page_numbers.json) gives six more independent readings of each page, beside the
scan's own two (proofreading/readings/ia and vision, from scripts/read_scan.py).

The page's Vision reading is the base. Wherever the scan's two readings disagree, each other copy is aligned to the
base and the passage is decided by majority among all eight readings. A dispute is settled when one reading has at
least four votes and twice as many as the next. Writes proofreading/vote.md (unsettled disputes, page by page) and
prints how many pages still have any.
"""
import difflib
import html
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = ROOT / "proofreading" / "readings"
W = ROOT / "original" / "witnesses"
OFFSET = 14
PAGES = list(range(8, 16)) + list(range(17, 548)) + list(range(549, 560)) + [561]


def norm(text):
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("ı", "i")
    text = re.sub(r"[—–]", "-", text)
    text = re.sub(r"-\s*\n\s*(?=[a-z])", "", text)
    return re.findall(r"[A-Za-z0-9]+(?:'[a-z]+)?|[\"'(),.;:?!*-]", text)


def strip_head(ws, printed):
    """Drop a running head (title words and the page number) from the start of a page's words."""
    i = 0
    while i < len(ws) and i < 8 and (ws[i].isupper() and len(ws[i]) > 1 or ws[i] == str(printed) or not ws[i].isalnum()):
        i += 1
    return ws[i:] if i < 8 else ws


def witness_pages():
    out = []
    for f in sorted(W.glob("*.hocr.html")):
        pages = f.read_text(encoding="utf-8").split('<div class="ocr_page"')[1:]
        nums = json.loads(f.with_name(f.name.replace(".hocr.html", ".pages.json")).read_text())["pages"]
        offs = Counter(p["leafNum"] - int(p["pageNumber"]) for p in nums if p["pageNumber"].isdigit())
        off = offs.most_common(1)[0][0]
        lines = {}
        for leaf, p in enumerate(pages):
            ls = [" ".join(html.unescape(w) for w in re.findall(r'class="ocrx_word"[^>]*>([^<]*)<', l))
                  for l in re.findall(r'(?s)class="ocr_line".*?(?=class="ocr_line"|$)', p)]
            lines[leaf - off] = "\n".join(ls)
        out.append((f.name.split(".")[0], lines))
    return out


def main():
    wits = witness_pages()
    report, unsettled_pages, total, settled = [], 0, 0, 0
    for pdf in PAGES:
        printed = pdf - OFFSET
        base = strip_head(norm((R / "vision" / f"{pdf:03d}.txt").read_text(encoding="utf-8")), printed)
        ia = strip_head(norm((R / "ia" / f"{pdf:03d}.txt").read_text(encoding="utf-8")), printed)
        others = [strip_head(norm(lines.get(printed, "")), printed) for _, lines in wits]
        maps = []
        for o in others:
            sm = difflib.SequenceMatcher(None, base, o, autojunk=False)
            maps.append(sm.get_opcodes())

        def reading(ops, o, i1, i2):
            """What copy o reads for base[i1:i2], or None if the passage straddles an unaligned edit."""
            out = []
            for op, a1, a2, b1, b2 in ops:
                if a2 <= i1 and not (a1 == a2 == i1):
                    continue
                if a1 >= i2 and not (a1 == a2 == i2) or a1 > i2:
                    break
                if op == "equal":
                    s, e = max(a1, i1), min(a2, i2)
                    out += o[b1 + s - a1:b1 + e - a1]
                elif a1 >= i1 and a2 <= i2:
                    out += o[b1:b2]
                else:
                    return None
            return " ".join(out)

        bad = []
        sm = difflib.SequenceMatcher(None, base, ia, autojunk=False)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op == "equal":
                continue
            total += 1
            # widen to one agreed word each side so insertions have an anchor
            a1, a2 = max(0, i1 - 1), min(len(base), i2 + 1)
            v = " ".join(base[a1:a2])
            x = " ".join(base[a1:i1] + ia[j1:j2] + base[i2:a2])
            votes = Counter([v, x])
            for ops, o in zip(maps, others):
                r = reading(ops, o, a1, a2)
                if r is not None:
                    votes[r] += 1
            (top, n), *rest = votes.most_common()
            second = rest[0][1] if rest else 0
            if n >= 4 and n >= 2 * second:
                settled += 1
            else:
                bad.append((v, x, votes.most_common(3)))
        if bad:
            unsettled_pages += 1
            report.append(f"## PDF {pdf} (p. {printed}): {len(bad)}")
            report += [f"- Vision `{v}` / IA `{x}`: " + ", ".join(f"`{r}` {n}" for r, n in top) for v, x, top in bad]
            report.append("")
    (ROOT / "proofreading" / "vote.md").write_text("# Disputes the vote leaves open\n\n" + "\n".join(report),
                                                    encoding="utf-8")
    print(f"{total} disputes between the scan's two readings; {settled} settled by vote; "
          f"{total - settled} open on {unsettled_pages} of {len(PAGES)} pages")


if __name__ == "__main__":
    main()
