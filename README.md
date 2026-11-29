# Writing Skill

An agent skill for **official and academic writing**: essays, reports (technical, lab, field, project and attachment), assignments, formal letters, memos, minutes, proposals, notices, and the diagrams that go in them, including **ER diagrams** in Chen or crow's foot notation.

It works with Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor, OpenCode, Windsurf and any other agent that reads the open `SKILL.md` format. It can also be uploaded to Claude.ai, the Claude Desktop app and other apps that accept skill files.

## What it does

- **Writes properly.** Formal, precise prose; each document type follows its correct structure. Reports explain in detail what was done, what was found and what it means. An essay stays an essay: continuous prose with no headings or diagrams unless you ask for them.
- **Always cites.** Essays, reports and assignments end with a reference list of real sources (APA by default) unless you say otherwise. Nothing is invented: missing facts become visible `[TO FILL: …]` placeholders.
- **Formats consistently.** A4, Times New Roman 12 pt, black text, justified body, numbered headings, plain tables, captions and page numbers, measured from a real assessed report. Letters put the sender's address and the date in the top right corner, the recipient's address on the left below them, and end with a signature line, name and status.
- **Draws exact diagrams.** Black line-art only. ER diagrams copy the notation of the included samples, take their entities and cardinalities from your question, and are checked automatically for overlapping labels and lines.
- **Keeps your design.** When you give it an existing document to edit, it changes only what you asked and proves the rest is unchanged.
- **You stay in charge.** Your own instructions always override the defaults, without argument.

The agent sees everything: the rules, the reference guides, and sample images of a correct report, letter, memo, essay and two ER diagrams (with text descriptions for agents that cannot view images).

## Install

### Option 1: the installer (recommended)

Needs Node.js 18 or later.

```bash
npx github:stanly-sys/Agent-writing-skill
```

It finds the agents on your computer and lets you choose:

1. **Agents.** Use ↑/↓ to move, space to tick or untick an agent, and Enter to continue. The last entry makes a `.zip` for apps that take uploads.
2. **Scope**: global (every project) or the current project only.
3. **Review and confirm.**

Restart your agent afterwards.

**Selecting many agents at once:**

- **All the agents on your computer:** just press Enter. The agents the installer detects are already ticked.
- **Every agent in the list:** press `a` to tick them all (press `a` again to untick them all). This also ticks the upload `.zip` at the bottom; if you don't want that file, move to it and press space to untick it before pressing Enter.

Without questions:

```bash
npx github:stanly-sys/Agent-writing-skill --yes                      # every agent found on your computer
npx github:stanly-sys/Agent-writing-skill --agent all --yes          # every supported agent, even ones you don't have
npx github:stanly-sys/Agent-writing-skill --agent claude-code,codex --global --yes
npx github:stanly-sys/Agent-writing-skill --zip                      # writing-skill.zip for upload apps
npx github:stanly-sys/Agent-writing-skill --list                     # supported agents and their folders
npx github:stanly-sys/Agent-writing-skill --agent claude-code --uninstall --yes
```

If the package is published to npm, `npx writing-skill` works the same way.

### Option 2: the `skills` CLI

The repository follows the standard layout, so the community [`skills` CLI](https://github.com/vercel-labs/skills) can install it for 40+ agents:

```bash
npx skills add stanly-sys/Agent-writing-skill
npx skills add stanly-sys/Agent-writing-skill -g -a claude-code -a codex -y
```

### Option 3: copy the folder

Copy `skills/writing-skill/` into your agent's skills folder and restart the agent:

| Agent | Global folder | Project folder |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.agents/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.agents/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.agents/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` | `.windsurf/skills/` |
| Google Antigravity | `~/.gemini/config/skills/` | `.agents/skills/` |
| Amp | `~/.config/agents/skills/` | `.agents/skills/` |
| Cline, Warp, Zed, Kimi and other `.agents` tools | `~/.agents/skills/` | `.agents/skills/` |
| Factory Droid | `~/.factory/skills/` | `.agents/skills/` |
| Goose | `~/.config/goose/skills/` | `.goose/skills/` |
| Kiro | `~/.kiro/skills/` | `.kiro/skills/` |
| Roo Code | `~/.roo/skills/` | `.roo/skills/` |
| Qwen Code | `~/.qwen/skills/` | `.qwen/skills/` |
| Continue | `~/.continue/skills/` | `.continue/skills/` |
| Junie (JetBrains) | `~/.junie/skills/` | `.junie/skills/` |
| Trae | `~/.trae/skills/` | `.trae/skills/` |
| OpenHands | `~/.openhands/skills/` | `.openhands/skills/` |

`~` is your home folder (`C:\Users\<you>` on Windows). Agents change their folders from time to time; check your agent's documentation if it does not pick the skill up.

### Option 4: apps that take uploads

- **Claude.ai and Claude Desktop:** run `npx github:stanly-sys/Agent-writing-skill --zip` (or zip the `skills/writing-skill` folder yourself), then upload `writing-skill.zip` under Settings → Capabilities → Skills.
- **ChatGPT and other chat apps:** where the app accepts skills, upload the same zip. Otherwise, paste `skills/writing-skill/SKILL.md` into a Project's instructions and upload the files from `references/` and `samples/` to the Project.

## Use

You don't need any special commands. Ask for the document in your own words, the way you would ask a colleague, and the agent picks the skill up by itself. If you want to call it by name, type `/writing-skill` in Claude Code or `$writing-skill` in Codex.

### Getting good results

The skill never makes up facts, so the more you give it, the more complete your document will be.

- **Say what kind of document you want.** "Essay", "lab report", "formal letter" and "memo" each get a different structure.
- **Give the real details.** Names, ID numbers, dates, addresses, results and data come from you. If something important is missing, the agent asks you once. If you are not around to answer, it leaves a clear gap such as `[TO FILL: date of meeting]` and lists every gap when it hands the document over.
- **Attach what you have.** Your notes, the question paper, the marking guide, your data, a logo, or your institution's template.
- **Mention any limits.** A word count, a page limit, a citation style (APA is the default), or a deadline the document has to mention.
- **Say which file you want.** You get a Word file by default. Ask for a PDF as well if you need one.

### Essays

Give the question or topic, the word count, and the citation style if your course uses a particular one. Add your name, ID number and course code if you want them under the title.

You get a proper essay: a title, an introduction that ends with a clear argument, body paragraphs that each make one point with evidence, a conclusion, and a reference list. There are no headings, bullet points, tables or diagrams, because a normal essay has none. If your lecturer wants headings or a diagram, just say so.

> "Write a 1,200-word essay on whether mobile money has improved financial inclusion in East Africa. Use APA referencing. My name is Amina Hassan, ID 2023-04-01234, course ECO 210."

### Reports

Give the cover details (institution, faculty or department, course code and name, report title, report type, group members with their ID numbers, and the supervisor if needed), then everything about the work itself: what you did, step by step, with which tools or equipment and which settings, and what you found. Rough notes are fine.

You get a cover page, numbered sections, a methodology that explains in detail what was done and why, results with every table and figure explained in the text, a discussion, a conclusion that answers each objective, recommendations if they fit, and references. Lab, field, project and industrial attachment reports each get the sections they normally have.

> "Turn these notes into a lab report on measuring the speed of sound. Group members and IDs are below. Our readings are in the attached table."

### Formal letters and applications

Give your postal address, the recipient's name or title, position, organisation and address, what the letter is about, the facts that support it, what you want the reader to do, your full name, and your status (for example Student, Manager or Head of Department).

The letter is laid out like this: your address in the top right corner with nothing above it, the date directly below it, then a blank line and the recipient's address on the left. Below that come the salutation, a bold subject line starting with "RE:", the body, "Yours faithfully," or "Yours sincerely,", a dotted line for your signature, your name and your status. It fits on one page where possible. There is no reference number unless you give one.

> "Write a formal letter to the Head of Department, Department of Engineering, asking for access to the networking lab from 1 to 12 December for my final-year project. My address is P.O. Box 1234, Arusha. I am a final-year student. Sign it John Mushi."

### Memos, minutes, proposals and notices

- **Memo:** who it is to and from, the subject, and what you need to say or ask.
- **Minutes:** the meeting name, date, time and venue, who chaired it and who took notes, who attended or sent apologies, and your notes on each agenda item. The minutes record the decisions and an action table with who does what by when.
- **Proposal:** the problem, what you plan to do, the timeline and the budget. The proposal gets a cover page, a work plan table, a budget table with totals, and references.
- **Notice or circular:** what is happening, from when, who it applies to, and who is issuing it.

### Assignments

Paste or attach the questions. The answers keep the same numbering as the assignment, show the working for any calculation, and share one reference list at the end. If a question asks for an essay or a diagram, that answer is written as an essay or drawn as a diagram.

### ER diagrams

Give the scenario or question. If your course uses a particular notation, say which one. Otherwise the skill uses Chen notation (rectangles, diamonds and ellipses) for a conceptual ER diagram, and crow's foot notation (boxes with attribute lists) for a database design. Two sample diagrams in the skill show exactly what each one looks like.

The entities, attributes and cardinalities all come from your question. The agent first lists every rule from the scenario, such as "each student enrols in one or more courses", then draws the diagram in black line-art and checks that no label, line or shape overlaps another. You get the diagram as an image, and inside your document if it belongs to one.

> "Draw an ER diagram in crow's foot notation for this scenario: a library has many members; each member can borrow zero or more books; each book belongs to exactly one category."

### Editing a document you already have

Attach the file and say exactly what to change. Only that changes: the fonts, colours, spacing, headings, tables and page layout stay as they are, even if they differ from this skill's own style. A Word file is edited in place. If you only have a PDF, the agent rebuilds it as a Word file that looks the same and checks it against the original page by page.

> "In the attached report, change the date in section 2 to 5 December 2026 and fix the spelling mistakes. Don't change anything else."

### Changing the defaults

Everything in this skill is a default, and your instructions always come first. Just say what you want, for example:

- "Use Arial 11 and blue headings."
- "Use Harvard referencing" or "Don't include references."
- "Put headings in the essay" or "Add a diagram to the essay."
- "Use US Letter paper."
- "Put the date on the left."

The agent follows the request without arguing or explaining its own rules.

### What you get back

The finished file (Word, plus a PDF if you asked for one), a line or two about what it contains, and a list of any `[TO FILL: …]` gaps. Before you submit or send it, fill in those gaps, check that names and ID numbers are spelled correctly, and make sure the references are ones your course accepts.

## Tools the scripts use (optional)

The skill works without these, but its scripts use them for building and checking files:

| Tool | Used for | Install |
|---|---|---|
| Node.js + `docx` | Building `.docx` files | `npm install -g docx` |
| Python 3 + matplotlib, Pillow, PyMuPDF | ER diagrams, charts, checks, measuring | `pip install matplotlib pillow pymupdf` |
| Graphviz, librsvg | Flowcharts and other diagrams | `apt install graphviz librsvg2-bin` / `brew install graphviz librsvg` |
| Mermaid CLI | Sequence and state diagrams | `npm install -g @mermaid-js/mermaid-cli` |
| LibreOffice or Microsoft Word | Rendering to PDF for checks | `apt install libreoffice` / `brew install --cask libreoffice` |

## Repository layout

```
bin/install.js                 the interactive installer (no dependencies)
package.json                   makes `npx github:stanly-sys/Agent-writing-skill` run the installer
skills/writing-skill/
├── SKILL.md                   main instructions: rules, routing, workflow
├── references/
│   ├── writing.md             writing standard, essays, reports, letters, all document types, references
│   ├── layout.md              page layout, letter and essay layouts, builder JSON format
│   ├── editing.md             edit an existing file without redesigning it
│   ├── drawings.md            black line-art diagrams and charts
│   ├── er-diagrams.md         ER notation, constraint ledger, label placement, ER script
│   ├── samples.md             text description of every sample
│   └── checklists.md          final checks
├── samples/                   report, letter, memo and essay pages, two ER diagrams, samples.pdf
├── scripts/
│   ├── build_docx.js          JSON → .docx with the default layout
│   ├── draw_er.py             JSON → Chen or crow's foot ER diagram, with collision check
│   ├── check_docx.py          no colour, shading, decorative lines or stray fonts
│   ├── check_drawing.py       rejects colour, fills and gridlines in drawings
│   ├── plot_style.py          matplotlib style: black, hollow, no gridlines
│   ├── render_drawing.sh      Graphviz / Mermaid / SVG → checked 300 dpi PNG
│   ├── measure.py             measures a PDF's layout
│   └── compare.py             line-by-line comparison of original and rebuild
└── assets/
    ├── plain.dot              Graphviz black defaults
    └── mermaid-plain.json     Mermaid black theme
```

## Licence

MIT. See `LICENSE`.
