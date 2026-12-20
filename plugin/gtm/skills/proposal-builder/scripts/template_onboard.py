#!/usr/bin/env python3
"""One-time onboarding of a company's existing Word proposal template to the marker contract used by docx_fill.py.

  python3 template_onboard.py --inspect template.docx            -> numbered outline: paragraphs, tables, content controls, TOC, header/footer text
  python3 template_onboard.py --mark template.docx map.json out.docx

map.json (every key optional, applied in this order):
  "page_break_before": ["1. Giriş", "Metin başı*"]   paragraphs that must start a page: whole text, or a prefix ending in *.
                                            Blank paragraphs used as spacing before them are removed (Google Docs exports often fake
                                            page breaks with empty lines); if a section or page break already precedes one, no second
                                            break is added. The report counts matches per entry: anything but 1 needs a look.
  "collapse_blanks": [["3. Ticari teklif", "4. Kapsam"]]   between these two paragraphs, runs of blank paragraphs shrink to one
  "replace_paragraph": [{"startswith": "PRICE TABLE HERE", "text": "{{PRICE_TABLE}}"}]   whole paragraph becomes a marker
  "regex_replace": [{"pattern": "(Ocak|Şubat)\\s+20\\d\\d", "replace": "{{AY_YIL}}", "scope": "headers"}]   scope: all | body | headers;
                                            runs before replace_text, so specific patterns win over a plain name replacement
  "replace_text": [{"find": "Müşteri Adı", "replace": "{{MUSTERI}}"}]           literal text anywhere, incl. headers/footers and tables
  "wrap_block": [{"name": "HIZMET", "start_startswith": "Hizmetler"}]   {{#NAME}} before that paragraph, {{/NAME}} after the next table or content control
  "optional_paragraph": [{"name": "GEMINI", "startswith": "Gemini ile", "count": 1}]
                                            {{#NAME}} ... {{/NAME}} around that body paragraph (and the next count-1 paragraphs),
                                            no table needed; fill.json "blocks": {"GEMINI": false} drops it. A single sentence
                                            inside a paragraph is a replace_text to a marker instead, filled with the sentence or ""
  "toc_page_markers": true                   page numbers in a Word TOC become {{PAGE}} (docx_fill.py --fix-toc fills them later)
  "toc_normalize": true                      each TOC line rebuilt as "<number> <title>" TAB {{PAGE}} in its first run's formatting
                                            (repairs "4.4Title", spaces used instead of a tab, titles split over hyperlinks)
  "toc_tab_stop": "auto" | 8760              right tab stop of TOC lines moved inside the text width, with dot leaders
                                            (Google Docs exports put it beyond the margin, where LibreOffice hides the numbers)
  "trim_price_table": true                   the table right after {{PRICE_TABLE}} keeps 3 rows (header, first data row, last row as total),
                                            which docx_fill.py clones per option
  "set_table_cells": [{"after_paragraph": "Hizmetler", "row": 1, "values": [null, "{{HIZMET_GUN}}", ...]}]
                                            cells of the first table after that paragraph (also inside a content control); null keeps a cell
Save the marked copy next to the original and list its markers in company-context under "Teklif şablonu ve teslim".
"""
import copy, json, re, sys
import docx
from docx.oxml.ns import qn

W = lambda t: qn("w:" + t)

def ptext(p):
    return "".join(t.text or "" for t in p.iter(W("t")))

def set_text(p, text):
    runs = p.findall(W("r")) or [p.makeelement(W("r"), {})]
    if runs[0].getparent() is None:
        p.append(runs[0])
    for r in runs[1:]:
        p.remove(r)
    r = runs[0]
    for c in list(r):
        if c.tag in (W("t"), W("br"), W("tab")):
            r.remove(c)
    t = r.makeelement(W("t"), {}); t.text = text
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); r.append(t)

def hf_parts(d):
    """Headers and footers that are actually defined (touching an undefined one would add an empty part)."""
    seen, out = set(), []
    for s in d.sections:
        for part in (s.header, s.footer, s.first_page_header, s.first_page_footer, s.even_page_header, s.even_page_footer):
            if not part.is_linked_to_previous:
                el = part._element
                if id(el) not in seen:
                    seen.add(id(el)); out.append(el)
    return out

def roots(d, scope="all"):
    out = [] if scope == "headers" else [d.element.body]
    if scope in ("all", "headers"):
        out += hf_parts(d)
    return out

def toc_bookmarks(d):
    return {h.get(W("anchor")) for h in d.element.body.iter(W("hyperlink")) if h.get(W("anchor"))}

def is_blank(el, keep_marks=()):
    if el.tag != W("p") or ptext(el).strip():
        return False
    if any(b.get(W("name")) in keep_marks for b in el.iter(W("bookmarkStart"))):
        return False  # a TOC link points here
    if any(b.get(W("type")) == "page" for b in el.iter(W("br"))):
        return False
    return not any(next(el.iter(W(t)), None) is not None for t in ("drawing", "pict", "sectPr", "object"))

def breaks_page(el):
    return el is not None and el.tag == W("p") and (next(el.iter(W("sectPr")), None) is not None or
                                                      any(b.get(W("type")) == "page" for b in el.iter(W("br"))))

def set_pbb(p, on):
    ppr = p.find(W("pPr"))
    if ppr is None:
        ppr = p.makeelement(W("pPr"), {}); p.insert(0, ppr)
    e = ppr.find(W("pageBreakBefore"))
    if e is None:
        e = ppr.makeelement(W("pageBreakBefore"), {})
        st = ppr.find(W("pStyle")); st.addnext(e) if st is not None else ppr.insert(0, e)
    e.set(W("val"), "1" if on else "0")

def page_break_before(d, heads):
    body, marks, hits = d.element.body, toc_bookmarks(d), {}
    for el in list(body):
        if el.tag != W("p"):
            continue
        tx = ptext(el).strip()
        h = next((h for h in heads if (tx.startswith(h[:-1]) if h.endswith("*") else tx == h)), None)
        if h is None:
            continue
        hits[h] = hits.get(h, 0) + 1
        prev = el.getprevious()
        while prev is not None and is_blank(prev, marks):
            nxt = prev.getprevious(); body.remove(prev); prev = nxt
        while prev is not None and prev.tag == W("p") and not ptext(prev).strip() and not breaks_page(prev) \
                and next(prev.iter(W("drawing")), None) is None:
            prev = prev.getprevious()  # empty paragraphs kept for TOC links
        set_pbb(el, not (prev is None or breaks_page(prev)))
    return {h: hits.get(h, 0) for h in heads}

def collapse_blanks(d, start, end):
    body, inside, n = d.element.body, False, 0
    marks = toc_bookmarks(d)
    for el in list(body):
        tx = ptext(el).strip()
        if tx.startswith(start):
            inside = True
        elif tx.startswith(end):
            inside = False
        prev = el.getprevious()
        if inside and is_blank(el, marks) and prev is not None and is_blank(prev, marks):
            body.remove(el); n += 1
    return n

def set_table_cells(d, after, row, values):
    body = d.element.body
    p = next((e for e in body if e.tag == W("p") and ptext(e).strip().startswith(after)), None)
    el = p.getnext() if p is not None else None
    while el is not None and not (el.tag == W("tbl") or (el.tag == W("sdt") and next(el.iter(W("tbl")), None) is not None)):
        el = el.getnext()
    if el is None:
        return 0
    tbl = el if el.tag == W("tbl") else next(el.iter(W("tbl")))
    cells = tbl.findall(W("tr"))[row].findall(W("tc"))
    n = 0
    for c, v in zip(cells, values):
        if v is None:
            continue
        ps = c.findall(W("p"))
        for extra in ps[1:]:
            c.remove(extra)
        set_text(ps[0], v); n += 1
    return n

def replace_text(d, find, rep, scope="all", regex=False):
    n = 0
    for root in roots(d, scope):
        for p in root.iter(W("p")):
            tx = ptext(p)
            hit = re.search(find, tx) if regex else (find in tx)
            if not hit:
                continue
            done = False
            for t in p.iter(W("t")):  # prefer a single-run replacement: keeps mixed formatting intact
                if t.text and (re.search(find, t.text) if regex else find in t.text):
                    t.text = re.sub(find, rep, t.text) if regex else t.text.replace(find, rep); done = True
            if not done:
                set_text(p, re.sub(find, rep, tx) if regex else tx.replace(find, rep))
            n += 1
    return n

def marker_para(like, text):
    p = copy.deepcopy(like); set_text(p, text)
    ppr = p.find(W("pPr"))
    if ppr is not None:
        for tag in ("pageBreakBefore", "numPr"):
            e = ppr.find(W(tag))
            if e is not None:
                ppr.remove(e)
    return p

def wrap_block(d, name, start):
    body = d.element.body
    sp = next((p for p in body if p.tag == W("p") and ptext(p).strip().startswith(start)), None)
    if sp is None:
        return False
    end, skipped = sp.getnext(), 0
    # block ends after the next table, or the next content control that holds a table (never a TOC)
    while end is not None and not (end.tag == W("tbl") or (end.tag == W("sdt") and next(end.iter(W("tbl")), None) is not None)):
        if end.tag == W("p") and ptext(end).strip():
            skipped += 1
        end = end.getnext()
    if end is None or skipped > 2:
        return False  # no table close by: wrap it by hand rather than swallow half the document
    sp.addprevious(marker_para(sp, "{{#" + name + "}}"))
    end.addnext(marker_para(sp, "{{/" + name + "}}"))
    return True

def optional_paragraph(d, name, start, count=1):
    body = d.element.body
    sp = next((p for p in body if p.tag == W("p") and ptext(p).strip().startswith(start)), None)
    if sp is None:
        return False
    end = sp
    for _ in range(int(count) - 1):
        nxt = end.getnext()
        if nxt is None or nxt.tag != W("p"):
            return False  # the run of paragraphs is shorter than count: mark it by hand
        end = nxt
    sp.addprevious(marker_para(sp, "{{#" + name + "}}"))
    end.addnext(marker_para(sp, "{{/" + name + "}}"))
    return True

def toc_markers(d):
    n = 0
    for sdt in d.element.body.iter(W("sdt")):
        if "TOC" not in "".join(i.text or "" for i in sdt.iter(W("instrText"))) and \
           not any(g.get(W("val")) == "Table of Contents" for g in sdt.iter(W("docPartGallery"))):
            continue
        for p in sdt.iter(W("p")):
            n += _page_marker(p)
    for p in d.element.body.iter(W("p")):  # TOC styled paragraphs outside a content control
        st = p.find(W("pPr") + "/" + W("pStyle"))
        if st is not None and (st.get(W("val")) or "").lower().startswith("toc") and "{{PAGE}}" not in ptext(p):
            n += _page_marker(p)
    return n

def toc_normalize(d):
    n = 0
    for p in d.element.body.iter(W("p")):
        tx = ptext(p)
        if "{{PAGE}}" not in tx:
            continue
        title = re.sub(r"\s+", " ", tx.replace("{{PAGE}}", "")).strip()
        title = re.sub(r"^(\d+(?:\.\d+)*\.?)(?=[^\d\s.])", r"\1 ", title)
        runs = [r for r in p.iter(W("r")) if r.find(W("t")) is not None]
        r0 = runs[0]
        for r in runs[1:]:
            r.getparent().remove(r)
        for c in list(r0):
            if c.tag in (W("t"), W("tab")):
                r0.remove(c)
        for tag, text in (("t", title), ("tab", None), ("t", "{{PAGE}}")):
            e = r0.makeelement(W(tag), {})
            if text is not None:
                e.text = text; e.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            r0.append(e)
        for h in p.findall(W("hyperlink")):
            if h.find(".//" + W("t")) is None and h.find(".//" + W("fldChar")) is None:
                p.remove(h)
        n += 1
    return n

def text_width(d):
    sp = d.element.body.find(W("sectPr"))
    sz, mar = sp.find(W("pgSz")), sp.find(W("pgMar"))
    return int(float(sz.get(W("w"))) - float(mar.get(W("left"))) - float(mar.get(W("right"))))

def toc_tab_stop(d, pos):
    pos = text_width(d) if pos == "auto" else int(pos)
    n = 0
    for p in d.element.body.iter(W("p")):
        if "{{PAGE}}" not in ptext(p):
            continue
        ppr = p.find(W("pPr"))
        if ppr is None:
            ppr = p.makeelement(W("pPr"), {}); p.insert(0, ppr)
        tabs = ppr.find(W("tabs"))
        if tabs is None:
            tabs = ppr.makeelement(W("tabs"), {}); ppr.insert(0, tabs)
        right = [t for t in tabs.findall(W("tab")) if t.get(W("val")) == "right"]
        if not right:
            right = [tabs.makeelement(W("tab"), {})]; tabs.append(right[0])
        for t in right:
            t.set(W("val"), "right"); t.set(W("pos"), str(pos)); t.set(W("leader"), "dot")
        n += 1
    return f"{n} lines, tab at {pos}"

def _page_marker(p):
    """The trailing page number may be split over several runs ('1', '2') or share a run with spacing ('    14')."""
    tail = []
    for t in reversed([t for t in p.iter(W("t")) if t.text]):
        if not t.text.strip().isdigit():
            break
        tail.insert(0, t)
        if not t.text.isdigit():  # leading spacing: first piece of the number
            break
    if not tail:
        return 0
    lead = re.match(r"\s*", tail[0].text).group(0)
    for t in tail[:-1]:
        t.text = ""
    tail[-1].text = lead + "{{PAGE}}"
    return 1

def trim_price_table(d):
    body = d.element.body
    anchor = next((p for p in body if p.tag == W("p") and ptext(p).strip() == "{{PRICE_TABLE}}"), None)
    tbl = anchor.getnext() if anchor is not None else None
    if tbl is None or tbl.tag != W("tbl"):
        return "no table directly after {{PRICE_TABLE}}"
    rows = tbl.findall(W("tr"))
    if len(rows) < 3:
        return f"table has {len(rows)} rows, needs header, data and total"
    for r in rows[2:-1]:
        tbl.remove(r)
    return f"{len(rows)} -> 3 rows"

def inspect(d):
    body = d.element.body
    for i, el in enumerate(body):
        tag = el.tag.split("}")[1]
        if tag == "p":
            st = el.find(W("pPr") + "/" + W("pStyle"))
            tx = ptext(el).strip()
            if tx:
                print(f"{i:4} p   [{st.get(W('val')) if st is not None else ''}] {tx[:110]}")
        elif tag == "tbl":
            rows = el.findall(W("tr"))
            print(f"{i:4} TBL {len(rows)} rows | first row: " + " | ".join(ptext(c).strip()[:18] for c in rows[0].findall(W("tc"))) if rows else f"{i:4} TBL empty")
        elif tag == "sdt":
            kind = "TOC" if "TOC" in "".join(t.text or "" for t in el.iter(W("instrText"))) else "content control"
            print(f"{i:4} SDT {kind}: " + ptext(el).strip()[:90])
    for s_i, s in enumerate(d.sections):
        for nm, part in (("header", s.header), ("footer", s.footer), ("first header", s.first_page_header), ("first footer", s.first_page_footer)):
            tx = " / ".join(ptext(p).strip() for p in part._element.iter(W("p")) if ptext(p).strip())
            if tx:
                print(f"   section {s_i} {nm}: {tx[:120]}")
        if s.different_first_page_header_footer:
            print(f"   section {s_i}: the first page has its own header and footer; check them for dates, names and language too")
    hf = " ".join(ptext(p) for el in hf_parts(d) for p in el.iter(W("p")))
    months = re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{4}\b|"
                        r"\b(?:Ocak|Şubat|Mart|Nisan|Mayıs|Haziran|Temmuz|Ağustos|Eylül|Ekim|Kasım|Aralık)\s+\d{4}\b", hf)
    if months:
        print("   dates in headers/footers (make them markers or check the language): " + ", ".join(sorted(set(months))))

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 2)
    if sys.argv[1] == "--inspect":
        inspect(docx.Document(sys.argv[2])); sys.exit()
    _, _, tpl, mp, out = sys.argv
    m = json.load(open(mp, encoding="utf8")); d = docx.Document(tpl); rep = {}
    if m.get("page_break_before"):
        for h, k in page_break_before(d, m["page_break_before"]).items(): rep[f"page_break:{h[:30]}"] = k
    for a, b in m.get("collapse_blanks", []):
        rep[f"collapse:{a[:20]}"] = collapse_blanks(d, a, b) or "nothing to collapse"
    for r in m.get("replace_paragraph", []):
        hits = [p for p in d.element.body.iter(W("p")) if ptext(p).strip().startswith(r["startswith"])]
        for p in hits: set_text(p, r["text"])
        rep[f"paragraph:{r['startswith'][:30]}"] = len(hits)
    for r in m.get("regex_replace", []):
        rep[f"regex:{r['pattern'][:30]}"] = replace_text(d, r["pattern"], r["replace"], r.get("scope", "all"), regex=True)
    for r in m.get("replace_text", []):
        rep[f"text:{r['find'][:30]}"] = replace_text(d, r["find"], r["replace"])
    for b in m.get("wrap_block", []):
        rep[f"block:{b['name']}"] = wrap_block(d, b["name"], b["start_startswith"])
    for b in m.get("optional_paragraph", []):
        rep[f"paragraph_block:{b['name']}"] = optional_paragraph(d, b["name"], b["startswith"], b.get("count", 1))
    if m.get("toc_page_markers"): rep["toc_page_markers"] = toc_markers(d)
    if m.get("toc_normalize"): rep["toc_normalize"] = toc_normalize(d)
    if m.get("toc_tab_stop"): rep["toc_tab_stop"] = toc_tab_stop(d, m["toc_tab_stop"])
    if m.get("trim_price_table"): rep["trim_price_table"] = trim_price_table(d)
    for c in m.get("set_table_cells", []):
        rep[f"cells:{c['after_paragraph'][:30]}"] = set_table_cells(d, c["after_paragraph"], c["row"], c["values"])
    d.save(out)
    found = sorted(set(re.findall(r"\{\{[^{}]+\}\}", " ".join(ptext(p) for root in roots(d) for p in root.iter(W("p"))))))
    zero = [k for k, v in rep.items() if not v]
    print(json.dumps({"out": out, "applied": rep, "not_applied": zero, "markers_now_in_template": found}, ensure_ascii=False, indent=1))
