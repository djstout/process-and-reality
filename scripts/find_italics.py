#!/usr/bin/env python3
"""Find the book's italics from the slant of each word on the scan, and mark them in the text.

    python3 scripts/find_italics.py

read_slant.py scores every hOCR word on the scan by how much it leans. A word is italic when it scores HIGH, or LOW
next to an italic word; words the text has in capitals are not (small capitals lean a little). The hOCR's words are
aligned with the settled text of the page (scripts/text.py) so the flags fall on its words, and each run of italic
words becomes a phrase. The phrases are then found, in order, in the page as proofreading/text-notes.md has it, and set
between asterisks.

Writes proofreading/italics.md (| PDF | phrase | found | mark |): a proofreading list. Put `drop` in the last column
of a wrong row, or add a missed phrase with `keep`; a rerun remembers both. And writes proofreading/text-final.md, the
text with its italics: the source of the build.
"""
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import text as page_text  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SLANT = ROOT / "proofreading" / "readings" / "slant"
SOURCE = ROOT / "proofreading" / "text-notes.md"
LIST = ROOT / "proofreading" / "italics.md"
OUT = ROOT / "proofreading" / "text-final.md"

HIGH, LOW = 1.10, 1.0
LOW_CAPITAL = 0.93   # italic capitals (W, M, V) lean less: 0.94-1.01 beside italics, upright names 0.83-0.91
ABSTRACT_ONLY = {17, 71, 72, 73, 74, 75, 345, 346, 347, 445, 446, 525}   # proofreading/abstracts.md has their italics
TOKEN = re.compile(r"[A-Za-zÀ-žāēīōūœæ0-9α-ωἀ-ῼ₀-₉]+")


def norm(w):
    return w.lower().translate(str.maketrans("āēīōūéèêàâôûç", "aeiouseeaaouc".replace("s", "e")))


def slant(pdf):
    f = SLANT / f"{pdf:03d}.tsv"
    if not f.exists():
        return []
    out = []
    for row in f.read_text(encoding="utf-8").splitlines():
        sc, x0, y0, x1, y1, w = row.split("\t", 5)
        out.append((None if sc == "-" else float(sc), w))
    return out


def flags(words):
    """Italic flags on (score, token) pairs: high scorers, then fairly high neighbours."""
    n = len(words)
    # capitals are small capitals; "Cf" leans because the note's figure stands in its box; figures are never italic
    caps = [t.isupper() and len(t) > 1 or t == "Cf" or t.isdigit() for _, t in words]
    f = [sc is not None and sc >= HIGH and not caps[i] for i, (sc, t) in enumerate(words)]
    changed = True
    while changed:
        changed = False
        for i in range(n):
            sc = words[i][0]
            low = LOW_CAPITAL if words[i][1][:1].isupper() else LOW
            if f[i] or sc is None or sc < low or caps[i]:
                continue
            if (i and f[i - 1]) or (i + 1 < n and f[i + 1]):
                f[i] = changed = True
    return f


def page_phrases(pdf, text):
    """The italic phrases of a page, in order, as runs of the settled text's tokens."""
    sw = []
    for sc, w in slant(pdf):
        for t in TOKEN.findall(w):
            sw.append((sc, t))
    if not sw:
        return []
    fl = flags(sw)
    # the settled text's tokens, with the words broken at line ends joined
    joined = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    toks = [(m.group(), m.start(), m.end()) for m in TOKEN.finditer(joined)]
    a = [norm(t) for _, t in sw]
    b = [norm(t) for t, _, _ in toks]
    # a hyphenated word is one token in the text but two in the hOCR: let either half carry the flag
    tf = [False] * len(toks)
    sm = SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                tf[j1 + k] = fl[i1 + k]
        elif tag == "replace":
            for j in range(j1, j2):
                tf[j] = any(fl[i1:i2]) and all(fl[i1:i2]) and len(b[j]) > 0 and any(
                    b[j].startswith(a[i]) or b[j].endswith(a[i]) for i in range(i1, i2))
    phrases, run = [], []
    for (t, s, e), f in zip(toks, tf):
        if f and not (t.isupper() and len(t) > 1) and not re.fullmatch(r"[IVX]+\.?", t.strip()):   # V's strokes lean
            if run and re.search(r"[.;:!?—)(\"“”]|\n\n", joined[run[-1][2]:s]):   # an italic run stops at a sentence
                phrases.append(run)
                run = []
            run.append((t, s, e))
        elif run:
            phrases.append(run)
            run = []
    if run:
        phrases.append(run)
    return [re.sub(r"\s+", " ", joined[r[0][1]:r[-1][2]]) for r in phrases]


def phrase_rx(phrase):
    parts = [re.escape(p) for p in phrase.split(" ")]
    return re.compile(r"(?<![\w*])" + r"(?:\s+|\s*\[\^\d+\]\s*)".join(parts) + r"(?![\w*])")


def read_marks():
    marks = {}
    if LIST.exists():
        for row in LIST.read_text(encoding="utf-8").splitlines():
            c = [x.strip() for x in row.strip("|").split("|")]
            if len(c) == 4 and c[0].isdigit() and c[3] in ("drop", "keep"):
                marks[int(c[0]), c[1]] = c[3]
    return marks


PART_FOUR = range(447, 523)
VARIABLE = re.compile(r"(?<![\w*.’‘])([A-HJ-Z][₀-₉′]*)(?![\w*’]|\.[A-Z])")
ARTICLE_NEXT = re.compile(r"\s+[‘“]?[a-z]")
NOT_AFTER = re.compile(r"(?:Part|Ch\.|Chapter|Vol\.|Sect\.|Section|Book|Bk\.|Category|Appendix|Diagrams?|Set)\s*$")
VERBS = ("is ", "and ", "be ", "or ", "are ", "with ", "has ", "must ", "can ", "cannot ", "includes ", "overlaps ",
         "will ", "may ", "lies ", "contains ")


def part_four(text):
    """Part IV, on extension: its labels "Definition 3." and "Assumption 4." are italic, numeral and all; and its
    regions, points and loci named by capitals (A, B₁, M) are italic letters, which lean too little for the slant to
    find them all."""
    parts = re.split(r"(<!-- Page \d+ -->)", text)
    for k in range(1, len(parts), 2):
        if int(re.search(r"\d+", parts[k]).group()) not in PART_FOUR:
            continue
        lines = parts[k + 1].split("\n")
        for i, l in enumerate(lines):
            if l.startswith(("#", "{", "<!--")) or not l:
                continue
            out, pos = [], 0
            for m in VARIABLE.finditer(l):
                before, after = l[:m.start()], l[m.end():]
                # inside an italic phrase already?
                if before.count("*") % 2:
                    continue
                if NOT_AFTER.search(before) or re.search(r"\[\^$", before):
                    continue
                if after.startswith(".") and re.search(r"(?:[A-Z][a-z]+|[A-Z]\.|Trans\.|\*)\s$", before):
                    continue                                    # an initial: Sir Thomas L. Heath, R. S.
                if m.group(1) == "A" and (re.search(r"(^|[.?!:]\*?\s|^[+>] |[“‘(])$", before) or before == "") \
                        and ARTICLE_NEXT.match(after) and not after.lstrip().startswith(VERBS):
                    continue
                if m.group(1) in ("C", "V", "X", "L", "D", "M") and re.match(r"[IVXLCDM]*\b", after) and \
                        re.search(r"\b(Ch|Part|Vol)\.?\s+$", before):
                    continue
                out.append(l[pos:m.start()] + "*" + m.group(1) + "*")
                pos = m.end()
            lines[i] = "".join(out) + l[pos:]
        parts[k + 1] = "\n".join(lines)
    text = re.sub(r"\* +\*", " ", "".join(parts))
    # the slant takes a roman capital A for italic now and then: an A opening a sentence before a noun is the article
    return re.sub(r"(^|[.?!:]\*?\s|^[+>] |[“‘(])\*A\*(?=\s+[‘“]?[a-z])(?!\s+(?:" + "|".join(v.strip() for v in VERBS) + r")\b)",
                  r"\1A", text, flags=re.M)


def main():
    marks = read_marks()
    pages = page_text.load()
    src = SOURCE.read_text(encoding="utf-8")
    parts = re.split(r"(<!-- Page \d+ -->)", src)
    rows, out, found_n, missed = [], [parts[0]], 0, 0
    for k in range(1, len(parts), 2):
        pdf = int(re.search(r"\d+", parts[k]).group())
        body = parts[k + 1]
        phrases = [] if pdf in ABSTRACT_ONLY else page_phrases(pdf, pages.get(pdf, ""))
        phrases += [ph for (p, ph), m in marks.items() if p == pdf and m == "keep" and ph not in phrases]
        pos = 0
        for ph in phrases:
            mark = marks.get((pdf, ph), "")
            if mark == "drop":
                rows.append((pdf, ph, "", "drop"))
                continue
            if "⟨" in ph:          # a keep with context: only the part in ⟨⟩ is italic
                before, inner, after = re.match(r"(.*)⟨(.*)⟩(.*)", ph).groups()
                hits = [h for h in re.finditer(re.escape(before) + "(" + re.escape(inner) + ")" + re.escape(after), body)]
                if len(hits) != 1:
                    rows.append((pdf, ph, f"{len(hits)} found", mark))
                    missed += 1
                    continue
                a, b = hits[0].span(1)
                body = body[:a] + "*" + body[a:b] + "*" + body[b:]
                found_n += 1
                rows.append((pdf, ph, "", mark))
                continue
            m = phrase_rx(ph).search(body, pos)
            if not m:
                m = phrase_rx(ph).search(body)
            if not m or "{abstract}" in body[:m.start()] and pdf in (18, 76, 348, 447) and False:
                rows.append((pdf, ph, "not found", mark))
                missed += 1
                continue
            body = body[:m.start()] + "*" + m.group() + "*" + body[m.end():]
            pos = m.end() + 2
            found_n += 1
            rows.append((pdf, ph, "", mark))
        out += [parts[k], body]
    text = "".join(out)
    text = re.sub(r"\* +\*", " ", text)              # two phrases side by side: one
    text = re.sub(r"(?<=\w)\*\. \*(?=\w)", ". ", text)     # abbreviations in italic: Trans. Amer. Math. Soc.
    text = text.replace("*rēs* verœ", "*rēs verœ*")      # the œ spoils the slant of verœ: the phrase is italic
    # the numbered labels: "Definition 3." "Assumption 4." "Category I." are italic, numeral and all
    text = re.sub(r"^(\+ |> )?\*?(Definition|Assumption|Category)\*? (\d+[a-z]?|[IVX]+)\.(?!\*)", r"\1*\2 \3.*", text,
                  flags=re.M)
    text = part_four(text)
    OUT.write_text(text, encoding="utf-8")
    LIST.write_text("# Italics found on the scan\n\nBy scripts/find_italics.py from the slant of each word. Mark a wrong "
                    "row `drop`, add a missed phrase as `keep`.\n\n| PDF | phrase | found | mark |\n|---|---|---|---|\n"
                    + "\n".join(f"| {p} | {ph} | {f} | {m} |" for p, ph, f, m in rows) + "\n", encoding="utf-8")
    print(f"{found_n} italic phrases set; {missed} not found in the text")


if __name__ == "__main__":
    main()
