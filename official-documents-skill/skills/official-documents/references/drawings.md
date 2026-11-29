# Drawings: plain black line-art

Every drawing in an official document follows these rules, unless the user explicitly asks for something else. This covers diagrams, flowcharts, charts, graphs, organisation charts, timelines, sequence diagrams and network diagrams.

## Rules

1. **Black only.** All lines, arrows, text and markers are black (#000000) on a white background. There is no colour anywhere, not even one accent.
2. **No fill.** Shapes, bars, boxes, nodes, wedges and areas are outlines only. There is no grey shading, no gradients, no patterns standing in for fills, and no filled backgrounds behind labels or legends.
3. **No gridlines or background lines.** Charts have no horizontal or vertical gridlines, no reference bands, and no frame around the plot or legend. Keep only the x-axis and y-axis lines needed to read the values.
4. **Plain.** No shadows, 3-D effects, icons, clip art, photos, decorative borders or rounded "card" styling. Use simple shapes: rectangles, ellipses and diamonds.
5. **Tell series apart without colour.** Use line style (solid, dashed, dotted), hollow marker shapes (circle, square, triangle) and direct labels. Don't rely on a legend alone when a direct label fits.
6. **Text matches the document.** Use a serif font (Times New Roman or Liberation Serif), 9–11 pt at the printed size. Labels are horizontal, short and in sentence case. Axis titles include units: "Time (ms)".
7. **Readable when printed.** Lines are about 1 pt thick at the printed size. Leave enough white space that labels don't touch lines. Export PNG at 300 dpi, sized to the page: about 440 pt wide for a full-width figure, and no taller than about 330 pt.
8. **Accurate.** Plot real data only. Axes start at zero for bar charts. Never smooth, extrapolate or invent points.
9. **Captioned.** Every drawing gets `Figure N: …` below it and is mentioned in the text before it appears.

## How to draw

Use whichever tool fits, then run the check. `scripts/render_drawing.sh` renders and checks in one step.

### Flowcharts, process, organisation and network diagrams: Graphviz
Start from `assets/plain.dot` and copy its three attribute lines (`graph`, `node`, `edge`) to the top of your file. Use `rankdir=LR` for long linear processes, so the drawing is wide rather than tall.
```bash
scripts/render_drawing.sh diagram.dot diagram.png
```
Render via SVG, as the script does. Graphviz's direct PNG output can swap the serif font for a sans-serif one.

### Sequence diagrams, timelines, state and class diagrams: Mermaid
Write a `.mmd` file, then render it with the plain black theme in `assets/mermaid-plain.json` (needs `npm i -g @mermaid-js/mermaid-cli`):
```bash
scripts/render_drawing.sh sequence.mmd sequence.png
```
Don't use `style`, `classDef` or `fill:` lines in the Mermaid source.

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
- For pie charts, prefer a table or a bar chart instead. If a pie chart is required, draw white wedges with black edges and put the labels outside.

### Hand-drawn SVG
When drawing SVG directly, use `stroke="#000"`, `fill="none"` on shapes, `fill="#000"` on text only, `stroke-width="1"`, and `font-family="Times New Roman, serif"`. No `<linearGradient>`, no `filter`, no `opacity`. Convert it with `scripts/render_drawing.sh drawing.svg drawing.png`.

## Check every drawing

```bash
python3 scripts/check_drawing.py figure1.png figure2.png
```
It fails if it finds any colour, grey fill or shading, filled shapes, or evenly spaced horizontal lines (gridlines). Fix the source and render again until every file prints `PASS`. Then look at the image yourself: are the labels readable, does nothing overlap, and is the text the right way up?

If the user explicitly asks for colour or a particular style, follow their request and skip the checks that conflict with it. Keep every other rule.
