// Fictional Kıyı Bulut proposal template in the standard structure, with {{markers}} and a {{PAGE}} TOC (test fixture).
const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
  HeadingLevel, Header, Footer, BorderStyle, TabStopType, Tab, LevelFormat } = require("docx");
const F = "Arial", ACC = "0B6E6E", TW = 9026;
const p = (t, o = {}) => new Paragraph({ spacing: { after: o.after ?? 140 }, alignment: o.align, numbering: o.bullet ? { reference: "bul", level: 0 } : undefined,
  children: [new TextRun({ text: t, font: F, size: o.size || 21, bold: o.bold, color: o.color })] });
const h1 = (t, first) => new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: !!first, keepNext: true, spacing: { before: 300, after: 150 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: ACC, space: 2 } }, children: [new TextRun({ text: t, font: F, size: 30, bold: true, color: ACC })] });
const h2 = (t) => new Paragraph({ keepNext: true, spacing: { before: 200, after: 100 }, children: [new TextRun({ text: t, font: F, size: 22, bold: true, color: ACC })] });
const cell = (t, w, o = {}) => new TableCell({ width: { size: w, type: WidthType.DXA }, shading: o.fill ? { type: ShadingType.CLEAR, fill: o.fill, color: "auto" } : undefined,
  margins: { top: 60, bottom: 60, left: 90, right: 90 },
  children: [new Paragraph({ alignment: o.align || AlignmentType.CENTER, children: [new TextRun({ text: t, font: F, size: 18, bold: o.bold, color: o.color })] })] });
const W3 = [3009, 3009, 3008];
const sample = new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: W3, rows: [
  new TableRow({ children: ["Plan", "Kullanıcı", "Toplam"].map((t, i) => cell(t, W3[i], { fill: ACC, color: "FFFFFF", bold: true })) }),
  new TableRow({ children: [cell("örnek", W3[0], { align: AlignmentType.LEFT }), cell("0", W3[1]), cell("₺0", W3[2])] }),
  new TableRow({ children: [cell("Toplam", W3[0], { fill: "E3F1F1", bold: true, align: AlignmentType.LEFT }), cell("", W3[1], { fill: "E3F1F1" }), cell("₺0", W3[2], { fill: "E3F1F1", bold: true })] }) ] });
const W4 = [3200, 1900, 1963, 1963];
const svc = new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: W4, rows: [
  new TableRow({ children: ["Hizmet", "Süre", "Birim bedel", "Toplam"].map((t, i) => cell(t, W4[i], { fill: ACC, color: "FFFFFF", bold: true })) }),
  new TableRow({ children: [cell("E-posta taşıma", W4[0], { align: AlignmentType.LEFT }), cell("{{HIZMET_GUN}}", W4[1]), cell("{{HIZMET_BIRIM}}", W4[2]), cell("{{HIZMET_TOPLAM}}", W4[3])] }) ] });
const SECTIONS = ["1. Özet", "2. Firmamızın Tanıtımı", "3. Kapsam", "4. Çözüm", "5. Fiyatlandırma", "6. Ödeme Koşulları"];
const toc = SECTIONS.map((s) => new Paragraph({ spacing: { after: 160 }, tabStops: [{ type: TabStopType.RIGHT, position: TW, leader: "dot" }],
  children: [new TextRun({ text: s, font: F, size: 22 }), new TextRun({ children: [new Tab(), "{{PAGE}}"], font: F, size: 22 })] }));
const doc = new Document({
  styles: { paragraphStyles: [{ id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", run: { font: F, size: 30, bold: true, color: ACC }, paragraph: { outlineLevel: 0 } }] },
  numbering: { config: [{ reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    headers: { default: new Header({ children: [p("Kıyı Bulut Çözümleri · Bulutofis Ticari Teklif · {{TARIH}}", { size: 16, color: "777777", align: AlignmentType.RIGHT })] }) },
    footers: { default: new Footer({ children: [p("Gizlidir. {{MUSTERI}} için hazırlanmıştır.", { size: 16, color: "777777", align: AlignmentType.CENTER })] }) },
    children: [
      new Paragraph({ spacing: { before: 2400, after: 200 }, children: [new TextRun({ text: "{{MUSTERI}}", font: F, size: 48, bold: true, color: ACC })] }),
      p("Bulutofis Ticari Teklifi", { size: 30 }), p("Tarih: {{TARIH}}", { size: 22 }), p("Geçerlilik: {{GECERLILIK}}", { size: 22 }),
      new Paragraph({ spacing: { before: 3600 }, children: [] }),
      p("Kıyı Bulut Çözümleri A.Ş.", { size: 18, bold: true, after: 40 }), p("Karşıyaka V.D. / 0000000000", { size: 18, color: "555555", after: 40 }),
      p("Örnek Mah. Deneme Sok. No: 2, Bayraklı / İzmir", { size: 18, color: "555555", after: 40 }),
      new Paragraph({ pageBreakBefore: true, spacing: { after: 280 }, children: [new TextRun({ text: "İçindekiler", font: F, size: 32, bold: true, color: ACC })] }),
      ...toc,
      h1("1. Özet", true), p("{{OZET}}"),
      h1("2. Firmamızın Tanıtımı"),
      p("Kıyı Bulut, 2019'dan bu yana Bulutofis'in yetkili satıcısı olarak Ege Bölgesi'ndeki üretim ve perakende şirketlerine bulut ofis çözümleri sunar. Lisanslama, taşıma, eğitim ve ilk yıl destek hizmetlerini tek ekipten veriyoruz."),
      p("Bulutofis Yetkili Satıcı sertifikası", { bullet: true }), p("2025'te 300 kullanıcılı bir tekstil üreticisinin e-posta taşıması 4 haftada tamamlandı (müşteri adı verilemez).", { bullet: true }),
      h1("3. Kapsam"), p("{{KAPSAM}}", { bullet: true }),
      h1("4. Çözüm"), p("{{COZUM}}"),
      h1("5. Fiyatlandırma"), p("{{PRICE_TABLE}}", { bold: true, color: ACC }), sample,
      p("{{#HIZMET}}"), h2("Taşıma hizmeti"), svc, p("{{/HIZMET}}"),
      h1("6. Ödeme Koşulları"), p("{{KOSULLAR}}", { bullet: true }),
    ] }] });
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(process.argv[2], b); console.log("template v3 ok"); });
