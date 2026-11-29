# Editing a user's document without redesigning it

**The file the user gives you is the design spec.** Change only the words or items they ask you to change. Do not "improve", modernise, restyle or re-theme anything. Users notice at once when an AI quietly swaps the font, recolours headings or reflows pages, and it destroys their trust in the edit.

The default layout in `layout.md` does **not** apply here: the original file's design wins. If you are unsure whether something counts as content or design, treat it as design and leave it alone, or ask.

## 1. Choose the method

| What the user gave you | What you do |
|---|---|
| A `.docx` | **Edit it in place.** Unzip it, change only the needed text runs in `word/document.xml` (merge split runs first if text is fragmented), and zip it back. Never regenerate it from scratch, which throws away its styles, numbering, margins and settings. For tracked changes, wrap your edits in `<w:ins>` and `<w:del>`. |
| A Google Doc or other live document | Edit it through its own tool or connector, text only. Leave its styles alone. |
| A PDF only (no source file) | Rebuild it as a `.docx`: **measure** (step 2), **rebuild** to those numbers (step 3), **prove** it matches (step 4). |
| A scanned or image PDF | Tell the user that the text has to be recognised (OCR) first and the layout rebuilt, then follow the PDF route. |

Return the same format you received. If the user gave you a PDF so that they could edit it, give them a `.docx` that renders like the PDF, plus a PDF if they want one.

## 2. Measure the original (PDF route)

Never guess a design from a screenshot or from memory. Measure it:

```bash
pdfinfo  original.pdf               # page size (A4 = 595 x 842 pt, Letter = 612 x 792) and page count
pdffonts original.pdf               # real fonts (LiberationSerif = Times New Roman metrics)
pdfimages -list original.pdf        # every image, and whether it has an smask (transparency)
pdfimages -all  original.pdf img/i  # the ORIGINAL image bytes: reuse them, never re-encode
python3 scripts/measure.py original.pdf     # every line, image and table rule with coordinates
```

From that output, write a **spec table** before building anything:

- Page size and all four margins. The left margin is the x0 of body text; the top margin is the top of the first text line.
- Font family and the **size of every element**: cover, headings, body, tables, captions and footer.
- The **casing** of every heading, copied character for character (`1. INTRODUCTION` versus `1.1 Objectives`).
- **The alignment of each paragraph.** Justified lines end at the same x1; left-aligned lines are ragged. Documents often mix both.
- Line pitch (baseline to baseline within a paragraph), and the gap between every kind of neighbour: body→body, body→heading, heading→body, caption→body, body→table, table→body, body→image and image→caption.
- Tables: every column boundary, border colour and width, row height, cell inset, whether the header is bold, and whether there is shading.
- Images: x position (left, centred or indented), exact width and height, and where the caption sits and how it is aligned.
- Bullets: the glyph, its x position, and the text's x position.
- Footer and page numbers: where they sit, and whether the title page is numbered.
- **What is absent**: no running header, no colour, no shading. Absence is part of the design.

## 3. Rebuild rules (each one is a mistake that has really happened)

1. **Page size:** use the measured one. A4 is 11906 × 16838 twips. Never default to US Letter.
2. **Margins:** use the measured ones. Never default to 1 inch.
3. **Font:** use the measured one. Never default to Calibri or Arial. Times New Roman stands in for LiberationSerif.
4. **Sizes:** match every element. Don't enlarge the title or shrink tables and captions.
5. **Colour:** keep the measured colours. Never add blue headings, grey table shading or coloured accents.
6. **Additions:** never add a running header, footer text, logo, border or rule that wasn't there.
7. **Casing:** copy it exactly. Never convert ALL CAPS to Title Case or the reverse.
8. **Captions:** keep their measured alignment. Don't centre them by habit.
9. **Images:** keep their measured size and position. Don't shrink and centre them. Reuse the original bytes. If `pdfimages -list` shows an **smask**, apply it, or the logo gets a black box behind it:
   ```python
   from PIL import Image
   base = Image.open("img/i-000.jpg").convert("RGB"); mask = Image.open("img/i-001.png").convert("L")
   out = Image.new("RGB", base.size, "white"); out.paste(base, mask=mask); out.save("logo.png")
   ```
10. **Line spacing:** use **exact** line spacing (pitch in pt × 20 = twips; 15.85 pt → 317). Put spacing *before* paragraphs and none after. The exception is a paragraph directly above a table, which needs spacing after, because tables have none before. This avoids Word adding two gaps together where LibreOffice uses only the larger.
11. **Line breaks:** if justified lines wrap at different words from the original, set Word compatibility mode **14** (in docx-js, `compatabilityModeVersion: 14`). In mode 15, Word 2013+ and LibreOffice 24.2+ squeeze the spaces in justified lines, which pulls extra words onto each line and moves page breaks. Tell the user Word may show "Compatibility Mode".
12. **Tables:** use exact column widths (pt × 20), border colour and width (sz is in eighths of a point), cell inset (108 twips by default), vertical alignment and fixed layout. No shading unless the original has it. In compatibility mode 14, give the table an indent of about 128–132 twips so its borders land where the original's are.
13. **Page numbers:** if the title page is unnumbered, give the first page a separate, empty footer and start numbering at 0, so the next page shows "1".
14. **Bullets:** use the original glyph (Word's standard is Symbol U+F0B7) and the original indent.
15. **Flow:** turn on widow/orphan control. Keep headings with the next paragraph and figures with their captions.
16. **Text:** never retype or "tidy" the wording, punctuation, symbols (→ ↔ − ’ –) or numbers. Copy them exactly.

## 4. Prove it matches before saying so

```bash
soffice --headless --convert-to pdf rebuilt.docx
python3 scripts/compare.py original.pdf rebuilt.pdf
```

Passing means all of the following:

- Same page count, and every page starts and ends on the same line.
- No rewrapped lines, except where the user asked for an edit.
- Nothing moved more than 3 pt (about 1 mm).
- The words are identical, apart from the requested edits.
- A side-by-side image of every page (e.g. `pdftoppm -r 45`, original above rebuilt) looks the same.

If something still differs, fix it. If it can't be fixed, tell the user exactly what differs and why. Never claim "identical" or "matches exactly" without running these checks.

## 5. Report back

Keep it short. List the edits you made at the user's request. Then either list every remaining design difference, or say there are none and that you checked. Don't summarise the document's content back to them.
