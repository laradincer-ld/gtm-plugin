// Test harness (default layout, standard structure): cover, TOC with {{PAGE}} markers, numbered sections 1-6.
// usage: node build_docx_v3.js spec.json out.docx   then: soffice -> pdf -> docx_fill.py --fix-toc -> soffice
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  HeadingLevel, Header, Footer, PageNumber, LevelFormat, BorderStyle, TabStopType, Tab,
} = require("docx");

const spec = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const ACC = "1F4E79", F = "Arial", TW = 9026;

function runs(text, o = {}) {
  return String(text).split(/(\*\*[^*]+\*\*)/g).filter(Boolean).map((p) => {
    const b = p.startsWith("**") && p.endsWith("**"); const t = b ? p.slice(2, -2) : p;
    const ph = /\[\[.*\]\]/.test(t);
    return new TextRun({ text: t, bold: b || o.bold, font: F, size: o.size || 21, color: ph ? "C00000" : o.color, highlight: ph ? "yellow" : undefined });
  });
}
const para = (t, o = {}) => new Paragraph({ children: runs(t, o), spacing: { after: o.after ?? 120 }, alignment: o.align });

function table(b) {
  const mk = (cells, header, bold, last) => new TableRow({ tableHeader: header, cantSplit: true, children: cells.map((c, i) =>
    new TableCell({ width: { size: b.widths[i], type: WidthType.DXA },
      shading: header ? { type: ShadingType.CLEAR, fill: ACC, color: "auto" } : bold ? { type: ShadingType.CLEAR, fill: "E8EEF5", color: "auto" } : undefined,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: [new Paragraph({ keepNext: !last, alignment: b.align && b.align[i] === "r" ? AlignmentType.RIGHT : AlignmentType.LEFT,
        children: runs(c, { bold: header || bold, color: header ? "FFFFFF" : undefined, size: 19 }) })] })) });
  const rows = [mk(b.columns, true, false, false)];
  b.rows.forEach((r, i) => rows.push(mk(r, false, (b.bold_rows || []).includes(i), i === b.rows.length - 1)));
  return new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: b.widths, rows });
}

const ch = [];
// Cover
const c = spec.cover;
ch.push(new Paragraph({ spacing: { before: 2400, after: 200 }, children: [new TextRun({ text: c.title, bold: true, size: 48, font: F, color: ACC })] }));
ch.push(para(c.subtitle, { size: 28, after: 240 }));
ch.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ACC, space: 1 } }, spacing: { after: 240 }, children: [] }));
c.lines.forEach((l) => ch.push(para(l, { size: 22 })));
ch.push(new Paragraph({ spacing: { before: 3600 }, children: [] }));
c.legal.forEach((l, i) => ch.push(para(l, { size: 18, color: "555555", after: 40, bold: i === 0 })));
// TOC page
ch.push(new Paragraph({ pageBreakBefore: true, spacing: { after: 280 }, children: [new TextRun({ text: spec.toc_title, bold: true, size: 32, font: F, color: ACC })] }));
spec.sections.forEach((s) => ch.push(new Paragraph({ spacing: { after: 160 },
  tabStops: [{ type: TabStopType.RIGHT, position: TW, leader: "dot" }],
  children: [new TextRun({ text: `${s.num}. ${s.heading}`, font: F, size: 22 }), new TextRun({ children: [new Tab(), "{{PAGE}}"], font: F, size: 22 })] })));
// Sections
spec.sections.forEach((s, idx) => {
  ch.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: idx === 0, keepNext: true, spacing: { before: 320, after: 160 },
    children: [new TextRun({ text: `${s.num}. ${s.heading}`, bold: true, font: F, size: 30, color: ACC })] }));
  (s.blocks || []).forEach((b) => {
    if (b.type === "p") ch.push(para(b.text));
    else if (b.type === "h2") ch.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 100 }, children: runs(b.text, { bold: true, color: ACC, size: 22 }) }));
    else if (b.type === "note") ch.push(para(b.text, { size: 18, color: "555555" }));
    else if (b.type === "bullets") b.items.forEach((it) => ch.push(new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 80 }, children: runs(it) })));
    else if (b.type === "table") { if (b.label) ch.push(new Paragraph({ keepNext: true, spacing: { before: 120, after: 80 }, children: runs(b.label, { bold: true, color: ACC }) })); ch.push(table(b)); ch.push(new Paragraph({ spacing: { after: 160 }, children: [] })); }
  });
});

const hdr = [];
if (spec.draft) hdr.push(new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: spec.lang === "en" ? "DRAFT - NOT FOR SENDING" : "TASLAK - GÖNDERİLMEZ", bold: true, color: "C00000", font: F, size: 20 })] }));
hdr.push(new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: spec.header_text, font: F, size: 16, color: "777777" })] }));
const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 21 } } },
    paragraphStyles: [{ id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: F, size: 30, bold: true, color: ACC }, paragraph: { outlineLevel: 0 } }] },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    headers: { default: new Header({ children: hdr }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: spec.footer + "  |  ", font: F, size: 16, color: "777777" }), new TextRun({ children: [PageNumber.CURRENT], font: F, size: 16, color: "777777" })] })] }) },
    children: ch }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(process.argv[3], b); console.log("wrote", process.argv[3]); });
