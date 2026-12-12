#!/usr/bin/env node
/*
 * Listicle optimizer: branded .docx report generator.
 *
 * Usage:  node build_report.js <spec.json> "<Output Name.docx>"
 * Needs:  npm install docx   (in the working directory)
 *
 * The spec is a JSON object:
 * {
 *   "title": "...", "subtitle": "...", "preparedBy": "Your company", "date": "June 18, 2026",
 *   "footer": "Listicle audit",
 *   "brand": { "navy":"0B2545","blue":"1F6FB2","accent":"13A89E","grey":"55606B" },   // optional
 *   "sections": [
 *     { "type":"h1", "text":"1. Executive summary" },
 *     { "type":"h2", "text":"..." },
 *     { "type":"h3", "text":"..." },
 *     { "type":"p",  "text":"...", "bold":false, "italic":false },
 *     { "type":"bullets", "items":["...","..."] },
 *     { "type":"numbers", "items":["...","..."] },
 *     { "type":"box", "title":"Paste as ...:", "lines":["line 1","line 2"] },
 *     { "type":"table", "header":["A","B"], "widths":[4680,4680], "rows":[["1","2"]] },
 *     { "type":"scorecard", "columns":["Criterion","Page A","Page B"],
 *       "rows":[["Named author","N","~"]] },   // Y/~/N auto-colored
 *     { "type":"pagebreak" }
 *   ]
 * }
 * Widths are in DXA (1440 = 1 inch); content width on US Letter w/ 1" margins is 9360.
 * If table "widths" are omitted they are distributed evenly across 9360.
 */
const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Footer, AlignmentType, LevelFormat, HeadingLevel, BorderStyle,
  WidthType, ShadingType, PageNumber, PageBreak, TableOfContents
} = require("docx");

const specPath = process.argv[2];
const outPath = process.argv[3] || "Listicle-Audit.docx";
if (!specPath) { console.error("Usage: node build_report.js <spec.json> <output.docx>"); process.exit(1); }
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));

const B = Object.assign({ navy: "0B2545", blue: "1F6FB2", accent: "13A89E", grey: "55606B",
  boxbg: "F4F7FA", pass: "1E7D45", partial: "B6862C", fail: "B23A3A" }, spec.brand || {});
const CW = 9360;

const styles = {
  default: { document: { run: { font: "Arial", size: 21, color: "23272B" } } },
  paragraphStyles: [
    { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", run: { size: 52, bold: true, color: B.navy, font: "Arial" }, paragraph: { spacing: { after: 80 } } },
    { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 32, bold: true, color: B.navy, font: "Arial" }, paragraph: { spacing: { before: 320, after: 160 }, outlineLevel: 0, border: { bottom: { style: BorderStyle.SINGLE, size: 10, color: B.accent, space: 6 } } } },
    { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 26, bold: true, color: B.blue, font: "Arial" }, paragraph: { spacing: { before: 240, after: 120 }, outlineLevel: 1 } },
    { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 22, bold: true, color: B.navy, font: "Arial" }, paragraph: { spacing: { before: 160, after: 80 }, outlineLevel: 2 } },
  ]
};
const numbering = { config: [
  { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 460, hanging: 260 } } } }] },
  { reference: "ord", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 460, hanging: 260 } } } }] },
]};

const cellBorder = { style: BorderStyle.SINGLE, size: 1, color: "C9D4DE" };
function tCell(text, { w, fill, bold, color, align, size } = {}) {
  return new TableCell({
    width: { size: w, type: WidthType.DXA },
    shading: fill ? { fill, type: ShadingType.CLEAR } : undefined,
    margins: { top: 70, bottom: 70, left: 110, right: 110 },
    borders: { top: cellBorder, bottom: cellBorder, left: cellBorder, right: cellBorder },
    children: String(text).split("\n").map(t => new Paragraph({
      alignment: align || AlignmentType.LEFT,
      children: [new TextRun({ text: t, bold: !!bold, color: color || "1A1A1A", size: size || 18 })]
    }))
  });
}
function evenWidths(n) { const each = Math.floor(CW / n); const a = Array(n).fill(each); a[n - 1] += CW - each * n; return a; }
function markColor(v) { const t = String(v).trim(); return t === "Y" ? B.pass : t === "N" ? B.fail : (t === "~" ? B.partial : null); }

function render(s) {
  switch (s.type) {
    case "h1": return [new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(s.text)] })];
    case "h2": return [new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(s.text)] })];
    case "h3": return [new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun(s.text)] })];
    case "p": return [new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: s.text, bold: !!s.bold, italics: !!s.italic, color: s.color })] })];
    case "bullets": return (s.items || []).map(it => new Paragraph({ numbering: { reference: "bul", level: 0 }, spacing: { after: 60 }, children: [new TextRun(it)] }));
    case "numbers": return (s.items || []).map(it => new Paragraph({ numbering: { reference: "ord", level: 0 }, spacing: { after: 60 }, children: [new TextRun(it)] }));
    case "pagebreak": return [new Paragraph({ children: [new PageBreak()] })];
    case "box": {
      const kids = [];
      if (s.title) kids.push(new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: s.title, bold: true, color: B.navy, size: 18, font: "Arial" })] }));
      (s.lines || []).forEach((ln, i) => kids.push(new Paragraph({ spacing: { after: i === s.lines.length - 1 ? 0 : 60 }, children: [new TextRun({ text: ln === "" ? " " : ln, font: "Consolas", size: 18, color: "1A1A1A" })] })));
      return [new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: [CW], rows: [new TableRow({ children: [new TableCell({
        width: { size: CW, type: WidthType.DXA }, shading: { fill: B.boxbg, type: ShadingType.CLEAR }, margins: { top: 120, bottom: 120, left: 160, right: 160 },
        borders: { top: { style: BorderStyle.SINGLE, size: 1, color: "D5DEE7" }, bottom: { style: BorderStyle.SINGLE, size: 1, color: "D5DEE7" }, right: { style: BorderStyle.SINGLE, size: 1, color: "D5DEE7" }, left: { style: BorderStyle.SINGLE, size: 18, color: B.accent } },
        children: kids })] })] }), new Paragraph({ spacing: { after: 80 }, children: [new TextRun("")] })];
    }
    case "table": {
      const widths = s.widths && s.widths.length === s.header.length ? s.widths : evenWidths(s.header.length);
      const rows = [new TableRow({ tableHeader: true, children: s.header.map((h, i) => tCell(h, { w: widths[i], fill: B.navy, bold: true, color: "FFFFFF" })) })];
      (s.rows || []).forEach(r => rows.push(new TableRow({ children: r.map((c, i) => tCell(c, { w: widths[i], bold: i === 0 && s.boldFirst })) })));
      return [new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: widths, rows })];
    }
    case "scorecard": {
      const cols = s.columns;
      const w0 = 2460; const rest = evenWidths(cols.length - 1).map(() => Math.floor((CW - w0) / (cols.length - 1)));
      const widths = [w0, ...rest]; widths[widths.length - 1] += CW - widths.reduce((a, b) => a + b, 0);
      const rows = [new TableRow({ tableHeader: true, children: cols.map((h, i) => tCell(h, { w: widths[i], fill: B.navy, bold: true, color: "FFFFFF" })) })];
      (s.rows || []).forEach(r => rows.push(new TableRow({ children: r.map((c, i) => i === 0
        ? tCell(c, { w: widths[i], bold: true })
        : tCell(c, { w: widths[i], align: AlignmentType.CENTER, bold: true, color: markColor(c) || "1A1A1A" })) })));
      return [new Table({ width: { size: CW, type: WidthType.DXA }, columnWidths: widths, rows })];
    }
    case "toc": return [new Paragraph({ children: [new TextRun({ text: s.text || "Contents", bold: true, color: B.navy, size: 24 })] }), new TableOfContents(s.text || "Contents", { hyperlink: true, headingStyleRange: "1-2" })];
    default: return [new Paragraph({ children: [new TextRun(String(s.text || ""))] })];
  }
}

const body = [];
if (spec.title) body.push(new Paragraph({ style: "Title", spacing: { before: 200, after: 0 }, children: [new TextRun(spec.title)] }));
if (spec.subtitle) body.push(new Paragraph({ spacing: { after: 40 }, children: [new TextRun({ text: spec.subtitle, italics: true, color: B.grey, size: 22 })] }));
if (spec.preparedBy || spec.date) body.push(new Paragraph({ spacing: { after: 200 }, border: { bottom: { style: BorderStyle.SINGLE, size: 14, color: B.navy, space: 8 } }, children: [
  new TextRun({ text: spec.preparedBy ? `Prepared by ${spec.preparedBy}` : "", bold: true, color: B.navy }),
  new TextRun({ text: spec.date ? `   |   ${spec.date}` : "", color: B.grey })
]}));
(spec.sections || []).forEach(s => render(s).forEach(el => body.push(el)));

const footer = new Footer({ children: [new Paragraph({
  tabStops: [{ type: "right", position: CW }],
  border: { top: { style: BorderStyle.SINGLE, size: 6, color: B.accent, space: 6 } },
  children: [
    new TextRun({ text: spec.footer || (spec.preparedBy ? `${spec.preparedBy}` : "Listicle Audit"), color: B.grey, size: 16 }),
    new TextRun({ text: "\tPage ", color: B.grey, size: 16 }),
    new TextRun({ children: [PageNumber.CURRENT], color: B.grey, size: 16 }),
  ]
})]});

const doc = new Document({
  creator: spec.preparedBy || "Listicle Optimizer", title: spec.title || "Listicle Audit",
  styles, numbering,
  sections: [{
    properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    footers: { default: footer },
    children: body
  }]
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(outPath, buf); console.log("wrote", outPath, buf.length, "bytes"); });
