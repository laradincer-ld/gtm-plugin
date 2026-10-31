// Test harness: builds a proposal .docx from a JSON spec.
// usage: node build_docx.js spec.json out.docx
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, AlignmentType, HeadingLevel, Header, Footer, PageNumber,
  LevelFormat, BorderStyle,
} = require("docx");

const spec = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const out = process.argv[3];
const ACCENT = "1F4E79";
const FONT = "Arial";
const TABLE_W = 9026; // A4 minus 1-inch margins

function runs(text, opts = {}) {
  // **bold** segments
  const parts = String(text).split(/(\*\*[^*]+\*\*)/g).filter(Boolean);
  return parts.map((p) => {
    const bold = p.startsWith("**") && p.endsWith("**");
    const t = bold ? p.slice(2, -2) : p;
    const isPlaceholder = /\[\[.*\]\]/.test(t);
    return new TextRun({
      text: t, bold: bold || opts.bold, font: FONT, size: opts.size || 21,
      color: isPlaceholder ? "C00000" : opts.color,
      highlight: isPlaceholder ? "yellow" : undefined,
    });
  });
}
const para = (text, opts = {}) =>
  new Paragraph({ children: runs(text, opts), spacing: { after: 120 }, alignment: opts.align });

function table(block) {
  const widths = block.widths;
  const mk = (cells, header, bold, last) =>
    new TableRow({
      tableHeader: header, cantSplit: true,
      children: cells.map((c, i) =>
        new TableCell({
          width: { size: widths[i], type: WidthType.DXA },
          shading: header ? { type: ShadingType.CLEAR, fill: ACCENT, color: "auto" }
                          : bold ? { type: ShadingType.CLEAR, fill: "E8EEF5", color: "auto" } : undefined,
          margins: { top: 60, bottom: 60, left: 100, right: 100 },
          children: [new Paragraph({
            keepNext: !last,
            alignment: block.align && block.align[i] === "r" ? AlignmentType.RIGHT : AlignmentType.LEFT,
            children: runs(c, { bold: header || bold, color: header ? "FFFFFF" : undefined, size: 19 }),
          })],
        })),
    });
  const rows = [mk(block.columns, true, false, false)];
  block.rows.forEach((r, idx) => {
    const isBold = (block.bold_rows || []).includes(idx);
    rows.push(mk(r, false, isBold, idx === block.rows.length - 1));
  });
  return new Table({ width: { size: TABLE_W, type: WidthType.DXA }, columnWidths: widths, rows });
}

const children = [];
// cover
children.push(new Paragraph({ spacing: { before: 1800, after: 240 },
  children: [new TextRun({ text: spec.title, bold: true, size: 44, font: FONT, color: ACCENT })] }));
if (spec.subtitle) children.push(para(spec.subtitle, { size: 26 }));
children.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ACCENT, space: 1 } }, spacing: { after: 240 }, children: [] }));
spec.cover_lines.forEach((l) => children.push(para(l, { size: 22 })));
children.push(new Paragraph({ pageBreakBefore: true, children: [] }));

spec.sections.forEach((s) => {
  children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, spacing: { before: 280, after: 140 },
    children: [new TextRun({ text: s.heading, bold: true, font: FONT, size: 28, color: ACCENT })] }));
  (s.blocks || []).forEach((b) => {
    if (b.type === "p") children.push(para(b.text));
    else if (b.type === "note") children.push(para(b.text, { size: 18, color: "555555" }));
    else if (b.type === "bullets") b.items.forEach((it) =>
      children.push(new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 80 }, children: runs(it) })));
    else if (b.type === "table") { children.push(table(b)); children.push(new Paragraph({ spacing: { after: 120 }, children: [] })); }
  });
});

const headerChildren = [];
if (spec.draft) headerChildren.push(new Paragraph({ alignment: AlignmentType.RIGHT,
  children: [new TextRun({ text: spec.lang === "en" ? "DRAFT - NOT FOR SENDING" : "TASLAK - GÖNDERİLMEZ", bold: true, color: "C00000", font: FONT, size: 20 })] }));
headerChildren.push(new Paragraph({ alignment: AlignmentType.RIGHT,
  children: [new TextRun({ text: spec.header_text, font: FONT, size: 16, color: "777777" })] }));

const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: 21 } } } },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•",
    alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{
    properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    headers: { default: new Header({ children: headerChildren }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: spec.footer + "  |  ", font: FONT, size: 16, color: "777777" }),
                 new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: "777777" })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(out, buf); console.log("wrote", out); });
