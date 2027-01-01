#!/usr/bin/env python3
"""Papers a customer's purchasing department asks for, against what we have; and the numbers that go into their form.
Standard library only.

Usage
  vendor.py papers REQUEST.csv ARCHIVE.csv --on 2027-01-25
        REQUEST: paper, condition ("son 3 ay içinde alınmış", "noter onaylı", "original"), must (yes/no)
        ARCHIVE: paper, day (issued), until (last day, if it has one), file, kept by, note
        each paper asked for: ready, too old on that day, runs out, missing, ask somebody first, not clear; what else is in the archive is
        not sent
  vendor.py numbers [--vkn 1234567890] [--iban TR...] [--mersis 0...] [--mail name@firm.example --domain firm.example]
        whether the numbers can be right at all (check digits, length, whether they belong together); a typing mistake is found here,
        a wrong account with a right number is not
  vendor.py soon ARCHIVE.csv --on 2027-01-25 [--days 60]
        papers that run out or are older than three months by then
"""
import csv, datetime as dt, json, re, sys

KIND = [  # what people call it; who usually issues it; care
    ("vergi levhası", r"(vergi levha|tax (plate|certificate|registration))", None),
    ("imza sirküleri", r"(imza sirk|imza beyan|signature (circular|specimen)|authori[sz]ed signator)", "names, signatures and often identity numbers of people"),
    ("ticaret sicil gazetesi", r"(sicil gazete|trade regist\w* gazette|articles of (association|incorporation)|ana sozlesme)", None),
    ("faaliyet belgesi", r"(faaliyet belge|oda (sicil )?kayit|activity certificate|chamber of commerce|certificate of good standing)", None),
    ("ticaret sicil tasdiknamesi", r"(sicil tasdik|trade registry certificate|company regist|certificate of incorporation|sicil kayit)", None),
    ("vergi borcu yoktur", r"(vergi.{0,12}borc|borcu yoktur.{0,15}vergi|tax clearance|no tax debt)", None),
    ("SGK borcu yoktur", r"(sgk|sosyal guvenlik|social security)", None),
    ("banka hesap bilgisi", r"(banka|iban|bank)", "account number: confirmed by phone with somebody they know"),
    ("yetkili kimlik fotokopisi", r"(kimlik|nufus cuzdan|pasaport|passport|identity card|id card)", "a person's identity paper: only with that person's yes, and only if it is really needed"),
    ("bilanço ve gelir tablosu", r"(bilanco|gelir tablo|mali tablo|financial statement|balance sheet|annual account)", "internal figures: management decides"),
    ("referans listesi", r"(referans|reference)", "customers' names only with their permission"),
    ("ISO sertifikası", r"(\biso\b|27001|9001|sertifika|certificat)", None),
    ("sigorta poliçesi", r"(sigorta|police|insurance)", None),
    ("gizlilik sözleşmesi", r"(gizlilik|\bnda\b|confidential)", "a contract: whoever may sign decides"),
    ("tedarikçi davranış kuralları", r"(davranis kural|etik|code of conduct|taahhut)", "a declaration: whoever may sign decides"),
    ("ortaklık yapısı", r"(ortaklik|hissedar|pay sahip|shareholder|ownership|beneficial owner|gercek faydalan)", "people's names and shares: management decides"),
    ("KVKK belgesi", r"(kvkk|verbis|gdpr|data processing|veri isleme)", "whoever is responsible for data protection"),
]


def fold(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().replace("ı", "i").translate(str.maketrans("şğüöçâîû", "sguocaiu")).strip()


def table(p):
    raw = open(p, "rb").read()
    for e in ("utf-8-sig", "cp1254"):
        try:
            t = raw.decode(e)
            break
        except UnicodeDecodeError:
            pass
    h = t.split("\n", 1)[0]
    return [{fold(k): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(t.splitlines(), delimiter=max(";,\t", key=h.count))]


def g(r, *names):
    for n in names:
        for k in r:
            if k == n or k.startswith(n):
                return r[k]
    return ""


def day(s):
    m = re.search(r"(\d{4})-(\d\d)-(\d\d)", s or "")
    if m:
        return dt.date(*map(int, m.groups()))
    m = re.search(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", s or "")
    return dt.date(int(m[3]), int(m[2]), int(m[1])) if m else None


def kind(s):
    f = fold(s)
    return next(((n, c) for n, p, c in KIND if re.search(p, f)), (None, None))


def age(cond):
    """days a paper may be old, from the words of the condition"""
    f = fold(cond)
    w = {"bir": 1, "iki": 2, "uc": 3, "alti": 6, "one": 1, "two": 2, "three": 3, "six": 6, "twelve": 12}
    m = re.search(r"(\d+|bir|iki|uc|alti|one|two|three|six|twelve)\s*(gun|ay|yil|hafta|day|week|month|year)", f)
    if not m:
        return None
    n = int(m[1]) if m[1].isdigit() else w[m[1]]
    return n, {"gun": "d", "day": "d", "hafta": "w", "week": "w", "ay": "m", "month": "m", "yil": "y", "year": "y"}[m[2]]


def back(on, n, u):
    if u in "dw":
        return on - dt.timedelta(days=n * (7 if u == "w" else 1))
    y, m = on.year, on.month - n * (12 if u == "y" else 1)
    while m < 1:
        y, m = y - 1, m + 12
    for d in range(on.day, 27, -1):
        try:
            return dt.date(y, m, d)
        except ValueError:
            pass
    return dt.date(y, m, min(on.day, 28))


def papers(Q, A, on):
    arc = [{"name": g(a, "belge", "evrak", "paper", "document"), "day": day(g(a, "tarih", "duzenlen", "alindig", "day", "issued", "date")), "until": day(g(a, "son gecerli", "gecerli", "until", "valid", "expir")), "file": g(a, "dosya", "file"), "by": g(a, "kimde", "kept", "sorumlu", "owner"), "note": g(a, "not", "note", "aciklama")} for a in A]
    used, out = set(), []
    for q in Q:
        n, c = g(q, "belge", "evrak", "paper", "document"), " ".join(x for x in (g(q, "kosul", "condition", "aciklama", "not", "note"),) if x)
        k, care = kind(n)
        C = [(i, a) for i, a in enumerate(arc) if (k and kind(a["name"])[0] == k and (k != "ISO sertifikası" or not re.search(r"\d{4,5}", n) or set(re.findall(r"\d{4,5}", n)) & set(re.findall(r"\d{4,5}", a["name"])))) or fold(a["name"]) == fold(n)]
        C.sort(key=lambda x: x[1]["day"] or dt.date.min, reverse=True)
        r = {"paper": n, "condition": c or None, "must": not re.search(r"^(hayir|no|istege|opsiyon|option)", fold(g(q, "zorunlu", "must", "required"))), "have": None, "state": "missing"}
        if C:
            i, a = C[0]
            used.update(j for j, _ in C)
            r["have"], r["kept_by"] = {"paper": a["name"], "issued": a["day"].isoformat() if a["day"] else None, "until": a["until"].isoformat() if a["until"] else None, "file": a["file"] or None, "note": a["note"] or None}, a["by"] or None
            lim = age(c)
            if a["until"] and a["until"] < on:
                r["state"] = "run out"
            elif lim and not a["day"]:
                r["state"] = "not clear: no day of issue"
            elif lim and a["day"] < back(on, *lim):
                r["state"] = "too old"
                r["must_be_from"] = back(on, *lim).isoformat()
            elif not a["file"]:
                r["state"] = "known, but no file"
            else:
                r["state"] = "ready"
            if lim and r["state"] == "ready":
                e = a["day"]
                while back(e, *lim) < a["day"]:
                    e += dt.timedelta(days=1)
                r["good_until"] = e.isoformat()
            if len(C) > 1:
                r["newest_of"] = len(C)
        if re.search(r"(asli|islak|noter|original|notari|certified copy|apostil)", fold(c)):
            r["paper_form"] = "original or certified: cannot be sent as a file, takes longer"
        if care:
            r["ask_first"] = care
        out.append(r)
    S = {}
    for r in out:
        S[r["state"]] = S.get(r["state"], 0) + 1
    return {"on": on.isoformat(), "asked": len(out), "count": S, "papers": out, "in_the_archive_but_not_asked_for": [a["name"] for i, a in enumerate(arc) if i not in used]}


def vkn_ok(d):
    if not re.fullmatch(r"\d{10}", d):
        return False
    s = 0
    for i in range(9):
        t = (int(d[i]) + 9 - i) % 10
        v = (t * 2 ** (9 - i)) % 9
        s += 9 if t and not v else v
    return (10 - s % 10) % 10 == int(d[9])


def numbers(vkn, iban, mersis, mail, domain):
    r = {}
    if vkn:
        d = re.sub(r"\D", "", vkn)
        r["vkn"] = "a person's number (11 digits), not a company's" if len(d) == 11 else "can be right" if vkn_ok(d) else f"wrong: {'check digit' if len(d) == 10 else str(len(d)) + ' digits instead of 10'}"
    if iban:
        s = re.sub(r"\s", "", iban).upper()
        ok = re.fullmatch(r"[A-Z]{2}\d{2}[A-Z0-9]+", s) and int("".join(str(int(c, 36)) for c in s[4:] + s[:4])) % 97 == 1
        r["iban"] = f"wrong: {len(s)} characters instead of 26" if s.startswith("TR") and len(s) != 26 else "can be right; whose account it is, only the bank's paper says" if ok else "wrong: check digits"
    if mersis:
        m = re.sub(r"\D", "", mersis)
        r["mersis"] = f"wrong: {len(m)} digits instead of 16" if len(m) != 16 else "can be right" if not vkn or len(re.sub(r'\D', '', vkn)) != 10 or m[1:11] == re.sub(r"\D", "", vkn) else "does not belong to this tax number: the company's tax number usually stands in it after the first 0"
    if mail:
        r["mail"] = "a private or another address, not the company's" if domain and not fold(mail).endswith("@" + fold(domain)) else "can be right"
    return r


def soon(A, on, days):
    out = []
    for a in A:
        n, d, u = g(a, "belge", "evrak", "paper", "document"), day(g(a, "tarih", "duzenlen", "alindig", "day", "issued", "date")), day(g(a, "son gecerli", "gecerli", "until", "valid", "expir"))
        t = on + dt.timedelta(days=days)
        if u and u <= t:
            out.append((u, f"{n}: {'ran out' if u < on else 'runs out'} on {u}", g(a, "kimde", "kept", "sorumlu", "owner")))
        elif not u and d and kind(n)[0] in ("faaliyet belgesi", "vergi borcu yoktur", "SGK borcu yoktur", "ticaret sicil tasdiknamesi") and d < back(t, 3, "m"):
            out.append((d, f"{n}: from {d}; customers often ask for one not older than three months", g(a, "kimde", "kept", "sorumlu", "owner")))
        elif not d and not u:
            out.append((dt.date.max, f"{n}: no day known", g(a, "kimde", "kept", "sorumlu", "owner")))
    return [{"what": w, "who": b or None} for _, w, b in sorted(out)]


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    try:
        on = day(v("--on")) or dt.date.today()
        if argv[0] == "papers":
            r = papers(table(argv[1]), table(argv[2]), on)
        elif argv[0] == "numbers":
            r = numbers(v("--vkn"), v("--iban"), v("--mersis"), v("--mail"), v("--domain"))
        elif argv[0] == "soon":
            r = soon(table(argv[1]), on, int(v("--days", 60)))
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
