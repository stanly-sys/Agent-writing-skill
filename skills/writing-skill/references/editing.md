# Editing a user's document without redesigning it

**The file the user gives you is the design spec.** Change only the words or items they ask you to change. Do not "improve", modernise, restyle or re-theme anything. Users notice at once when an agent quietly swaps the font, recolours headings or reflows pages, and it destroys their trust in the edit.

The default layout in `layout.md` does **not** apply here: the original file's design wins, including its colours. If you are unsure whether something counts as content or design, treat it as design and leave it alone, or ask.

## 1. Choose the method

| What the user gave you | What you do |
|---|---|
| A `.docx` | **Edit it in place.** Unzip it, change only the needed text runs in `word/document.xml` (merge split runs first if the text is fragmented), and zip it back. Or use a library that edits the existing file. Never regenerate it from scratch, which throws away its styles, numbering, margins and settings. For tracked changes, wrap your edits in `<w:ins>` and `<w:del>`. |
| A Google Doc or other live document | Edit it through its own tool or connector, text only. Leave its styles alone. |
| A PDF with selectable text, no source file | Rebuild it as a `.docx`: **measure** (step 3), **rebuild** to those numbers (step 4), **prove** it matches (step 5). |
| A scanned or image PDF | Tell the user that the text must be recognised (OCR) first and the layout rebuilt, then follow the PDF route. Check every OCR'd name, number, formula and table cell against the page image. |

Return the same format you received. If the user gave you a PDF so that they could edit it, give them a `.docx` that renders like the PDF, plus a PDF if they want one. Never claim you modified the original file when you only made a reconstruction.

## 2. Inspect and fingerprint before editing

Read the complete file and look at the rendered pages, including the pages before and after any insertion. Record the recurring patterns as a **style fingerprint**:

- Page size, orientation, margins, columns, and section and page breaks.
- Fonts, sizes, weights, colours, highlighting and text effects for every element.
- Heading levels and casing, paragraph styles, alignment, line and paragraph spacing, indents and tab stops.
- Numbered and bulleted lists, multilevel numbering, captions, footnotes, citations and cross-references.
- Tables: column widths, row heights, borders, cell margins, alignment, shading and header repetition.
- Images and diagrams: size, crop, alignment, wrapping, captions and anchors.
- Headers, footers, page numbers, watermarks and the cover page.
- **What is absent**: no running header, no colour, no shading. Absence is part of the design.

Use this fingerprint as the baseline for the comparison in step 5.

## 3. Measure the original (PDF route)

Never guess a design from a screenshot or from memory. Measure it:

```bash
pdfinfo  original.pdf               # page size (A4 = 595 x 842 pt, Letter = 612 x 792) and page count
pdffonts original.pdf               # real fonts (LiberationSerif = Times New Roman metrics)
pdfimages -list original.pdf        # every image, and whether it has an smask (transparency)
pdfimages -all  original.pdf img/i  # the ORIGINAL image bytes: reuse them, never re-encode
python3 scripts/measure.py original.pdf     # every line, image and table rule with coordinates
```

From that output, write a **spec table** before building anything: page size and all four margins; the font and size of every element; the exact casing of every heading; the alignment of each paragraph (justified lines end at the same x1; left-aligned lines are ragged); the line pitch and the gap between every kind of neighbour (body to body, body to heading, heading to body, caption to body, body to table, table to body, body to image, image to caption); every table column boundary, border, row height, inset and shading; every image's position and size and its caption's alignment; the bullet glyph and indents; and the footer and page-number position.

## 4. Rebuild and edit rules (each one is a mistake that has really happened)

1. **Page size:** use the measured one. A4 is 11906 × 16838 twips. Never default to US Letter.
2. **Margins:** use the measured ones. Never default to 1 inch.
3. **Font:** use the measured one. Never default to Calibri or Arial. Times New Roman stands in for LiberationSerif.
4. **Sizes:** match every element. Do not enlarge the title or shrink tables and captions.
5. **Colour:** keep the existing colours. Never add blue headings, grey table shading or accents, and never remove colours the original has.
6. **Additions:** never add a running header, footer text, logo, border or rule that was not there.
7. **Casing:** copy it exactly. Never convert ALL CAPS to Title Case or the reverse.
8. **Captions:** keep their measured alignment. Do not centre them by habit.
9. **Images:** keep their measured size and position. Reuse the original bytes. If `pdfimages -list` shows an **smask**, apply it, or the logo gets a black box behind it:
   ```python
   from PIL import Image
   base = Image.open("img/i-000.jpg").convert("RGB"); mask = Image.open("img/i-001.png").convert("L")
   out = Image.new("RGB", base.size, "white"); out.paste(base, mask=mask); out.save("logo.png")
   ```
10. **Line spacing:** use **exact** line spacing (pitch in pt × 20 = twips; 15.85 pt is 317). Put spacing *before* paragraphs and none after, except for a paragraph directly above a table.
11. **Line breaks:** if justified lines wrap at different words from the original, set Word compatibility mode **14** (in docx-js, `compatabilityModeVersion: 14`). Tell the user Word may show "Compatibility Mode".
12. **Tables:** exact column widths (pt × 20), border colour and width (sz is in eighths of a point), cell inset, vertical alignment and fixed layout. No shading unless the original has it. In compatibility mode 14, give the table an indent of about 128 to 132 twips so its borders land where the original's are.
13. **Page numbers:** if the title page is unnumbered, give the first page a separate, empty footer and start numbering at 0, so the next page shows "1".
14. **Bullets:** use the original glyph and indent.
15. **Flow:** turn on widow and orphan control. Keep headings with the next paragraph and figures with their captions.
16. **Text:** never retype or "tidy" the wording, punctuation, symbols or numbers outside the requested edit. Copy them exactly.
17. **New material** copies the formatting of the nearest equivalent element in the source (same heading level, same kind of table), not an unrelated one.
18. **Structure:** do not turn prose into lists or lists into prose, and do not remove repeated wording, sections, diagrams, notes or references, unless asked. Flag possible problems instead.
19. **Diagrams:** do not replace an existing diagram with a visually different one unless the user asks for it to be corrected or replaced. Do not flatten editable text or diagrams into screenshots.

## 5. Fixing a layout problem caused by an edit

Try local fixes in this order, and stop as soon as one works:

1. Remove unintended extra spaces, empty paragraphs or manual line breaks.
2. Adjust local paragraph spacing or keep-with-next settings, consistent with the source.
3. Adjust a nearby image's size or wrapping, only if this keeps its meaning and the source pattern.
4. Adjust table column widths or cell padding locally.
5. Insert a page or section break, only when structurally justified.
6. Change orientation or margins only when the content truly needs it and the user agrees.

Never shrink text to an unreadable size or compress the whole document to avoid one extra page.

## 6. Prove it matches before saying so

```bash
soffice --headless --convert-to pdf rebuilt.docx
python3 scripts/compare.py original.pdf rebuilt.pdf
```

Passing means all of the following:

- Same page count, and every page starts and ends on the same line.
- No rewrapped lines, except where the user asked for an edit.
- Nothing moved more than 3 pt (about 1 mm).
- The words are identical, apart from the requested edits.
- A side-by-side image of every page (for example `pdftoppm -r 45`, original above rebuilt) looks the same.
- Every unrequested section, table, figure, caption and reference is still present and in the same order.

If something still differs, fix it. If it cannot be fixed, tell the user exactly what differs and why. Never claim "identical" or "matches exactly" without running these checks.

## 7. Report back

Keep it short. List the edits you made at the user's request. Then either list every remaining design difference, or say there are none and that you checked. Do not summarise the document's content back to the user.
