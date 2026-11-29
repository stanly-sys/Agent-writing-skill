# Drawings: plain black line-art

Every drawing in a document follows these rules unless the user explicitly asks for something else. This covers diagrams, flowcharts, charts, graphs, organisation charts, timelines, sequence diagrams, network diagrams and ER diagrams (which also follow `er-diagrams.md`). When editing a diagram inside a user's file, keep that diagram's existing style instead.

Essays contain no diagrams unless the user or the assignment asks for one.

## 1. Rules

1. **Black only.** All lines, arrows, text and markers are black (#000000) on a white background. No colour anywhere, not even one accent.
2. **No fill.** Shapes, bars, boxes, nodes, wedges and areas are outlines only. No grey shading, gradients, patterns standing in for fills, or filled backgrounds behind labels or legends.
3. **No gridlines or background lines.** Charts have no horizontal or vertical gridlines, reference bands, or frame around the plot or legend. Keep only the axis lines needed to read the values.
4. **Plain.** No shadows, 3-D effects, icons, clip art, photos, decorative borders or rounded "card" styling. Use simple shapes: rectangles, ellipses and diamonds.
5. **Tell series apart without colour.** Use line style (solid, dashed, dotted), hollow marker shapes (circle, square, triangle) and direct labels.
6. **Text matches the document.** A serif font (Times New Roman or Liberation Serif), 9 to 11 pt at the printed size. Labels are horizontal, short and in sentence case. Axis titles include units: "Time (ms)".
7. **Readable when printed.** Lines about 1 pt thick at the printed size. Export PNG at 300 dpi, about 440 pt wide for a full-width figure and no taller than about 330 pt.
8. **Accurate.** Plot real data only. Bar chart axes start at zero. Never smooth, extrapolate or invent points.
9. **Captioned.** Every drawing gets `Figure N: …` below it and is mentioned in the text before it appears.
10. **Deterministic.** Build exact technical diagrams with code or explicit shapes (Graphviz, Mermaid, matplotlib, SVG, `scripts/draw_er.py`). Never use an AI image generator for a diagram whose labels, symbols or connectors must be exact.

## 2. Layout and connector rules

- **No collisions.** Text, shapes, labels, symbols and connectors must not overlap, touch or hide one another. A label that nearly touches a line is not acceptable just because it is still readable.
- Keep text inside its shape with comfortable padding. Labels never sit on top of a connector line.
- Connectors attach to the correct shape boundary and never pass through other shapes, text or labels. Route around them.
- Avoid crossings: reposition nodes or reroute first. If a crossing cannot be avoided, make it unmistakable and never let it look like a junction. Use junction dots only where lines truly join.
- Where several connectors meet one shape, spread the attachment points around it.
- Keep relationship labels, cardinalities, arrowheads and endpoint marks unambiguous and close to the end they describe.
- Do not crowd a large diagram: widen the canvas, use landscape, or split it into clearly linked views.
- Keep the editable source (`.dot`, `.mmd`, `.py`, `.json`, `.svg`) next to the rendered figure, and make sure they show the same final diagram.

## 3. How to draw

Use whichever tool fits and is available, then run the check in section 4. `scripts/render_drawing.sh` renders and checks in one step.

### Flowcharts, process, organisation and network diagrams: Graphviz
Start from `assets/plain.dot` and copy its three attribute lines (`graph`, `node`, `edge`) to the top of your file. Use `rankdir=LR` for long linear processes, so the drawing is wide rather than tall.
```bash
scripts/render_drawing.sh diagram.dot diagram.png
```
Render via SVG, as the script does. Graphviz's direct PNG output can swap the serif font for a sans-serif one.

### Sequence diagrams, timelines, state and class diagrams: Mermaid
Write a `.mmd` file and render it with the plain black theme in `assets/mermaid-plain.json` (needs `npm i -g @mermaid-js/mermaid-cli`):
```bash
scripts/render_drawing.sh sequence.mmd sequence.png
```
Do not use `style`, `classDef` or `fill:` lines in the Mermaid source.

### ER diagrams: `scripts/draw_er.py`
See `er-diagrams.md`.

### Charts and graphs: matplotlib
```python
import sys; sys.path.insert(0, "scripts")
import plot_style as ps
ps.apply()                                   # black, no fills, no gridlines, serif, 300 dpi
fig, ax = ps.figure(width_pt=440, aspect=0.5)
ax.plot(x, y1, label="Site A")               # series 1: solid, hollow circles
ax.plot(x, y2, label="Site B")               # series 2: dashed, hollow squares
ax.set_xlabel("Day"); ax.set_ylabel("Response time (ms)")
ax.legend()                                  # frameless; or label lines directly with ax.annotate
ps.save(fig, "figure2.png")
```
- For bar charts, use `ps.hollow_bars(ax, labels, values)`, which draws outlines only.
- For histograms, use `ax.hist(data, histtype="step", color="black")`.
- Never call `ax.grid(True)`, never use `fill_between`, and never pass `color=` with anything but `"black"`.
- Prefer a table or bar chart to a pie chart. If a pie chart is required, draw white wedges with black edges and put the labels outside.

### Hand-drawn SVG
Use `stroke="#000"`, `fill="none"` on shapes, `fill="#000"` on text only, `stroke-width="1"`, and `font-family="Times New Roman, serif"`. No `<linearGradient>`, `filter` or `opacity`. Convert it with `scripts/render_drawing.sh drawing.svg drawing.png`.

## 4. Check every drawing

```bash
python3 scripts/check_drawing.py figure1.png figure2.png
```
It fails if it finds colour, grey fill or shading, filled shapes, or evenly spaced horizontal lines (gridlines). Fix the source and render again until every file prints `PASS`.

Then look at the image yourself, at full size and zoomed in: are all labels readable, does nothing overlap or touch, do all connectors reach the right shapes, and is the text the right way up? Re-render and re-check after every correction. A diagram is not finished just because its source compiled. If you cannot render or view it, say so and supply the source; never describe an unviewed diagram as collision-free.

If the user explicitly asks for colour or a particular style, follow the request and skip the checks that conflict with it. Keep every other rule.
