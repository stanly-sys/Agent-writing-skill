---
name: official-documents
description: Writing skill for official documents such as reports, technical and lab reports, assignments, letters, memos, minutes, proposals, applications and notices. Use when creating, writing, filling in, editing or formatting any formal document. Produces well-written Word files in a plain black-and-white layout with black line-art drawings, and keeps the original design exactly when editing an existing file. The user's own instructions override these defaults.
---

# Official documents

This skill makes official documents that read well and look plain and professional. Every document gets the same layout and writing standard unless the user asks for something specific. When the user hands over an existing file, its design is kept exactly.

## The three rules that always apply

1. **The user's instructions win.** If the user names a format, font, colour, layout, template or feature, do that, even where it contradicts this skill. These defaults only fill the gaps the user leaves open.
2. **Never redesign a file the user gives you.** When editing, the file is the design spec: change only what was asked. Follow `references/editing.md`.
3. **Never invent facts.** Names, ID numbers, dates, figures, results, references and quotes come from the user or their material. If something is missing, write a visible placeholder like `[TO FILL: date of meeting]` and list every placeholder when you hand the document over.

## Pick the route

| Situation | Route |
|---|---|
| New document, or a plain draft or notes to turn into a proper document | Section A below |
| An existing document to edit, fix, update or convert | `references/editing.md` (keep the design exactly) |
| A diagram, chart, flowchart or other drawing for a document | `references/drawings.md` |

## A. Create a new document

1. **Identify the document type**: report, technical or lab report, assignment, formal letter, memo, minutes, proposal, application or notice. Read its structure in `references/writing.md`.
2. **Collect the content.** Take everything you can from the user's message and attachments. Then ask once, in one short list, for anything essential that is missing, such as the recipient, institution, author names and ID numbers, dates, or data. If the user is not available to answer, use placeholders.
3. **Write the text** to the standard in `references/writing.md`: clear, formal, precise and consistent.
4. **Make any drawings** following `references/drawings.md`. They must be black line-art: no colour, no fills, no gridlines. Check every drawing with `scripts/check_drawing.py` before using it.
5. **Build the Word file** with the default layout in `references/layout.md`. The quickest route is to write the content as JSON and run:
   ```bash
   npm install docx            # once, if it is missing
   node scripts/build_docx.js spec.json document.docx
   ```
   The builder applies the whole layout automatically: A4 paper, Times New Roman 12 pt, black text only, justified body, the measured spacing, plain tables, captions, and page numbers. Section A of `references/layout.md` explains the JSON format.
6. **Check it before handing it over**:
   - `python3 scripts/check_docx.py document.docx` must print `CLEAN` (no colour, shading, decorative lines or stray fonts).
   - Render it (`soffice --headless --convert-to pdf document.docx`) and look at every page. Headings must not be stranded at the bottom of a page, figures must sit next to their captions, and tables must not overflow.
7. **Deliver** the `.docx` (and a PDF if asked). Say what the document contains in a line or two and list any `[TO FILL]` placeholders. Don't paste the whole document into the chat.

## Default look (when the user hasn't specified one)

- A4 paper, Times New Roman 12 pt for everything, and black text only. No colour anywhere.
- Body text is justified. Headings are bold and numbered: `1. MAIN HEADING` in capitals, `1.1 Sub Heading` in title case.
- Tables have plain black grid lines, a bold header row and no shading.
- Figures are black line-art with an italic caption below (`Figure 1: …`). Tables have their caption above (`Table 1: …`).
- There are no decorative horizontal lines anywhere: no lines under headings, no separators, no lines in the header or footer. A table's own grid is the only kind of line allowed.
- Page numbers are centred at the bottom. Documents with a cover page leave the cover unnumbered, and the first content page is 1.

The exact values are in `references/layout.md`.

## Files in this skill

- `references/writing.md`: the writing standard, plus structures for each document type.
- `references/layout.md`: the default layout values and the builder's JSON format.
- `references/drawings.md`: rules and recipes for black line-art diagrams and charts.
- `references/editing.md`: how to edit a user's file without changing its design, and how to prove it.
- `scripts/build_docx.js`: builds the Word file from JSON.
- `scripts/check_docx.py`: checks a new document for colour, shading and stray lines.
- `scripts/plot_style.py`: black line-art style for matplotlib charts.
- `scripts/render_drawing.sh`: renders a Graphviz, Mermaid or SVG drawing to PNG and checks it.
- `scripts/check_drawing.py`: checks a drawing for colour, fills and gridlines.
- `scripts/measure.py` and `scripts/compare.py`: measure an original PDF's layout and compare a rebuilt document against it.
- `assets/plain.dot` and `assets/mermaid-plain.json`: plain black defaults for Graphviz and Mermaid.
