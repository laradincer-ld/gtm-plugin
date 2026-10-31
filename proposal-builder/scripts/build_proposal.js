// Default layout when the company has no Word template: cover, table of contents, numbered sections.
// usage:  node build_proposal.js spec.json out.docx
// then:   soffice --headless --convert-to pdf out.docx
//         python3 docx_fill.py --fix-toc out.docx out.pdf      (real page numbers into the TOC)
//         soffice --headless --convert-to pdf out.docx          (again, so the PDF carries them)
// needs the "docx" npm package (npm install -g docx if require fails)
//
// spec.json
// {
//   "lang": "tr" | "en",
//   "draft": true,                       // red DRAFT line in the header while [[...]] placeholders remain
//   "brand": {"color": "1F4E79", "font": "Arial", "logo": "logo.png", "logo_width": 150},   // all optional, from company-context
//   "header_text": "Firma · Teklif No · Tarih", "footer": "Firma · Gizli",
//   "toc_title": "İçindekiler",
//   "cover": {"title": "...", "subtitle": "...", "lines": ["Hazırlanan: ...", "Tarih: ..."], "legal": ["Unvan", "Adres", "Vergi dairesi / no"]},
//   "sections": [{"num": 1, "heading": "Özet", "blocks": [
//       {"type": "p", "text": "**bold** and plain"}, {"type": "h2", "text": "..."}, {"type": "note", "text": "..."},
//       {"type": "bullets", "items": ["..."]},
//       {"type": "table", "label": "Opsiyon 1", "columns": ["Kalem", "Tutar"], "widths": [6026, 3000],
//        "align": ["l", "r"], "rows": [["...", "..."]], "bold_rows": [2]}]}]
// }
// Table widths are in twentieths of a point and should add up to 9026 (A4 with 2.54 cm margins).
// Text inside [[...]] is printed red on yellow so open items cannot be missed.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  HeadingLevel, Header, Footer, PageNumber, LevelFormat, BorderStyle, TabStopType, Tab,
} = require("docx");

const specPath = process.argv[2];
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
const brand = spec.brand || {};
const ACC = (brand.color || "1F4E79").replace("#", ""), F = brand.font || "Arial", TW = 9026;
const tint = (hex, k = 0.88) => hex.match(/../g).map((h) => Math.round(parseInt(h, 16) + (255 - parseInt(h, 16)) * k).toString(16).padStart(2, "0")).join("").toUpperCase();

function imageSize(buf, ext) {
  if (ext === "png") return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
  let i = 2; // jpeg: walk markers to the first SOFn
  while (i < buf.length) {
    const m = buf[i + 1], len = buf.readUInt16BE(i + 2);
    if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [buf.readUInt16BE(i + 7), buf.readUInt16BE(i + 5)];
    i += 2 + len;
  }
  return [300, 100];
}
function logo() {
  if (!brand.logo) return null;
  const p = path.isAbsolute(brand.logo) ? brand.logo : path.join(path.dirname(specPath), brand.logo);
  if (!fs.existsSync(p)) { console.error("logo not found, skipped:", p); return null; }
  const data = fs.readFileSync(p), ext = path.extname(p).slice(1).toLowerCase().replace("jpeg", "jpg");
  if (!["png", "jpg"].includes(ext)) { console.error("logo must be png or jpg, skipped:", p); return null; }
  const [w, h] = imageSize(data, ext), width = brand.logo_width || 150;
  return new ImageRun({ type: ext, data, transformation: { width, height: Math.round((width * h) / w) } });
}

function runs(text, o = {}) {
  return String(text).split(/(\*\*[^*]+\*\*)/g).filter(Boolean).map((p) => {
    const b = p.startsWith("**") && p.endsWith("**"); const t = b ? p.slice(2, -2) : p;
    const ph = /\[\[.*\]\]/.test(t);
    return new TextRun({ text: t, bold: b || o.bold, font: F, size: o.size || 21, color: ph ? "C00000" : o.color, highlight: ph ? "yellow" : undefined });
  });
}
const para = (t, o = {}) => new Paragraph({ children: runs(t, o), spacing: { after: o.after ?? 120 }, alignment: o.align });

function table(b) {
  const widths = b.widths || b.columns.map(() => Math.floor(TW / b.columns.length));
  const mk = (cells, header, bold, last) => new TableRow({ tableHeader: header, cantSplit: true, children: cells.map((c, i) =>
    new TableCell({ width: { size: widths[i], type: WidthType.DXA },
      shading: header ? { type: ShadingType.CLEAR, fill: ACC, color: "auto" } : bold ? { type: ShadingType.CLEAR, fill: tint(ACC), color: "auto" } : undefined,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: [new Paragraph({ keepNext: !last, alignment: b.align && b.align[i] === "r" ? AlignmentType.RIGHT : AlignmentType.LEFT,
        children: runs(c, { bold: header || bold, color: header ? "FFFFFF" : undefined, size: 19 }) })] })) });
  const rows = [mk(b.columns, true, false, false)];
  b.rows.forEach((r, i) => rows.push(mk(r, false, (b.bold_rows || []).includes(i), i === b.rows.length - 1)));
  return new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: widths, rows });
}

const ch = [];
// Cover
const c = spec.cover, img = logo();
if (img) ch.push(new Paragraph({ spacing: { before: 600, after: 0 }, children: [img] }));
ch.push(new Paragraph({ spacing: { before: img ? 1600 : 2400, after: 200 }, children: [new TextRun({ text: c.title, bold: true, size: 48, font: F, color: ACC })] }));
ch.push(para(c.subtitle, { size: 28, after: 240 }));
ch.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ACC, space: 1 } }, spacing: { after: 240 }, children: [] }));
(c.lines || []).forEach((l) => ch.push(para(l, { size: 22 })));
ch.push(new Paragraph({ spacing: { before: img ? 2800 : 3600 }, children: [] }));
(c.legal || []).forEach((l, i) => ch.push(para(l, { size: 18, color: "555555", after: 40, bold: i === 0 })));
// Table of contents: "<num>. <heading>" TAB "{{PAGE}}" (docx_fill.py --fix-toc fills the numbers)
ch.push(new Paragraph({ pageBreakBefore: true, spacing: { after: 280 }, children: [new TextRun({ text: spec.toc_title || (spec.lang === "en" ? "Table of Contents" : "İçindekiler"), bold: true, size: 32, font: F, color: ACC })] }));
spec.sections.forEach((s) => ch.push(new Paragraph({ spacing: { after: 160 },
  tabStops: [{ type: TabStopType.RIGHT, position: TW, leader: "dot" }],
  children: [new TextRun({ text: `${s.num}. ${s.heading}`, font: F, size: 22 }), new TextRun({ children: [new Tab(), "{{PAGE}}"], font: F, size: 22 })] })));
// Sections
spec.sections.forEach((s, idx) => {
  ch.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: idx === 0 || !!s.new_page, keepNext: true, spacing: { before: 320, after: 160 },
    children: [new TextRun({ text: `${s.num}. ${s.heading}`, bold: true, font: F, size: 30, color: ACC })] }));
  (s.blocks || []).forEach((b) => {
    if (b.type === "p") ch.push(para(b.text));
    else if (b.type === "h2") ch.push(new Paragraph({ keepNext: true, spacing: { before: 200, after: 100 }, children: runs(b.text, { bold: true, color: ACC, size: 22 }) }));
    else if (b.type === "note") ch.push(para(b.text, { size: 18, color: "555555" }));
    else if (b.type === "bullets") b.items.forEach((it) => ch.push(new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 80 }, children: runs(it) })));
    else if (b.type === "table") {
      if (b.label) ch.push(new Paragraph({ keepNext: true, spacing: { before: 120, after: 80 }, children: runs(b.label, { bold: true, color: ACC }) }));
      ch.push(table(b)); ch.push(new Paragraph({ spacing: { after: 160 }, children: [] }));
    }
  });
});

const hdr = [];
if (spec.draft) hdr.push(new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: spec.lang === "en" ? "DRAFT - NOT FOR SENDING" : "TASLAK - GÖNDERİLMEZ", bold: true, color: "C00000", font: F, size: 20 })] }));
hdr.push(new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: spec.header_text || "", font: F, size: 16, color: "777777" })] }));
const doc = new Document({
  styles: { default: { document: { run: { font: F, size: 21 } } },
    paragraphStyles: [{ id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: F, size: 30, bold: true, color: ACC }, paragraph: { outlineLevel: 0 } }] },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    headers: { default: new Header({ children: hdr }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: (spec.footer || "") + "  |  ", font: F, size: 16, color: "777777" }), new TextRun({ children: [PageNumber.CURRENT], font: F, size: 16, color: "777777" })] })] }) },
    children: ch }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(process.argv[3], b); console.log(JSON.stringify({ out: process.argv[3], sections: spec.sections.length, logo: !!img, draft: !!spec.draft })); });
