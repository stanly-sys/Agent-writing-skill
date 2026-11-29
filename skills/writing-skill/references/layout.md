# Default layout

These are the defaults for every new document unless the user asks for something else. The values were measured from an approved, assessed report and reproduce it to within about 3 pt (1 mm) in both Word and LibreOffice. `scripts/build_docx.js` applies all of them, so build with it whenever possible. If the user supplies an institution template, letterhead or style guide, it overrides this file. When editing a user's file, this file does not apply at all: follow `editing.md`.

## 1. Values

| Element | Value |
|---|---|
| Paper | A4, 210 × 297 mm (11906 × 16838 twips), portrait. Never US Letter. |
| Margins | Left and right 0.75 in (1080 twips); top 850; bottom 864; footer 424 twips from the edge. |
| Font | Times New Roman 12 pt for **every** element: cover, headings, body, tables, captions and page numbers. Black only. |
| Body text | Justified. Exact line height 15.85 pt (317 twips). 5 pt before each paragraph, 0 after. |
| Main heading (`1. INTRODUCTION`) | Bold, capitals, left-aligned. 11 pt before; the next paragraph has 5 pt before. Kept with the next paragraph. |
| Subheading (`1.1 Objectives`) | Bold, title case, left-aligned. 7 pt before; the next paragraph has 4 pt before. Kept with the next paragraph. |
| Third level (`1.1.1 Detail`) | Bold italic, title case. 6 to 7 pt before. |
| Bullets | Standard bullet (Symbol font, U+F0B7) at the margin, text 0.25 in in (left 360, hanging 360). No extra space between items. Numbered lists use the same indent. |
| Tables | Plain black single grid lines 0.6 pt (sz 5), no shading. Bold header row. 12 pt text, exact line height 13.9 pt (278), cells vertically centred, 108 twips inset left and right. Fixed width 9696 twips (full text width), indent 132 twips. 6.75 pt between the preceding paragraph and the table; 0 between the table and the next paragraph. |
| Figures | Black line-art (see `drawings.md`). Full-width figures are left-aligned and indented 178 twips, normally 440 pt wide. Smaller figures are centred at about 358 pt. Height at most about 330 pt. 8.5 pt before. Kept with their caption. |
| Figure caption | Below the figure: `Figure N: …`, italic 12 pt, justified, 2.6 pt before (5.6 pt for centred figures). The text after a caption has 7 pt before. |
| Table caption | Above the table: `Table N: …`, italic 12 pt. |
| Cover page | Every line centred, bold, 12 pt, in this order: institution; logo (about 88 pt wide, white background); faculty or department; course or project line; document title; document type. Then a gap, the author heading (for example `GROUP MEMBERS` or `PREPARED BY`), and the author table (columns #, Name, ID Number and Programme, relative widths 7/32/21/40). The cover has no page number. The content starts on a new page, numbered 1. |
| References | Heading `REFERENCES` (report) or `References` (essay). Entries left-aligned (not justified), hanging indent 0.5 in (720 twips), 5 pt between entries. |
| Page numbers | Centred at the bottom, 12 pt. Nothing else in the header or footer. |
| Lines | No decorative horizontal rules: nothing under headings, no separators, no header or footer lines, no page borders. A table's own grid is the only kind of line allowed. |
| Colour | None. Text, lines and drawings are black on white, with no highlighting or shading. |
| Word compatibility | Mode 14 (Word 2010). This stops Word 2013+ and LibreOffice 24.2+ from squeezing extra words onto justified lines, so line and page breaks stay stable. Word shows "Compatibility Mode" in its title bar, which is intended. |

## 2. Formal letter layout

See `samples/letter.png`. No cover page and no page number on a one-page letter (`"pageNumbers": false`).

| Part | Position and format |
|---|---|
| Sender's address | The very first lines of the page, in the top right corner: a block of left-aligned lines that start 3.5 in (5040 twips) from the left margin. Nothing above it: no reference number, heading or logo. One item per line (for example `P.O. Box 1234` / `City` / `Country`). |
| Date | In the same right-hand block, on the line directly below the sender's address. |
| Recipient's address | One blank line (about 12 pt) below the date, back at the left margin. Title or name, position, organisation and postal address, one item per line. |
| Salutation | Left-aligned, about 12 pt below the recipient's address. |
| Subject line | Bold capitals, left-aligned: `RE: SUBJECT`. |
| Body | Justified paragraphs, 5 pt before each. |
| Closing | Left-aligned: `Yours faithfully,` or `Yours sincerely,`. |
| Signature block | Left-aligned. About 24 pt below the closing, a signature line of dots (`………………………`), then the sender's full name, then the sender's status or position (for example `Student`, `Manager`). |

A reference number appears only if the user supplies one, in the right-hand block directly below the date.

## 3. Essay layout

See `samples/essay.png`.

- Title centred and bold at the top of the first page (or a cover page as in section 1, if the user supplies cover details, with the essay starting on the next page).
- If the user gives an author line (name, ID, course, date), put it centred and not bold under the title.
- Body paragraphs justified, 5 pt before each, no headings, no lists, no tables, no figures.
- The heading `References` in bold, left-aligned, after the conclusion, followed by the reference entries. Start the references on a new page only if the citation style or the user requires it.
- Page numbers centred at the bottom.

## 4. Content spec for `scripts/build_docx.js`

```bash
npm install -g docx                       # once (or npm install docx in the working folder)
node scripts/build_docx.js spec.json out.docx
```

Image paths are relative to the JSON file. Text supports `**bold**`, `*italic*`, and `\n` for a line break within a paragraph. The builder inserts every spacing value above automatically, according to what comes before and after each block.

```json
{
  "title": "Document title (file metadata)",
  "author": "Author name (file metadata)",
  "font": "Times New Roman",
  "fontSize": 12,
  "pageNumbers": true,

  "cover": {
    "lines": [
      "NAME OF INSTITUTION",
      { "logo": "logo.png", "width": 88 },
      "FACULTY OR DEPARTMENT",
      "CODE 101 - COURSE OR PROJECT NAME",
      "DOCUMENT TITLE IN CAPITALS",
      "DOCUMENT TYPE (e.g. TECHNICAL REPORT)"
    ],
    "authorsHeading": "GROUP MEMBERS",
    "authorsTable": {
      "columns": ["#", "Name", "Registration Number", "Programme"],
      "widths": [7, 32, 21, 40],
      "rows": [["1", "Full Name", "0000-00-00000", "Programme name"]]
    },
    "afterLines": ["Supervisor: Name", "Submission date: 29 November 2026"]
  },

  "blocks": [
    { "h1": "1. INTRODUCTION" },
    { "p": "Justified paragraph text. **Bold** and *italic* are allowed." },
    { "p": "A left-aligned paragraph.", "align": "left" },
    { "h2": "1.1 Objectives" },
    { "bullets": ["First item.", "Second item."] },
    { "numbered": ["First step.", "Second step."] },
    { "h3": "1.1.1 Detail" },
    { "table": {
        "caption": "Table 1: What the table shows.",
        "columns": ["Item", "Value"],
        "widths": [35, 65],
        "rows": [["Row label", "Row value"]]
    } },
    { "table": { "header": false, "widths": [20, 80], "rows": [["To:", "Recipient"], ["From:", "Sender"]] } },
    { "figure": "drawing.png", "caption": "Figure 1: What the figure shows." },
    { "figure": "small_chart.png", "center": true, "width": 358, "caption": "Figure 2: A smaller centred figure." },
    { "h1": "REFERENCES" },
    { "references": ["Author, A. (2020). *Title of book*. Publisher.", "Author, B. (2021). Title of article. *Journal*, 4(2), 10-20."] },
    { "pageBreak": true }
  ]
}
```

A formal letter (no `cover`, so numbering is off and the letter starts at the top of page 1):

```json
{
  "title": "Request for laboratory access",
  "pageNumbers": false,
  "blocks": [
    { "p": "P.O. Box 1234\nCity\nCountry\n29 November 2026", "block": "right" },
    { "p": "The Head of Department\nDepartment of Engineering\nName of Institution\nP.O. Box 5678\nCity", "align": "left", "before": 12 },
    { "p": "Dear Sir or Madam,", "align": "left", "before": 12 },
    { "p": "**RE: REQUEST FOR LABORATORY ACCESS**", "align": "left" },
    { "p": "I am writing to request access to the networking laboratory from 1 to 12 December 2026 ..." },
    { "p": "Yours faithfully,", "align": "left" },
    { "p": "………………………………\nFull Name\nStudent", "align": "left", "before": 30 }
  ]
}
```

An essay (no cover):

```json
{
  "blocks": [
    { "p": "**THE ROLE OF RENEWABLE ENERGY IN RURAL ELECTRIFICATION**", "align": "center" },
    { "p": "First paragraph of the introduction ... ending with the thesis statement." },
    { "p": "Body paragraph ..." },
    { "p": "Conclusion ..." },
    { "p": "**References**", "align": "left", "before": 12 },
    { "references": ["Entry one.", "Entry two."] }
  ]
}
```

Notes:
- Leave out `cover` for letters, memos, minutes, notices and short essays. Page numbering then starts at 1 on the first page; set `"pageNumbers": false` for one-page letters.
- `align` accepts `justify` (the default for paragraphs), `left`, `right` or `center`. Use `left` for addresses, dates, salutations, sign-offs and short label lines.
- `"block": "right"` places a left-aligned block on the right half of the page. Use it for the sender's address and the date in a letter (one paragraph, with the date as its last line).
- `"before"` (in points) on a paragraph overrides the automatic spacing above it. Use it for the gaps in a letter.
- `references` entries are left-aligned with a 0.5 in hanging indent.
- Table cells are left-aligned unless `"align": "justify"` is set. `widths` are relative; they are scaled to the full text width.
- A table with `"header": false` has no header row, and its first column is bold (as in a memo's To/From block). Set `"boldFirstColumn": false` to turn that off.
- A figure's `width` is in points. Its height follows the image's aspect ratio and is limited by `maxHeight` (330 pt by default).
- PNG and JPEG are supported. Convert SVG first: `scripts/render_drawing.sh in.svg out.png`.

## 5. Building without the script

If you must use another tool (python-docx, a Word template, Google Docs), apply the same values by hand:

- Use exact line spacing in points.
- Put spacing *before* paragraphs and none after. The one exception is the paragraph right above a table.
- Remove every built-in style colour: Word's default headings and hyperlinks are blue.
- Turn on widow and orphan control, and keep each heading and figure with the block that follows it.
- Set Word compatibility mode 14 if the line breaks must stay stable.

Then run `scripts/check_docx.py` on the result.

## 6. Rendering to PDF

- LibreOffice: `soffice --headless --convert-to pdf document.docx`.
- Microsoft Word on Windows (PowerShell): open the file with the `Word.Application` COM object and call `SaveAs2($pdfPath, 17)`. Work from a normal folder, not the system Temp folder: Word opens files there in Protected View, and a hidden automation session then hangs. Run the conversion as a background job with a timeout, and close the `/Automation` Word process if it stops responding.
- Look at every rendered page. Headings must not be stranded at the bottom of a page, figures must sit next to their captions, and tables must not overflow.
