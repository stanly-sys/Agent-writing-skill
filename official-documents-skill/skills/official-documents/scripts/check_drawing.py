#!/usr/bin/env python3
"""Check that a drawing is plain black line-art before it goes into a document.

Usage: python3 check_drawing.py figure.png [more.png ...]
       (SVG: convert first with  rsvg-convert -d 300 -p 300 in.svg -o in.png)

Fails if it finds: any colour, grey shading or filled areas, or evenly spaced
horizontal lines (gridlines). Exit code 0 = all pass, 1 = something failed.
"""
import sys
from PIL import Image


def check(path):
    im = Image.open(path).convert("RGB")
    im.thumbnail((1600, 1600))
    w, h = im.size
    px = im.load()
    total = w * h
    colour = grey = dark = 0
    rows = []  # per row: (longest dark run length, start x, end x)
    for y in range(h):
        run = best = 0
        start = bs = 0
        for x in range(w):
            r, g, b = px[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if max(r, g, b) - min(r, g, b) > 40 and lum < 245:
                colour += 1
            if lum < 200:
                dark += 1
                if run == 0:
                    start = x
                run += 1
                if run > best:
                    best, bs = run, start
            else:
                run = 0
            if 90 < lum < 225 and max(r, g, b) - min(r, g, b) <= 40:
                grey += 1
        rows.append((best, bs, bs + best))
    problems = []
    if colour / total > 0.001:
        problems.append(f"colour found in {colour / total:.2%} of pixels (must be black only)")
    if grey / total > 0.06:
        problems.append(f"grey shading or fill in {grey / total:.2%} of pixels (no fills or shading)")
    if dark / total > 0.20:
        problems.append(f"{dark / total:.0%} of the image is dark (looks like filled shapes; use outlines)")
    # Gridlines = 3+ long horizontal lines with the same start/end and even spacing.
    # (Box edges in diagrams have varied widths or uneven spacing, so they are not flagged.)
    lines, cur = [], None
    for y, (best, x0, x1) in enumerate(rows):
        if best > 0.3 * w:
            if cur and y - cur[3] <= 1 and abs(x0 - cur[1]) < 4 and abs(x1 - cur[2]) < 4:
                cur[3] = y
            else:
                cur = [y, x0, x1, y]
                lines.append(cur)
        else:
            cur = None
    tol = 0.02 * w

    def joined(ya, yb, x):
        """True if a vertical line runs between two horizontal lines at column x."""
        col = [0.299 * px[min(max(x, 0), w - 1), y][0] + 0.587 * px[min(max(x, 0), w - 1), y][1]
               + 0.114 * px[min(max(x, 0), w - 1), y][2] < 200 for y in range(ya, yb + 1)]
        return sum(col) >= 0.9 * len(col)

    worst = 0
    for a in lines:
        same = sorted((b for b in lines if abs(b[1] - a[1]) <= tol and abs(b[2] - a[2]) <= tol), key=lambda b: b[0])
        if len(same) < 3:
            continue
        # each gap: (spacing, joined-by-vertical-at-either-end)
        gaps = [(b[0] - c[0], joined(c[0], b[0], c[1] + 1) or joined(c[0], b[0], c[2] - 2)) for c, b in zip(same, same[1:])]
        streak = best_streak = 1
        for (g1, j1), (g2, j2) in zip(gaps, gaps[1:]):
            even = g1 > 3 and abs(g1 - g2) <= max(2, 0.08 * g1)
            streak = streak + 1 if (even and j1 == j2) else 1   # boxes alternate joined/unjoined; grids don't
            best_streak = max(best_streak, streak)
        if best_streak >= 2:
            worst = max(worst, best_streak + 1)
    if worst >= 3:
        problems.append(f"{worst} evenly spaced horizontal lines (gridlines or rules; remove them)")
    return problems


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    bad = 0
    for p in sys.argv[1:]:
        probs = check(p)
        print(("PASS " if not probs else "FAIL ") + p)
        for q in probs:
            print("   - " + q)
        bad += bool(probs)
    sys.exit(1 if bad else 0)
