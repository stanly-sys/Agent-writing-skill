# official-documents

An agent skill for writing **official documents**: reports, technical and lab reports, assignments, formal letters, memos, minutes, proposals, applications and notices.

It works with Claude Code, Codex, ChatGPT and any agent that supports the open `SKILL.md` format.

What it does:

- **Writes well.** Each paragraph leads with its main point, the language is precise and formal, terms and numbering stay consistent, and each document type follows its proper structure.
- **Formats consistently.** It produces Word files with A4 paper, Times New Roman 12 pt, black text only, justified body text, numbered headings, plain tables, captions, a cover page and page numbers. The spacing was measured from a real assessed report.
- **Draws plainly.** Diagrams and charts are black line-art: no colour, no fills, no gridlines. A checker rejects drawings that break these rules.
- **Never redesigns your files.** When you hand it an existing document to edit, it keeps the original design exactly and proves it, line by line, before saying so.
- **Never invents facts.** Anything missing becomes a visible `[TO FILL: …]` placeholder.

Your own instructions always override the defaults. Ask for a different font, colour or layout and the skill follows your request.

## Install

Replace `OWNER/REPO` with this repository's GitHub path.

**Any agent, with the `skills` CLI** (Node.js 18+):
```bash
npx skills add OWNER/REPO                 # choose which agents to install it for
npx skills add OWNER/REPO -g -a claude-code -a codex -y   # global install, no prompts
```

**With the GitHub CLI** (a recent `gh` that includes the `gh skill` command):
```bash
gh skill install OWNER/REPO official-documents
```

**With the install script** (macOS, Linux, Git Bash or WSL):
```bash
curl -fsSL https://raw.githubusercontent.com/OWNER/REPO/main/install.sh | OFFICIAL_DOCS_REPO=https://github.com/OWNER/REPO.git bash
```
This copies the skill into `~/.claude/skills`, `~/.codex/skills` and `~/.agents/skills`. Add `--project` when running from a clone (`./install.sh --project`) to install into the current project instead.

**By hand:** copy `skills/official-documents/` into your agent's skills folder (`~/.claude/skills/`, `~/.codex/skills/` or `~/.agents/skills/`), then restart the agent.

**ChatGPT on the web:** paste the contents of `skills/official-documents/SKILL.md` into a Project's instructions, and upload the `references/` files to the Project.

## Tools used by the scripts

The skill works without these, but its scripts need them:

| Tool | Used for | Install |
|---|---|---|
| Node.js + `docx` | Building `.docx` files | `npm install -g docx` |
| Python 3 + Pillow, PyMuPDF, matplotlib | Checks, measuring, charts | `pip install pillow pymupdf matplotlib` |
| Graphviz, librsvg | Diagrams | `apt install graphviz librsvg2-bin` / `brew install graphviz librsvg` |
| Mermaid CLI (optional) | Sequence and state diagrams | `npm install -g @mermaid-js/mermaid-cli` |
| LibreOffice | Rendering to PDF for checks | `apt install libreoffice` / `brew install --cask libreoffice` |

## Use

You don't need special commands; the agent picks the skill up when you ask for an official document. For example:

- "Write a formal letter to the Head of Department requesting lab access from 1 to 12 December."
- "Turn these notes into a technical report. Group members and IDs are below."
- "Edit this report: change the date in section 2 and fix the typos. Keep the design exactly."
- "Add a flowchart of the registration process to section 3."

To call it explicitly: in Codex type `$official-documents`; in Claude Code type `/official-documents`.

## Layout

```
skills/official-documents/
├── SKILL.md                 main instructions (routing, rules, workflow)
├── references/
│   ├── writing.md           writing standard and structures per document type
│   ├── layout.md            default layout values and the builder's JSON format
│   ├── drawings.md          black line-art rules and recipes
│   └── editing.md           edit without redesigning; measure, rebuild, prove
├── scripts/
│   ├── build_docx.js        JSON → .docx with the default layout
│   ├── check_docx.py        no colour, shading, decorative lines or stray fonts
│   ├── plot_style.py        matplotlib style: black, hollow, no gridlines
│   ├── render_drawing.sh    Graphviz / Mermaid / SVG → checked 300 dpi PNG
│   ├── check_drawing.py     rejects colour, fills and gridlines in drawings
│   ├── measure.py           measures a PDF's layout
│   └── compare.py           line-by-line comparison of original and rebuild
└── assets/
    ├── plain.dot            Graphviz black defaults
    └── mermaid-plain.json   Mermaid black theme
```

## Licence

MIT. See `LICENSE`.
