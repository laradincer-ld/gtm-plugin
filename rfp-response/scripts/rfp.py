#!/usr/bin/env python3
"""Read a questionnaire (RFP, RFI, security form), find answers that were given before, check the new ones and write them back
into the file the customer sent. Standard library; openpyxl for .xlsx, python-docx for .docx if they are there.

Usage
  rfp.py read   FILE [--out questions.json] [--sheet NAME] [--question COLUMN] [--answer COLUMN]
        each question with its number, place in the file, the kind of answer asked for and its limit; columns are guessed, check them
  rfp.py match  questions.json LIBRARY.csv [--top 2]
        for each question the nearest answers in the library (columns: question, answer, source, valid_until, scope), with a warning
        when one has run out or was given for somebody else only
  rfp.py check  answers.json --on 2027-02-01 [--names names.txt]
        what is open, too long, without a source, run out on the day of hand-in; the same thing answered in two ways; promises and
        absolute words; names of customers that may not be given; what stands in the answer although it is meant for us only
  rfp.py fill   FILE answers.json --out FILE2
        the answers in their cells, and yes, partly, no in the form's own code where it has a column for it, everything else as it came; says what it could not place
  rfp.py score  criteria.json
        weights, must-haves and our standing: what is lost already, what the best possible result is
  rfp.py --example
        an example of answers.json (a bakery)

answers.json: [{"id": "3.2", "place": "...", "question": "...", "answer": "...", "fits": "yes|partly|no|open", "source": "...",
"valid_until": "2027-05-31", "owner": "role", "due": "2027-01-20", "note_for_us": "...", "limit": "500 characters"}]
place, fit_place, codes and limit come from "read" and stay as they are; for a .docx only "place" is used.
"""
import csv, datetime as dt, json, os, re, sys

EXAMPLE = [{"id": "2.1", "place": "Form!C7", "question": "Do you have a certificate for food safety?", "answer": "Yes. ISO 22000, valid until 30 September 2026; the certificate is attached (A1).", "fits": "yes", "source": "certificate of 1 October 2023", "valid_until": "2026-09-30", "limit": "300 characters"},
           {"id": "2.4", "place": "Form!C10", "question": "Can you deliver on Sundays?", "answer": "Partly. We deliver on Saturdays until 18:00. For Sundays we bake the day before and deliver in cooled boxes.", "fits": "partly", "source": "delivery plan 2026", "note_for_us": "The driver does not want to work on Sundays."},
           {"id": "3.1", "place": "Form!C14", "question": "How long do you keep samples?", "answer": "", "fits": "open", "owner": "Head baker", "due": "2026-03-05"}]
HEAD = {"question": r"^(soru|question|requirement|gereksinim|madde metni|açıklama|aciklama|kontrol|control|istenen|description|talep)", "answer": r"(cevap|yanıt|yanit|answer|response|tedarikçi|tedarikci|vendor|supplier|karşıla|comment|açıklamanız)", "id": r"^(no|#|id|sıra|sira|madde( no)?|ref|nr)\b", "limit": r"(karakter|limit|max|en çok|words|characters)", "fit": r"(uyum|karşılanıyor|compl(y|ian)|e ?/ ?k ?/ ?h|y ?/ ?p ?/ ?n|yes ?/ ?no|evet ?/ ?hayır|status)", "must": r"^(zorunlu|mandatory|must|eleme)", "kind": r"(tür|tip|type|format)"}
STOP = set("ve ile için bir bu mi mı mu mü da de ne nasıl var mıdır midir olarak veya ya the a an of to and or is are do does you your for in on how what which with any please describe provide lütfen açıklayınız belirtiniz firmanızın firmanız tarafından göre olan hangi".split())
PROMISE = r"(garanti ed|taahhüt ed|kesinlikle|her zaman|asla|hiçbir zaman|%\s?100|yüzde yüz|sınırsız|tamamen güvenli|we guarantee|guaranteed|always|never|100\s?%|fully secure|unlimited|zero risk|completely secure|any time)"


def fold(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().replace("ı", "i").translate(str.maketrans("şğüöçâîû", "sguocaiu")).strip()


def stems(s):
    return {w[:5] for w in re.findall(r"[a-z0-9]{2,}", fold(s)) if w not in {fold(x) for x in STOP}}


def day(s):
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", str(s or "")) or None
    if m:
        return dt.date(*map(int, m.groups()))
    m = re.match(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", str(s or ""))
    return dt.date(int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


def grid(path):
    """[(sheet, rows)] with rows as lists of text."""
    e = path.lower().rsplit(".", 1)[-1]
    if e in ("xlsx", "xlsm"):
        import openpyxl
        wb = openpyxl.load_workbook(path, data_only=True)
        return [(ws.title, [[("" if c is None else str(c)).strip() for c in r] for r in ws.iter_rows(values_only=True)]) for ws in wb]
    if e == "docx":
        import docx
        d = docx.Document(path)
        return [(f"table {i}", [[c.text.strip() for c in r.cells] for r in t.rows]) for i, t in enumerate(d.tables, 1)]
    if e in ("csv", "tsv"):
        raw = open(path, "rb").read()
        for enc in ("utf-8-sig", "cp1254"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        h = text.split("\n", 1)[0]
        return [("csv", [[c.strip() for c in r] for r in csv.reader(text.splitlines(), delimiter=max(";,\t", key=h.count))])]
    raise ValueError("read .xlsx, .docx, .csv; for a PDF make one of these first")


def find_head(rows, q=None, a=None):
    """(line of the headings, {what: column})"""
    best = (None, {}, 0)
    for i, r in enumerate(rows[:25]):
        m = {}
        for j, c in enumerate(r):
            f = c.strip().lower()
            if not f or len(f) > 80:
                continue
            for k, p in HEAD.items():
                if k not in m and re.search(p, f) and not (k == "answer" and re.search(HEAD["fit"], f)):
                    m[k] = j
                    break
        if q or a:
            for j, c in enumerate(r):
                if q and fold(c) == fold(q):
                    m["question"] = j
                if a and fold(c) == fold(a):
                    m["answer"] = j
        pts = ("question" in m) * 3 + ("answer" in m) * 2 + ("id" in m) + len(m) * 0.1
        if pts > best[2]:
            best = (i, m, pts)
    return best[0], best[1]


def col(j):
    s = ""
    j += 1
    while j:
        j, r = divmod(j - 1, 26)
        s = chr(65 + r) + s
    return s


def codes(h):
    """What the form wants to see for yes, partly and no, from the heading of its column."""
    f = h.replace(" ", "").upper()
    for y, p, n in (("E", "K", "H"), ("Y", "P", "N"), ("F", "P", "N"), ("C", "P", "N")):
        if f"{y}/{p}/{n}" in f or all(f"{x}(" in f for x in (y, p, n)):
            return {"yes": y, "partly": p, "no": n}
    return {"yes": "Evet", "partly": "Kısmen", "no": "Hayır"} if re.search("[İŞĞUÜÖÇ]|EVET|UYUM", f) and not re.search("COMPL|YES", f) else {"yes": "Yes", "partly": "Partly", "no": "No"}


def limit_of(s):
    m = re.search(r"(\d[\d.]*)\s*(karakter|character|kelime|word)", s or "", re.I)
    return f"{m.group(1).replace('.', '')} {'characters' if m.group(2).lower().startswith(('kar', 'char')) else 'words'}" if m else None


def read(path, sheet=None, q=None, a=None):
    out, notes = [], []
    for name, rows in grid(path):
        if sheet and name != sheet:
            continue
        i, m = find_head(rows, q, a)
        if i is None or "question" not in m:
            if rows:
                notes.append(f"'{name}': no column of questions found; give it with --question, or read it by eye")
            continue
        part, n = "", 0
        for k, r in enumerate(rows[i + 1:], i + 2):
            get = lambda w: r[m[w]] if w in m and m[w] < len(r) else ""
            text = get("question")
            if not any(r):
                continue
            only = [c for c in dict.fromkeys(r) if c]
            if len(only) == 1 or (not text and get("id")):
                part = only[0]
                continue
            if not text:
                continue
            if fold(text) == fold(part):
                continue
            n += 1
            kind = "yes/no" if re.search(r"(e/h|evet ?/ ?hayır|yes ?/ ?no|y/n|var mı|mıdır|midir|\bmi\?|\bmı\?)", (get("kind") + " " + text).lower()) else "file" if re.search(r"(ekleyiniz|ekte|belge(yi|sini)|attach|upload|kopyası|copy of)", text.lower()) else "text"
            out.append({"id": get("id") or f"{name}-{n}", "part": part, "place": f"{name}!{col(m['answer'])}{k}" if "answer" in m else f"{name}!row {k}", "question": text, "kind": kind, "limit": limit_of(get("limit") + " " + text) or limit_of(rows[i][m["answer"]] if "answer" in m else ""), "already_there": get("answer") or None, "must": fold(get("must")) in ("evet", "e", "yes", "y", "x", "zorunlu", "mandatory", "must") if "must" in m else bool(re.search(r"(zorunlu|şart|must |mandatory|eleme|knock)", " ".join(r).lower())), **({"fit_place": f"{name}!{col(m['fit'])}{k}", "codes": codes(rows[i][m["fit"]])} if "fit" in m else {})})
        notes.append(f"'{name}': headings in row {i + 1}, " + ", ".join(f"{w} = '{rows[i][j]}'" for w, j in m.items()))
    return {"questions": out, "count": len(out), "read_as": notes}


def match(Q, lib, top=2):
    rows = [dict(zip([fold(h) for h in lib[0]], r)) for r in lib[1:] if any(r)]
    g = lambda r, *k: next((r[x] for x in k if r.get(x)), "")
    L = [{"q": g(r, "question", "soru"), "a": g(r, "answer", "cevap"), "source": g(r, "source", "kaynak"), "until": g(r, "valid_until", "gecerlilik", "gecerli"), "scope": g(r, "scope", "kapsam", "izin")} for r in rows]
    S = [stems(x["q"]) for x in L]
    SA = [stems(x["a"]) for x in L]
    df = {}
    for s in S:
        for w in s:
            df[w] = df.get(w, 0) + 1
    w_ = lambda w: 1 / (1 + df.get(w, 0)) ** 0.5
    out = []
    for q in Q:
        s = stems(q["question"])
        sc = []
        for i, t in enumerate(S):
            b = s & t
            u = sum(map(w_, s | t)) or 1
            lo = min(sum(map(w_, s)), sum(map(w_, t))) or 1
            sc.append((0.6 * sum(map(w_, b)) / u + 0.4 * sum(map(w_, b)) / lo + 0.2 * sum(map(w_, s & SA[i])) / (sum(map(w_, s)) or 1), i))
        sc = sorted(sc, reverse=True)[:top]
        hits = [{"likeness": round(x, 2), "question": L[i]["q"], "answer": L[i]["a"], "source": L[i]["source"], "valid_until": L[i]["until"], "scope": L[i]["scope"], "warning": ("ran out " + L[i]["until"]) if day(L[i]["until"]) and day(L[i]["until"]) < dt.date.today() else None} for x, i in sc if x >= 0.22]
        out.append({"id": q["id"], "question": q["question"], "nearest": hits, "new": not hits})
    return {"questions": len(Q), "with_a_near_one": sum(not x["new"] for x in out), "new": [x["id"] for x in out if x["new"]], "matches": out, "note": "likeness is a count of shared words, not of meaning: read both questions before an old answer is used"}


def check(A, on, names):
    R = {k: [] for k in ("open", "too_long", "without_a_source", "run_out_on_the_day", "promises", "names_that_may_not_be_given", "ours_only_in_the_answer", "answered_in_two_ways", "says_yes_but_reads_otherwise")}
    seen = {}
    for a in A:
        t, i = (a.get("answer") or "").strip(), a.get("id")
        if a.get("fits") == "open" or not t:
            R["open"].append({"id": i, "owner": a.get("owner") or "NOBODY", "due": a.get("due"), "late": bool(day(a.get("due")) and day(a["due"]) > on)})
            continue
        m = re.match(r"(\d+)\s*(characters|words)", a.get("limit") or "")
        if m:
            n = len(t) if m.group(2) == "characters" else len(t.split())
            if n > int(m.group(1)):
                R["too_long"].append(f"{i}: {n} {m.group(2)}, allowed {m.group(1)}")
        if not a.get("source"):
            R["without_a_source"].append(i)
        d = day(a.get("valid_until"))
        if d and d < on:
            R["run_out_on_the_day"].append(f"{i}: {a.get('source')}, until {d}")
        p = sorted({x.group(0) for x in re.finditer(PROMISE, t.replace("I", "ı").lower() if re.search("[ığşİ]", t) else t.lower())})
        if p:
            R["promises"].append(f"{i}: {', '.join(p)}")
        for n in names:
            if fold(n) and re.search(r"\b" + re.escape(fold(n)), fold(t)):
                R["names_that_may_not_be_given"].append(f"{i}: {n}")
        if re.search(r"(iç not|hipotez|\[\[|soru s?\d|hypothesis|for us only|teyit edilmedi|tbd|xxx|doldurulacak)", t.lower()):
            R["ours_only_in_the_answer"].append(i)
        if a.get("fits") == "yes" and re.search(r"(henüz|planlan|yol harita|hedefliyoruz|devam ediyor|in progress|planned|roadmap|not yet|we intend|sürec(i|inde))", t.lower()):
            R["says_yes_but_reads_otherwise"].append(i)
        for o, (fits, s, txt) in seen.items():
            q = stems(a.get("question"))
            if q and s and len(q & s) / len(q | s) > 0.6 and (fits != a.get("fits") or ({x for x in re.findall(r"\d+[.,]?\d*", txt)} ^ {x for x in re.findall(r"\d+[.,]?\d*", t)})):
                R["answered_in_two_ways"].append(f"{o} and {i}")
        seen[i] = (a.get("fits"), stems(a.get("question")), t)
    F = {k: sum(a.get("fits") == k for a in A) for k in ("yes", "partly", "no", "open")}
    return {"answers": len(A), "fits": F, "by_owner": {o: sum((x["owner"] == o) for x in R["open"]) for o in {x["owner"] for x in R["open"]}}, **{k: v for k, v in R.items() if v}, "clean": not any(R.values())}


def fill(path, A, out):
    e, missing, done = path.lower().rsplit(".", 1)[-1], [], 0
    if e in ("xlsx", "xlsm"):
        import openpyxl
        from openpyxl.styles import Alignment
        wb = openpyxl.load_workbook(path)
        for a in A:
            m = re.fullmatch(r"(.+)!([A-Z]+)(\d+)", a.get("place") or "")
            f = re.fullmatch(r"(.+)!([A-Z]+)(\d+)", a.get("fit_place") or "")
            if f and a.get("fits") in ("yes", "partly", "no") and f.group(1) in wb.sheetnames:
                wb[f.group(1)][f.group(2) + f.group(3)].value = (a.get("codes") or {}).get(a["fits"], a["fits"])
            if not (a.get("answer") or "").strip():
                continue
            if not m or m.group(1) not in wb.sheetnames:
                missing.append(a.get("id"))
                continue
            c = wb[m.group(1)][m.group(2) + m.group(3)]
            if c.__class__.__name__ == "MergedCell":
                missing.append(a.get("id"))
                continue
            c.value = a["answer"]
            c.alignment = Alignment(wrap_text=True, vertical="top", horizontal=c.alignment.horizontal)
            done += 1
        wb.save(out)
    elif e == "docx":
        import docx
        d = docx.Document(path)
        for a in A:
            m = re.fullmatch(r"table (\d+)!([A-Z]+)(\d+)", a.get("place") or "")
            if not (a.get("answer") or "").strip():
                continue
            try:
                j = 0
                for ch in m.group(2):
                    j = j * 26 + ord(ch) - 64
                c = d.tables[int(m.group(1)) - 1].rows[int(m.group(3)) - 1].cells[j - 1]
                c.paragraphs[0].text = a["answer"]
                for p in c.paragraphs[1:]:
                    p.text = ""
                done += 1
            except (AttributeError, IndexError):
                missing.append(a.get("id"))
        d.save(out)
    else:
        raise ValueError("fill writes .xlsx and .docx")
    left = [a.get("id") for a in A if not (a.get("answer") or "").strip()]
    return {"file": out, "written": done, "no_place_found": missing, "left_empty": left}


def score(C):
    """criteria: [{"name","weight","must":bool,"ours":0..1 or null,"why"}]"""
    lost = [c["name"] for c in C if c.get("must") and c.get("ours") == 0]
    w = sum(c.get("weight", 0) for c in C)
    known = [c for c in C if c.get("ours") is not None]
    have = sum(c["weight"] * c["ours"] for c in known if c.get("weight"))
    openw = sum(c.get("weight", 0) for c in C if c.get("ours") is None)
    return {"weights_add_up_to": w, "must_haves_not_met": lost, "must_haves_open": [c["name"] for c in C if c.get("must") and c.get("ours") is None], "ours_now": round(have, 1), "at_best": round(have + openw, 1), "lost_for_good": round(w - have - openw, 1), "note": "ours is an estimate of how well the criterion is met; say whose"}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    J = lambda p: json.load(open(p, encoding="utf-8"))
    try:
        c = argv[0]
        if c == "read":
            r = read(argv[1], v("--sheet"), v("--question"), v("--answer"))
            if v("--out"):
                json.dump(r["questions"], open(v("--out"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        elif c == "match":
            r = match(J(argv[1]), grid(argv[2])[0][1], int(v("--top", 2)))
        elif c == "check":
            n = [x.strip() for x in open(v("--names"), encoding="utf-8")] if v("--names") else []
            r = check(J(argv[1]), day(v("--on")) or dt.date.today(), [x for x in n if x])
        elif c == "fill":
            r = fill(argv[1], J(argv[2]), v("--out"))
        elif c == "score":
            r = score(J(argv[1]))
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError, TypeError, ImportError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
