#!/usr/bin/env python3
"""Times of an incident, what the service level says, a look at a message before it goes to a customer, and a rescue plan against the
renewal date. Standard library; uses plan_check.py (calendar) beside it.

Usage
  incident.py times EVENTS.csv [--rhythm 60]
        EVENTS: time (2027-01-14 09:40, all in one time zone), what, kind (start, noticed, told, update, fixed, confirmed, other), source
        in order; how long until noticed, told, fixed; the longest silence towards the customer; what is missing or stands in the wrong order
  incident.py sla --month 2027-01 --target 99.9 --down 95 [--not-counted 20] [--table '[[99.0, 10], [95.0, 25]]'] [--hours 24x7|MINUTES]
        reached, allowed and used minutes; the step of the contract's table it falls under (the contract's owner decides, not this script)
  incident.py message FILE [--cause known|unknown] [--names names.txt] [--max 170]
        what does not belong into it: a cause nobody knows yet, blame, promises, liability, inner names, words that make it small;
        what is missing: what is affected, since when, what we do, when they hear from us again
  incident.py rescue PLAN.json --on 2027-01-18
        PLAN: {"renewal": "2027-06-30", "notice": "2027-03-31", "country": "TR", "measures": [{"what", "now", "target", "by", "ours",
        "theirs", "source", "confirmed"}], "steps": [{"what", "by", "ours", "theirs"}]}
        measures without a value of today, without an owner on both sides or too late to count before the notice; days that are no working
        days; a step that waits for nobody; who carries how much
"""
import csv, datetime as dt, json, re, sys
import plan_check as pc

KIND = {"start": r"(basla|start|began)", "noticed": r"(fark|notic|detect|alarm|tespit)", "told": r"(ilk bilgi|told|bildir|ilk mesaj|first message)", "update": r"(guncel|update|ara bilgi)", "fixed": r"(duzel|fixed|cozul|resolv|acildi)", "confirmed": r"(onay|confirm|dogrula)"}
BAD = [("a cause is named, and it is not known yet", r"(nedeni(?!(ni)? (henüz|bil|araştır|hâlâ|ne olursa))|sebebi(?!(ni)? (henüz|bil|araştır|hâlâ))|kaynaklan|kaynaklı|yüzünden|due to|caused by|because of|root cause was|root cause is)", "unknown"),
       ("somebody is blamed", r"(tedarikçimizin hatası|üçüncü taraf|sizin tarafınız|ekibinizin|kullanıcı hatası|your team|your side|third.?party|vendor'?s fault|google|microsoft|amazon|azure)", None),
       ("a promise", r"(bir daha (asla|olmayacak|yaşanmayacak)|garanti|kesinlikle|söz veriyoruz|taahhüt|never happen again|guarantee|we promise|ensure (that )?this)", None),
       ("liability, credit or money", r"(tazmin|telafi bedeli|kredi (vereceğiz|tanımla|uygula)|iade|indirim|sorumluluğu(nu)? (kabul|üstlen)|compensat|refund|credit|liab|discount)", None),
       ("words that make it small", r"(küçük bir|ufak|kısa süreli|sadece birkaç|minor|brief|small issue|only a few|slight|hiccup)", None),
       ("empty words", r"(anlayışınız için teşekkür|yaşanan aksaklıktan dolayı|any inconvenience|sabrınız için|thank you for your patience|understanding)", None)]
NEED = [("what is affected", r"(etkilen|kullanılam|erişilem|çalışmıyor|çalışmad|gönderilem|açılmıyor|yavaş|affect|unavailable|not working|cannot|could not|couldn't|down|failed|slow)"),
        ("since when", r"(\d{1,2}[:.]\d{2}|since|itibar|beri)"),
        ("what we do", r"(çalış|inceli|geri al|yeniden|yönlendir|kontrol|working|investigat|restor|rolled|switch|moved|checking)"),
        ("when they hear from us again", r"(bir sonraki|tekrar yaz|bilgi vere|yazaca|arayaca|next update|update you|write again|call you|by \d|en geç)")]


def fold(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().replace("ı", "i").translate(str.maketrans("şğüöçâîû", "sguocaiu")).strip()


def span(m):
    m = int(round(m))
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def times(path, rhythm):
    raw = open(path, encoding="utf-8-sig").read()
    h = raw.split("\n", 1)[0]
    E, bad = [], []
    for i, r in enumerate(csv.DictReader(raw.splitlines(), delimiter=max(";,\t", key=h.count)), 2):
        v = [x.strip() for x in r.values() if isinstance(x, str)]
        k = {fold(a): (b or "").strip() for a, b in r.items() if a}
        m = re.search(r"(\d{4})-(\d\d)-(\d\d)[ T](\d{1,2})[:.](\d\d)", " ".join(v)) or None
        if m:
            t = dt.datetime(*map(int, m.groups()))
        else:
            m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})[ ,]+(\d{1,2})[:.](\d\d)", " ".join(v))
            if not m:
                bad.append(f"line {i}: no time")
                continue
            t = dt.datetime(int(m[3]), int(m[2]), int(m[1]), int(m[4]), int(m[5]))
        g = lambda *n: next((k[x] for x in n if k.get(x)), "")
        kd = fold(g("kind", "tur", "tip"))
        kd = next((a for a, p in KIND.items() if kd == a or (kd and re.search(p, kd))), "other")
        E.append({"time": t, "what": g("what", "ne oldu", "olay", "ne"), "kind": kd, "source": g("source", "kaynak")})
    order = [e["time"] for e in E]
    E.sort(key=lambda e: e["time"])
    f = lambda k, last=False: next((e["time"] for e in (reversed(E) if last else E) if e["kind"] == k), None)
    s, n, t, x, c = f("start"), f("noticed"), f("told"), f("fixed", True), f("confirmed", True)
    d = lambda a, b: span((b - a).total_seconds() / 60) if a and b else None
    talk = [e["time"] for e in E if e["kind"] in ("told", "update") or (e["kind"] in ("fixed", "confirmed") and re.search(r"(musteri|yazdik|bildir|customer|told|wrote|mail)", fold(e["what"])))]
    ends = talk + ([c or x] if (c or x) and (not talk or (c or x) > talk[-1]) else [])
    gaps = [((b - a).total_seconds() / 60, a, b) for a, b in zip(ends, ends[1:])]
    g = max(gaps) if gaps else None
    miss = [k for k, v in (("start", s), ("noticed", n), ("told", t), ("fixed", x)) if not v]
    wrong = [w for w, a, b in (("noticed before it began", s, n), ("fixed before it was noticed", n, x)) if a and b and b < a]
    return {"in_order": [f"{e['time']:%d.%m. %H:%M} {e['kind']}: {e['what']}" + (f" [{e['source']}]" if e["source"] else " [no source]") for e in E],
            "until_noticed": d(s, n), "from_noticed_to_told": d(n, t), "from_start_to_told": d(s, t), "down": d(s, x), "down_minutes": int((x - s).total_seconds() / 60) if s and x else None, "until_confirmed": d(s, c),
            "longest_silence": {"length": span(g[0]), "from": f"{g[1]:%H:%M}", "to": f"{g[2]:%H:%M}", "longer_than_agreed": g[0] > rhythm} if g else None,
            "missing": miss, "wrong_order": wrong, "not_in_order_in_the_file": order != sorted(order), "unreadable": bad, "without_a_source": sum(not e["source"] for e in E)}


def sla(month, target, down, out, tab, hours):
    y, m = map(int, month.split("-"))
    days = ((dt.date(y + m // 12, m % 12 + 1, 1)) - dt.date(y, m, 1)).days
    total = days * 1440 if hours == "24x7" else float(hours)
    c = max(0, down - out)
    reached = 100 * (total - c) / total
    allowed = total * (100 - target) / 100
    step = None
    for lim, pct in sorted(tab or [], key=lambda x: x[0]):
        if reached < lim:
            step = {"below": lim, "table_says_percent": pct}
            break
    return {"minutes_in_the_month": total, "counted": c, "reached_percent": round(reached, 3), "target_percent": target, "allowed_minutes": round(allowed, 1), "met": c <= allowed, "over_by_minutes": round(max(0, c - allowed), 1), "step_in_the_table": step, "note": "how downtime is measured and what is not counted stands in the contract; whether anything is paid is decided by its owner"}


def message(path, cause, names, mx):
    t = open(path, encoding="utf-8-sig").read()
    low = t.replace("İ", "i").replace("I", "ı").lower() if re.search("[ığşçöüİ]", t) else t.lower()
    no = [{"what": w, "words": sorted({x.group(0) for x in re.finditer(p, low)})} for w, p, only in BAD if (only is None or cause == only) and re.search(p, low)]
    n = [x for x in names if x and re.search(r"\b" + re.escape(fold(x)), fold(t))]
    if n:
        no.append({"what": "inner names or people", "words": n})
    w = len(t.split())
    return {"words": w, "too_long": w > mx, "does_not_belong": no, "missing": [a for a, p in NEED if not re.search(p, low)], "ok": not no and w <= mx and all(re.search(p, low) for _, p in NEED)}


def rescue(P, on):
    D = lambda s: dt.date.fromisoformat(s) if s else None
    ren, note = D(P.get("renewal")), D(P.get("notice"))
    end = note or ren
    ds = [D(x.get("by")) for x in P.get("measures", []) + P.get("steps", []) if x.get("by")]
    hol, warn = pc.holidays(P.get("country", "TR"), {d.year for d in ds + [on]}, P.get("holidays", ()))
    F, load = [], {}
    for m in P.get("measures", []):
        n, b = m.get("what", "?"), D(m.get("by"))
        for k, w in (("now", "no value of today"), ("target", "no target"), ("source", "nobody knows where the figure comes from"), ("ours", "nobody on our side"), ("theirs", "nobody on their side"), ("by", "no day")):
            if m.get(k) in (None, ""):
                F.append(f"{n}: {w}")
        if m.get("now") not in (None, "") and m.get("now") == m.get("target"):
            F.append(f"{n}: the target is the value of today")
        if not m.get("confirmed"):
            F.append(f"{n}: the customer has not said yet that this is what counts")
        if b and end and (end - b).days < 14:
            F.append(f"{n}: seen on {b}, {'after' if b > end else f'{(end - b).days} days before'} {'the last day to give notice' if note else 'the renewal'} ({end}): too late to change a decision")
    for s in P.get("steps", []) + P.get("measures", []):
        b = D(s.get("by"))
        if b and pc.not_working(b, hol):
            F.append(f"{s.get('what')}: {b} is no working day ({pc.not_working(b, hol)})")
        if b and b < on:
            F.append(f"{s.get('what')}: {b} is past")
    for s in P.get("steps", []):
        if not s.get("ours") and not s.get("theirs"):
            F.append(f"{s.get('what')}: nobody does it")
        if not s.get("by"):
            F.append(f"{s.get('what')}: no day")
        if s.get("ours"):
            load[s["ours"]] = load.get(s["ours"], 0) + 1
    first = min((D(s["by"]) for s in P.get("steps", []) if s.get("by")), default=None)
    if first and (first - on).days > 7:
        F.append(f"the first step is on {first}: the customer sees nothing for {(first - on).days} days")
    return {"days_until_notice": (note - on).days if note else None, "days_until_renewal": (ren - on).days if ren else None, "to_put_right": F, "steps_for": load, "calendar": warn, "ok": not F}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    try:
        if argv[0] == "times":
            r = times(argv[1], int(v("--rhythm", 60)))
        elif argv[0] == "sla":
            r = sla(v("--month"), float(v("--target")), float(v("--down")), float(v("--not-counted", 0)), json.loads(v("--table", "[]")), v("--hours", "24x7"))
        elif argv[0] == "message":
            r = message(argv[1], v("--cause", "unknown"), [x.strip() for x in open(v("--names"), encoding="utf-8")] if v("--names") else [], int(v("--max", 170)))
        elif argv[0] == "rescue":
            r = rescue(json.load(open(argv[1], encoding="utf-8")), dt.date.fromisoformat(v("--on")) if v("--on") else dt.date.today())
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError, TypeError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
