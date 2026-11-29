# Diagram and Figure Production Standard

## 1. Choose a representation that can be checked

Select the diagram type and notation that match the subject and the user's instructions. The user, assignment, supplied example, or existing source convention takes priority. Never impose one notation as a universal default. Do not use a generic flowchart or decorative illustration when a formal technical notation is required.

Preferred output order when supported:

1. Editable native diagram objects or editable vector source.
2. SVG or another suitable vector format embedded in the document.
3. High-resolution raster output only when vector/native output is impractical.

For exact technical diagrams, do not rely on an AI-generated bitmap as the only source. Generative image systems can misspell labels, distort symbols, invent connectors, and alter cardinalities. Use deterministic diagram construction or explicit shapes and connectors instead.

When practical, retain the editable source (for example, a native diagram file or source code) alongside the rendered figure. Ensure the embedded figure and supplied source represent the same final diagram.

## 2. Plan before drawing

Create a semantic inventory before positioning objects:

- Required nodes, entities, actors, processes, attributes, or components.
- Required relationships, connectors, directions, and labels.
- Cardinalities, constraints, states, decision branches, and legends.
- User-specified notation and any notation already established in the document.
- Required title, caption, source note, and page placement.

Check that every element has a clear purpose. Do not add decorative objects that carry no information.

## 3. Layout rules

- Use a clean white background and black or near-black strokes and text by default. Follow an existing document's diagram palette if the diagram is being edited in place; otherwise use monochrome unless the user requests colour.
- Use consistent shapes, line weights, font family, font sizing, corner styles, and spacing.
- Leave sufficient whitespace around and between all nodes, labels, and connectors.
- Keep text inside its intended shape with comfortable internal padding.
- Do not let labels touch shape borders or sit on top of connector lines.
- Do not let connectors pass through nodes, text, images, or unrelated shapes.
- Do not allow shapes, words, labels, images, legends, or connectors to overlap.
- Avoid connector crossings. Reroute connectors with orthogonal or curved paths, reposition nodes, or reorganise the layout. If a crossing is mathematically unavoidable, make it unmistakable and use an accepted visual convention; never let it resemble a junction.
- Use connector junction dots only when lines truly connect. Do not place junction dots at mere crossings.
- Keep arrowheads, crow's-foot marks, cardinality labels, and relationship labels unambiguous. Treat every text label and endpoint symbol as an independent object with its own bounds.
- Never allow a cardinality label such as `(1,N)` to touch a connector, box, symbol, arrowhead, or another label. Place it close enough to identify its endpoint, but offset into clear whitespace.
- Do not place a connector behind, through, or immediately against a cardinality label. Reroute the connector or reposition the nodes and label. Do not fake clearance by drawing a white box over a line.
- If two labels compete for space, widen the layout, reroute connectors, or enlarge the canvas. Do not accept near-tangencies or cramped labels.
- Keep all text horizontal unless the notation or space constraints genuinely require otherwise.
- Maintain consistent alignment and balanced spacing. Do not force symmetry at the expense of semantic clarity.
- Do not crowd a large diagram into a small image. Increase page size, use landscape orientation when justified, or divide it into clearly related views while preserving all relationships.
- Keep legends close enough to the diagram to be understood, but outside the main connector paths.
- Keep diagram title/caption formatting consistent with the surrounding document.

## 4. Connector discipline

- Connect to the correct node boundary or designated attachment point.
- Route lines around nodes rather than through them.
- Avoid unnecessary bends and parallel lines that are too close to distinguish.
- Keep labels beside the line segment they describe, not directly on top of the line.
- Where several relationships connect to one entity, distribute attachment points to prevent a dense knot.
- Do not use the same visual convention for two different meanings.
- For directed diagrams, ensure arrow direction is visible and consistent.
- For relationship diagrams, label recursive roles and multiple relationships between the same pair of nodes clearly.

## 5. Text and image integration in documents

- Place diagrams where the text introduces or discusses them.
- Do not place a figure over body text or make text wrap through critical labels.
- Keep the figure within page margins and ensure it is not clipped at page edges.
- Use a readable size at the final print/page scale, not merely when zoomed in.
- Keep captions attached to their figures where the format permits.
- Avoid splitting a diagram across pages. If it cannot fit, create a larger page/section or a deliberate separate figure.
- Ensure references such as "Figure 2" match the actual caption and order.
- Do not stretch an image non-proportionally.

## 6. Visual validation

After rendering:

1. Inspect the complete diagram at its intended display size.
2. Zoom in to check all text, symbols, endpoints, and small connector labels.
3. Confirm no text is truncated or clipped.
4. Confirm no node or connector overlaps unrelated content.
5. Confirm no accidental crossings, ambiguous intersections, or hidden connectors.
6. Inspect every small endpoint symbol and cardinality label individually. Confirm that `(1,N)`-style labels are fully readable, associated with the correct connector endpoint, and separated by visible whitespace from every line and shape.
7. Confirm all intended connectors reach the correct endpoints.
8. Confirm the diagram remains legible when embedded in the final document and exported to the requested format.
9. Re-render after any correction and repeat the checks.

A diagram is not complete merely because the source code compiles or the image file exports successfully.

## 7. When a diagram cannot be rendered or inspected

Do not claim visual verification. Provide the editable source and state that the final rendered layout still needs inspection. Do not describe a diagram as collision-free unless it has actually been examined at the final output size.
