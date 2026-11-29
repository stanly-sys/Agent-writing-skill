#!/usr/bin/env node
// Build an official .docx from a JSON content spec using the skill's default layout.
// Usage: node build_docx.js spec.json out.docx
// Requires: npm package "docx", installed globally (npm install -g docx) or in the current folder (npm install docx).
// Spec format: see references/layout.md, section "Content spec".

const fs = require("fs");
const path = require("path");

// Find docx next to this script, in the current folder, or in the global npm folder
// (plain require() does not look in the global folder).
function loadDocx() {
  const attempts = [
    () => require("docx"),
    () => require(require.resolve("docx", { paths: [process.cwd()] })),
    () => require(path.join(require("child_process").execSync("npm root -g", { encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim(), "docx")),
  ];
  for (const attempt of attempts) {
    try { return attempt(); } catch (e) { /* try the next location */ }
  }
  console.error("Missing dependency: run `npm install -g docx` (or `npm install docx` in the current folder) and try again.");
  process.exit(1);
}
const docx = loadDocx();
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, Table, TableRow, TableCell, WidthType,
  AlignmentType, BorderStyle, ImageRun, Footer, PageNumber, VerticalAlign, LineRuleType,
  LevelFormat, TableLayoutType,
} = docx;

const [, , specPath, outPath = "document.docx"] = process.argv;
if (!specPath) { console.error("Usage: node build_docx.js spec.json out.docx"); process.exit(1); }
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
const baseDir = path.dirname(path.resolve(specPath));
const FONT = spec.font || "Times New Roman";
const SIZE = Math.round((spec.fontSize || 12) * 2);          // half-points
const TEXT_WIDTH_PT = 487.3;                                  // A4 with 0.75 in side margins
const TABLE_WIDTH = 9696;                                     // twips
const BODY_LINE = 317, CELL_LINE = 278;                       // exact line heights (twips)
const RIGHT_BLOCK_INDENT = 5040;                              // 3.5 in: start of the recipient's address block in letters

// ---------- layout constants (twips) ----------
const ALIGN = { justify: AlignmentType.JUSTIFIED, left: AlignmentType.LEFT, right: AlignmentType.RIGHT, center: AlignmentType.CENTER };

// ---------- inline formatting: **bold**, *italic* ----------
function runs(text, base = {}) {
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*)/g;
  let last = 0, m;
  const push = (t, extra = {}) => {
    if (!t) return;
    t.split("\n").forEach((part, i) => out.push(new TextRun({ text: part, break: i > 0 ? 1 : undefined, font: FONT, size: SIZE, ...base, ...extra })));
  };
  while ((m = re.exec(text))) {
    push(text.slice(last, m.index));
    const tok = m[0];
    if (tok.startsWith("**")) push(tok.slice(2, -2), { bold: true });
    else push(tok.slice(1, -1), { italics: true });
    last = m.index + tok.length;
  }
  push(text.slice(last));
  return out.length ? out : [new TextRun({ text: "", font: FONT, size: SIZE })];
}

function para(text, o = {}) {
  return new Paragraph({
    heading: o.heading,
    alignment: o.align || AlignmentType.JUSTIFIED,
    keepNext: !!o.keepNext,
    pageBreakBefore: !!o.pageBreakBefore,
    widowControl: true,
    numbering: o.numbering,
    indent: o.indent,
    spacing: { before: o.before || 0, after: o.after || 0, line: o.line || BODY_LINE, lineRule: LineRuleType.EXACT },
    children: runs(text, { bold: !!o.bold, italics: !!o.italic }),
  });
}

// ---------- images ----------
function imageSize(buf) {
  if (buf.slice(0, 8).toString("hex") === "89504e470d0a1a0a") return { type: "png", w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
  if (buf[0] === 0xff && buf[1] === 0xd8) {
    let i = 2;
    while (i < buf.length) {
      if (buf[i] !== 0xff) { i++; continue; }
      const marker = buf[i + 1], len = buf.readUInt16BE(i + 2);
      if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker))
        return { type: "jpg", h: buf.readUInt16BE(i + 5), w: buf.readUInt16BE(i + 7) };
      i += 2 + len;
    }
  }
  throw new Error("Unsupported image (use PNG or JPEG). Convert SVG drawings with: rsvg-convert -d 300 -p 300 in.svg -o out.png");
}
function imagePara(file, o) {
  const data = fs.readFileSync(path.resolve(baseDir, file));
  const { type, w, h } = imageSize(data);
  const maxW = o.center ? TEXT_WIDTH_PT : TEXT_WIDTH_PT - 9;
  let wPt = Math.min(o.width || (o.center ? 358 : 440), maxW);
  const maxH = o.maxHeight || 330;                 // about 45% of the text area height
  if (wPt * h / w > maxH) wPt = maxH * w / h;      // keep aspect ratio, shrink to fit
  const hPt = wPt * h / w;
  return new Paragraph({
    alignment: o.center ? AlignmentType.CENTER : AlignmentType.LEFT,
    indent: o.center ? undefined : { left: 178 },
    keepNext: true,
    spacing: { before: o.before || 0, after: o.after || 0, line: 240, lineRule: LineRuleType.AUTO },
    children: [new ImageRun({ type, data, transformation: { width: wPt / 0.75, height: hPt / 0.75 } })],
  });
}

// ---------- tables ----------
const BORDER = { style: BorderStyle.SINGLE, size: 5, color: "000000" };
function makeTable(t) {
  const header = t.header !== false && Array.isArray(t.columns);   // header:false -> no header row (e.g. memo To/From block)
  const cols = header ? t.columns.length : t.rows[0].length;
  const rel = t.widths || Array(cols).fill(1);
  const sum = rel.reduce((a, b) => a + b, 0);
  const widths = rel.map(x => Math.round(TABLE_WIDTH * x / sum));
  const cell = (txt, w, bold) => new TableCell({
    width: { size: w, type: WidthType.DXA },
    verticalAlign: VerticalAlign.CENTER,
    borders: { top: BORDER, bottom: BORDER, left: BORDER, right: BORDER },
    margins: { top: 0, bottom: 0, left: 108, right: 108 },
    children: [new Paragraph({
      alignment: t.align === "justify" ? AlignmentType.JUSTIFIED : AlignmentType.LEFT,
      spacing: { before: 0, after: 0, line: CELL_LINE, lineRule: LineRuleType.EXACT },
      children: runs(String(txt), { bold }),
    })],
  });
  return new Table({
    width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    indent: { size: 132, type: WidthType.DXA },
    borders: { top: BORDER, bottom: BORDER, left: BORDER, right: BORDER, insideHorizontal: BORDER, insideVertical: BORDER },
    rows: [
      ...(header ? [new TableRow({ tableHeader: true, children: t.columns.map((c, i) => cell(c, widths[i], true)) })] : []),
      ...t.rows.map(r => new TableRow({ children: r.map((c, i) => cell(c, widths[i], !header && i === 0 && t.boldFirstColumn !== false)) })),
    ],
  });
}

// ---------- flatten blocks into typed items ----------
// Each item: {kind, ...}. kinds: h1 h2 h3 p bullet numbered table figure caption break
const items = [];
for (const b of spec.blocks || []) {
  if (b.h1 !== undefined) items.push({ kind: "h1", text: b.h1 });
  else if (b.h2 !== undefined) items.push({ kind: "h2", text: b.h2 });
  else if (b.h3 !== undefined) items.push({ kind: "h3", text: b.h3 });
  else if (b.p !== undefined) items.push({ kind: "p", text: b.p, align: b.align, block: b.block, beforePt: b.before });
  else if (b.references) b.references.forEach((t, i) => items.push({ kind: "ref", text: t, first: i === 0 }));
  else if (b.bullets) b.bullets.forEach((t, i) => items.push({ kind: "bullet", text: t, first: i === 0 }));
  else if (b.numbered) {
    const ref = `num${items.length}`;
    b.numbered.forEach((t, i) => items.push({ kind: "numbered", text: t, first: i === 0, ref }));
  }
  else if (b.table) {
    if (b.table.caption) items.push({ kind: "tcaption", text: b.table.caption });
    items.push({ kind: "table", table: b.table });
  }
  else if (b.figure) {
    items.push({ kind: "figure", file: b.figure, width: b.width, maxHeight: b.maxHeight, center: !!b.center });
    if (b.caption) items.push({ kind: "caption", text: b.caption, center: !!b.center });
  }
  else if (b.pageBreak) items.push({ kind: "break" });
  else throw new Error("Unknown block: " + JSON.stringify(b));
}

// spacing BEFORE an item given the previous item (measured values, in twips)
function before(prev, cur) {
  const p = prev ? prev.kind : "start";
  switch (cur.kind) {
    case "h1": return p === "start" || p === "break" ? 0 : 220;
    case "h2": return p === "start" || p === "break" ? 0 : (p === "table" ? 120 : 140);
    case "h3": return p === "start" || p === "break" ? 0 : (p === "h2" || p === "h1" ? 120 : 140);
    case "p":
    case "tcaption":
      return { start: 0, break: 0, h1: 100, h2: 80, h3: 80, caption: 140, table: 0, figure: 140 }[p] ?? 100;
    case "ref":
      if (!cur.first) return 100;
      return { start: 0, break: 0, h1: 100, h2: 80, h3: 80, p: 100 }[p] ?? 100;
    case "bullet":
    case "numbered":
      if (!cur.first) return 0;
      return { start: 0, break: 0, h1: 100, h2: 80, h3: 80, caption: 140, table: 0 }[p] ?? 100;
    case "figure": return { start: 0, break: 0, table: 134, caption: 129, h1: 120, h2: 120, h3: 120 }[p] ?? 171;
    case "caption": return cur.center ? 112 : 52;
    default: return 0;
  }
}
// spacing AFTER an item when the next item is a table (tables have no "before")
function afterIfTableNext(cur) {
  return { h1: 119, h2: 119, h3: 119, caption: 175, tcaption: 100, figure: 135 }[cur.kind] ?? 135;
}

const hasCover = !!spec.cover;
const children = [];

// ---------- cover page ----------
if (hasCover) {
  const c = spec.cover;
  let prevWasLogo = false, first = true;
  for (const line of c.lines || []) {
    if (typeof line === "object" && line.logo) {
      const data = fs.readFileSync(path.resolve(baseDir, line.logo));
      const { type, w, h } = imageSize(data);
      const wPt = line.width || 88;
      children.push(new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { before: first ? 0 : 189, after: 0, line: 240, lineRule: LineRuleType.AUTO },
        children: [new ImageRun({ type, data, transformation: { width: wPt / 0.75, height: (wPt * h / w) / 0.75 } })],
      }));
      prevWasLogo = true;
    } else {
      children.push(para(String(line), { bold: true, align: AlignmentType.CENTER, before: first ? 0 : (prevWasLogo ? 152 : 60) }));
      prevWasLogo = false;
    }
    first = false;
  }
  if (c.authorsHeading) children.push(para(c.authorsHeading, { bold: true, align: AlignmentType.CENTER, before: 677, after: c.authorsTable ? 143 : 0 }));
  if (c.authorsTable) children.push(makeTable(c.authorsTable));
  for (const line of c.afterLines || []) children.push(para(String(line), { align: AlignmentType.CENTER, before: 100 }));
}

// ---------- body ----------
const numberingConfigs = [{
  reference: "bullets",
  levels: [{ level: 0, format: LevelFormat.BULLET, text: "", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 360, hanging: 360 } }, run: { font: "Symbol" } } }],
}];
let prev = null, prevTable = false;
items.forEach((cur, idx) => {
  const next = items[idx + 1];
  const after = next && next.kind === "table" ? afterIfTableNext(cur) : 0;
  const firstBody = idx === 0 || (prev && prev.kind === "break");
  const pageBreakBefore = hasCover && idx === 0;
  const b = typeof cur.beforePt === "number" ? Math.round(cur.beforePt * 20) : before(prev, cur);   // "before" (pt) overrides the measured spacing
  if (cur.kind === "table" && prevTable) children.push(para("", { before: 0, line: 200 }));
  switch (cur.kind) {
    case "h1": children.push(para(cur.text, { bold: true, keepNext: true, heading: HeadingLevel.HEADING_1, align: AlignmentType.LEFT, before: b, after, pageBreakBefore })); break;
    case "h2": children.push(para(cur.text, { bold: true, keepNext: true, heading: HeadingLevel.HEADING_2, align: AlignmentType.LEFT, before: b, after, pageBreakBefore })); break;
    case "h3": children.push(para(cur.text, { bold: true, italic: true, keepNext: true, heading: HeadingLevel.HEADING_3, align: AlignmentType.LEFT, before: b, after, pageBreakBefore })); break;
    case "p":
      if (cur.block === "right")   // address block on the right half of the page (letters): left-aligned text, indented to the centre
        children.push(para(cur.text, { align: AlignmentType.LEFT, indent: { left: RIGHT_BLOCK_INDENT }, before: b, after, pageBreakBefore }));
      else
        children.push(para(cur.text, { align: ALIGN[cur.align] || AlignmentType.JUSTIFIED, before: b, after, pageBreakBefore }));
      break;
    case "ref": children.push(para(cur.text, { align: AlignmentType.LEFT, indent: { left: 720, hanging: 720 }, before: b, after })); break;
    case "tcaption": children.push(para(cur.text, { italic: true, keepNext: true, before: b, after, pageBreakBefore })); break;
    case "bullet": children.push(para(cur.text, { before: b, after, numbering: { reference: "bullets", level: 0 }, pageBreakBefore: pageBreakBefore && cur.first })); break;
    case "numbered":
      if (cur.first) numberingConfigs.push({ reference: cur.ref, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 360, hanging: 360 } }, run: { font: FONT } } }] });
      children.push(para(cur.text, { before: b, after, numbering: { reference: cur.ref, level: 0 } })); break;
    case "table": children.push(makeTable(cur.table)); break;
    case "figure": children.push(imagePara(cur.file, { width: cur.width, maxHeight: cur.maxHeight, center: cur.center, before: b, after })); break;
    case "caption": children.push(para(cur.text, { italic: true, before: b, after })); break;
    case "break": children.push(new Paragraph({ pageBreakBefore: true, spacing: { before: 0, after: 0, line: 20, lineRule: LineRuleType.EXACT }, children: [] })); break;
  }
  prevTable = cur.kind === "table";
  prev = cur;
});

// ---------- document ----------
const hs = { run: { font: FONT, size: SIZE, bold: true, color: "000000" }, paragraph: { spacing: { before: 0, after: 0 } } };
const showNumbers = spec.pageNumbers !== false;
const numberFooter = new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
  children: showNumbers ? [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: SIZE })] : [] })] });
const doc = new Document({
  compatabilityModeVersion: 14,     // Word 2010 layout: justified lines are not squeezed (stable line breaks)
  creator: spec.author || "",
  title: spec.title || "",
  styles: { default: {
    document: { run: { font: FONT, size: SIZE } },
    title: hs, heading1: hs, heading2: hs, heading3: { ...hs, run: { ...hs.run, italics: true } },
    heading4: hs, heading5: hs, heading6: hs,                         // all heading styles black, never blue
    hyperlink: { run: { color: "000000", underline: { type: "single", color: "000000" } } },
  },
  // docx's built-in "Caption" style is blue-grey (44546A); redefine it in black so Word's Caption style stays black too
  paragraphStyles: [{ id: "Caption", name: "caption", basedOn: "Normal", next: "Normal", quickFormat: true,
    run: { font: FONT, size: SIZE, italics: true, color: "000000" } }] },
  numbering: { config: numberingConfigs },
  sections: [{
    properties: {
      titlePage: hasCover,
      page: {
        size: { width: 11906, height: 16838 },
        margin: { top: 850, bottom: 864, left: 1080, right: 1080, header: 708, footer: 424 },
        pageNumbers: { start: hasCover ? 0 : 1 },
      },
    },
    footers: hasCover ? { first: new Footer({ children: [new Paragraph({})] }), default: numberFooter } : { default: numberFooter },
    children,
  }],
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(outPath, buf); console.log("Wrote " + outPath); });
