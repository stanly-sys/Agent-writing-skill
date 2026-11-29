# Samples

The `samples/` folder holds images of correct output. **Open the image that matches your task and look at it before you start.** This file describes each sample in words, for agents that cannot view images and as a checklist for those that can.

The samples show layout, structure and notation only. Never copy their wording, names, numbers, entities or attributes into the user's work: all content comes from the user's question and material.

`samples/samples.pdf` holds the six document pages below in one file (report cover, report pages 1 and 2, letter, memo, essay).

## Report: `report-cover.png`, `report-page-1.png`, `report-page-2.png`

**Cover (no page number).** Every line centred, bold, Times New Roman 12 pt, black: `NAME OF INSTITUTION`; a round logo about 88 pt wide; `FACULTY OR DEPARTMENT NAME`; `CODE 101 - COURSE OR SUBJECT NAME`; the title in capitals (`NETWORK PERFORMANCE ASSESSMENT`); the document type (`TECHNICAL REPORT`). After a large gap, `PREPARED BY` centred and bold, then a full-width table with a bold header row: `#`, `Name`, `Identification Number`, `Department`, one row per author. Plain black grid lines, no shading.

**Page 1 (numbered 1, centred at the bottom).** `1. INTRODUCTION` bold capitals at the left margin. A justified paragraph that states the purpose and what the report contains. `1.1 Objectives` bold title case, then three bullet points. `1.2 Equipment`, then a two-column table (`Component`, `Configuration`) with a bold header row. A short paragraph, then a flowchart in black line-art (ellipse `Start`, box `Collect input`, diamond `Valid?` with `yes`/`no` labels, box `Process request`, ellipse `End`), left-aligned. Below it the italic caption `Figure 1: Measurement procedure.` and then a paragraph of text.

**Page 2 (numbered 2).** `2. RESULTS`, then a black line chart: two series told apart by line style and hollow markers (solid with circles, dashed with squares), axis titles with units (`Time (ms)`, `Bytes`), a frameless legend, no gridlines. Italic caption `Figure 2: …` below. `2.1 Summary of Results`, the italic table caption `Table 1: Summary of measurements.` *above* the table, and a two-column table. `2.2 Recommendations` with a numbered list. A centred sequence diagram (two boxes `Client` and `Server` at top and bottom, vertical lifelines, labelled arrows `SYN`, `SYN-ACK`, `ACK`), with its italic caption below.

What to copy: numbered headings (capitals for main, title case for sub), justified body, captions below figures and above tables, plain tables, black line-art, page numbers centred at the bottom, no decorative lines, no colour.

## Formal letter: `letter.png`

From the top of the page down:

1. **Sender's address** in the top right corner, nothing above it: a left-aligned block that starts at the middle of the page (on the right half), `P.O. Box 1234` / `City` / `Country`, one item per line.
2. The **date** on the next line, in the same right-hand block: `29 November 2026`.
3. One blank line, then the **recipient's address** back at the left margin: `The Head of Department` / `Department of Engineering` / `Name of Institution` / `P.O. Box 5678` / `City`.
4. One blank line, then `Dear Sir or Madam,` on the left.
5. The subject line in bold capitals on the left: `RE: REQUEST FOR LABORATORY ACCESS`.
6. Three justified paragraphs: the purpose; the supporting facts; the requested action with its deadline and how to reach the sender.
7. `Yours faithfully,` on the left.
8. A gap for the signature, then a dotted signature line `………………………………`, then the sender's name (`Name of Sender`), then the sender's status (`Student`), each on its own line at the left.

There is no reference number, no letterhead, no page number and no line or border anywhere.

## Memo: `memo.png`

`MEMORANDUM` centred and bold at the top. Below it a full-width table without a header row and with a bold first column: `To:`, `From:`, `Date:`, `Subject:` with their values. Then the message as a paragraph. Page number centred at the bottom.

## Essay: `essay.png`

1. The title in bold capitals, centred, at the top of the page.
2. An author line, centred, not bold: name, ID number and course code (only when the user supplies them).
3. Five justified paragraphs and nothing else: an introduction that ends with the thesis, three body paragraphs (each opening with a topic sentence, with in-text citations such as `(IEA et al., 2023)`; the last one answers a counter-argument), and a conclusion that restates the thesis without new material.
4. `References` in bold at the left, then the entries in APA style, left-aligned with a hanging indent, in alphabetical order.
5. Page number centred at the bottom.

There are no section headings, bullet lists, tables, figures or diagrams in the body.

## ER diagram, Chen notation: `er-chen-railway-reservation.png`

A railway reservation model. Entities are rectangles (`Train`, `Station`, `Zone`, `Class`, `PAX_info`, `Ticket_reservation`, `Pay_info`, `Login_credential`, `Refund-rule`, `Via_details`, `Train_fare`, `Seat availability`). Relationships are diamonds with a verb (`has`, `stops`, `gets`, `Banks`, `gets refund`, `Determines`) on the line between two entities. Attributes are ellipses around each entity, each joined to it by one straight line (for example `Station` has `Station_code`, `Station_id`, `Station_name`, `Zone_id`). Cardinalities are plain text labels beside each line near the entity: `1` beside Zone and `N` beside Station on `has`; `M` beside Train and `N` beside Station on `stops`; `M` beside Class and `N` beside Train on `has`.

Copy: the shapes, straight attribute lines, verb names in diamonds, and the `1`/`N`/`M` labels beside the lines. Do not copy: the green colour (draw black), the few places where lines cross or come close to labels, or any of its content. Underline key attributes. Full rules in `er-diagrams.md`.

## ER diagram, crow's foot notation: `er-crowsfoot-waste-management.png`

A waste management model with four entities drawn as boxes: a header with the entity name (`Location`, `Subject of Waste Management`, `Waste`, `Method of Waste Management`) separated by a horizontal line from the attribute list (for example `ID`, `Longitude`, `Latitude`, `Located In`, `Ecological factor`). Relationships are lines with horizontal and vertical segments only, entering the boxes at right angles, with the name written beside the line (`is located`, `has`, `has`, `use`). End symbols: two bars (exactly one) at `Location` and at `Subject of Waste Management` on its `has` lines; bar and crow's foot (one or many) at `Subject of Waste Management` on `is located`; circle and crow's foot (zero or many) at `Waste` and at `Method of Waste Management` on the `has` lines; crow's foot with a bar at both ends of `use` (many to many).

Copy: the box style, the orthogonal lines, the relationship names beside the lines, and the end symbols. Mark keys as described in `er-diagrams.md`. Do not copy its content.
