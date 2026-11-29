# Final checklists

Use the sections that apply to the task. Do not tell the user the work was checked unless you actually ran these checks.

## A. Content and writing

- [ ] The document type is the one requested (an essay is continuous prose with no headings or diagrams unless asked).
- [ ] The output answers the exact question, for the right audience, within any word limit.
- [ ] The tone is formal; grammar, spelling, terms, tense and date format are consistent.
- [ ] Reports explain in detail what was done (method), what was found (results, each table and figure explained) and what it means (discussion).
- [ ] Facts, names, ID numbers, dates and amounts match the user's material exactly. Nothing was invented.
- [ ] Every gap is a visible `[TO FILL: …]` placeholder, listed at hand-over.
- [ ] A reference list is present (unless the user said not to), in one style, with every in-text citation matched and only real sources.
- [ ] No stylistic em dashes, en dashes or double hyphens remain in new or rewritten text.
- [ ] Nothing in the document or the reply mentions this skill or its rules.

## B. New document appearance

- [ ] It matches the sample for its type in `samples/`.
- [ ] A4, Times New Roman 12 pt, black text on white, justified body.
- [ ] Headings, lists, tables, captions and page numbers follow `layout.md`.
- [ ] No colour, shading, decorative lines, icons or borders were added.
- [ ] Letters: sender's address first in the top right corner, date directly below it, one blank line, recipient's address at the left margin, salutation, bold subject, body, closing, signature line, name, status.
- [ ] `python3 scripts/check_docx.py document.docx` prints `CLEAN`.
- [ ] Every page was rendered and looked at: no stranded headings, figures next to their captions, no overflowing tables, no blank pages.

## C. Editing an existing document

- [ ] The original was inspected (text and rendered pages) before editing.
- [ ] Only the requested content changed; fonts, colours, spacing, margins, numbering, tables, headers and footers are unchanged elsewhere.
- [ ] New material matches the nearest equivalent element in the source.
- [ ] No content, image, table, caption or reference disappeared.
- [ ] `scripts/compare.py` passes, or every remaining difference is reported to the user.

## D. Diagrams

- [ ] The diagram type and notation are right for the task (section 1 of `er-diagrams.md` for ER).
- [ ] All required objects, labels, relationships and constraints are present and correct.
- [ ] Black line-art: no colour, fills, gridlines or shadows (`scripts/check_drawing.py` prints `PASS`), unless the user asked otherwise.
- [ ] No text, shape, label, symbol or line overlaps or touches another; no line passes through a shape or label.
- [ ] Crossings removed, or unmistakable where unavoidable.
- [ ] Every cardinality label and end symbol sits next to the correct end, with clear space around it.
- [ ] Text is readable at the final printed size (at least about 7 pt).
- [ ] The rendered image was looked at after the last change, at full size and zoomed in.
- [ ] The figure has a caption and is mentioned in the text before it appears.

## E. ER diagrams (in addition to D)

- [ ] A constraint ledger was written from the question, with the minimum and maximum at each end.
- [ ] Every entity has a key; relationship attributes are on the relationship; recursive roles are named.
- [ ] Weak and associative entities are used only where the question justifies them.
- [ ] `scripts/draw_er.py` prints `PASS` (or the same checks were done by eye).
- [ ] The diagram, the ledger and the written explanation agree.

## F. Delivery

- [ ] The requested format is delivered (PDF if PDF was asked for).
- [ ] The file name is clear and professional.
- [ ] Editable sources (JSON, `.dot`, `.py`) are kept when useful.
- [ ] The hand-over note says in a line or two what the document contains, lists the placeholders, and discloses any check that could not be done.
