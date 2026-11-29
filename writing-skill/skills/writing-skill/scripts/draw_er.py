#!/usr/bin/env python3
"""Draw an ER diagram in plain black line-art from a JSON spec, then check it for collisions.

Usage:  python3 draw_er.py spec.json out.png        (needs: pip install matplotlib)

Notations (copy the samples in ../samples/):
  "chen"       entities = rectangles, relationships = diamonds, attributes = ellipses,
               cardinality = text labels such as 1, N, M or (1,N) beside each line.
  "crowsfoot"  entities = boxes with a header and an attribute list; relationships = lines
               with a name; cardinality = end symbols (bar = one, crow's foot = many, circle = zero).

Spec (all coordinates in points, x to the right, y downwards; "pos" is optional everywhere):
{
  "notation": "chen",
  "entities": [
    {"name": "Station", "attributes": ["*Station_id", "Station_name", "Zone_id"], "pos": [300, 120]},
    {"name": "Dependant", "weak": true, "attributes": [{"name": "Name", "key": true}]}
  ],
  "relationships": [
    {"name": "has", "between": ["Zone", "Station"], "cardinality": ["1", "N"],
     "attributes": ["Since"], "identifying": false, "pos": [200, 120]}
  ]
}
Attributes: a string ("*Name" marks a key) or an object with "name" and optional "key",
"fk" (crow's foot), "multivalued", "derived", "partial" (partial key of a weak entity, Chen), "pos".
cardinality[i] belongs to the end at between[i]. Chen prints it as given. Crow's foot accepts
"1" (one and only one), "0..1", "1..N" (one or more), "0..N" (zero or more), "N"/"M"/"*" (many).

Output: out.png (300 dpi, white background), out.layout.json (the positions used, so you can
move things and run again), and a report. Exit code 0 = PASS, 1 = collisions found.
Every collision must be fixed (move "pos" values or let the script spread the layout) before
the diagram is used. Look at the PNG yourself afterwards as well.
"""
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle
from matplotlib.textpath import TextPath

FS = 10                      # font size (pt) at natural size
from matplotlib import font_manager as _fm
_have = {f.name for f in _fm.fontManager.ttflist}
FAMILY = next((f for f in ("Times New Roman", "Liberation Serif", "Nimbus Roman", "DejaVu Serif") if f in _have), "serif")
FONT = FontProperties(family=FAMILY, size=FS)
BOLD = FONT.copy(); BOLD.set_weight("bold")
LW = 1.0
GAP = 4.0                    # minimum clearance between objects (pt)
PAGE_W = 487.0               # A4 text width with the default margins (pt)


# ---------------------------------------------------------------- geometry helpers
def text_w(s, prop=FONT):
    return TextPath((0, 0), s or " ", prop=prop).get_extents().width


def rect_poly(cx, cy, w, h):
    return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]


def diamond_poly(cx, cy, w, h):
    return [(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)]


def ellipse_poly(cx, cy, w, h, n=28):
    return [(cx + w / 2 * math.cos(2 * math.pi * i / n), cy + h / 2 * math.sin(2 * math.pi * i / n)) for i in range(n)]


def grow(poly, d):
    """Expand a convex polygon outward by about d points."""
    cx = sum(p[0] for p in poly) / len(poly); cy = sum(p[1] for p in poly) / len(poly)
    out = []
    for x, y in poly:
        vx, vy = x - cx, y - cy
        L = math.hypot(vx, vy) or 1
        out.append((x + vx / L * d, y + vy / L * d))
    return out


def seg_x(a, b, c, d):
    """True if segment ab properly intersects segment cd."""
    def orient(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    return (o1 * o2 < 0) and (o3 * o4 < 0)


def inside(pt, poly):
    x, y = pt; n = len(poly); res = False
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            res = not res
    return res


def edges(poly):
    return [(poly[i], poly[(i + 1) % len(poly)]) for i in range(len(poly))]


def seg_hits_poly(a, b, poly):
    if inside(a, poly) or inside(b, poly):
        return True
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return inside(mid, poly) or any(seg_x(a, b, c, d) for c, d in edges(poly))


def polys_overlap(p, q):
    return any(inside(v, q) for v in p) or any(inside(v, p) for v in q) or \
        any(seg_x(a, b, c, d) for a, b in edges(p) for c, d in edges(q))


def clip_to_border(inner, outer, poly):
    """Point where the segment from inner (inside poly) to outer leaves poly."""
    best, bt = outer, 1.0
    for c, d in edges(poly):
        x1, y1 = inner; x2, y2 = outer; x3, y3 = c; x4, y4 = d
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        if abs(den) < 1e-9:
            continue
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den
        if 0 <= t <= 1 and 0 <= u <= 1 and t < bt:
            bt, best = t, (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    return best


def attr_obj(a):
    if isinstance(a, str):
        key = a.startswith("*")
        return {"name": a[1:] if key else a, "key": key}
    return dict(a)


# ---------------------------------------------------------------- layout
def grid_order(spec):
    """Order entities so that related entities sit next to each other (breadth first)."""
    names = [e["name"] for e in spec["entities"]]
    adj = {n: [] for n in names}
    for r in spec.get("relationships", []):
        a, b = r["between"][0], r["between"][-1]
        if a in adj and b in adj and a != b:
            adj[a].append(b); adj[b].append(a)
    seen, order = set(), []
    for start in sorted(names, key=lambda n: -len(adj[n])):
        if start in seen:
            continue
        queue = [start]; seen.add(start)
        while queue:
            n = queue.pop(0); order.append(n)
            for m in adj[n]:
                if m not in seen:
                    seen.add(m); queue.append(m)
    return order


def auto_positions(spec, sx, sy, stagger):
    order = grid_order(spec)
    cols = max(1, math.ceil(math.sqrt(len(order))))
    pos = {}
    for i, n in enumerate(order):
        r, c = divmod(i, cols)
        pos[n] = (c * sx + (sx / 2 if (r % 2 and stagger) else 0), r * sy)   # Chen: stagger rows to reduce crossings
    return pos


def spread(n, free_arcs):
    """Place n angles in the free arcs, proportionally to arc length, evenly inside each arc."""
    total = sum(b - a for a, b in free_arcs)
    if n == 0 or total <= 0:
        return []
    counts = [max(0, round(n * (b - a) / total)) for a, b in free_arcs]
    while sum(counts) > n:
        counts[counts.index(max(counts))] -= 1
    while sum(counts) < n:
        i = max(range(len(free_arcs)), key=lambda k: (free_arcs[k][1] - free_arcs[k][0]) / (counts[k] + 1))
        counts[i] += 1
    out = []
    for (a, b), k in zip(free_arcs, counts):
        out += [a + (b - a) * (j + 1) / (k + 1) for j in range(k)]
    return out


def free_arcs(blocked, half_width):
    """Arcs (radians) of the full circle not within half_width of any blocked direction."""
    if not blocked:
        return [(-math.pi / 2, 1.5 * math.pi)]
    bl = sorted(b % (2 * math.pi) for b in blocked)
    arcs = []
    for i, b in enumerate(bl):
        nxt = bl[(i + 1) % len(bl)] + (2 * math.pi if i == len(bl) - 1 else 0)
        a0, a1 = b + half_width, nxt - half_width
        if a1 > a0:
            arcs.append((a0, a1))
    return arcs


# ---------------------------------------------------------------- build the scene
def build(spec, scale):
    chen = spec.get("notation", "chen").lower().startswith("chen")
    ents = {e["name"]: e for e in spec["entities"]}
    rels = spec.get("relationships", [])
    objs = []        # dict(kind, id, poly, draw)
    lines = []       # dict(a, b, ends=(id1, id2), kind)
    labels = []      # dict(text, x, y, w, h, owner)

    # entity sizes
    size = {}
    for n, e in ents.items():
        attrs = [attr_obj(a) for a in e.get("attributes", [])]
        if chen:
            size[n] = (max(70, text_w(n, BOLD) + 24), 28)
        else:
            w = max([text_w(n, BOLD)] + [text_w(a["name"] + (" (FK)" if a.get("fk") else "")) for a in attrs]) + 20
            size[n] = (max(110, w), 24 + max(1, len(attrs)) * 15 + 8)
    maxw = max(s[0] for s in size.values()); maxh = max(s[1] for s in size.values())
    if chen:
        sx, sy = (maxw + 150) * scale, (maxh + 150) * scale
    else:
        sx, sy = (maxw + 110) * scale, (maxh + 90) * scale
    auto = auto_positions(spec, sx, sy, chen)
    pos = {n: tuple(ents[n].get("pos") or auto[n]) for n in ents}

    # entities
    for n, e in ents.items():
        cx, cy = pos[n]; w, h = size[n]
        objs.append({"kind": "entity", "id": n, "poly": rect_poly(cx, cy, w, h), "c": (cx, cy), "w": w, "h": h,
                     "weak": e.get("weak", False), "attrs": [attr_obj(a) for a in e.get("attributes", [])]})
    by_id = {o["id"]: o for o in objs}

    if chen:
        # relationships: diamond between the entities, offset when the same pair has several
        pair_count = {}
        for i, r in enumerate(rels):
            a, b = r["between"][0], r["between"][-1]
            key = tuple(sorted((a, b)))
            k = pair_count.get(key, 0); pair_count[key] = k + 1
            ax, ay = pos[a]; bx, by = pos[b]
            dw = max(64, text_w(r["name"]) + 34); dh = max(38, dw * 0.55)
            if r.get("pos"):
                cx, cy = r["pos"]
            elif a == b:                       # recursive relationship: diamond beside the entity
                cx, cy = ax + by_id[a]["w"] / 2 + dw / 2 + 50, ay - 70 - 60 * k
            else:
                L = math.hypot(bx - ax, by - ay) or 1
                nx, ny = -(by - ay) / L, (bx - ax) / L
                off = (dh + 40) * ((k + 1) // 2) * (1 if k % 2 else -1)     # 0, +1, -1, +2, ... steps
                cx, cy = (ax + bx) / 2 + nx * off, (ay + by) / 2 + ny * off
            rid = f"rel{i}:{r['name']}"
            objs.append({"kind": "rel", "id": rid, "poly": diamond_poly(cx, cy, dw, dh), "c": (cx, cy), "w": dw, "h": dh,
                         "name": r["name"], "ident": r.get("identifying", False),
                         "attrs": [attr_obj(x) for x in r.get("attributes", [])]})
            by_id[rid] = objs[-1]
            card = r.get("cardinality", [])
            ends = r["between"] if a != b else [a, a]
            for j, en in enumerate(ends):
                eo = by_id[en]
                if a == b:   # two separate lines for a recursive relationship
                    ex, ey = eo["c"][0] + (eo["w"] / 4 if j else -eo["w"] / 4), eo["c"][1]
                else:
                    ex, ey = eo["c"]
                p1 = clip_to_border((ex, ey), (cx, cy), eo["poly"]) if a != b else (ex, ey - eo["h"] / 2)
                p2 = clip_to_border((cx, cy), p1, diamond_poly(cx, cy, dw, dh))
                lines.append({"a": p1, "b": p2, "ends": (en, rid), "kind": "rel"})
                if j < len(card) and str(card[j]).strip():
                    t = str(card[j]); tw, th = text_w(t) + 2, FS
                    L = math.hypot(p2[0] - p1[0], p2[1] - p1[1]) or 1
                    nx, ny = -(p2[1] - p1[1]) / L, (p2[0] - p1[0]) / L
                    if ny > 0 or (abs(ny) < 1e-6 and nx < 0):
                        nx, ny = -nx, -ny               # first choice: above / to the right of the line
                    d = abs(nx) * tw / 2 + abs(ny) * th / 2 + GAP + 2
                    cands = []
                    for f in (0.5, 0.38, 0.62, 0.28, 0.72):
                        mx, my = p1[0] + (p2[0] - p1[0]) * f, p1[1] + (p2[1] - p1[1]) * f
                        cands += [(mx + nx * d, my + ny * d), (mx - nx * d, my - ny * d)]
                    labels.append({"text": t, "x": cands[0][0], "y": cands[0][1], "w": tw, "h": th, "owner": rid, "cands": cands})

        # attributes around entities and relationships, away from relationship lines
        for o in list(objs):
            if o["kind"] not in ("entity", "rel") or not o["attrs"]:
                continue
            cx, cy = o["c"]
            blocked = []
            for ln in lines:
                if o["id"] in ln["ends"]:
                    other = ln["b"] if o["kind"] == "entity" else ln["a"]
                    blocked.append(math.atan2(other[1] - cy, other[0] - cx))
            n = len(o["attrs"])
            sizes = [(text_w(a["name"]) + 22, 24) for a in o["attrs"]]
            R = max(o["w"] / 2 + max(s[0] for s in sizes) / 2 + 28, 36 + n * 13) * scale
            arcs = free_arcs(blocked, math.radians(28)) or [(-math.pi / 2, 1.5 * math.pi)]
            angs = spread(n, arcs) if blocked else [-math.pi / 2 + 2 * math.pi * k / n for k in range(n)]
            for a, (aw, ah), ang in zip(o["attrs"], sizes, angs):
                if a.get("pos"):
                    ax, ay = a["pos"]
                else:
                    ax, ay = cx + R * math.cos(ang), cy + R * 0.72 * math.sin(ang)
                aid = f"attr:{o['id']}:{a['name']}"
                poly = ellipse_poly(ax, ay, aw, ah)
                objs.append({"kind": "attr", "id": aid, "poly": poly, "c": (ax, ay), "w": aw, "h": ah, "a": a})
                p1 = clip_to_border(o["c"], (ax, ay), o["poly"])
                p2 = clip_to_border((ax, ay), p1, poly)
                lines.append({"a": p1, "b": p2, "ends": (o["id"], aid), "kind": "attr"})
    else:
        # crow's foot: orthogonal connectors between box sides
        side_use = {}
        plan = []
        for i, r in enumerate(rels):
            a, b = r["between"][0], r["between"][-1]
            A, B = by_id[a], by_id[b]
            (ax, ay), (bx, by) = A["c"], B["c"]
            gap_x = abs(bx - ax) - (A["w"] + B["w"]) / 2
            gap_y = abs(by - ay) - (A["h"] + B["h"]) / 2
            horiz = gap_x >= gap_y
            if horiz:
                sa, sb = ("R", "L") if bx > ax else ("L", "R")
            else:
                sa, sb = ("B", "T") if by > ay else ("T", "B")
            plan.append((i, r, a, b, sa, sb, horiz))
            side_use.setdefault((a, sa), []).append(i); side_use.setdefault((b, sb), []).append(i)

        def anchor(eid, side, i):
            o = by_id[eid]; cx, cy = o["c"]; w, h = o["w"], o["h"]
            lst = side_use[(eid, side)]; k = lst.index(i); m = len(lst)
            f = (k + 1) / (m + 1) - 0.5
            if side == "R": return (cx + w / 2, cy + f * h * 0.6), (1, 0)
            if side == "L": return (cx - w / 2, cy + f * h * 0.6), (-1, 0)
            if side == "B": return (cx + f * w * 0.6, cy + h / 2), (0, 1)
            return (cx + f * w * 0.6, cy - h / 2), (0, -1)

        for i, r, a, b, sa, sb, horiz in plan:
            (p, ua), (q, ub) = anchor(a, sa, i), anchor(b, sb, i)
            A, B = by_id[a], by_id[b]
            k = 1 if horiz else 0                       # coordinate that runs along the box sides
            ext = (lambda o: (o["c"][1] - o["h"] / 2, o["c"][1] + o["h"] / 2)) if horiz else                   (lambda o: (o["c"][0] - o["w"] / 2, o["c"][0] + o["w"] / 2))
            lo = max(ext(A)[0], ext(B)[0]) + 10; hi = min(ext(A)[1], ext(B)[1]) - 10
            if hi >= lo and len(side_use[(a, sa)]) == 1 and len(side_use[(b, sb)]) == 1:
                v = min(max((p[k] + q[k]) / 2, lo), hi)  # boxes overlap: one straight line
                p = (p[0], v) if horiz else (v, p[1]); q = (q[0], v) if horiz else (v, q[1])
            if horiz:
                xm = (p[0] + q[0]) / 2
                pts = [p, (xm, p[1]), (xm, q[1]), q]
            else:
                ym = (p[1] + q[1]) / 2
                pts = [p, (p[0], ym), (q[0], ym), q]
            rid = f"rel{i}:{r.get('name', '')}"
            for s0, s1 in zip(pts, pts[1:]):
                if math.hypot(s1[0] - s0[0], s1[1] - s0[1]) > 0.5:
                    lines.append({"a": s0, "b": s1, "ends": (a, b), "kind": "rel", "rid": rid})
            card = r.get("cardinality", ["", ""])
            objs.append({"kind": "cf-end", "id": rid + ":A", "p": p, "u": ua, "card": str(card[0]) if card else ""})
            objs.append({"kind": "cf-end", "id": rid + ":B", "p": q, "u": ub, "card": str(card[-1]) if card else ""})
            if r.get("name"):
                t = r["name"]; tw, th = text_w(t) + 2, FS
                segs = sorted([(s0, s1) for s0, s1 in zip(pts, pts[1:]) if math.hypot(s1[0] - s0[0], s1[1] - s0[1]) > 0.5],
                              key=lambda sg: -math.hypot(sg[1][0] - sg[0][0], sg[1][1] - sg[0][1]))
                cands = []
                for s0, s1 in segs:
                    mx, my = (s0[0] + s1[0]) / 2, (s0[1] + s1[1]) / 2
                    if abs(s1[1] - s0[1]) < 0.5:     # horizontal segment: above, then below
                        cands += [(mx, my - th / 2 - GAP - 3), (mx, my + th / 2 + GAP + 3)]
                    else:                            # vertical segment: right, then left
                        cands += [(mx + tw / 2 + GAP + 3, my), (mx - tw / 2 - GAP - 3, my)]
                labels.append({"text": t, "x": cands[0][0], "y": cands[0][1], "w": tw, "h": th, "owner": rid, "cands": cands})
    place_labels(objs, lines, labels)
    return chen, objs, lines, labels, pos


def label_clear(lp, shapes, lines, placed):
    if any(polys_overlap(grow(lp, GAP / 2), grow(s, GAP / 2)) for s in shapes):
        return False
    if any(seg_hits_poly(ln["a"], ln["b"], grow(lp, GAP)) for ln in lines):
        return False
    return not any(polys_overlap(grow(lp, GAP / 2), grow(q, GAP / 2)) for q in placed)


def place_labels(objs, lines, labels):
    shapes = [o["poly"] for o in objs if "poly" in o]
    placed = []
    for l in labels:
        for x, y in l.get("cands", [(l["x"], l["y"])]):
            if label_clear(rect_poly(x, y, l["w"], l["h"]), shapes, lines, placed):
                l["x"], l["y"] = x, y
                break
        placed.append(rect_poly(l["x"], l["y"], l["w"], l["h"]))


# ---------------------------------------------------------------- collision check
def check(chen, objs, lines, labels):
    problems, warnings = [], []
    shapes = [o for o in objs if "poly" in o]
    lab_polys = [(l, rect_poly(l["x"], l["y"], l["w"], l["h"])) for l in labels]
    # shapes against shapes
    for i in range(len(shapes)):
        for j in range(i + 1, len(shapes)):
            if polys_overlap(grow(shapes[i]["poly"], GAP / 2), grow(shapes[j]["poly"], GAP / 2)):
                problems.append(f"shapes too close or overlapping: {shapes[i]['id']} / {shapes[j]['id']}")
    # labels against shapes, labels and lines
    for k, (l, lp) in enumerate(lab_polys):
        for s in shapes:
            if polys_overlap(grow(lp, GAP / 2), grow(s["poly"], GAP / 2)):
                problems.append(f"label '{l['text']}' touches {s['id']}")
        for l2, lp2 in lab_polys[k + 1:]:
            if polys_overlap(grow(lp, GAP / 2), grow(lp2, GAP / 2)):
                problems.append(f"labels '{l['text']}' and '{l2['text']}' touch")
        for ln in lines:
            if seg_hits_poly(ln["a"], ln["b"], grow(lp, GAP)):
                problems.append(f"a line runs through or against label '{l['text']}'")
    # lines against unrelated shapes
    for ln in lines:
        for s in shapes:
            if s["id"] in ln["ends"]:
                continue
            if seg_hits_poly(ln["a"], ln["b"], grow(s["poly"], GAP / 2)):
                problems.append(f"line {ln['ends'][0]} - {ln['ends'][1]} passes through {s['id']}")
    # crossings
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            a, b = lines[i], lines[j]
            if set(a["ends"]) & set(b["ends"]):
                continue
            if seg_x(a["a"], a["b"], b["a"], b["b"]):
                warnings.append(f"lines cross: {a['ends'][0]} - {a['ends'][1]} and {b['ends'][0]} - {b['ends'][1]}")
    return sorted(set(problems)), sorted(set(warnings))


# ---------------------------------------------------------------- draw
def draw(chen, objs, lines, labels, out):
    xs, ys = [], []
    for o in objs:
        for x, y in o.get("poly", [o.get("p", (0, 0))]):
            xs.append(x); ys.append(y)
    for l in labels:
        xs += [l["x"] - l["w"] / 2, l["x"] + l["w"] / 2]; ys += [l["y"] - l["h"] / 2, l["y"] + l["h"] / 2]
    pad = 14
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    W, H = x1 - x0, y1 - y0
    fig = plt.figure(figsize=(W / 72, H / 72), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(x0, x1); ax.set_ylim(y1, y0); ax.axis("off")
    fig.patch.set_facecolor("white")
    k = dict(lw=LW, color="black")
    for ln in lines:
        ax.plot([ln["a"][0], ln["b"][0]], [ln["a"][1], ln["b"][1]], solid_capstyle="butt", zorder=1, **k)
    for o in objs:
        kind = o["kind"]
        if kind == "entity":
            cx, cy = o["c"]; w, h = o["w"], o["h"]
            ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fill=True, fc="white", ec="black", lw=LW, zorder=2))
            if o["weak"]:
                ax.add_patch(Rectangle((cx - w / 2 + 3, cy - h / 2 + 3), w - 6, h - 6, fill=False, ec="black", lw=LW, zorder=3))
            if chen:
                ax.text(cx, cy, o["id"], ha="center", va="center", fontproperties=BOLD, zorder=4)
            else:
                ax.text(cx, cy - h / 2 + 12, o["id"], ha="center", va="center", fontproperties=BOLD, zorder=4)
                ax.plot([cx - w / 2, cx + w / 2], [cy - h / 2 + 24, cy - h / 2 + 24], zorder=3, **k)
                for j, a in enumerate(o["attrs"]):
                    t = a["name"] + (" (FK)" if a.get("fk") else "")
                    ty = cy - h / 2 + 24 + 4 + 15 * j + 7.5
                    ax.text(cx - w / 2 + 8, ty, t, ha="left", va="center", fontproperties=FONT, zorder=4)
                    if a.get("key"):
                        ax.plot([cx - w / 2 + 8, cx - w / 2 + 8 + text_w(a["name"])], [ty + 5.5, ty + 5.5], lw=0.7, color="black", zorder=4)
        elif kind == "rel":
            ax.add_patch(Polygon(o["poly"], closed=True, fc="white", ec="black", lw=LW, zorder=2))
            if o["ident"]:
                ax.add_patch(Polygon(grow(o["poly"], -4), closed=True, fill=False, ec="black", lw=LW, zorder=3))
            ax.text(o["c"][0], o["c"][1], o["name"], ha="center", va="center", fontproperties=FONT, zorder=4)
        elif kind == "attr":
            a = o["a"]; cx, cy = o["c"]
            ax.add_patch(Ellipse((cx, cy), o["w"], o["h"], fc="white", ec="black", lw=LW, ls="--" if a.get("derived") else "-", zorder=2))
            if a.get("multivalued"):
                ax.add_patch(Ellipse((cx, cy), o["w"] - 6, o["h"] - 6, fill=False, ec="black", lw=LW, zorder=3))
            ax.text(cx, cy, a["name"], ha="center", va="center", fontproperties=FONT, zorder=4)
            if a.get("key") or a.get("partial"):   # key: solid underline; partial key of a weak entity: dashed
                tw = text_w(a["name"]); ax.plot([cx - tw / 2, cx + tw / 2], [cy + 5.5, cy + 5.5], lw=0.7, color="black",
                                                ls="--" if a.get("partial") else "-", zorder=4)
        elif kind == "cf-end":
            draw_crowsfoot_end(ax, o["p"], o["u"], o["card"])
    for l in labels:
        ax.text(l["x"], l["y"], l["text"], ha="center", va="center", fontproperties=FONT, zorder=5)
    fig.savefig(out, dpi=300, facecolor="white")
    plt.close(fig)
    return W, H


def draw_crowsfoot_end(ax, p, u, card):
    """Crow's foot end symbols, drawn outward from the box border at p in direction u."""
    c = card.replace(" ", "").upper().replace("*", "N").replace("M", "N")
    many = c.endswith("N") or c in ("MANY",)
    zero = c.startswith("0")
    px, py = p; ux, uy = u; nx, ny = -uy, ux
    k = dict(lw=LW, color="black", zorder=3, solid_capstyle="butt")

    def at(d, s=0):
        return (px + ux * d + nx * s, py + uy * d + ny * s)

    def bar(d):
        a, b = at(d, -7), at(d, 7); ax.plot([a[0], b[0]], [a[1], b[1]], **k)
    if many:
        tip = at(13)
        for s in (-8, 0, 8):
            e = at(0, s); ax.plot([tip[0], e[0]], [tip[1], e[1]], **k)
        if zero:
            cx, cy = at(24); ax.add_patch(Circle((cx, cy), 4.5, fc="white", ec="black", lw=LW, zorder=4))
        else:
            bar(18)
    else:
        if zero:
            bar(9); cx, cy = at(20); ax.add_patch(Circle((cx, cy), 4.5, fc="white", ec="black", lw=LW, zorder=4))
        else:
            bar(8); bar(14)


# ---------------------------------------------------------------- main
def main(spec_path, out):
    spec = json.loads(Path(spec_path).read_text(encoding="utf8"))
    names = {e["name"] for e in spec["entities"]}
    for r in spec.get("relationships", []):
        for n in r["between"]:
            if n not in names:
                sys.exit(f"Relationship '{r.get('name')}' refers to unknown entity '{n}'")
    placed_by_hand = all(e.get("pos") for e in spec["entities"])
    scale, best = 0.7, None
    for attempt in range(10):                     # spread an automatic layout until it is clean
        chen, objs, lines, labels, pos = build(spec, scale)
        problems, warnings = check(chen, objs, lines, labels)
        if best is None or (len(problems), len(warnings)) < (len(best[0]), len(best[1])):
            best = (problems, warnings, chen, objs, lines, labels, pos, scale)
        if (not problems and not warnings) or placed_by_hand:
            break
        scale *= 1.18
    problems, warnings, chen, objs, lines, labels, pos, scale = best
    W, H = draw(chen, objs, lines, labels, out)
    layout = {"entities": {n: [round(x, 1), round(y, 1)] for n, (x, y) in pos.items()},
              "relationships": {o["id"]: [round(o["c"][0], 1), round(o["c"][1], 1)] for o in objs if o["kind"] == "rel"}}
    Path(str(out) + "").with_suffix(".layout.json").write_text(json.dumps(layout, indent=2), encoding="utf8")
    printed = FS * min(1.0, 440 / W)
    print(f"{'PASS' if not problems else 'FAIL'} {out}  ({W:.0f} x {H:.0f} pt; text prints at about {printed:.1f} pt when 440 pt wide)")
    for p in problems:
        print("   - " + p)
    for w in warnings:
        print("   ~ " + w + " (reposition to remove it if you can)")
    if printed < 7:
        print("   ~ the diagram is large: use a landscape page, a wider figure, or split it into linked views")
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
