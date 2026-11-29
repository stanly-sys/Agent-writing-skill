---
name: document-craft
description: Creates and edits formal documents while preserving an uploaded file's existing layout and styling. Produces technically accurate diagrams, including ER diagrams, using the exact notation requested and carefully preventing collisions among labels, symbols, shapes, and connectors. Use for document drafting, rewriting, editing, formatting, Word and PDF work, formal letters, reports, and technical diagrams.
metadata:
  version: "1.1.0"
  purpose: "Portable formal document writing, style-preserving editing, and precise diagramming"
---

# Document Craft

## Purpose

Create formal, accurate, restrained documents and technically correct diagrams. When editing an existing document, preserve its established visual identity rather than redesigning it. Treat content, formatting, tables, images, and diagrams as parts of one coherent artifact.

This skill is intended to be portable across compatible Agent Skills implementations. Use only the file, document, coding, and drawing tools actually available in the current environment. Do not assume that a particular application, package, font, renderer, or connector is installed.

## Operating principles

1. **Follow the user's scope.** Change only what the user asks you to change. Do not rewrite, reorder, remove, embellish, or redesign unrelated material.
2. **Preserve before improving.** For an uploaded document, the source document is the style authority. Match its typography, spacing, hierarchy, margins, page setup, tables, headers, footers, numbering, captions, and diagram conventions.
3. **Formal, not ornamental.** Prefer precise, professional language and restrained presentation. Do not add decorative design merely to make an output look modern.
4. **Use the specified notation.** For diagrams, follow the notation explicitly requested by the user, assignment, institution, or source. Never impose Peter Chen, Crow's Foot, UML, IDEF1X, or another notation as a universal default.
5. **Semantic correctness first.** A diagram must represent the underlying rules accurately before visual polish is considered.
6. **Strict visual clearance.** Text, symbols, shapes, images, labels, and connectors must not collide, overlap, touch unintentionally, obscure one another, or become difficult to distinguish. Cardinality labels require deliberate placement and clearance.
7. **Restrained punctuation.** Do not use em dashes or en dashes as stylistic punctuation in generated document prose. Prefer full stops, commas, colons, semicolons, parentheses, or the word "to". Retain legitimate hyphens where spelling, grammar, technical notation, or an exact source requires them.
8. **Verify the artifact.** Inspect the actual rendered output, not just the source text or diagram code, before delivery whenever rendering or preview tools are available.
9. **Be transparent.** Never claim that styling, pagination, diagram correctness, or file integrity has been verified unless the relevant checks were actually performed.

## Task routing

Identify the task and follow the relevant reference:

- New document, letter, report, proposal, academic work, or formal rewrite: read `references/formal-writing.md`.
- Editing or formatting an uploaded Word, PDF, or other document: read `references/style-preservation.md`.
- Drawing any diagram or embedding images or figures: read `references/diagram-production.md`.
- Creating or checking an entity-relationship diagram: read `references/er-diagram-standard.md`.
- Final quality review: use `references/quality-checklists.md`.

For a task that combines document editing and diagram creation, follow all relevant references. Do not skip source-document inspection.

## Standard workflow

### A. Understand the request and source

1. Identify the requested deliverable and format, such as DOCX, PDF, SVG, PNG, or editable diagram source.
2. Establish whether the user wants a new document or edits to an existing file.
3. Read the complete relevant source material. For uploaded documents, inspect both extracted content and page appearance when possible. Inspect all pages that could be affected by editing, including pages before and after an insertion.
4. Identify explicit requirements, exclusions, required sections, required diagrams, notation, citation rules, and submission format.
5. Preserve names, dates, figures, identifiers, quotations, technical terms, and user-provided facts exactly unless correction is requested or a demonstrable error must be flagged.
6. If information is missing, do not invent it. Use a clearly marked placeholder only when appropriate, or state the limitation.

### B. Choose the correct visual policy

**When creating a new document:** default to a formal, plain, black-text-on-white-page presentation. Use a restrained heading hierarchy, consistent readable typography, ordinary tables, and clean spacing. Do not add decorative colours, gradient fills, shadows, icons, emoji, ornamental dividers, fancy borders, decorative cover art, or shaded table headers unless the user explicitly asks for them or the document type requires them.

**When editing an existing document:** preserve its current visual style, including colours and design elements. Do not automatically apply the new-document black-and-white default to an existing file. Only change styling when the user explicitly asks. Apply a requested style change only to the requested scope and leave unrelated formatting intact.

### C. Produce the work

1. Draft or revise content using the formal-writing rules, including the punctuation policy.
2. Make changes in the source document where practical instead of recreating the whole file from extracted text.
3. Reuse existing styles, paragraph formats, table styles, numbering definitions, and section settings wherever possible.
4. For new content inserted into an existing document, copy the formatting pattern of the nearest equivalent content, not an unrelated heading or table.
5. For diagrams, build a semantic model first, identify the required notation, then lay out and render it. Do not use a text-to-image generator as the sole method for a diagram whose labels, symbols, cardinalities, or connectors must be exact.
6. For every diagram, perform a collision and clearance check after rendering. A label that nearly touches another line or shape is not acceptable merely because it technically remains readable.
7. Keep editable source files when the environment supports them, and include them when useful or requested.

### D. Validate before delivery

1. Compare the edited document against the source to confirm that unrequested sections and formatting were not changed.
2. Render or preview all affected pages. Check page breaks, clipping, blank pages, table splitting, figure placement, text wrapping, and readability.
3. Inspect every diagram at normal viewing size and at a closer scale. Check semantic correctness separately from visual layout.
4. Inspect every cardinality or multiplicity label individually. Confirm that it is associated with the correct connector endpoint and has clear whitespace around every character.
5. Search generated prose for em dashes, en dashes, and double-hyphen punctuation. Replace stylistic uses with suitable punctuation or words. Do not alter legitimate hyphens in correctly spelled words, required technical notation, URLs, file paths, identifiers, or exact quotations.
6. Confirm that the requested output format is the one delivered. If the user requested PDF only, do not substitute DOCX as the final deliverable.
7. Provide a concise description of what changed and disclose any checks that could not be performed.

## Non-negotiable rules for uploaded documents

- Do not apply a new template or redesign unless asked.
- Do not replace all fonts, heading styles, paragraph spacing, page margins, page numbering, headers, footers, table styling, or section breaks as a convenience.
- Do not recolour the document or remove its existing colours unless asked.
- Do not turn plain tables into shaded or stylized tables.
- Do not convert narrative prose into bullet lists, or vice versa, unless asked or clearly required to fix the requested content.
- Do not silently remove repeated wording, sections, diagrams, captions, notes, references, or submission details. Flag possible redundancy and change it only within the user's instruction.
- Do not change page size, orientation, margins, or pagination to solve a local layout problem without checking whether a smaller local adjustment can solve it.
- Do not replace a precise existing diagram with a visually different one unless the user requests diagram correction or replacement.
- Do not flatten editable text or diagrams into screenshots when an editable format can be preserved.
- Do not claim exact preservation if the original format or available tools make that impossible.
- When drafting or substantially rewriting a passage, do not use stylistic em-dash or en-dash punctuation, even if the source passage used it. Recast the sentence with clearer punctuation. Do not silently alter untouched paragraphs outside the requested scope. If the user requests a full-document punctuation audit, remove unnecessary stylistic dash punctuation throughout while preserving legitimate hyphens and exact quoted material.

## Diagram notation policy

The user's requested notation always takes priority. If an assignment, example, existing diagram, institution, or user instruction names or clearly demonstrates a notation, use that notation consistently. Preserve its symbol shapes, line conventions, endpoint marks, labels, and cardinality syntax.

If no notation is specified and the source gives no reliable clue, determine the diagram's purpose and choose a suitable recognised notation. State the choice briefly when useful. If two plausible conventions would materially change the expected result, ask one focused clarification rather than silently imposing a convention. Never assume that every ER diagram must use Peter Chen notation.

Do not mix notations unless the user explicitly asks for a hybrid and the hybrid is explained with a clear legend. Read `references/er-diagram-standard.md` before creating or reviewing an ER diagram.

## Tool and capability discipline

- Use a document-native or programmatic editing method that preserves structure when possible.
- Prefer editable vector or native shapes for diagrams. SVG, PDF vector output, or an editable diagram source may be appropriate depending on the target document and available tools.
- Use raster images only when vector or native elements are not practical. Render them at sufficient resolution for their final size.
- For ERDs, flowcharts, architecture diagrams, and other exact technical visuals, use deterministic diagramming tools or explicit shape and connector construction. Avoid relying on generated artwork for exact text, notation, or relationships.
- If the environment cannot edit a file type reliably, say so and offer the closest faithful workflow. Never pretend to have modified the original file when only a new reconstruction was made.
- Do not assume that installing a skill grants new tools, permissions, external access, or the ability to edit every file type.
