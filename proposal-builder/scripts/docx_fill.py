#!/usr/bin/env python3
"""Fill a company's Word proposal template without restyling it.

Usage:
  python3 docx_fill.py template.docx fill.json out.docx
  python3 docx_fill.py --fix-toc out.docx out.pdf    -> writes real page numbers into TOC lines, then convert again
  python3 docx_fill.py --genitive "Ege Tekstil"      -> Turkish possessive guess (Ege Tekstil'in)

Template contract (write it into company-context.md):
  {{KEY}}                       text markers anywhere (body, tables, headers, footers);
                                a list value on a marker-only paragraph gives one paragraph per item
  {{#NAME}} ... {{/NAME}}       optional block; each marker alone in its own paragraph
  {{PRICE_TABLE}}               paragraph directly followed by a sample table with 3 rows
                                (header, data, total) whose styling is cloned per option
  <heading> TAB {{PAGE}}        table-of-contents line; {{PAGE}} in its own text run
fill.json:
  {"markers": {"CUSTOMER": "Ege Tekstil"}, "blocks": {"SERVICES": false},
   "price_tables": [{"label": "Option 1: ...", "columns": [...], "widths": [2,1,1],
                     "rows": [[...], ...], "total": [...], "total_label_span": 1}]}
  total_label_span k: the first total cell ("Toplam") spans the first k columns, so "total" has one value
  for the label plus one per remaining column
  "compact": {"font": 16, "margin": 50}: smaller text (half-points, 16 = 8 pt; do not go below 16) and cell padding for wide tables, row heights
  released and cell indents cleared, so 8-9 columns fit without numbers breaking over two lines
Prints JSON with leftover markers; a non-empty list means the file is not ready to send.
"""
import copy, json, re, sys
import docx
from docx.oxml.ns import qn

W = lambda t: qn("w:" + t)
MARK = re.compile(r"\{\{[^{}]+\}\}")

def ptext(p):
    return "".join(t.text or "" for t in p.iter(W("t")))

def set_text(el, text):
    """Replace the text of a w:p or w:tc, keeping the first run's formatting."""
    ps = el.findall(W("p")) if el.tag == W("tc") else [el]
    p = ps[0]
    for extra in ps[1:]:
        el.remove(extra)
    runs = p.findall(W("r"))
    if not runs:
        r = p.makeelement(W("r"), {}); p.append(r); runs = [r]
    for r in runs[1:]:
        p.remove(r)
    r = runs[0]
    for c in list(r):
        if c.tag in (W("t"), W("br"), W("tab")):
            r.remove(c)
    t = r.makeelement(W("t"), {}); t.text = text
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); r.append(t)

def all_roots(d):
    """Body plus every header and footer that is actually defined (touching an undefined one would add an empty part)."""
    roots, seen = [d.element.body], set()
    for s in d.sections:
        for part in (s.header, s.footer, s.first_page_header, s.first_page_footer, s.even_page_header, s.even_page_footer):
            if not part.is_linked_to_previous and id(part._element) not in seen:
                seen.add(id(part._element)); roots.append(part._element)
    return roots

def replace_markers(d, markers):
    """A list value on a paragraph that holds only its marker becomes one paragraph per item,
    each keeping that paragraph's style (style the marker paragraph as a bullet to get a list)."""
    for root in all_roots(d):
        for p in list(root.iter(W("p"))):
            tx = ptext(p)
            if "{{" not in tx:
                continue
            key = tx.strip()[2:-2] if tx.strip().startswith("{{") and tx.strip().endswith("}}") else None
            if key in markers and isinstance(markers[key], list):
                anchor = p
                for item in markers[key]:
                    c = copy.deepcopy(p); set_text(c, str(item)); anchor.addnext(c); anchor = c
                p.getparent().remove(p)
                continue
            for t in p.iter(W("t")):  # a marker inside one text run: replace there, keeping tabs and mixed formatting
                if t.text and "{{" in t.text:
                    for k, v in markers.items():
                        if not isinstance(v, list):
                            t.text = t.text.replace("{{" + k + "}}", str(v))
            tx = ptext(p)
            new = tx
            for k, v in markers.items():
                if not isinstance(v, list):
                    new = new.replace("{{" + k + "}}", str(v))
            if new != tx:  # a marker split across runs
                set_text(p, new)

def apply_blocks(d, blocks):
    body = d.element.body
    for name, keep in blocks.items():
        start = next((p for p in body if p.tag == W("p") and ptext(p).strip() == "{{#" + name + "}}"), None)
        end = next((p for p in body if p.tag == W("p") and ptext(p).strip() == "{{/" + name + "}}"), None)
        if start is None or end is None:
            continue
        if keep:
            body.remove(start); body.remove(end)
        else:
            el = start
            while el is not None:
                nxt = el.getnext(); body.remove(el)
                if el is end:
                    break
                el = nxt

def set_width(tc, w):
    pr = tc.find(W("tcPr"))
    if pr is None:
        pr = tc.makeelement(W("tcPr"), {}); tc.insert(0, pr)
    tw = pr.find(W("tcW"))
    if tw is None:
        tw = pr.makeelement(W("tcW"), {}); pr.insert(0, tw)
    tw.set(W("w"), str(int(w))); tw.set(W("type"), "dxa")
    gs = pr.find(W("gridSpan"))
    if gs is not None:
        pr.remove(gs)

def keep_together(tbl):
    rows = tbl.findall(W("tr"))
    for r in rows[:-1]:
        for p in r.iter(W("p")):
            ppr = p.find(W("pPr"))
            if ppr is None:
                ppr = p.makeelement(W("pPr"), {}); p.insert(0, ppr)
            if ppr.find(W("keepNext")) is None:
                ppr.insert(0, ppr.makeelement(W("keepNext"), {}))

def compact(tbl, font=16, margin=50):
    for tr in tbl.findall(W("tr")):
        trpr = tr.find(W("trPr"))
        if trpr is not None and trpr.find(W("trHeight")) is not None:
            trpr.remove(trpr.find(W("trHeight")))
    for tc in tbl.iter(W("tc")):
        pr = tc.find(W("tcPr"))
        mar = pr.find(W("tcMar")) if pr is not None else None
        if mar is not None:
            for side in mar:
                side.set(W("w"), str(margin)); side.set(W("type"), "dxa")
        for p in tc.iter(W("p")):
            ppr = p.find(W("pPr"))
            ind = ppr.find(W("ind")) if ppr is not None else None
            if ind is not None:
                for a in list(ind.attrib):
                    del ind.attrib[a]
                ind.set(W("left"), "0"); ind.set(W("right"), "0"); ind.set(W("firstLine"), "0")
        for r in tc.iter(W("r")):
            rpr = r.find(W("rPr"))
            if rpr is None:
                rpr = r.makeelement(W("rPr"), {}); r.insert(0, rpr)
            for tag in ("sz", "szCs"):
                e = rpr.find(W(tag))
                if e is None:
                    e = rpr.makeelement(W(tag), {}); rpr.append(e)
                e.set(W("val"), str(font))

def price_tables(d, tables):
    body = d.element.body
    anchor = next((p for p in body if p.tag == W("p") and ptext(p).strip() == "{{PRICE_TABLE}}"), None)
    if anchor is None or not tables:
        return 0
    sample = anchor.getnext()
    while sample is not None and sample.tag != W("tbl"):
        sample = sample.getnext()
    rows = sample.findall(W("tr"))
    h_row, d_row, t_row = rows[0], rows[1], rows[-1]
    grid_w = sum(int(float(g.get(W("w")))) for g in sample.find(W("tblGrid")).findall(W("gridCol")))  # Google Docs exports add tblGridChange
    sp = body.find(W("sectPr"))
    if sp is not None and sp.find(W("pgSz")) is not None and sp.find(W("pgMar")) is not None:
        sz, mar = sp.find(W("pgSz")), sp.find(W("pgMar"))
        text_w = int(float(sz.get(W("w"))) - float(mar.get(W("left"))) - float(mar.get(W("right"))))
        grid_w = min(grid_w, text_w)  # a table never runs past the text width, compact or not
    pos = anchor
    for spec in tables:
        cols = spec["columns"]; wts = spec.get("widths") or [1] * len(cols)
        ws = [w * grid_w / sum(wts) for w in wts]
        tbl = copy.deepcopy(sample)
        grid = tbl.find(W("tblGrid"))
        for g in list(grid):
            grid.remove(g)
        for w in ws:
            g = grid.makeelement(W("gridCol"), {}); g.set(W("w"), str(int(w))); grid.append(g)
        for r in tbl.findall(W("tr")):
            tbl.remove(r)
        def add_row(tpl_row, values):
            r = copy.deepcopy(tpl_row)
            cells = r.findall(W("tc"))
            for c in cells:
                r.remove(c)
            span = spec.get("total_label_span", 1) if tpl_row is t_row else 1
            col_ws = [sum(ws[:span])] + ws[span:]
            for i, v in enumerate(values):
                src = cells[0] if i == 0 else cells[min(1, len(cells) - 1)] if len(cells) > 1 else cells[0]
                if tpl_row is t_row and i == len(values) - 1:
                    src = cells[-1]
                c = copy.deepcopy(src); set_width(c, col_ws[i]); set_text(c, str(v))
                if i == 0 and span > 1:
                    pr = c.find(W("tcPr")); gs = pr.makeelement(W("gridSpan"), {}); gs.set(W("val"), str(span))
                    pr.find(W("tcW")).addnext(gs)
                r.append(c)
            tbl.append(r)
        add_row(h_row, cols)
        for row in spec["rows"]:
            add_row(d_row, row)
        if spec.get("total"):
            add_row(t_row, spec["total"])
        tblpr = tbl.find(W("tblPr"))
        if tblpr is not None:
            tw = tblpr.find(W("tblW"))
            if tw is None:
                tw = tblpr.makeelement(W("tblW"), {}); tblpr.append(tw)
            tw.set(W("w"), str(int(sum(ws)))); tw.set(W("type"), "dxa")
        keep_together(tbl)
        c = spec.get("compact")
        if c is not None and c is not False:  # "compact": {} or true uses the defaults
            compact(tbl, **(c if isinstance(c, dict) else {}))
        label = copy.deepcopy(anchor); set_text(label, spec.get("label", ""))
        lpr = label.find(W("pPr"))
        if lpr is None:
            lpr = label.makeelement(W("pPr"), {}); label.insert(0, lpr)
        if lpr.find(W("keepNext")) is None:  # the option label stays on the page of its table
            lpr.insert(0, lpr.makeelement(W("keepNext"), {}))
        spacer = copy.deepcopy(anchor); set_text(spacer, "")  # air between a table and what follows
        pos.addnext(label); label.addnext(tbl); tbl.addnext(spacer); pos = spacer
    body.remove(sample); body.remove(anchor)
    return len(tables)

def leftovers(d):
    found = []
    for root in all_roots(d):
        for p in root.iter(W("p")):
            found += MARK.findall(ptext(p))
    return sorted(set(found))

def _norm(s):
    return re.sub(r"\s+", "", s).lower()

def fix_toc(docx_path, pdf_path, toc_titles=("İçindekiler", "Table of Contents")):
    """Table of contents lines are written as '<heading>' + tab + '{{PAGE}}' (the marker in its own text run).
    LibreOffice does not refresh TOC fields, so page numbers are read from the converted PDF instead."""
    import subprocess
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True).stdout).group(1))
    pages = [[_norm(l) for l in subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf_path, "-"],
              capture_output=True, text=True).stdout.splitlines() if l.strip()] for i in range(1, n + 1)]
    toc_page = next((i for i, pg in enumerate(pages) if any(l.startswith(_norm(t)) for t in toc_titles for l in pg)), 0)
    d = docx.Document(docx_path)
    result, missing = {}, []
    for p in d.element.body.iter(W("p")):
        ts = [t for t in p.iter(W("t")) if "{{PAGE}}" in (t.text or "")]
        if not ts:
            continue
        title = ptext(p).replace("{{PAGE}}", "").strip()
        key = _norm(title)
        pg = next((i + 1 for i in range(toc_page + 1, n) if any(l.startswith(key) for l in pages[i])), None)
        ts[0].text = ts[0].text.replace("{{PAGE}}", str(pg) if pg else "?")
        result[title] = pg
        if pg is None:
            missing.append(title)
    d.save(docx_path)
    return {"toc": result, "not_found": missing}

def tr_genitive(name):
    """Turkish possessive for a company name: Ege Tekstil -> Ege Tekstil'in. Abbreviations need a human check."""
    word = name.strip().split()[-1]
    low = word.replace("I", "ı").replace("İ", "i").lower()
    vowels = [c for c in low if c in "aeıioöuü"]
    last = vowels[-1] if vowels else "e"
    suf = {"a": "ın", "ı": "ın", "e": "in", "i": "in", "o": "un", "u": "un", "ö": "ün", "ü": "ün"}[last]
    if low[-1] in "aeıioöuü":
        suf = "n" + suf
    check = word.isupper() and len(word) <= 5
    return {"genitive": f"{name.strip()}'{suf}", "check_by_human": check}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 2)
    if sys.argv[1] == "--genitive":
        print(json.dumps(tr_genitive(sys.argv[2]), ensure_ascii=False)); sys.exit()
    if sys.argv[1] == "--fix-toc":  # --fix-toc doc.docx doc.pdf  (then convert to PDF again)
        print(json.dumps(fix_toc(sys.argv[2], sys.argv[3]), ensure_ascii=False)); sys.exit()
    tpl, cfg_p, out = sys.argv[1:4]
    cfg = json.load(open(cfg_p, encoding="utf8"))
    d = docx.Document(tpl)
    apply_blocks(d, cfg.get("blocks", {}))
    n = price_tables(d, cfg.get("price_tables", []))
    replace_markers(d, cfg.get("markers", {}))
    d.save(out)
    print(json.dumps({"out": out, "price_tables": n, "leftover_markers": leftovers(docx.Document(out))}, ensure_ascii=False))
