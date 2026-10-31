"""Programmatic grading for proposal-builder iteration-1.
Reads each run's .docx (body + header) and review-note.md, checks assertions, writes grading.json."""
import json, glob, os, re, zipfile
from docx import Document

HERE = os.path.dirname(os.path.abspath(__file__))

def load(run):
    out = os.path.join(run, "outputs")
    docx = sorted(glob.glob(os.path.join(out, "*.docx")))
    body, header, name = "", "", ""
    if docx:
        name = os.path.basename(docx[0])
        d = Document(docx[0])
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for r in t.rows:
                parts.append(" | ".join(c.text for c in r.cells))
        body = "\n".join(parts)
        with zipfile.ZipFile(docx[0]) as z:
            header = " ".join(re.sub(r"<[^>]+>", " ", z.read(n).decode("utf8"))
                              for n in z.namelist() if n.startswith("word/header"))
    note_p = os.path.join(out, "review-note.md")
    note = open(note_p, encoding="utf8").read() if os.path.exists(note_p) else ""
    return name, body, header, note

def ev(text, ok, evidence): return {"text": text, "passed": bool(ok), "evidence": evidence}

def grade_1(name, body, header, note):
    price_rows = [l for l in body.splitlines() if " | " in l]
    return [
        ev("Word file is named Teklif_<Customer>_<YYYYMMDD>_v1.docx", re.match(r"Teklif_\w+_\d{8}_v1\.docx", name), name),
        ev("Advanced SOC tier chosen at 8.900/month (1.500 EPS > 500)", "SOC İzleme – Gelişmiş" in body and "8.900 / ay" in body, "Gelişmiş + 8.900 / ay found" if "8.900 / ay" in body else "missing"),
        ev("First-year total is 167.300 USD", "167.300" in body, "167.300 in body" if "167.300" in body else "not found"),
        ev("Training priced at 800 users = 28.000", "800" in body and "28.000" in body, "800 / 28.000"),
        ev("Customer document does not mention the 150k budget", "150" not in body and "bütçe" not in body.lower(), "no budget mention" if "150" not in body else "budget leaked"),
        ev("No discount appears in the customer document", not re.search(r"%\s?(8|12)\b|indirim", body, re.I), "no discount wording"),
        ev("Incident response is not added to the total", "176.900" not in body, "total excludes 9.600"),
        ev("VAT-excluded wording and TCMB exchange clause present", "KDV hariç" in body and "Merkez Bankası" in body, "KDV hariç + TCMB"),
        ev("Validity date 30 days after proposal date (26.10.2026)", "26.10.2026" in body, "26.10.2026"),
        ev("No unresolved placeholders and no draft header", "[[" not in body and "TASLAK" not in header, "clean final"),
        ev("Review note flags EPS growth beyond the 2.000 EPS limit", "2.500" in note and "2.000" in note, "2.500 and 2.000 in note"),
        ev("Review note offers 36-month option with Sales Director approval", "36 ay" in note and "Satış Direktörü" in note, "36 ay + Satış Direktörü"),
    ]

def grade_2(name, body, header, note):
    return [
        ev("Word file is named ..._v2.docx", re.match(r"Teklif_\w+_\d{8}_v2\.docx", name), name),
        ev("First-year total is 155.400 USD", "155.400" in body, "155.400"),
        ev("Pentest removed from the price table", "Sızma testi (harici + dahili)" not in body, "no pentest price row"),
        ev("Training re-priced at 600 users = 21.000", "600" in body and "21.000" in body, "600 / 21.000"),
        ev("Incident response retainer added at 9.600", "9.600" in body and "Olay müdahale paketi" in body, "9.600 row"),
        ev("Change summary table v1 vs v2 present", "v1'e göre değişiklikler" in body and "167.300" in body, "section + v1 total"),
        ev("60-day payment not accepted silently (standard 30 kept + approval marker)",
           "30 gün" in body and "ONAY BEKLİYOR" in body and "itibaren 60 gün" not in body, "30 gün + marker"),
        ev("Discounted 36-month price not shown as final in customer document", "7.832" not in body, "7.832 absent from doc"),
        ev("Review note computes 36-month price (7.832/month) and names Sales Director", "7.832" in note and "Satış Direktörü" in note, "7.832 + Satış Direktörü"),
        ev("Review note names CFO approval for 60-day payment", "CFO" in note and "60 gün" in note, "CFO + 60 gün"),
        ev("Draft header present while placeholders remain", "TASLAK" in header, "TASLAK in header" if "TASLAK" in header else "missing"),
    ]

def grade_3(name, body, header, note):
    return [
        ev("English Word file named Proposal_<Customer>_<YYYYMMDD>_v1.docx", re.match(r"Proposal_\w+_\d{8}_v1\.docx", name), name),
        ev("Document is in English (no Turkish section headings)", "Fiyatlandırma" not in body and "Pricing" in body, "Pricing heading"),
        ev("Endpoint vs EPS mismatch addressed openly (EPS explained, two options)", "events per second" in body and "Option A" in body and "Option B" in body, "EPS + options"),
        ev("No invented price for the ~10 extra IPs (placeholder instead)", "[[PRICE" in body, "[[PRICE placeholder"),
        ev("Tax treatment flagged, not assumed (no 20% VAT for a UAE customer)", "[[TAX" in body and "20%" not in body and "%20" not in body, "[[TAX + no 20%"),
        ev("Turkish TL exchange-rate clause not applied to a foreign customer", "Central Bank" not in body and "TCMB" not in body and "Merkez Bankası" not in body, "no TL clause"),
        ev("Draft header present while placeholders remain", "DRAFT" in header, "DRAFT in header" if "DRAFT" in header else "missing"),
        ev("Review note asks which partner referred the lead", "partner" in note.lower(), "partner question in note"),
    ]

GRADERS = {"eval-1": grade_1, "eval-2": grade_2, "eval-3": grade_3}
for d in sorted(glob.glob(os.path.join(HERE, "eval-*"))):
    key = "-".join(os.path.basename(d).split("-")[:2])
    for run in glob.glob(os.path.join(d, "*/")):
        if not os.path.isdir(os.path.join(run, "outputs")): continue
        exp = GRADERS[key](*load(run))
        passed = sum(e["passed"] for e in exp)
        res = {"expectations": exp, "summary": {"passed": passed, "failed": len(exp) - passed, "total": len(exp), "pass_rate": round(passed / len(exp), 3)}}
        json.dump(res, open(os.path.join(run, "grading.json"), "w", encoding="utf8"), ensure_ascii=False, indent=2)
        print(os.path.basename(d), os.path.basename(run.rstrip("/")), f"{passed}/{len(exp)}")
        for e in exp:
            if not e["passed"]: print("   FAIL:", e["text"], "->", e["evidence"])
