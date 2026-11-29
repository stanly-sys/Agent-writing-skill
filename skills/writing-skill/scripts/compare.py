#!/usr/bin/env python3
"""Compare a rebuilt document with the original, page by page and line by line.

Usage: python3 compare.py original.pdf rebuilt.pdf        (needs: pip install pymupdf)
       (render a .docx first: soffice --headless --convert-to pdf rebuilt.docx)

Passes when: same page count; every page starts and ends on the same line; no line
rewrapped; nothing moved more than 3 pt (about 1 mm); same words. Exit code 0 = pass, 1 = differences.
"""
import re
import sys

import pymupdf

TOL = 3.0   # points (about 1 mm): differences smaller than this are invisible in print

BULLETS = str.maketrans({"\uf0b7": "\u2022", "\u25cf": "\u2022", "\uf0a7": "\u2022", "\u25aa": "\u2022"})


def pages(path):
    out = []
    for p in pymupdf.open(path):
        lines = []
        for b in p.get_text("dict")["blocks"]:
            if b["type"] == 1:
                lines.append((b["bbox"][1], "IMG", b["bbox"][0]))
                continue
            for l in b["lines"]:
                t = "".join(s["text"] for s in l["spans"]).strip().translate(BULLETS)
                if t:
                    lines.append((l["spans"][0]["origin"][1], t[:40], l["bbox"][0]))
        lines.sort()
        seen = {}
        for i, (y, t, x) in enumerate(lines):      # repeated lines/images matched in page order
            seen[t] = seen.get(t, 0) + 1
            if seen[t] > 1 or t == "IMG":
                lines[i] = (y, f"{t} #{seen[t]}", x)
        out.append(lines)
    return out


def words(path):
    text = "".join(p.get_text() for p in pymupdf.open(path)).translate(BULLETS)
    return sorted(w for w in re.split(r"\s+", text) if w and not w.isdigit())


def main(a_path, b_path):
    A, B = pages(a_path), pages(b_path)
    ok = len(A) == len(B)
    print(f"pages: {len(A)} vs {len(B)}" + ("" if ok else "  <-- DIFFERENT"))
    for i, (a, b) in enumerate(zip(A, B), 1):
        if not a or not b:
            continue
        pos = {}
        for y, t, x in b:
            pos.setdefault(t, (y, x))
        rewrapped = [t for _, t, _ in a if t not in pos]
        moved = [(round(pos[t][0] - y, 1), round(pos[t][1] - x, 1), t) for y, t, x in a
                 if t in pos and (abs(pos[t][0] - y) > TOL or abs(pos[t][1] - x) > 1.5)]
        same_ends = a[0][1] == b[0][1] and a[-1][1] == b[-1][1]
        flag = "" if (same_ends and not rewrapped and not moved) else "  <-- CHECK"
        ok = ok and not flag
        print(f"p{i}: first {a[0][1]!r} / {b[0][1]!r} | last {a[-1][1]!r} / {b[-1][1]!r} | "
              f"rewrapped={len(rewrapped)} moved>{TOL}pt={len(moved)}{flag}")
        for t in rewrapped[:4]:
            print("    rewrapped:", t)
        for m in moved[:4]:
            print("    moved (dy, dx, line):", m)
    wa, wb = words(a_path), words(b_path)
    if wa != wb:
        ok = False
        only_a = sorted(set(wa) - set(wb))[:10]
        only_b = sorted(set(wb) - set(wa))[:10]
        print("WORDS DIFFER. only in original:", only_a, " only in rebuilt:", only_b)
    else:
        print("words: identical")
    print("RESULT:", "PASS" if ok else "DIFFERENCES FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
