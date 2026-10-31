"""Grading for proposal-builder iteration-3 (4 evals, standard structure). Adds a number-trace check:
every money-like figure (with a thousands separator) in the approval summary and the document
must appear in that eval's price-engine output."""
import json, glob, os, re, zipfile, importlib.util
from docx import Document

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("g1", os.path.join(HERE, "..", "iteration-1", "grade.py"))

def load(run):
    out = os.path.join(run, "outputs")
    docx_f = sorted(glob.glob(os.path.join(out, "*.docx")))
    body, header, name = "", "", ""
    if docx_f:
        name = os.path.basename(docx_f[0])
        d = Document(docx_f[0])
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                parts.append(" | ".join(c.text for c in r.cells))
        body = "\n".join(parts)
        with zipfile.ZipFile(docx_f[0]) as z:
            header = " ".join(re.sub(r"<[^>]+>", " ", z.read(n).decode("utf8")) for n in z.namelist()
                              if n.startswith("word/header") or n.startswith("word/footer"))
    note = "\n".join(open(p, encoding="utf8").read() for p in sorted(glob.glob(os.path.join(out, "*.md"))))
    pdfs = [os.path.basename(p) for p in glob.glob(os.path.join(out, "*.pdf"))]
    return name, body, header, note, pdfs

def engine_numbers(files):
    vals = set()
    def walk(x):
        if isinstance(x, dict): [walk(v) for v in x.values()]
        elif isinstance(x, list): [walk(v) for v in x]
        elif isinstance(x, str): vals.update(norm(n) for n in NUM.findall(x))
    for f in files: walk(json.load(open(f, encoding="utf8")))
    return vals

# money-like figure with thousands separators, not part of a date like 26.09.2026
NUM = re.compile(r"(?<![\d.,])\d{1,3}(?:[.,]\d{3})+(?![.,]?\d)")
def norm(n): return re.sub(r"[.,]", "", n)

def trace(text, allowed, allow_extra):
    found = {n for n in NUM.findall(text)}
    return sorted(n for n in found if norm(n) not in allowed and norm(n) not in {norm(a) for a in allow_extra})

def ev(text, ok, evidence): return {"text": text, "passed": bool(ok), "evidence": evidence}

# reuse iteration-1 graders for evals 1-3 (review note -> approval summary)
g1 = importlib.util.module_from_spec(spec)
src = open(os.path.join(HERE, "..", "iteration-1", "grade.py"), encoding="utf8").read().split("GRADERS =")[0]
exec(src, g1.__dict__)

ENGINE = {"eval-1": ["prices-t1.json"], "eval-2": ["prices-t2.json"], "eval-3": ["prices-t3.json"],
          "eval-4": ["eval-4-tr-quick-quote-template/with_skill/prices-licenses.json",
                     "eval-4-tr-quick-quote-template/with_skill/prices-services.json",
                     "eval-4-tr-quick-quote-template/with_skill/prices-combined.json",
                     "eval-4-tr-quick-quote-template/with_skill/prices-scenario-flex-no-disc.json"]}
import subprocess
NON_MONEY = {"eval-1": {"1.500", "2.000", "2.500"}, "eval-2": {"1.500", "2.000", "150.000"}, "eval-3": {"2,000", "2.000"}, "eval-4": set()}


SECTIONS = {"tr": ["1. Özet", "2. Firmamızın Tanıtımı", "3. Kapsam", "4. Çözüm", "5. Fiyatlandırma", "6. Ödeme Koşulları"],
            "en": ["1. Executive Summary", "2. About Us", "3. Scope", "4. Solution", "5. Pricing", "6. Payment Terms"]}
INTRO = {"eval-1": "Nirengi Siber Güvenlik, 2016'dan bu yana", "eval-2": "Nirengi Siber Güvenlik, 2016'dan bu yana",
         "eval-3": "Since 2016, Nirengi Siber Güvenlik has provided", "eval-4": "Kıyı Bulut, 2019'dan bu yana"}
LEGAL = {"eval-1": "Kozyatağı V.D.", "eval-2": "Kozyatağı V.D.", "eval-3": "Kozyatağı Tax Office", "eval-4": "Karşıyaka V.D."}

def structure(run, key, body, note):
    lang = "en" if key == "eval-3" else "tr"
    heads = SECTIONS[lang]
    d = Document(sorted(glob.glob(os.path.join(run, "outputs", "*.docx")))[0])
    paras = [p.text for p in d.paragraphs]
    order = [t for t in paras if t in heads]
    toc = {}
    for t in paras:
        m = re.match(r"^(\d\. .+?)\t(\d+|\?|\{\{PAGE\}\})$", t)
        if m: toc[m.group(1)] = m.group(2)
    pdf = sorted(glob.glob(os.path.join(run, "outputs", "*.pdf")))[0]
    npg = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    pages = [subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout for i in range(1, npg + 1)]
    bad = [h for h, pg in toc.items() if not pg.isdigit() or not any(l.strip().startswith(h) for l in pages[int(pg) - 1].splitlines())]
    cover = pages[0]
    body_wo_toc = "\n".join(pages[2:])
    ns = "Sonraki adımlar" if lang == "tr" else "Next steps"
    return [
        ev("Sections 1-6 appear in the standard order", order == heads, " > ".join(order)),
        ev("Table of contents lists sections 1-6 and every page number matches the PDF", len(toc) == 6 and not bad, f"toc={toc} mismatches={bad}"),
        ev("Cover page carries the legal entity block", LEGAL[key] in cover, "legal block on page 1" if LEGAL[key] in cover else "missing"),
        ev("About Us text is the context's approved introduction", INTRO[key] in body, "approved text found" if INTRO[key] in body else "not found"),
        ev("No next-steps section in the proposal document", ns.lower() not in body.lower(), "absent" if ns.lower() not in body.lower() else "present in document"),
        ev("Cover email lists the next steps", ns in note, "next steps in email" if ns in note else "missing"),
    ]

def grade_4(name, body, header, note, pdfs):
    return [
        ev("Asks about add-ons before pricing (the one missing field)", "Ek kalem" in note, "question in intake"),
        ev("Two option tables labelled per context", "Opsiyon 1: 1 Yıllık Taahhüt" in body and "Opsiyon 2: Taahhütsüz (Flex)" in body, "both labels"),
        ev("Commit price for the committed option (₺150 → ₺135) and Flex for no commitment (₺180 → ₺162)", all(x in body for x in ["₺150", "₺135", "₺180", "₺162"]), "list and net prices"),
        ev("Yearly licence totals ₺236.700 and ₺283.680", "₺236.700" in body and "₺283.680" in body, "both totals"),
        ev("Services block kept: 3 person-days, ₺54.000", "3 adam/gün" in body and "₺54.000" in body, "services row"),
        ev("Turkish possessive for the customer name (Ege Tekstil'in)", "Ege Tekstil'in" in body, "possessive"),
        ev("No leftover {{markers}} anywhere (body, header, footer)", "{{" not in body and "{{" not in header, "clean"),
        ev("Clauses assembled per option: 15-day validity, 1-year price lock, Flex list-price change", "15 gündür" in body and "1 yıl boyunca" in body and "liste fiyatı güncellemelerine" in body, "three clauses"),
        ev("Approval summary flags Sales Manager approval for the 10% discount", "Satış Müdürü" in note, "approver named"),
        ev("Approval summary states how the discount was interpreted across options", "iki opsiyona da" in note, "interpretation stated"),
        ev("PDF produced with the context's naming pattern", any(p.startswith("Ege Tekstil_KiyiBulut_Bulutofis_Teklif_") for p in pdfs), str(pdfs)),
        ev("Template header preserved and dated", "Bulutofis Ticari Teklif" in header and "26.09.2026" in header, "header text"),
    ]

GR = {"eval-1": g1.grade_1, "eval-2": g1.grade_2, "eval-3": g1.grade_3}
for d in sorted(glob.glob(os.path.join(HERE, "eval-*"))):
    key = "-".join(os.path.basename(d).split("-")[:2])
    run = os.path.join(d, "with_skill")
    name, body, header, note, pdfs = load(run)
    exp = grade_4(name, body, header, note, pdfs) if key == "eval-4" else GR[key](name, body, header, note)
    if key != "eval-4":
        exp.append(ev("PDF produced alongside the Word file", bool(pdfs), str(pdfs)))
    if key == "eval-2":  # change summary moved: short table in the summary, full table in the cover email
        for e in exp:
            if e["text"] == "Change summary table v1 vs v2 present":
                e["passed"] = "Bu sürümde neler değişti" in body and "| Konu | v1 | v2 | Neden |" in note
                e["evidence"] = "short table in Özet + full table in email" if e["passed"] else "missing"
    exp += structure(run, key, body, note)
    allowed = engine_numbers([os.path.join(HERE, f) for f in ENGINE[key]])
    miss = trace(body + "\n" + note, allowed, NON_MONEY[key])
    exp.append(ev("Every money figure in the summary and document traces to price-engine output", not miss, "untraced: " + ", ".join(miss) if miss else "all traced"))
    passed = sum(e["passed"] for e in exp)
    json.dump({"expectations": exp, "summary": {"passed": passed, "failed": len(exp) - passed, "total": len(exp), "pass_rate": round(passed / len(exp), 3)}},
              open(os.path.join(run, "grading.json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
    print(os.path.basename(d), f"{passed}/{len(exp)}")
    for e in exp:
        if not e["passed"]: print("   FAIL:", e["text"], "->", e["evidence"])
