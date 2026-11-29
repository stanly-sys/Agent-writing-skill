# Entity-relationship (ER) diagrams

Two sample ER diagrams in `samples/` show the exact notation to copy. **They show form, never content.** The entities, attributes, relationships and cardinalities always come from the user's question or scenario. Never copy an entity, attribute or relationship from a sample into the user's diagram.

## 1. Choose the notation

Use the first of these that applies:

1. The notation the user names ("Chen", "crow's foot", "UML class diagram", "(min,max)", "IE"), or a diagram the user supplies as an example.
2. The notation named or shown in the assignment, marking guide or course material.
3. The notation already used in the document being edited.
4. Otherwise, choose by purpose:
   - A **conceptual ER diagram** ("draw an ER diagram for…", entities, attributes and relationships from a scenario): **Chen notation**, as in `samples/er-chen-railway-reservation.png`.
   - A **database design, logical or relational model, or schema** (tables, keys, "ERD for the database", "crow's foot"): **crow's foot notation**, as in `samples/er-crowsfoot-waste-management.png`.

Use one notation per diagram. Never mix symbols from two notations unless the user asks for a hybrid, and then add a legend.

## 2. Sample A: Chen notation (`samples/er-chen-railway-reservation.png`)

Copy these conventions exactly:

- **Entity:** a rectangle with the entity name inside, in singular form (`Train`, `Station`, `Zone`).
- **Relationship:** a diamond with a short verb inside (`has`, `stops`, `gets`, `Determines`), placed on the line between the two entities it connects.
- **Attribute:** an ellipse with the attribute name inside, joined to its entity (or to its relationship, for a relationship attribute) by a single straight line. Attributes sit around their own entity, away from the relationship lines.
- **Cardinality:** a short text label (`1`, `N`, `M`) placed beside each entity-to-diamond line, close to the entity it describes. A one-to-many relationship reads `1` on one side and `N` on the other; many-to-many reads `M` and `N`.
- **Key attribute:** underline the name of the primary key (standard Chen; the sample image omits the underline, but it is required unless the user says otherwise).
- **Weak entity** (only when the scenario supports it): double rectangle, with a double diamond for its identifying relationship and a dashed underline for its partial key.
- **Multivalued attribute:** double ellipse. **Derived attribute:** dashed ellipse.
- If the question asks for `(min,max)` pairs instead of `1`/`N`, write them as `(0,1)`, `(1,1)`, `(0,N)`, `(1,N)` in the same label positions.

Differences from the sample image that are deliberate: draw in black only (the sample's green is not part of the notation), keep all text horizontal, and never let lines cross labels or shapes (the sample has a few crossings; your diagram must not).

## 3. Sample B: crow's foot notation (`samples/er-crowsfoot-waste-management.png`)

Copy these conventions exactly:

- **Entity:** a box with the entity name centred in a header, separated by a horizontal line from the attribute list below it. One attribute per line, left-aligned. Mark the primary key by underlining it (or with `PK` if the user or course uses that) and foreign keys with `(FK)`.
- **Relationship:** a line between the two boxes, drawn with horizontal and vertical segments only, entering each box at a right angle. The relationship name (`is located`, `has`, `use`) is written beside the line, never on it.
- **Cardinality symbols** at each end of the line, next to the box they describe. Read each end as minimum then maximum:

  | Meaning | Symbol at the box end | Spec value for `draw_er.py` |
  |---|---|---|
  | Exactly one (one and only one) | two bars `‖` | `"1"` |
  | Zero or one | circle and bar `o|` | `"0..1"` |
  | One or many | bar and crow's foot `|<` | `"1..N"` |
  | Zero or many | circle and crow's foot `o<` | `"0..N"` |

  The circle is always the symbol furthest from the box, and the crow's foot touches the box.

## 4. Read the scenario as constraints

Before drawing anything, write a **constraint ledger** from the question: one row per relationship, with both entities, the relationship name, the minimum and maximum at *each* end, and the sentence that supports it.

| Wording in the question | Minimum | Maximum |
|---|---|---|
| "exactly one", "belongs to one", "must have one" | 1 | 1 |
| "at most one", "may have one" | 0 | 1 |
| "one or more", "at least one", "must have" | 1 | N |
| "zero or more", "may have many", "can have" | 0 | N |
| "up to 5" | 0 (unless stated) | 5 |

- Decide each end separately. Never infer one end from the other.
- "Each" names the subject of a rule; it does not set the maximum on the other side.
- A maximum of one does not imply a minimum of one. Minimum participation is a separate fact.
- If the question gives an exact minimum greater than one, keep it (for example `(10,N)`), or add a note if the notation cannot show it.
- If the question is ambiguous or silent about something, choose the most reasonable reading, keep it consistent, and state the assumption in one line under the diagram or in the text. Do not invent business rules the question does not imply.

Then list every entity with its attributes and key, every relationship with its degree (binary, ternary or recursive), and every relationship attribute. Model only what the question supports:

- An entity is a distinct thing with its own identity. Not every noun is an entity; many are attributes.
- Every entity needs a key.
- A relationship attribute describes the association (for example `Date_enrolled` on `enrols`), not one of the entities.
- Recursive relationships get role names (`manages` / `is managed by`) and two separate lines.
- Do not split a ternary relationship into binaries if that changes its meaning.
- Use weak or associative entities only when the scenario justifies them.

## 5. Draw it with `scripts/draw_er.py`

Write the ledger as JSON and render it. The script draws either notation in black line-art, places attributes and labels, and checks the result for collisions.

```bash
python3 scripts/draw_er.py er.json er.png       # needs matplotlib
```

```json
{
  "notation": "chen",
  "entities": [
    {"name": "Student", "attributes": ["*Student_id", "Name", "Email"]},
    {"name": "Course",  "attributes": ["*Course_code", "Title", "Credits"]}
  ],
  "relationships": [
    {"name": "enrols in", "between": ["Student", "Course"], "cardinality": ["M", "N"], "attributes": ["Date_enrolled"]}
  ]
}
```

- `"*Name"` marks a key. An attribute can also be an object: `{"name": "Phone", "multivalued": true}`, `{"name": "Age", "derived": true}`, `{"name": "Course_code", "fk": true}`, `{"name": "Dependant_name", "partial": true}`.
- `cardinality[i]` belongs to the end at `between[i]`. For crow's foot use `"1"`, `"0..1"`, `"1..N"` or `"0..N"`.
- `"weak": true` on an entity and `"identifying": true` on a relationship give the double shapes.
- The script spreads an automatic layout until there are no collisions, and saves the positions it used in `er.layout.json`. To fine-tune, copy positions into `"pos": [x, y]` on entities, relationships or attributes and run it again.
- It prints `PASS` or `FAIL` with every collision, plus warnings for crossing lines and for text that will print too small. Fix every `FAIL`, and remove crossings where you can. If the text prints below about 7 pt, put the diagram on a landscape page, use a wider figure, or split it into linked views.
- Then open the PNG and look at it yourself: every label readable and next to the right line, nothing touching, every line ending at the right shape.

If the script cannot be used, draw with Graphviz, Mermaid (`erDiagram` for crow's foot) or SVG under the same rules, and do the same checks by eye.

## 6. Label and symbol clearance

Cardinality labels and end symbols are where most ER diagrams go wrong. For every one of them:

- It sits next to the end it describes, never halfway between two ends where its owner is unclear.
- No character, parenthesis or symbol touches a line, box, diamond, ellipse or another label. Leave visible white space on every side, at least half the text height.
- No line passes behind or through a label. Move the label or reroute the line; never hide a line under a white box.
- Labels stay at a readable size. Never shrink them to make things fit; enlarge the canvas instead.

## 7. Audit before delivery

Compare the diagram with the question sentence by sentence:

- Every required entity, attribute, key and relationship is present, and nothing was added for visual convenience.
- Every minimum and maximum matches the constraint ledger, and optional and mandatory participation are correct.
- Relationship attributes are on the relationship; recursive roles are named.
- The notation matches section 1 and is used consistently.
- The diagram, the ledger and any written explanation agree.
- `draw_er.py` (or your own check) passes and you have looked at the rendered image.
