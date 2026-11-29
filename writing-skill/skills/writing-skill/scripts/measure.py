#!/usr/bin/env python3
"""Measure the layout of a PDF so a document can be rebuilt without redesigning it.

Usage: python3 measure.py original.pdf [page,page,...]      (needs: pip install pymupdf)

Prints, per page: every text line (x start, x end, baseline, font, size, text), every
image (position and size in points), and table rules (x positions, colour, width).
Name this file anything except inspect.py (that clashes with a Python module).
"""
import collections
import sys

import pymupdf


def main(path, pages=None):
    d = pymupdf.open(path)
    print(f"pages={len(d)} size={d[0].rect.width:.1f}x{d[0].rect.height:.1f} pt (A4 = 595.3x841.9, Letter = 612x792)")
    for pno, p in enumerate(d, 1):
        if pages and pno not in pages:
            continue
        print(f"=== page {pno}")
        items = []
        for b in p.get_text("dict")["blocks"]:
            if b["type"] == 1:
                r = b["bbox"]
                items.append((r[1], f"IMG  x0={r[0]:.1f} w={r[2]-r[0]:.1f} h={r[3]-r[1]:.1f} top={r[1]:.1f} bottom={r[3]:.1f}"))
                continue
            for l in b["lines"]:
                t = "".join(s["text"] for s in l["spans"]).strip()
                if t:
                    s = l["spans"][0]
                    items.append((s["origin"][1], f"x0={l['bbox'][0]:.1f} x1={l['bbox'][2]:.1f} base={s['origin'][1]:.1f} "
                                                  f"{s['font']} {s['size']:.1f} | {t[:70]}"))
        for _, t in sorted(items):
            print(t)
        rules = collections.defaultdict(set)
        for dr in p.get_drawings():
            key = (tuple(round(c, 2) for c in (dr.get("color") or ())), round(dr.get("width") or 0, 2))
            for it in dr["items"]:
                if it[0] == "re" and it[1].width < 1.5:
                    rules[key].add(round(it[1].x0, 1))
                elif it[0] == "l" and abs(it[1].x - it[2].x) < 0.5:
                    rules[key].add(round(it[1].x, 1))
        for (col, w), xs in rules.items():
            print(f"  table rules colour={col} width={w} x={sorted(xs)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sel = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else None
    main(sys.argv[1], sel)
