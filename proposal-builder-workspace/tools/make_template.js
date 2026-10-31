// Builds the fictional Kıyı Bulut proposal template with {{markers}} (test fixture).
const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, Header, Footer, BorderStyle } = require("docx");
const F = "Arial", ACC = "0B6E6E";
const p = (t, o = {}) => new Paragraph({ spacing: { after: 140 }, alignment: o.align,
  children: [new TextRun({ text: t, font: F, size: o.size || 21, bold: o.bold, color: o.color })] });
const h = (t) => new Paragraph({ spacing: { before: 280, after: 140 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: ACC, space: 2 } },
  children: [new TextRun({ text: t, font: F, size: 28, bold: true, color: ACC })] });
const cell = (t, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA },
  shading: o.fill ? { type: ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined,
  margins: { top: 60, bottom: 60, left: 90, right: 90 },
  children: [new Paragraph({ alignment: o.align || AlignmentType.CENTER, children: [new TextRun({ text: t, font: F, size: 18, bold: o.bold, color: o.color })] })] });
const W3 = [3009, 3009, 3008];
const sample = new Table({ width: { size: 9026, type: WidthType.DXA }, columnWidths: W3, rows: [
  new TableRow({ children: [cell("Plan", W3[0], { fill: ACC, color: "FFFFFF", bold: true }), cell("Kullanıcı", W3[1], { fill: ACC, color: "FFFFFF", bold: true }), cell("Toplam", W3[2], { fill: ACC, color: "FFFFFF", bold: true })] }),
  new TableRow({ children: [cell("örnek", W3[0], { align: AlignmentType.LEFT }), cell("0", W3[1]), cell("₺0", W3[2])] }),
  new TableRow({ children: [cell("Toplam", W3[0], { fill: "E3F1F1", bold: true, align: AlignmentType.LEFT }), cell("", W3[1], { fill: "E3F1F1" }), cell("₺0", W3[2], { fill: "E3F1F1", bold: true })] }),
] });
const W4 = [3200, 1900, 1963, 1963];
const svc = new Table({ width: { size: 9026, type: WidthType.DXA }, columnWidths: W4, rows: [
  new TableRow({ children: ["Hizmet", "Süre", "Birim bedel", "Toplam"].map((t, i) => cell(t, W4[i], { fill: ACC, color: "FFFFFF", bold: true })) }),
  new TableRow({ children: [cell("E-posta taşıma", W4[0], { align: AlignmentType.LEFT }), cell("{{HIZMET_GUN}}", W4[1]), cell("{{HIZMET_BIRIM}}", W4[2]), cell("{{HIZMET_TOPLAM}}", W4[3])] }),
] });
const doc = new Document({ sections: [{
  properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
  headers: { default: new Header({ children: [p("Kıyı Bulut Çözümleri · Bulutofis Ticari Teklif · {{TARIH}}", { size: 16, color: "777777", align: AlignmentType.RIGHT })] }) },
  footers: { default: new Footer({ children: [p("Gizlidir. {{MUSTERI}} için hazırlanmıştır.", { size: 16, color: "777777", align: AlignmentType.CENTER })] }) },
  children: [
    new Paragraph({ spacing: { before: 2000, after: 200 }, children: [new TextRun({ text: "{{MUSTERI}}", font: F, size: 48, bold: true, color: ACC })] }),
    p("Bulutofis Ticari Teklifi", { size: 30 }), p("{{TARIH}}", { size: 22, color: "555555" }),
    h("1. Özet"),
    p("Kıyı Bulut, {{MUSTERI_IN}} ihtiyaçlarını karşılamak üzere Bulutofis lisanslarını ve gerekli durumlarda taşıma hizmetini sunar. Kıyı Bulut, Bulutofis'in yetkili satıcısıdır ve 2019'dan beri kurumsal müşterilere hizmet vermektedir."),
    h("2. Ticari teklif"),
    p("{{PRICE_TABLE}}", { bold: true, color: ACC }), sample,
    p("{{#HIZMET}}"), p("Taşıma hizmeti:", { bold: true, color: ACC }), svc, p("{{/HIZMET}}"),
    h("3. Koşullar"), p("{{KOSULLAR}}"),
    h("4. İletişim"), p("Kıyı Bulut Çözümleri A.Ş. · Karşıyaka V.D. / 0000000000 · Örnek Mah. Deneme Sok. No: 2, Bayraklı / İzmir"),
  ] }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(process.argv[2], b); console.log("template ok"); });
