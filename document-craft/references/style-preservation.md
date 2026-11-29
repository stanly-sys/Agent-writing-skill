# Existing Document Style Preservation

## 1. Inspect before editing

Treat the uploaded file as the visual and structural source of truth.

Before changing it, inspect:

- The complete text and section order.
- Page size, orientation, margins, columns, section breaks, and page breaks.
- Fonts, font sizes, weights, colours, highlighting, and text effects.
- Heading levels, paragraph styles, line spacing, paragraph spacing, indents, alignment, and tab stops.
- Numbered lists, bullets, multilevel numbering, captions, footnotes, endnotes, citations, and cross-references.
- Tables: widths, column proportions, row heights, borders, cell margins, alignment, shading, header repetition, and split behavior.
- Images and diagrams: size, crop, alignment, wrapping, captions, anchors, and surrounding whitespace.
- Headers, footers, page numbers, watermarks, cover pages, and section-specific settings.

Inspect page images or rendered previews when available. Extracted text alone cannot reveal layout, clipping, visual hierarchy, or diagram collisions.

## 2. Create a style fingerprint

Record the document's recurring patterns before making changes. At minimum, identify:

- Body font and size.
- Heading styles and hierarchy.
- Paragraph spacing and line spacing.
- Page margins and orientation.
- List indentation and numbering pattern.
- Table appearance and width conventions.
- Figure/diagram placement and caption format.
- Header/footer and page-number conventions.

Use this fingerprint as the comparison baseline after editing.

## 3. Edit in place

- Prefer modifying the source document while preserving its existing paragraph, character, table, and section styles.
- Reuse existing style definitions rather than creating near-duplicate styles.
- When inserting a paragraph, table, figure, or heading, match the closest equivalent element in the source.
- Preserve intentional manual formatting where it is part of the document's design.
- Keep numbering definitions and list continuity intact.
- Preserve hyperlinks, citations, cross-references, footnotes, endnotes, bookmarks, and fields when possible.
- Keep images anchored and wrapped as in the original unless the requested change requires movement.
- Do not rebuild an entire DOCX from plain extracted text unless in-place editing is impossible. If reconstruction is unavoidable, disclose that formatting may differ and compare every page carefully.

## 4. Make the smallest sufficient change

- Correct only the identified errors or requested sections.
- Do not standardise unrelated headings, spacing, capitalization, table fills, or image sizes.
- Do not remove existing colours from an uploaded document simply because new documents default to black and white.
- Do not apply a new theme, template, or design system unless the user explicitly requests a redesign.
- Do not silently change content to make the page layout easier. Solve layout problems locally first.
- If a new section has no direct equivalent, derive its formatting from the nearest section of the same hierarchy and purpose.

## 5. Page-layout repair order

When an edit causes an awkward page break, overflow, or collision, try local fixes in this order:

1. Correct unintended extra spaces, paragraph breaks, or manual line breaks.
2. Adjust local paragraph spacing or keep-with-next/keep-lines settings consistent with the source.
3. Adjust a nearby image's size or wrapping only if doing so preserves meaning and the source pattern.
4. Adjust table column widths or cell padding locally without distorting content.
5. Use a section break or page break only when structurally justified.
6. Consider page orientation or margin changes only when the content genuinely requires it and the user has authorised or the original layout clearly supports it.

Never shrink text to an unreadable size or compress the entire document to avoid one extra page.

## 6. Format-specific caution

### DOCX

Preserve styles, section properties, numbering, fields, tables, anchors, relationships, and embedded media. Validate the document after saving by reopening or rendering it where possible.

### PDF

Determine whether the PDF contains selectable text or scanned pages. A PDF is often a final-layout format; editing text directly can shift glyphs or break layout. Prefer the original editable source when available. If direct PDF editing is necessary, make the smallest possible changes and inspect every affected page.

### Scanned documents

Do not assume OCR is exact. Compare extracted text with the page image, especially names, numbers, formulas, table cells, and symbols. Preserve the original scan when authenticity matters.

### Other formats

Preserve the native structure and conventions of the supplied format. Do not convert formats unless needed for the requested task or explicitly authorised.

## 7. Before-and-after comparison

Compare the edited file with the source:

- Confirm every unrequested section remains present and in the same order.
- Confirm tables, figures, captions, references, and page furniture remain intact.
- Check for changed fonts, colors, spacing, margins, and numbering outside the requested scope.
- Check page count and pagination changes; determine whether they are caused by the requested content or accidental reflow.
- Check that no text, image, table, or shape has become hidden, clipped, or displaced.

If exact preservation cannot be achieved due to file format limitations or the editing method, disclose the limitation clearly.
