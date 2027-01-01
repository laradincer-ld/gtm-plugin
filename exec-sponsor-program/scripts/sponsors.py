#!/usr/bin/env python3
"""Which of our executives looks after which account, and who has gone quiet. Standard library only.

Usage
  sponsors.py match ACCOUNTS.csv EXECS.csv [--on 2027-01-18] [--hours 3] [--price-window 120]
        a proposal: each account with the executive who fits best and why, the second best, those who get nobody, and warnings
        ACCOUNTS: account, value, level (1 = top of the company, 2 = head of a division, 3 = head of a department), topics, sector,
                  language, renewal, knows (an executive of ours they know already), not (executives who must not)
        EXECS:    name, level, topics, sectors, languages, hours_per_quarter, has (accounts looked after already), decides_price (yes/no)
        several values in one cell are separated by / or ,
  sponsors.py look  LOG.csv --on 2027-04-01 [--every 90]
        LOG: account, executive, day, what, promise, by, done (yes/no), next
        per account: last contact, promises kept, open and late, next day agreed; per executive: how many, how quiet
Hours are those one account takes an executive in a quarter: one talk, preparing it, one message (default 3).
"""
import csv, datetime as dt, json, re, sys

COL = {"account": r"(hesap|account|musteri|firma|customer)", "value": r"(ciro|value|arr|gelir|revenue|tutar|yillik)", "level": r"(seviye|level|kademe)", "topics": r"(konu|topic|alan|oncelik)", "sectors": r"(sektor|sector|industr)", "language": r"(dil|lang)", "renewal": r"(yenileme|renew)", "knows": r"(tanidigi|tanir|knows|mevcut bag|tie)", "not": r"(olmasin|^not$|haric|must not|conflict|cakis)", "name": r"(yonetici|ad\b|^ad|name|exec)", "hours": r"(saat|hours|zaman)", "has": r"(ustunde|^has|mevcut hesap|already|bakiyor)", "price": r"(fiyat|indirim|price|discount)"}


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
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if k} for r in csv.DictReader(t.splitlines(), delimiter=max(";,\t", key=h.count))]


def get(r, k, *more):
    for w in (k, *more):
        for c in r:
            if fold(c) == w:
                return r[c]
    for w in (k, *more):
        for c in r:
            if w in COL and re.search(COL[w], fold(c)):
                return r[c]
    return ""


many = lambda s: [x.strip() for x in re.split(r"[/,;]", s or "") if x.strip()]
yes = lambda s: fold(s) in ("evet", "yes", "e", "y", "x", "1", "true", "tamam", "ok")


def money(s):
    d = re.sub(r"[^\d]", "", (s or "").split(",")[0] if re.search(r",\d{1,2}$", s or "") else s or "")
    return int(d) if d else 0


def date(s):
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)", s or "")
    if m:
        return dt.date(*map(int, m.groups()))
    m = re.match(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", s or "")
    return dt.date(int(m[3]), int(m[2]), int(m[1])) if m else None


def fit(a, e):
    """(points, reasons, what forbids it)"""
    w, p = [], 0
    if fold(e["name"]) in map(fold, a["not"]):
        return -99, [], "not wanted or a conflict"
    if a["language"] and e["languages"] and not set(map(fold, a["language"])) & set(map(fold, e["languages"])):
        return -99, [], "no common language"
    if a["level"] and e["level"] and e["level"] > a["level"] + 1:
        return -99, [], "two levels below the other side"
    if fold(e["name"]) in map(fold, a["knows"]):
        p += 5
        w.append("they know each other")
    t = [x for x in a["topics"] if any(fold(x) in fold(y) or fold(y) in fold(x) for y in e["topics"])]
    if t:
        p += min(3 * len(t), 6)
        w.append("subject: " + ", ".join(t))
    if a["level"] and e["level"]:
        if e["level"] <= a["level"]:
            p += 2
            w.append("same level or above")
        else:
            w.append("one level below")
    if any(fold(s) in map(fold, e["sectors"]) for s in a["sectors"]):
        p += 1
        w.append("knows the sector")
    return p, w, None


def match(A, E, on, hours, window):
    acc = [{"account": get(r, "account"), "value": money(get(r, "value")), "level": int(re.sub(r"\D", "", get(r, "level")) or 0), "topics": many(get(r, "topics")), "sectors": many(get(r, "sectors")), "language": many(get(r, "language")), "renewal": date(get(r, "renewal")), "knows": many(get(r, "knows")), "not": many(get(r, "not"))} for r in A]
    ex = [{"name": get(r, "name"), "level": int(re.sub(r"\D", "", get(r, "level")) or 0), "topics": many(get(r, "topics")), "sectors": many(get(r, "sectors")), "languages": many(get(r, "language")), "hours": float(re.sub(r"[^\d.]", "", get(r, "hours")) or 0), "has": many(get(r, "has")), "price": yes(get(r, "price"))} for r in E]
    for e in ex:
        e["room"] = max(0, int(e["hours"] // hours) - len([h for h in e["has"] if fold(h) not in {fold(a["account"]) for a in acc}]))
    F = {(a["account"], e["name"]): fit(a, e) for a in acc for e in ex}
    near = lambda a, e: bool(a["renewal"] and e["price"] and 0 <= (a["renewal"] - on).days <= window)
    F = {(a["account"], e["name"]): (lambda f: (f[0] - 3, f[1], f[2]) if near(a, e) and f[0] > -99 else f)(F[(a["account"], e["name"])]) for a in acc for e in ex}
    top = max((a["value"] for a in acc), default=1) or 1
    gain = lambda a, e: F[(a["account"], e["name"])][0] + 2 * a["value"] / top if e else 0
    got, use = {}, {e["name"]: [] for e in ex}
    for a in sorted(acc, key=lambda a: -a["value"]):
        c = sorted((e for e in ex if F[(a["account"], e["name"])][0] > 0 and len(use[e["name"]]) < e["room"]), key=lambda e: (-F[(a["account"], e["name"])][0], len(use[e["name"]]) / max(e["room"], 1)))
        if c:
            got[a["account"]] = c[0]
            use[c[0]["name"]].append(a["account"])
    byn = {a["account"]: a for a in acc}
    better = True
    while better:                                  # swaps and moves until none helps
        better = False
        for a in acc:
            x = got.get(a["account"])
            for e in ex:
                if e is x or F[(a["account"], e["name"])][0] <= 0:
                    continue
                if len(use[e["name"]]) < e["room"] and gain(a, e) > gain(a, x) + 1e-9:
                    if x:
                        use[x["name"]].remove(a["account"])
                    got[a["account"]] = e
                    use[e["name"]].append(a["account"])
                    x = e
                    better = True
                    continue
                for o in list(use[e["name"]]):
                    b = byn[o]
                    old = gain(a, x) + gain(b, e)
                    new = gain(a, e) + (gain(b, x) if x and F[(o, x["name"])][0] > 0 else 0)
                    if new > old + 1e-9:
                        use[e["name"]].remove(o)
                        use[e["name"]].append(a["account"])
                        if x:
                            use[x["name"]].remove(a["account"])
                        if x and F[(o, x["name"])][0] > 0:
                            got[o] = x
                            use[x["name"]].append(o)
                        else:
                            got.pop(o, None)
                        got[a["account"]] = e
                        x = e
                        better = True
                        break
    out = []
    for a in sorted(acc, key=lambda a: -a["value"]):
        e = got.get(a["account"])
        r = sorted(((F[(a["account"], y["name"])][0], y["name"]) for y in ex if y is not e and F[(a["account"], y["name"])][0] > 0), reverse=True)
        w = []
        if e and near(a, e):
            w.append(f"renewal in {(a['renewal'] - on).days} days and this executive decides about prices: the customer will use the talk for it. Another one, or a clear line before the first talk")
        if e and "they know each other" not in F[(a["account"], e["name"])][1] and not any(x.startswith("subject") for x in F[(a["account"], e["name"])][1]):
            w.append("no common subject: what would they talk about?")
        out.append({"account": a["account"], "value": a["value"], "executive": e["name"] if e else None, "why": F[(a["account"], e["name"])][1] if e else None, "second": r[0][1] if r else None, **({"warning": w} if w else {})} if e else {"account": a["account"], "value": a["value"], "executive": None, "because": "nobody has time" if r else "; ".join(sorted({F[(a["account"], y["name"])][2] or "no common subject or level" for y in ex})), "would_fit": r[0][1] if r else None})
    return {"proposal": out, "load": {e["name"]: f"{len(use[e['name']])} new, {len(e['has'])} before, room for {int(e['hours'] // hours)}" for e in ex}, "without": [x["account"] for x in out if not x["executive"]]}


def look(L, on, every):
    A = {}
    for r in L:
        A.setdefault(get(r, "account"), []).append(r)
    rows, ex = [], {}
    for a, R in A.items():
        D = [date(get(r, "day", "gun", "tarih")) for r in R]
        past = [d for d in D if d and d <= on]
        last = max(past) if past else None
        prom = [(get(r, "promise", "soz"), date(get(r, "by", "ne zamana")), yes(get(r, "done", "yapildi")), get(r, "executive", "name")) for r in R if get(r, "promise", "soz")]
        nxt = [d for d in (date(get(r, "next", "sonraki")) for r in R) if d and d >= on]
        e = next((get(r, "executive", "name") for r in reversed(R) if get(r, "executive", "name")), "")
        late = [f"{p} (by {b})" for p, b, ok, _ in prom if not ok and b and b < on]
        q = (on - last).days if last else None
        x = {"account": a, "executive": e, "last_contact": last.isoformat() if last else None, "days_ago": q, "quiet": q is None or q > every, "promises": len(prom), "kept": sum(ok for _, _, ok, _ in prom), "late": late, "open": [f"{p} (by {b or 'no day'})" for p, b, ok, _ in prom if not ok and not (b and b < on)], "next": min(nxt).isoformat() if nxt else None}
        rows.append(x)
        y = ex.setdefault(e, {"accounts": 0, "quiet": 0, "late_promises": 0})
        y["accounts"] += 1
        y["quiet"] += x["quiet"]
        y["late_promises"] += len(late)
    rows.sort(key=lambda x: (-len(x["late"]), -(x["days_ago"] or 9999)))
    return {"on": on.isoformat(), "accounts": rows, "executives": ex}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    on = date(v("--on")) or dt.date.today()
    try:
        if argv[0] == "match":
            r = match(table(argv[1]), table(argv[2]), on, float(v("--hours", 3)), int(v("--price-window", 120)))
        elif argv[0] == "look":
            r = look(table(argv[1]), on, int(v("--every", 90)))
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
