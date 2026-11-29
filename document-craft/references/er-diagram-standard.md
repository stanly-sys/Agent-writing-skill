# Entity-Relationship Diagram Standard

## 1. Determine the model and obey the required notation

First decide whether the task asks for a conceptual ER model, a logical relational model, or a physical database schema.

- **Conceptual ER model:** Focus on entities, attributes, relationships, constraints, and business meaning. Use the notation named in the task or demonstrated in the supplied source.
- **Logical relational model:** Show relations or tables, primary keys, foreign keys, and cardinality using the exact notation requested. Crow's Foot is common, but it is not an automatic choice.
- **Physical schema:** Include implementation details only when requested, such as data types, indexes, constraints, and database-specific objects.

The notation choice must follow this priority order:

1. The user's explicit instruction.
2. The assignment, marking guide, institutional specification, or diagram example supplied by the user.
3. The notation already used in the source document or related diagrams that the new diagram must match.
4. The established convention most appropriate to the model and audience, selected only when the first three sources provide no direction.

Never impose Peter Chen, Crow's Foot, UML, IDEF1X, or any other notation as a universal default. Do not assume that a conceptual model must use Chen or that a relational model must use Crow's Foot. If no notation is specified, choose deliberately based on the purpose and state the selected notation when useful. If two plausible options would materially affect the expected answer, ask one focused clarification rather than guessing.

Do not mix notation systems casually. Use one consistent visual grammar unless the user explicitly requests a hybrid. If a hybrid is necessary, explain every convention in a legend.

## 2. Build a notation specification before drawing

Before placing shapes, record the required notation and map every concept to its exact visual form. Verify the mapping against the user's supplied example or an authoritative reference when necessary.

Record at least:

- Entity or table shape.
- Relationship symbol, if the notation uses one.
- Attribute representation, if attributes are shown.
- Primary key, candidate key, and foreign key treatment.
- Weak entity and identifying relationship treatment, if relevant.
- Endpoint cardinality symbols or numeric labels.
- Minimum and maximum participation convention.
- Optional and mandatory participation marks.
- Recursive relationship role labels.
- Associative entity treatment.
- Line style, arrow direction, and connector attachment rules.

Do not change a requested symbol because a different symbol is easier to draw. Do not substitute words for required visual marks. Do not omit a key, crow's foot, circle, bar, double line, numeric tuple, or other required mark.

## 3. Read the scenario as constraints, not as vague prose

Translate each relevant sentence into explicit model facts. Pay particular attention to:

- "exactly one": minimum and maximum are both one on the stated participation side.
- "at least one" or "must have": minimum is one or the stated larger number.
- "at most one": maximum is one; minimum may still be zero.
- "may" or "can": usually indicates optional participation, but use context to establish the precise minimum.
- "one or more": minimum one, maximum many.
- "zero or many": minimum zero, maximum many.
- "up to N": maximum N. Do not assume minimum one.
- "each": identifies the subject of a rule but does not by itself establish the maximum on the other side.
- "belongs to exactly one": each instance of the subject participates in exactly one such relationship.
- A recursive statement such as "a person may have one manager": determine whether zero participation is allowed and label the roles separately.

Create a constraint ledger before drawing. For every relationship, record the minimum and maximum at each endpoint independently. Record the source sentence supporting each constraint. Do not infer one endpoint's constraint from the other endpoint.

## 4. Cardinality and participation semantics

- Use the cardinality representation required by the chosen notation. This may be endpoint symbols, labels such as `1` and `N`, or explicit minimum-maximum tuples such as `(0,1)`, `(1,1)`, `(0,N)`, and `(1,N)`.
- Do not replace an explicitly requested `(min,max)` notation with a crow's-foot symbol or a plain `1:N` label.
- When a tuple is required, the first value is the minimum and the second value is the maximum. Preserve the exact order and values.
- Assign every endpoint label to the endpoint it describes. A tuple beside the entity at one end must not be visually interpreted as belonging to the opposite entity.
- Do not infer mandatory participation from a maximum cardinality of one or many. Minimum participation is a separate constraint.
- If a minimum is greater than one, show the exact minimum. Do not simplify "at least ten" to `N`, `many`, or a generic mandatory mark unless the requested notation explicitly provides an equivalent and the numeric constraint remains documented.
- If the notation cannot express a constraint precisely, add a clear note or legend rather than silently losing information.
- Keep the diagram, constraint ledger, legend, and written explanation consistent.

## 5. Exact placement rules for cardinality labels and endpoint symbols

Cardinality and multiplicity labels are high-risk collision points. Treat every label such as `(1,N)`, `(0,1)`, `1..N`, `0..*`, `1`, `N`, `0..1`, and every crow's-foot, circle, or bar mark as an independent diagram object with its own measured bounding box.

### 5.1 Associate the label with the correct endpoint

- Place a minimum-maximum tuple beside the connector endpoint it describes, close enough to identify the relationship branch immediately.
- Keep the label on the same side and near the same endpoint consistently throughout the diagram.
- Do not place the label halfway between two endpoints if that makes its ownership ambiguous.
- For recursive relationships or multiple relationships between the same entity pair, use role labels or clearly separated connector branches so every endpoint symbol has one unambiguous meaning.
- Do not position a label so that it appears to describe a nearby parallel connector.

### 5.2 Maintain physical clearance

- Never allow any character, parenthesis, comma, number, asterisk, endpoint mark, or symbol to touch a connector line, entity box, relationship diamond, attribute ellipse, arrowhead, crow's-foot mark, or another label.
- Do not put text directly on top of a connector. Do not draw a connector through the whitespace occupied by a label.
- Leave visible whitespace on every side of the label. As a practical starting point, maintain a gap of at least one-half the label's text height from unrelated lines or shape borders. Increase the gap when the line is thick, the font is small, or the diagram is dense. This is a minimum starting target, not permission to accept a visually cramped result.
- Keep the label separate from the node boundary. Do not squeeze `(1,N)` between a box and a nearby line if the characters nearly touch either one.
- Place the label parallel to the nearby connector segment when that improves reading. Use a short perpendicular offset into clear space. Do not rotate labels unnecessarily.
- Ensure that the opening and closing parentheses are fully visible and do not appear attached to a line, border, or arrowhead.
- Keep labels at a readable font size. Do not reduce the label font until the distinction between `0`, `1`, `N`, `*`, commas, and parentheses becomes difficult.

### 5.3 Route the connector around the label

- Plan the label position before finalising the connector route.
- If a connector would pass behind or through the label, reroute the connector or move the label. Do not cover a line with a white label box as a shortcut if doing so makes the connector appear broken or disconnected.
- Avoid routing another relationship line through the open space immediately beside a cardinality label.
- Where two endpoint labels compete for the same space, move the entities or relationship symbol, change the connector path, or enlarge the canvas. Do not stack labels against each other.
- Where necessary, use distinct parallel paths with enough separation for each label to sit beside its own path.

### 5.4 Validate the actual geometry

After rendering, inspect each cardinality label at full diagram size and close zoom. Confirm all of the following:

1. The label is readable and fully visible.
2. The label is clearly associated with the correct endpoint.
3. No character touches or overlaps a line, shape, or other symbol.
4. No connector passes through the label's visual bounding area.
5. The label does not collide with another label, arrowhead, or connector branch.
6. There is enough whitespace that the label remains clear when printed or scaled to its final document size.

If geometry tools are available, measure the text and shape bounds and test them against expanded connector and shape bounds. If automated collision detection is unavailable, perform a deliberate visual inspection. Do not claim collision-free layout without checking the rendered output.

If there is not enough room, first reposition nodes and reroute connectors. Then increase the canvas, page size, or diagram scale, or divide the model into linked views where semantically safe. Never solve crowding by allowing labels to touch lines or boxes.

## 6. Entity, attribute, and key discipline

- Model an entity for a distinct class of real-world objects, people, places, events, or concepts with identity.
- Model a property as an attribute of the entity or relationship it describes. Do not create an entity for every noun.
- Use a key attribute or a clearly documented candidate or composite key to identify entity instances.
- Apply key notation exactly as required by the selected notation. For example, underline key attributes only when that convention is part of the specified notation.
- Use composite attributes only when the scenario or requirements justify meaningful components.
- Use multivalued attributes when one entity instance can hold multiple values of the attribute and no separate entity is justified by the requirements.
- Use derived attributes only when they are calculated from other stored or known values. Identify them according to the selected notation.
- Assign each attribute to the correct entity or relationship. Do not duplicate the same fact in multiple places without a reason.
- A relationship attribute describes the association itself, not one participating entity in isolation.

## 7. Relationship discipline

- Identify binary, ternary, and higher-degree relationships from the actual meaning of the scenario.
- Do not decompose a ternary relationship into several binary relationships if that loses the original dependency or changes the meaning.
- Represent relationships using the symbol or connector convention required by the chosen notation.
- Use a role name for each role in a recursive relationship, such as mentor and mentee or manager and subordinate.
- If multiple distinct relationships connect the same entities, give each a precise name and route them separately so they remain distinguishable.
- Use an associative entity when the modelling requirements treat the association as an entity in its own right, it has its own attributes or identity, or the logical relational mapping requires it. Do not mechanically convert every conceptual relationship into an associative entity.
- If a relationship has its own attributes, attach them according to the notation and model requested. Do not attach them to an unrelated entity.

## 8. Weak entities and identifying relationships

Use a weak entity only when it cannot be uniquely identified without an owner entity and the scenario supports that dependency.

- Draw the weak entity and identifying relationship using the symbols required by the selected notation.
- Identify the partial key using the notation's agreed convention.
- Show the identifying owner's participation and cardinality accurately.
- Do not label an entity weak merely because it has a foreign key in a relational implementation.

## 9. Relational mapping checks, when requested

When transforming a conceptual ER model into tables:

- Give every relation a primary key.
- Place foreign keys on the correct side of one-to-many relationships.
- Map many-to-many relationships through an associative relation, including relevant relationship attributes.
- Map one-to-one relationships according to participation and dependency constraints.
- Preserve composite, multivalued, and derived attribute semantics appropriately.
- Avoid unnecessary nullable columns or duplicated facts.
- State referential and uniqueness constraints where needed.
- Do not show foreign-key implementation details in a pure conceptual diagram unless requested.

## 10. ERD layout rules

- Follow the selected notation's exact symbol geometry and line conventions.
- Use monochrome linework and white fill by default. Keep text black unless the source document or user requests another palette.
- Keep node shapes visually consistent and large enough for their labels.
- Place attributes close to their owning entity or relationship and route each attribute connector directly to its owner.
- Keep key marks, underlining, endpoint markers, and other special symbols visible and separate from unrelated connector paths.
- Place related entities in a logical arrangement that reduces line crossings while keeping the model easy to read.
- Prefer orthogonal connectors with clear attachment points when compatible with the selected notation.
- Do not route a relationship line through an entity, relationship symbol, attribute symbol, label, or cardinality text.
- Separate relationship symbols from nearby entities enough to keep relationship names, endpoint symbols, and cardinalities legible.
- Distribute connectors around busy entities. Avoid a knot of lines at a single attachment point.
- Route parallel relationships independently and label them so they cannot be confused.
- Use sufficient canvas and whitespace. Do not shrink labels excessively to make everything fit.
- If one diagram becomes too dense, consider linked subdiagrams with clear boundary references. Do not split a relationship in a way that hides its participants or changes its degree.
- Include a legend when the notation uses special marks or non-obvious constraints.

## 11. ERD semantic audit

Before accepting the diagram, compare it with the original scenario or requirements sentence by sentence.

- Every required entity is present.
- Every required relationship is present and has the correct degree.
- Every attribute is assigned to the correct entity or relationship.
- All keys are identified and valid.
- Every minimum and maximum constraint matches the wording.
- Mandatory and optional participation are correct.
- Recursive role names distinguish the two roles.
- Associative and weak entities are used only when justified.
- No relationship was introduced merely for visual convenience.
- No requirement was lost during decomposition or layout.
- The diagram and accompanying written explanation or constraint ledger agree exactly.
- Every cardinality label and endpoint symbol has been checked for visual clearance.

Do not silently resolve contradictory requirements. List the inconsistency and state the modelling assumption used, or ask only the most important clarification when the task cannot be completed without it.
