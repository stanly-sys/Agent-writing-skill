# Document Craft: Portable Agent Skill

A vendor-neutral Agent Skill for formal document writing, faithful editing of existing documents, and precise technical diagramming. It is notation-neutral and follows the exact notation requested by the user or established by the supplied source.

## Included

- `SKILL.md`: main skill instructions and routing rules.
- `references/formal-writing.md`: formal tone, official letters, academic and technical writing, and a clear punctuation policy that avoids stylistic em dashes and en dashes.
- `references/style-preservation.md`: preserving the original appearance and structure of uploaded documents.
- `references/diagram-production.md`: diagram planning, layout, connectors, image integration, and visual validation.
- `references/er-diagram-standard.md`: notation selection, semantic constraints, cardinality, endpoint-label placement, symbol clearance, entity and relationship rules, and ERD validation.
- `references/quality-checklists.md`: final checks before delivery.

## Installation

This package follows the open Agent Skills folder format. Extract the ZIP so the `document-craft` folder is preserved, then place or import that folder using a skill location supported by your agent. Exact installation steps can change by product and version.

### Platform notes

- **Claude:** Custom skills can be uploaded or imported in supported Claude environments, or used through Claude Code and API workflows that support Agent Skills.
- **Codex:** Place the `document-craft` folder in a supported skills directory, such as a project `.agents/skills/` location or a user-level skills location.
- **ChatGPT:** Standalone skills availability depends on the ChatGPT product surface. Where a host does not load standalone skill folders, the same instructions can be adapted into a supported plugin or equivalent configuration.
- **Other agents:** Import the folder if the agent supports the Agent Skills format. Otherwise, adapt the instructions to its skill or system-prompt mechanism.

The skill folder is portable. That does not mean every agent or product surface automatically discovers it. The host must support Agent Skills or provide an appropriate import mechanism. The host also needs document-editing and diagram-rendering tools for the skill to perform file operations and visual verification.

## Core behaviour

- New documents: formal, restrained, black text on a white background by default.
- Existing documents: preserve their original styling unless a change is explicitly requested.
- ER diagrams: follow the user's requested notation or the notation established by the assignment or source. There is no Peter Chen default.
- Cardinality labels: place endpoint labels such as `(1,N)` next to the correct connector endpoint, with visible clearance from every line, box, symbol, and other label.
- Diagram quality: avoid collisions, unclear crossings, hidden connectors, and cramped symbols. Inspect the final rendering.
- Writing: avoid stylistic em dashes and en dashes. Prefer full stops, commas, colons, semicolons, parentheses, or the word `to`. Retain legitimate hyphens in correctly spelled compounds, technical terms, identifiers, and source material.

## Usage

Ask the agent to use `document-craft` when drafting or editing formal documents, preserving uploaded document styling, or creating/checking diagrams and ER diagrams. Select it explicitly where the host supports skill invocation.

## Version

1.1.0
