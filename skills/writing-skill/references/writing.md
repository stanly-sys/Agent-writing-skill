# Writing standard

The reader of an official or academic document is busy, may be marking it, and may act on what it says. Write so that they can find the point quickly, trust every statement, and never have to guess what you meant. The user's instructions, the assignment brief, a marking rubric or an institution's template always override this file.

## 1. Principles

- **Lead with the point.** Every document, section and paragraph opens with its main message; the detail comes after. A letter states its purpose in the first paragraph. A report gives its findings before it walks through the method.
- **One idea per paragraph.** The first sentence says what the paragraph is about; the remaining sentences support, explain or illustrate it. Most paragraphs run four to seven sentences.
- **Be precise.** Give numbers with units ("3.1 ms", "12 December 2026", "TZS 450,000"), name exact items ("frame 675", "Clause 4.2"), and say who did what. Replace vague words ("various", "some", "soon", "a lot") with the actual quantity, list or date.
- **Formal but plain.** Use standard vocabulary and full sentences. No slang, contractions ("don't"), exclamation marks, rhetorical questions or emoji. Prefer the plain word: "use" over "utilise", "start" over "commence", "about" over "with regard to". Do not make sentences complicated to sound academic.
- **Active voice by default.** Write "We measured the delay", not "The delay was measured". Passive voice is fine when the actor does not matter or is conventionally left out, as in "The samples were stored at 4 °C".
- **Consistent terms.** Once you have named something, keep calling it by that name. Define each abbreviation on first use, as in "round-trip time (RTT)", and use the short form after that.
- **Honest claims.** State what the evidence shows and no more. Mark estimates as estimates and limitations as limitations. Distinguish facts, interpretation, assumptions and recommendations.
- **No filler.** Cut openings like "It is important to note that", "In today's world" and "This document aims to discuss", and any summary of what you have just said. Every sentence must add information.
- **Tense.** Past tense for what was done ("We configured…"), present tense for what is true now or for what the document contains ("Table 2 lists…"), future tense for plans.
- **Person.** Group reports use "we"; individual reports use "I" or an impersonal style, consistently. Essays use the third person unless the assignment asks for a reflective, first-person piece. Letters use "I" or "we" for the sender and "you" for the recipient.
- **Numbers.** Write one to nine in words and 10 and above as numerals. Always use numerals with units, in tables and for measurements. Do not start a sentence with a numeral.
- **Dates.** One format throughout, for example "29 November 2026".
- **Spelling.** British English by default. Follow the user's variety or the institution's house style if one is evident.
- **Lists.** Bullets for unordered items, numbers for steps or priorities. Keep items grammatically parallel. Never turn prose into a list just to shorten it, and never use lists in an essay unless asked.
- **Cross-references.** Every figure and table is mentioned in the text before it appears ("as shown in Figure 2") and has a caption that makes sense on its own.

### 1.1 Punctuation: no stylistic dashes

Do not use the em dash (—) or the en dash (–) as sentence punctuation, and do not use a double hyphen (--) as a dash. Use the punctuation that states the relationship clearly:

| Instead of a dash for | Use |
|---|---|
| A break between two complete thoughts | A full stop, or a semicolon when the ideas are closely related |
| An explanation or a list that follows | A colon |
| A short aside | Commas or parentheses |
| A numeric or date range | The word "to": "pages 10 to 15", "1 to 12 December" |
| A heading with a subtitle | A colon |

Keep hyphens that belong to the spelling or the meaning: compound words ("well-defined", "long-term"), names, identifiers, commands, file paths, URLs, minus signs, exact quotations, and ranges that a required citation style prints with a dash. Before delivery, search the new or rewritten text for `—`, `–` and `--` and fix each stylistic one. When editing a user's file, apply this only to the passages you write or rewrite, unless the user asks for a full punctuation pass.

## 2. Headings and captions

- Report headings are numbered. Main headings are in capitals: `1. INTRODUCTION`. Subheadings are in title case: `1.1 Scope of Work`. Use a third level (`1.1.1`) only when it is truly needed.
- Unnumbered closing sections use capitals in reports: `REFERENCES`, `APPENDIX A: DATA TABLES`.
- Essays have no section headings by default. The only headings in a default essay are its title and the word `References` above the reference list.
- Figure captions go below the figure: `Figure 3: Response time per site over ten days.` Table captions go above the table: `Table 2: Summary of measurements.` Number figures and tables separately and in order.
- A caption describes what is shown; it does not interpret it. The interpretation belongs in the text.

## 3. Structures by document type

Adapt these to the user's instructions, the question or the institution's template. If the user provides a template, follow it instead.

### 3.1 Essay

An essay argues an answer to a question in continuous prose. Unless the user or the assignment asks otherwise:

- **No headings, no lists, no tables, no figures, no diagrams.** Structure comes from paragraphs and transitions, not from formatting.
- **Title.** Centred and bold at the top of the first page. If the user supplies cover details (institution, course, names and ID numbers), use the report cover page from `layout.md` instead and start the essay on the next page.
- **Introduction (about 10% of the length).** Move from the general context to the specific question, define key terms, and end with a clear thesis statement that answers the question and signals the order of the argument.
- **Body paragraphs.** Each paragraph makes one point that supports the thesis: a topic sentence, then evidence with in-text citations, then analysis that explains how the evidence supports the point, then a link to the thesis or to the next paragraph. Order the paragraphs so the argument builds. Address a counter-argument where the question invites one.
- **Conclusion (about 10% of the length).** Restate the thesis in new words, draw the main points together, and answer the question directly. Add no new evidence or new arguments.
- **References.** The reference list follows the conclusion, under the heading `References` (section 4).
- **Length.** Respect the word limit; a common tolerance is 10% either way. If no length is given, write enough to answer the question fully, usually 800 to 1,500 words for a short essay.

### 3.2 Report (technical, lab, field, project, practical or attachment)

A report explains in detail what was done, what was found and what it means. A reader who was not present must be able to understand, check and repeat the work from the report alone.

1. **Cover page:** institution, logo (if supplied), faculty or department, course or project code and name, title, document type, and an author block (a table of names and ID numbers for groups; name and ID for individuals). Add the supervisor and date if relevant.
2. **Executive summary or abstract** (required for long reports, optional otherwise): purpose, method, main findings and recommendations in at most 200 words.
3. **`1. INTRODUCTION`:** background, the problem or purpose, objectives (a bulleted list is fine here) and scope.
4. **`2. METHODOLOGY`** (or `METHOD`, `EXPERIMENTAL SETUP` or `WORK DONE`): this is where most reports are too thin. Describe every step in the order it was done, in the past tense. For each step give what was done, with which tools, equipment, software and versions, which settings, quantities, locations and durations, and why it was done. Put the equipment or materials in a table. Use a flowchart if the procedure has decisions or loops. Someone else must be able to repeat the work from this section.
5. **Results or findings:** one section per task, objective or question, in the same order as the objectives. Present each result in a table or figure, then explain it in the text: what it shows, the key values, and any pattern or anomaly. Never leave a table or figure without at least one paragraph of explanation.
6. **`DISCUSSION`:** what the results mean, how they compare with expectations, theory or other sources, why any differences occurred, and the limitations of the work.
7. **`CONCLUSION`:** answer each objective directly, in the same order. Add no new material.
8. **`RECOMMENDATIONS`** (if any): numbered, specific, actionable and in priority order.
9. **`REFERENCES`** (section 4).
10. **Appendices:** `APPENDIX A: …` for raw data, long tables, code, calculations and display filters.

A **lab report** uses the same order, with an aim, theory, apparatus, procedure, results (with calculations shown), discussion and conclusion. An **industrial attachment or field report** adds a description of the organisation or site and a section per activity or department, each saying what was done, what was learned and what problems were met.

### 3.3 Formal letter, application or cover letter

Use the letter layout in `layout.md` and `samples/letter.png`. From top to bottom:

1. **Sender's address**, in the top right corner, as a block on the right half of the page. It is the first thing on the page: nothing goes above it (no reference number, no logo, no heading). It holds the postal address lines only, not the sender's name.
2. **Date**, directly below the sender's address, in the same right-hand block.
3. **Recipient's address**, after one blank line, back at the left margin: title or name, position, organisation and postal address, one item per line.
4. **Salutation**, on the left: "Dear Mr Juma," for a named recipient, or "Dear Sir or Madam," otherwise.
5. **Subject line**, in bold capitals: `RE: APPLICATION FOR LABORATORY ACCESS`.
6. **Opening paragraph:** the purpose of the letter in one or two sentences.
7. **Body:** the supporting facts, one point per paragraph, in a respectful and neutral tone.
8. **Closing paragraph:** the exact action requested, any deadline, and how to reach the sender.
9. **Closing:** "Yours sincerely," for a named recipient, "Yours faithfully," for "Dear Sir or Madam".
10. **Signature block** at the bottom left: a signature line, then the sender's full name, then the sender's status or position (for example `Student`, `Manager`, `Head of Department`, or `Student, BSc Computer Science`).
11. `Enclosure:` or `cc:` lines, if needed, below the signature block.

Do not include a reference number unless the user supplies one. If they do, place it in the right-hand block directly below the date, never above the sender's address. Do not invent addresses, names, positions or contact details. Keep a letter to one page where possible.

An **application or cover letter** follows the same layout. The opening names the position or opportunity and where it was advertised. The body has two or three paragraphs matching the applicant's evidence to the stated requirements. The close says what is enclosed and when the applicant is available.

### 3.4 Memo

`MEMORANDUM` centred and bold, then a `To:`, `From:`, `Date:`, `Subject:` block (a table without a header row, as in `samples/memo.png`). Then: purpose in one paragraph, the background or findings, the action required with owners and dates, and any attachments.

### 3.5 Minutes of a meeting

- Title (meeting name), date, time, venue, chairperson and secretary.
- Attendees, then apologies or absent members.
- Agenda items numbered `1.`, `2.`, …, each with a short summary of the discussion and the **decision**.
- An action table with columns `Action | Responsible | Deadline`.
- Date of the next meeting, the closing time, and signature lines for the chair and secretary.
- Record decisions and actions, not a word-for-word transcript. Use the past tense and neutral wording.

### 3.6 Proposal

Cover page, then: summary; problem or need; objectives; proposed approach or method (detailed, as in 3.2 step 4); work plan or timeline (a table); budget (a table with totals); expected outcomes and how success will be measured; risks and how they will be handled; conclusion; references; appendices.

### 3.7 Notice or circular

Institution name, `NOTICE` or `CIRCULAR` with its reference number and date, and a bold subject line. Then the message in short paragraphs with the effective date and who it applies to, and finally the issuing officer's name, title and signature line.

### 3.8 Assignment answers

Answer each question under its own number, exactly as numbered in the assignment (`Question 1 (a)`). Answer what is asked, in the order asked, and show working for calculations. If a question asks for an essay, write that answer as an essay (3.1). If a question asks for a diagram, draw it (see `drawings.md` and `er-diagrams.md`). Put one reference list at the end.

## 4. References

- **Always include a reference list** in essays, reports, assignments, proposals and any document that uses outside information, unless the user says not to. A formal letter, memo, minutes or notice needs references only if it cites sources.
- **Default style:** APA 7th edition (author and date in the text). Use the style the user, the assignment or the institution names instead (for example Harvard or IEEE). Use one style throughout.
- **In-text citations** for every borrowed fact, figure, idea or quotation: (Kothari, 2004) or Kothari (2004, p. 31) in APA; [1] in IEEE. Every in-text citation appears in the reference list, and every entry in the list is cited in the text.
- **Real sources only.** Cite books, journal articles, standards, official reports and reputable websites that you know exist and that support the statement. Check them when you have web access. Never invent an author, title, year, journal, page range, DOI or URL. If you cannot confirm a detail, write `[TO FILL: verify reference details]` and list it at hand-over.
- **Format the list:** heading `References` (essay) or `REFERENCES` (report), alphabetical by author's surname for APA and Harvard, numbered in order of first citation for IEEE, with a hanging indent of 0.5 in where the tool allows.
- **Prefer recent and authoritative sources**: textbooks, peer-reviewed articles, standards and official publications over blogs.

## 5. Accuracy and fidelity

- Preserve the user's meaning, argument, facts, measurements, dates, names, figures and qualifications exactly.
- Never fabricate evidence, quotations, statistics, laws, policies or institutional facts. Never strengthen a claim beyond what the evidence supports.
- Where the user's material is ambiguous or contradictory, flag it and state the assumption you made, rather than choosing silently.

## 6. Before handing over

- Does the document type match the request (an essay is an essay; a report is a report)?
- Does every section do the job its heading promises, and does the method explain in enough detail what was done?
- Are all facts from the user, their material or real sources, and are all gaps marked `[TO FILL: …]`?
- Are the names, ID numbers, dates and amounts copied exactly?
- Are headings, figures and tables numbered in order, with every figure and table mentioned in the text?
- Is there a reference list, with every citation matched?
- Is it consistent in tense, person, spelling, date format and terms, and free of stylistic dashes?
