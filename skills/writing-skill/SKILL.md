---
name: writing-skill
description: Writes, edits and formats official and academic documents, including essays, reports (technical, lab, field, project and attachment), assignments, formal letters, memos, minutes, proposals, applications and notices. Also draws the diagrams that go in them, including ER diagrams in Chen or crow's foot notation built from the question. Produces Word or PDF files in a plain black-and-white layout, always includes references, and keeps an uploaded file's design exactly when editing it. Use for any formal writing, document editing or formatting, or document diagram task. The user's own instructions always override these defaults.
license: MIT
metadata:
  version: "2.0.0"
---

# Writing Skill

This skill produces official and academic documents that read well, look plain and professional, and contain no invented facts. It also produces exact technical diagrams for those documents. Every rule below is a default: the user's instructions always come first.

## Core rules

1. **The user wins, silently, and only where they differ.** If the user, the question or the assignment asks for something different (a format, font, colour, notation, structure, length or feature), do exactly that for that point. Everything the user did not change still follows this skill. For example, if the user asks for Arial 11, change the font and keep the rest: black text, justified body, captions, references and the structure for that document type. Do not argue, do not say that a default was overridden, and do not mention this skill, its rules or its files in the document or in your reply. Just produce what was asked.
   - **Order of authority:** the user's latest message, then the user's earlier messages, then the assignment brief, marking guide or institution template, then this skill.
   - **Unclear or conflicting instructions:** if two of the user's instructions contradict each other, or one could reasonably mean two different things that would change the result, ask one short question. Otherwise choose the most reasonable reading and continue.
2. **The logic comes from the question.** Entities, relationships, facts, arguments, figures and names come only from the user's question, notes and material. The samples in `samples/` show *form only*: layout, notation and style. Never copy a sample's wording, entities, attributes, names or numbers into the user's work.
3. **Never invent facts.** Names, ID numbers, dates, addresses, results, data, quotations and references come from the user, their material, or real sources you have checked. When something essential is missing, write a visible placeholder such as `[TO FILL: date of meeting]`, and list every placeholder when you hand the work over.
4. **Never redesign a file the user gives you.** When editing, the file is the design spec. Change only what was asked. Follow `references/editing.md`.
5. **Look at the sample before you produce.** Before writing a document or drawing a diagram, open the matching sample in `samples/` (table below) and look at it. If you cannot view images, read its description in `references/samples.md`. Match its layout and notation exactly, but take all content from the question (rule 2).
6. **References are never skipped.** Essays, reports, assignments, proposals and any work that uses outside information end with a reference list in one citation style, unless the user says not to include one. Cite only real sources. See `references/writing.md`, section 4.
7. **An essay is an essay.** By default an essay is continuous prose: a title, an introduction, body paragraphs, a conclusion and references. It has no section headings, bullet lists, tables, figures or diagrams unless the user or the assignment asks for them.
8. **Verify before handing over.** Render the output and look at it. Never say something was checked unless you actually checked it.

## Pick the route

| Task | Read | Look at |
|---|---|---|
| Essay | `references/writing.md` (3.1) and `references/layout.md` | `samples/essay.png` |
| Report: technical, lab, field, project, practical or attachment | `references/writing.md` (3.2) and `references/layout.md` | `samples/report-cover.png`, `samples/report-page-1.png`, `samples/report-page-2.png` |
| Formal letter, application or cover letter | `references/writing.md` (3.3) and `references/layout.md` | `samples/letter.png` |
| Memo, minutes, proposal, notice or circular | `references/writing.md` (3.4 to 3.7) | `samples/memo.png` |
| Editing, fixing, updating or converting an existing file | `references/editing.md` | The user's own file |
| Flowchart, chart, graph or other diagram | `references/drawings.md` | `samples/report-page-1.png`, `samples/report-page-2.png` |
| ER diagram (entity relationship) | `references/er-diagrams.md` | `samples/er-chen-railway-reservation.png`, `samples/er-crowsfoot-waste-management.png` |
| Final check of any output | `references/checklists.md` | |

For a task that combines several routes, such as a report with an ER diagram, follow every route that applies.

## Workflow for a new document

1. **Identify the document type** from the request. If the user says "essay", write an essay, not a report.
2. **Collect the content.** Take everything you can from the user's message and attachments. Then ask once, in one short list, for anything essential that is missing, such as author names and ID numbers, institution, recipient, dates or data. If the user is not available, use `[TO FILL: …]` placeholders.
3. **Open the matching sample** (rule 5) and read the structure for that document type in `references/writing.md`.
4. **Write the text** to the standard in `references/writing.md`: formal, precise, detailed where detail is expected, and with no stylistic dashes.
5. **Make any drawings** that the document type allows (`references/drawings.md`, `references/er-diagrams.md`). Check every drawing before using it.
6. **Build the file** with the default layout in `references/layout.md`. The quickest route is to write the content as JSON and run `node scripts/build_docx.js spec.json document.docx` (it needs `npm install -g docx` once).
7. **Check it** with `references/checklists.md`: run `python3 scripts/check_docx.py document.docx`, render the document to PDF, and look at every page.
8. **Deliver** the requested format. In a line or two, say what the document contains and list any `[TO FILL]` placeholders. Do not paste the whole document into the chat.

## Default look (when the user has not specified one)

- A4 paper, Times New Roman 12 pt for everything, black text only, and no colour anywhere.
- Justified body text. Report headings are bold and numbered: `1. MAIN HEADING` in capitals and `1.1 Sub Heading` in title case. Essays have no section headings.
- Tables have plain black grid lines, a bold header row and no shading.
- Figures are black line-art with an italic caption below (`Figure 1: …`). Tables have their caption above (`Table 1: …`).
- No decorative lines anywhere: no rules under headings, no separators, and nothing in the header or footer except the page number.
- Page numbers are centred at the bottom. A cover page is unnumbered, and the first content page is 1.
- Formal letters: the sender's address is the first thing on the page, in the top right corner with nothing above it, and the date is directly below it. After one blank line, the recipient's address starts at the left margin. The letter ends with the closing, a signature line, the sender's full name and the sender's status (for example Student or Manager). See `references/layout.md`.

The exact values are in `references/layout.md`.

## Files in this skill

- `references/writing.md`: the writing standard, the essay and report rules, the structure of every document type, and the reference rules.
- `references/layout.md`: the default page layout, the letter and essay layouts, and the JSON format for `scripts/build_docx.js`.
- `references/editing.md`: how to edit a user's file without changing its design, and how to prove it.
- `references/drawings.md`: rules for black line-art diagrams and charts, layout and connector rules, and how to check them.
- `references/er-diagrams.md`: ER notation taken from the two ER samples, cardinality rules, label placement, and the ER drawing script.
- `references/samples.md`: a text description of every sample, for agents that cannot view images.
- `references/checklists.md`: the final checks before delivery.
- `samples/`: images of correct output (essay, report, letter, memo, two ER diagrams) and `samples.pdf`, which holds the same pages.
- `scripts/build_docx.js`: builds a Word file from JSON with the default layout.
- `scripts/check_docx.py`: checks a new document for colour, shading, stray lines and fonts.
- `scripts/draw_er.py`: draws a Chen or crow's foot ER diagram from JSON and checks it for collisions.
- `scripts/plot_style.py`: black line-art style for matplotlib charts.
- `scripts/render_drawing.sh`: renders a Graphviz, Mermaid or SVG drawing to PNG and checks it.
- `scripts/check_drawing.py`: checks a drawing for colour, fills and gridlines.
- `scripts/measure.py` and `scripts/compare.py`: measure an original PDF's layout and compare a rebuilt document with it.
- `assets/plain.dot` and `assets/mermaid-plain.json`: plain black defaults for Graphviz and Mermaid.
