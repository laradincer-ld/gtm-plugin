#!/usr/bin/env python3
"""Status of a company-context.md: which sections are filled, partial, empty or missing, how old each one is,
how many open questions and sources it holds, and whether anything looks like personal data.

  python3 context_check.py company-context.md [--today YYYY-MM-DD] [--template path] [--json]

Section names are recognised in Turkish or English. A line that is still the template's placeholder text does not
count as content. Staleness limits come from the context's own "Eşikler / Thresholds" section
("fiyat listesi 90 gün", "diğer bölümler 180 gün" / "price list 90 days", "other sections 180 days"); defaults 90/180.
Any skill can run this before relying on the context and warn about stale or missing sections.

Optional sections (sales process, sending infrastructure, data providers, automation, people and links) are reported
only when present and never count as missing. A section whose body says "Kapsam dışı (...)" / "Out of scope (...)" is a
decision, not a gap: status "kapsam dışı", no staleness. If "Veri politikası" records that employee names are kept on
purpose, work e-mails in "Kişiler ve iç linkler" are listed as kept by decision rather than as personal-data suspects.
Role mailboxes (bid@, legal@, sales-tr@) are listed apart; phone numbers of any country, mobile or landline, are suspects
(company service lines 444 / 0850 / 0800 are not). The table is written in the context's language (Turkish or English
headings decide); JSON status codes stay the same in both.
"""
import datetime, json, os, re, sys

SECTIONS = [  # (key, Turkish heading, English heading)
    ("inventory", "Kaynaklar", "Sources"),
    ("motion", "GTM motion", "GTM motion"),
    ("model", "Müşteri yönetim modeli", "Customer management model"),
    ("offer", "Ürün ve teklif", "Product and offer"),
    ("prices", "Fiyat listesi", "Price list"),
    ("discounts", "İndirim ve onay", "Discounts and approvals"),
    ("terms", "Ticari şartlar ve madde kütüphanesi", "Commercial terms and clause library"),
    ("entity", "Firma bilgileri", "Legal entity"),
    ("intro", "Firma tanıtımı", "Company introduction"),
    ("writing", "Yazışma ve ton", "Correspondence and tone"),
    ("icp", "ICP ve personalar", "ICP and personas"),
    ("messaging", "Messaging", "Messaging"),
    ("competitors", "Rakipler", "Competitors"),
    ("partners", "Partner ekosistemi", "Partner ecosystem"),
    ("proof", "Kanıt noktaları", "Proof points"),
    ("tools", "Araçlar", "Tools"),
    ("data", "Veri politikası", "Data policy"),
    ("thresholds", "Eşikler", "Thresholds"),
    ("template", "Teklif şablonu ve teslim", "Proposal template and delivery"),
    ("log", "Değişiklik günlüğü", "Change log"),
]
OPTIONAL = [  # written only when the company has the material; never "yok"
    ("sales_process", "Satış süreci ve CRM kuralları", "Sales process and CRM rules"),
    ("sending", "Gönderim altyapısı", "Sending infrastructure"),
    ("providers", "Veri sağlayıcılar", "Data providers"),
    ("automation", "Otomasyon ve veri ambarı", "Automation and warehouse"),
    ("people", "Kişiler ve iç linkler", "People and internal links"),
]
OUT_OF_SCOPE = re.compile(r"^[-*_\s]*(?:Kapsam dışı|Out of scope)\b", re.I)
NAMES_KEPT = re.compile(r"(?:Çalışan adları bilerek tutuluyor|Employee names (?:are )?kept (?:on purpose|deliberately|by decision))", re.I)
ROLE_MAILBOXES = {"info", "sales", "satis", "destek", "support", "hello", "contact", "iletisim", "satis-destek",
                  "muhasebe", "finance", "legal", "hukuk", "partners", "partner", "billing", "fatura", "security", "guvenlik",
                  "privacy", "dpo", "kvkk", "gdpr", "careers", "kariyer", "ik", "hr", "press", "basin", "marketing", "pazarlama",
                  "bid", "bids", "teklif", "quote", "quotes", "rfp", "tender", "ihale", "order", "orders", "siparis",
                  "procurement", "satinalma", "purchasing", "accounts", "ap", "ar", "ops", "operations", "admin", "office",
                  "ofis", "team", "noreply", "no-reply", "help", "yardim", "service", "servis", "it", "bt", "success", "cs",
                  "onboarding", "renewals", "yenileme", "alliances", "channel", "kanal", "revops", "salesops", "events",
                  "etkinlik", "pr", "media", "ir", "investor", "compliance", "uyum", "webmaster", "postmaster", "abuse"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONES = [  # (kind, pattern); digits are counted afterwards so prices, dates and IDs are not caught
    ("mobil (TR)", re.compile(r"(?<![\d+])(?:\+90[\s.-]?|0)?\(?5\d{2}\)?[\s.-]?\d{3}[\s.-]?\d{2}[\s.-]?\d{2}(?!\d)")),
    ("sabit hat (TR)", re.compile(r"(?<![\d+])(?:\+90[\s.-]?\(?|\(?0)[2-4]\d{2}\)?[\s.-]?\d{3}[\s.-]?\d{2}[\s.-]?\d{2}(?!\d)")),
    ("uluslararası", re.compile(r"(?<![\w+])\+(?!90)\d{1,3}(?:[\s.-]?\(?\d{1,4}\)?){2,5}(?!\d)")),
]
SERVICE_LINE = re.compile(r"^(?:\+90|0)?\s*(?:444|850|800)")  # company call centres and toll-free lines, not people
HERE = os.path.dirname(os.path.abspath(__file__))

def low(s):
    return s.replace("I", "ı").replace("İ", "i").lower().strip()

def split_sections(text):
    out, cur, buf = {}, None, []
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf)
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf)
    return out

def strip_comments(s):
    return re.sub(r"<!--.*?-->", "", s, flags=re.S)

def placeholder_lines(template_path):
    if not os.path.exists(template_path):
        return set()
    t = strip_comments(open(template_path, encoding="utf8").read())
    return {l.strip() for l in t.splitlines() if l.strip()}

DATE_LINE = re.compile(r"^[_*]*(?:Son güncelleme|Last updated)(?:\s*\([^)]*\))?\s*:", re.I)
ONLY_QUESTION = re.compile(r"^(?:[-*]\s*)?(?:[^\[]{0,120}:\s*)?\[\[(?:SORU|QUESTION)[^\]]*\]\]\.?$", re.I)
EMPTY_SOURCE = ("-", "yok", "none", "yanıt bekleniyor", "(yanıt bekleniyor)", "tbd", "?", "not in the materials", "materyallerde yok")

def content_lines(body, placeholders):
    """Lines that carry information: not template text, not the date/source line, not empty table rows."""
    lines = []
    raw = [l.strip() for l in strip_comments(body).splitlines()]
    nonempty = [l for l in raw if l]
    for i, s in enumerate(nonempty):
        if s in placeholders or DATE_LINE.match(s):
            continue
        if s.startswith("|") and i + 1 < len(nonempty) and re.fullmatch(r"\|[\s|:-]*\|", nonempty[i + 1]):
            continue  # a table's header row
        if re.fullmatch(r"\|[\s|:-]*\|", s):  # empty table row or separator
            continue
        if re.fullmatch(r"[^:]{2,60}:\s*", s):  # "Para birimi:" left empty
            continue
        lines.append(s)
    return lines

def thresholds(sections_by_key):
    body = sections_by_key.get("thresholds", "")
    price = re.search(r"(?:fiyat listesi|fiyat|price list)\D{0,30}?(\d+)\s*[- ]?(?:gün|days?)", body, re.I)
    other = re.search(r"(?:diğer bölümler|other sections)\D{0,30}?(\d+)\s*[- ]?(?:gün|days?)", body, re.I)
    return int(price.group(1)) if price else 90, int(other.group(1)) if other else 180

def is_role(local):
    local = local.lower()
    return local in ROLE_MAILBOXES or re.split(r"[._+-]", local)[0] in ROLE_MAILBOXES

def phones(text):
    """Phone numbers with their kind; company service lines (444, 0850, 0800) are left out."""
    found, spans = [], []
    for kind, rx in PHONES:
        for m in rx.finditer(text):
            if any(m.start() < e and s < m.end() for s, e in spans):
                continue
            num = m.group(0).strip()
            digits = re.sub(r"\D", "", num)
            if not 7 <= len(digits) <= 15 or SERVICE_LINE.match(num):
                continue
            spans.append((m.start(), m.end())); found.append((num, kind))
    return found

def personal_data(text, kept_text=""):
    """(suspects, kept, roles): e-mails and phone numbers that look personal. E-mails inside kept_text (the people
    section, when the data policy keeps employee names on purpose) are returned as kept; role mailboxes (bid@, legal@,
    sales-tr@) are listed apart; phone numbers of any country, mobile or landline, are always suspects."""
    hits, kept, roles = [], [], []
    kept_mails = set(EMAIL.findall(kept_text))
    for m in EMAIL.finditer(text):
        if is_role(m.group(0).split("@")[0]):
            roles.append(m.group(0)); continue
        (kept if m.group(0) in kept_mails else hits).append(m.group(0))
    for num, _kind in phones(text):
        hits.append(num)
    return sorted(set(hits)), sorted(set(kept) - set(hits)), sorted(set(roles))

def duplicate_question_ids(text):
    """One question ID given to two different questions. Bare references ([[SORU S4]]) are fine."""
    seen = {}
    for qid, q in re.findall(r"\[\[(?:SORU|QUESTION)\s*:?\s*([SQ]\d+)\s*:?\s*([^\]]*)\]\]", text, re.I):
        norm = re.sub(r"[^0-9a-zçğıöşü]+", " ", low(q)).strip()
        if norm:
            seen.setdefault(qid.upper(), {}).setdefault(norm, q.strip())
    return [{"id": k, "questions": list(v.values())} for k, v in sorted(seen.items()) if len(v) > 1]

def check(path, today, template_path):
    text = open(path, encoding="utf8").read()
    raw = split_sections(text)
    placeholders = placeholder_lines(template_path)
    found, by_key, en_hits, tr_hits = {}, {}, 0, 0
    for key, tr, en in SECTIONS + OPTIONAL:
        for head, body in raw.items():
            h = low(head)
            if h.startswith(low(tr)) or h.startswith(low(en)):
                found[key], by_key[key] = head, body
                if low(tr) != low(en):
                    en_hits += h.startswith(low(en)); tr_hits += h.startswith(low(tr))
                break
    lang = "en" if en_hits > tr_hits else "tr"
    price_days, other_days = thresholds(by_key)
    rows = []
    optional_keys = {k for k, _, _ in OPTIONAL}
    order = SECTIONS[:-1] + [o for o in OPTIONAL if o[0] in found] + SECTIONS[-1:]  # optional ones before the change log
    for key, tr, en in order:
        if key not in found:
            rows.append({"section": en if lang == "en" else tr, "status": "yok", "updated": None, "age_days": None, "stale": False,
                         "questions": 0, "question_ids": [], "sources": 0, "hypotheses": 0})
            continue
        body = by_key[key]
        m = re.search(r"(?:Son güncelleme|Last updated)(?:\s*\([^)]*\))?\s*:\s*[_*]*(\d{4}-\d{2}-\d{2})", body)
        upd = m.group(1) if m else None
        # "2027-10-04 (only the summer rows; other rows 2027-01-04)": the section is as old as its oldest rows
        part = re.search(r"(?:Son güncelleme|Last updated)[^\n]*?\d{4}-\d{2}-\d{2}\s*\((?:yalnızca|only)\b([^)]*)\)", body, re.I)
        newest = upd
        if part:
            upd = min([upd] + re.findall(r"\d{4}-\d{2}-\d{2}", part.group(1)))
        age = (today - datetime.date.fromisoformat(upd)).days if upd else None
        limit = price_days if key == "prices" else other_days
        # thresholds hold defaults that match the template on purpose: any line counts
        lines = content_lines(body, set() if key == "thresholds" else placeholders)
        q = len(re.findall(r"\[\[(?:SORU|QUESTION)", body, re.I))
        # sources: "(kaynak: ...)" tags on content lines, plus the section's own source line if it names something
        src = sum(len(re.findall(r"\b(?:kaynak|source)\s*:", l, re.I)) for l in lines)
        head = re.search(r"(?:Son güncelleme|Last updated)[^\n]*?(?:Kaynak|Source)\s*:\s*([^·\n]*?)\s*(?:·|-->|[_*]*\s*$)", body, re.I | re.M)
        if head:
            h = head.group(1).strip().strip("_*").strip()
            if h and not low(h).startswith(EMPTY_SOURCE) and not h.startswith("[[") and re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]{3}", h):
                src += 1
        hyp = len(re.findall(r"\((?:hipotez|hypothesis)", body, re.I))
        q_ids = set(re.findall(r"\[\[(?:SORU|QUESTION)\s*:?\s*([SQ]\d+)\b", body, re.I))
        if key == "log":
            status = "-"
        elif any(OUT_OF_SCOPE.match(l) for l in lines):
            status = "kapsam dışı"  # a decision recorded by the company, not a gap
        elif not [l for l in lines if not ONLY_QUESTION.match(l)]:
            status = "boş"  # nothing but open questions
        elif q or any("[[" in l for l in lines):
            status = "kısmi"
        elif all(re.search(r"\((?:hipotez|hypothesis)", l, re.I) for l in lines if not l.startswith("|--") and not l.startswith("| ---")):
            status = "kısmi"  # everything in it still needs confirming
        else:
            status = "dolu"
        rows.append({"section": found[key], "status": status, "updated": upd, "partly_updated": newest if newest != upd else None, "age_days": age, "optional": key in optional_keys,
                     "stale": key not in ("thresholds", "log", "inventory") and status != "kapsam dışı" and (bool(age is not None and age > limit) or (status in ("dolu", "kısmi") and upd is None)),
                     "questions": q, "question_ids": sorted(q_ids), "sources": src, "hypotheses": hyp})
    extra = [h for h in raw if not any(h == v for v in found.values())]
    names_kept = bool(NAMES_KEPT.search(strip_comments(by_key.get("data", ""))))
    suspects, kept, roles = personal_data(text, by_key.get("people", "") if names_kept else "")
    return {"file": path, "today": today.isoformat(), "lang": lang, "limits_days": {"price_list": price_days, "other": other_days},
            "role_addresses": roles,
            "sections": rows, "unknown_sections": extra, "personal_data_suspects": suspects,
            "names_kept_by_decision": names_kept, "personal_data_explained": kept,
            "out_of_scope": [r["section"] for r in rows if r["status"] == "kapsam dışı"],
            "summary": {s: sum(1 for r in rows if r["status"] == s) for s in ("dolu", "kısmi", "boş", "yok", "kapsam dışı")},
            "open_questions": sum(r["questions"] for r in rows),
            "listed_questions": len({i for r in rows for i in r["question_ids"]}),
            "duplicate_question_ids": duplicate_question_ids(text),
            "stale": [r["section"] for r in rows if r["stale"] and r["section"]]}

LABELS = {
    "tr": {"head": "| Bölüm | Durum | Son güncelleme | Yaş (gün) | Eski | Soru | Kaynak | Hipotez |", "optional": " (isteğe bağlı)",
           "yes": "EVET", "status": {}, "sum": "Dolu {dolu} · kısmi {kısmi} · boş {boş} · yok {yok} · kapsam dışı {kd} · açık soru {q}{listed} · eski: {stale}",
           "listed": " (soru listesine bağlı: {n})", "none": "yok", "unknown": "Şablonda olmayan bölümler: ",
           "kept": "Şirket kararıyla tutulan çalışan adresleri (Veri politikası): ", "roles": "Rol adresleri (kişisel veri sayılmaz): ",
           "suspects": "Kişisel veri olabilir (bilerek yazılmadıysa kaldırın ya da rol adresiyle değiştirin): ",
           "dupes": "Aynı soru kimliği farklı sorularda (birine yeni kimlik verin): "},
    "en": {"head": "| Section | Status | Last updated | Age (days) | Stale | Questions | Sources | Hypotheses |", "optional": " (optional)",
           "yes": "YES", "status": {"dolu": "filled", "kısmi": "partial", "boş": "empty", "yok": "missing", "kapsam dışı": "out of scope"},
           "sum": "Filled {dolu} · partial {kısmi} · empty {boş} · missing {yok} · out of scope {kd} · open questions {q}{listed} · stale: {stale}",
           "listed": " (linked to the question list: {n})", "none": "none", "unknown": "Sections not in the template: ",
           "kept": "Employee addresses kept by company decision (Data policy): ", "roles": "Role addresses (not personal data): ",
           "suspects": "Possible personal data (remove or replace with a role address unless kept on purpose): ",
           "dupes": "One question ID used for different questions (give one a new ID): "},
}

def table(res):
    L = LABELS[res.get("lang", "tr")]
    st = lambda v: L["status"].get(v, v)
    out = [L["head"], "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in res["sections"]:
        label = r["section"] + (L["optional"] if r.get("optional") else "")
        out.append(f"| {label} | {st(r['status'])} | {r['updated'] or '-'} | {r['age_days'] if r['age_days'] is not None else '-'} | "
                   f"{L['yes'] if r['stale'] else ''} | {r['questions'] or ''} | {r['sources'] or ''} | {r['hypotheses'] or ''} |")
    s = res["summary"]
    out.append("")
    listed = L["listed"].format(n=res["listed_questions"]) if res["listed_questions"] else ""
    out.append(L["sum"].format(dolu=s["dolu"], kısmi=s["kısmi"], boş=s["boş"], yok=s["yok"], kd=s["kapsam dışı"],
                               q=res["open_questions"], listed=listed, stale=", ".join(res["stale"]) or L["none"]))
    if res["unknown_sections"]:
        out.append(L["unknown"] + ", ".join(res["unknown_sections"]))
    if res["personal_data_explained"]:
        out.append(L["kept"] + ", ".join(res["personal_data_explained"]))
    if res.get("role_addresses"):
        out.append(L["roles"] + ", ".join(res["role_addresses"]))
    if res["personal_data_suspects"]:
        out.append(L["suspects"] + ", ".join(res["personal_data_suspects"]))
    if res.get("duplicate_question_ids"):
        out.append(L["dupes"] + "; ".join(f"{d['id']}: " + " / ".join(d["questions"]) for d in res["duplicate_question_ids"]))
    return "\n".join(out)

if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help") or not os.path.isfile(args[0]):
        print("usage: context_check.py <company-context.md> [--today YYYY-MM-DD] [--template <file>] [--json]")
        sys.exit(0 if args and args[0] in ("-h", "--help") else 2)
    path = args[0]
    today = datetime.date.today()
    if "--today" in args:
        today = datetime.date.fromisoformat(args[args.index("--today") + 1])
    tpl = args[args.index("--template") + 1] if "--template" in args else os.path.join(HERE, "..", "references", "company-context.template.md")
    res = check(path, today, tpl)
    print(json.dumps(res, ensure_ascii=False, indent=1) if "--json" in args else table(res))
