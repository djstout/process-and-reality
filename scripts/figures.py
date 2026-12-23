#!/usr/bin/env python3
"""Crop the book's two figures, DIAGRAMS I and II (pp. 450-451, PDF 464-465), from the scan.

    python3 scripts/figures.py      # writes artwork/figures/diagrams-1.jpg and diagrams-2.jpg

Each runs from its title to just above the first line of text below it, across the text's width. The paper is
whitened and the ink darkened; saved as baseline RGB JPEG, as the handbook asks.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crops  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "artwork" / "figures"

# PDF page: (name, box on the full-size page image: left, top (above the title), right, bottom (above the text))
FIGURES = {
    464: ("diagrams-1", (300, 335, 2200, 1940)),
    465: ("diagrams-2", (60, 320, 1940, 2180)),
}


def main():
    OUT.mkdir(exist_ok=True)
    for pdf, (name, box) in FIGURES.items():
        im = crops.page_image(pdf).crop(box)
        im = ImageOps.autocontrast(im, cutoff=(1, 2))
        im = im.point(lambda v: 255 if v > 200 else int(v * 0.9))        # paper to white, ink a little darker
        im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
        path = OUT / f"{name}.jpg"
        im.convert("RGB").save(path, "JPEG", quality=90, progressive=False, subsampling=0, optimize=True)
        print(path.relative_to(ROOT), im.size)


if __name__ == "__main__":
    main()
