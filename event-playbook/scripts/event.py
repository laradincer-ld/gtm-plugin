#!/usr/bin/env python3
"""Dates, people and the sorting of contacts for an event (fair, own evening, webinar, a stand at somebody else's conference).
Standard library; uses plan_check.py (calendar) and spec.py (rules, tables) beside it.

Usage
  event.py calendar --day 2027-02-11 [--days 1] --kind fair|own|webinar [--country TR] [--today 2027-01-04]
        what has to be done by when, counted back from the day and forward from it, on working days; what is too late already
  event.py staff  PLAN.json
        how many conversations the people on the stand can hold, hours with too few of them, and what the goal needs
        PLAN: {"days": [{"day": "2027-02-11", "from": "10:00", "to": "18:00"}], "people": [{"name": "Ece", "day": "2027-02-11",
        "from": "10:00", "to": "14:00"}], "at_least": 2, "talk_minutes": 12, "busy_share": 0.5, "goal_talks": 60}
  event.py sort   CONTACTS.csv RULES.json TEAM.json --day 2027-02-11 [--crm COMPANIES.csv] [--optout LIST.csv] [--country TR] [--out DIR] [--lang tr|en]
        each contact once, in a group with the reason, with an owner and a working day; who is left out and why; whether the team can
        do it in the time promised
        RULES: {"name": "Ad Soyad", "company": "Firma", "mail": "E-posta", "note": "Not",
                "out": [rule + "why"], "points": [rule + "points", "why"],
                "groups": [{"name": "...", "from": 6, "within_days": 1}, ...]}          (rules as in spec.py; highest group first)
        TEAM: [{"name": "Ece", "per_day": 8, "off": ["2027-02-12"], "takes": {"field": "İl", "values": ["İzmir"]}}]
        COMPANIES: name, domain, owner, status (customer or not), open deal yes/no; the columns are guessed
"""
import csv, datetime as dt, json, os, re, sys
import plan_check as pc
import spec

LEGAL = r"\b(a ?s|as|ltd|sti|limited|sirketi|anonim|san|tic|sanayi|ticaret|ve|inc|gmbh|plc|llc|co|dis|ith|ihr|paz)\b"
STEPS = {
    "fair": [(-60, "goal in conversations, list of the companies we want to meet"), (-45, "people on the stand, travel, what they show"), (-30, "invitations to the stand: customers, open deals, the list"), (-14, "calls to the twenty most important, times fixed"), (-7, "half an hour with everybody on the stand: questions, capture card, roles"), (-2, "form or cards tested without network, list on paper"), (0, "the day; ten minutes at the end of it over the notes"), (1, "sorted, each contact has an owner; those who want to talk hear from us"), (3, "everybody who asked for something has it"), (10, "the rest has one message"), (30, "first look: conversations held"), (60, "second look: opportunities; do we go again?")],
    "own": [(-42, "goal, subject, speaker, room"), (-35, "first invitations, personal ones first"), (-21, "second round; customers asked who would bring somebody"), (-14, "calls to those we want there and who have not answered"), (-7, "reminder; who sits beside whom; half an hour with the team"), (-1, "short reminder with place and time; name list on paper"), (0, "the day; ten minutes at the end of it over the notes"), (1, "thanks; those who want to talk hear from us"), (3, "everybody who asked for something has it; those who did not come hear from us"), (10, "the rest has one message"), (30, "first look: conversations held"), (60, "second look: opportunities")],
    "webinar": [(-28, "subject, speaker, page for registration"), (-21, "first invitations"), (-10, "second round, other opening"), (-3, "rehearsal with sound, questions prepared, somebody reads the chat"), (-1, "reminder"), (0, "one hour before: reminder; the webinar"), (1, "recording; questions answered; those who want to talk hear from us"), (3, "those who did not come: recording, one question"), (10, "the rest has one message"), (30, "first look: conversations held"), (60, "second look: opportunities")]}
T = {"left out": "listede yok", "asked not to be written to": "yazılmasını istememiş", "twice": "iki kez", "customer": "müşteri", "open deal": "açık fırsat", "already known": "bizde kayıtlı"}


def firm(s):
    s = re.sub(r"[^a-z0-9 ]", " ", spec.fold(s).replace(".", " "))
    return re.sub(r"\s+", " ", re.sub(LEGAL, " ", s)).strip() or s.strip()


def dom(m):
    d = spec.fold(m).split("@")[-1].replace("www.", "").strip("/ ")
    return d if "." in d and d not in spec.FREE else ""


def calendar(day, days, kind, country, today):
    d0 = dt.date.fromisoformat(day)
    end = d0 + dt.timedelta(days=days - 1)
    hol, warn = pc.holidays(country, {d0.year - 1, d0.year, d0.year + 1})
    out = []
    for n, what in STEPS[kind]:
        d = (d0 if n <= 0 else end) + dt.timedelta(days=n)
        w = d if n == 0 else pc.last_workday(d, hol) if n < 0 else pc.next_workday(d, hol)
        out.append({"day": w.isoformat(), "what": what, **({"late": True} if today and w < today else {})})
    return {"event": [d0.isoformat(), end.isoformat()], "steps": out, "too_late": sum(bool(x.get("late")) for x in out), "calendar": [w for w in warn if str(d0.year) in w or country not in ("TR", "GB")]}


def mins(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def staff(P):
    tot, thin = 0, []
    for D in P["days"]:
        a, b = mins(D["from"]), mins(D["to"])
        L = [(mins(p["from"]), mins(p["to"])) for p in P["people"] if p["day"] == D["day"]]
        for x, y in L:
            w = max(0, min(y, b) - max(x, a))
            tot += w - 30 * (w // 300)
        h = a
        while h < b:
            n = sum(x <= h and y >= min(h + 60, b) for x, y in L)
            if n < P.get("at_least", 2):
                thin.append(f"{D['day']} {h // 60:02d}:{h % 60:02d}: {n} on the stand")
            h += 60
    t = P.get("talk_minutes", 12) + 3
    can = int(tot * P.get("busy_share", 0.5) / t)
    g = P.get("goal_talks")
    r = {"hours_on_the_stand": round(tot / 60, 1), "conversations_possible": can, "how": f"{P.get('talk_minutes', 12)} minutes and 3 for the note; busy {P.get('busy_share', 0.5):.0%} of the time; half an hour break after five hours. Both are assumptions: correct them with the last event", "too_few_people": thin}
    if g:
        r["goal"] = g
        r["goal_reached"] = can >= g
        if can < g:
            r["hours_needed"] = round(g * t / P.get("busy_share", 0.5) / 60, 1)
    return r


def guess(row, pats):
    for k in row:
        if any(re.search(p, spec.fold(k)) for p in pats):
            return k
    return None


def sort(C, R, team, day, crm, opt, country, lang):
    co = R.get("company", "Firma")
    g = lambda r, k: spec.column(r, R[k]) if R.get(k) else ""
    hol, warn = pc.holidays(country, {dt.date.fromisoformat(day).year, dt.date.fromisoformat(day).year + 1})
    byd, byn, left, seen, keep = {}, {}, [], {}, []
    if crm:
        h = crm[0]
        kn, kd, ko, ks, kp = guess(h, [r"^(firma|sirket|company|hesap|account|ad\b|name)"]), guess(h, [r"domain", r"alan adi", r"web"]), guess(h, [r"sahip", r"owner"]), guess(h, [r"durum", r"status", r"tip", r"type"]), guess(h, [r"acik", r"open"])
        for r in crm:
            x = {"name": r.get(kn, ""), "owner": r.get(ko, "") if ko else "", "customer": bool(ks and re.search(r"(musteri|customer)", spec.fold(r[ks])) and not re.search(r"(eski|aday|former|potansiyel|prospect)", spec.fold(r[ks]))), "deal": bool(kp and spec.fold(r[kp]) not in ("", "0", "hayir", "no", "yok"))}
            if kd and dom("x@" + r[kd].replace("https://", "").replace("http://", "")):
                byd[dom("x@" + r[kd].replace("https://", "").replace("http://", ""))] = x
            byn.setdefault(firm(x["name"]), x)
    O = {spec.fold(v) for r in opt or [] for v in r.values() if "@" in v or re.fullmatch(r"[\w-]+(\.[\w-]+)+", v.strip())}
    today = dt.date.fromisoformat(day)
    for i, r in enumerate(C, 2):
        who, comp, mail, note = g(r, "name"), spec.column(r, co), g(r, "mail"), g(r, "note")
        x = {"line": i, "name": who, "company": comp, "mail": mail, "note": note, "row": r}
        rule = next((q for q in R.get("out", []) if spec.holds(q, r, today, {})), None)
        if rule:
            left.append((x, rule["why"]))
            continue
        if spec.fold(mail) in O or (dom(mail) and dom(mail) in O):
            left.append((x, "asked not to be written to"))
            continue
        k = spec.fold(mail) or (spec.fold(who), firm(comp))
        k2 = (spec.fold(who), firm(comp)) if who and comp else k
        old = seen.get(k) or seen.get(k2)
        if old:
            if note and note not in old["note"]:
                old["note"] = (old["note"] + " / " + note).strip(" /")
                old["row"] = {**old["row"], **({R["note"]: old["note"]} if R.get("note") else {})}
            for a, b in r.items():
                if b and not old["row"].get(a):
                    old["row"][a] = b
            left.append((x, f"twice: line {old['line']}"))
            continue
        seen[k] = seen[k2] = x
        keep.append(x)
    for x in keep:
        a = byd.get(dom(x["mail"])) or byn.get(firm(x["company"]))
        x["known"] = a
        P = [(q["points"], q["why"]) for q in R.get("points", []) if spec.holds(q, x["row"], today, {})]
        x["points"], x["why"] = sum(p for p, _ in P), [w for p, w in P if p]
        x["group"] = next((G for G in R["groups"] if x["points"] >= G["from"]), R["groups"][-1])
        x["status"] = "customer" if a and a["customer"] else "open deal" if a and a["deal"] else "already known" if a else ""
    keep.sort(key=lambda x: (R["groups"].index(x["group"]), -x["points"], x["line"]))
    load, late, free = {}, [], {}
    first = pc.next_workday(today + dt.timedelta(days=1), hol)
    off = {t["name"]: set(t.get("off", [])) for t in team}
    for x in keep:
        owner = x["known"]["owner"] if x["known"] and x["known"]["owner"] else None
        if not owner:
            fit = [t for t in team if not t.get("only_known") and (not t.get("takes") or spec.fold(spec.column(x["row"], t["takes"]["field"])) in {spec.fold(v) for v in t["takes"]["values"]})] or [t for t in team if not t.get("only_known")] or team
            owner = min(fit, key=lambda t: (sum(load.get(t["name"], {}).values()) / max(t.get("per_day", 8), 1)))["name"]
        cap = next((t.get("per_day", 8) for t in team if spec.fold(t["name"]) == spec.fold(owner)), 8)
        d = first
        while pc.not_working(d, hol) or d.isoformat() in off.get(owner, ()) or load.setdefault(owner, {}).get(d, 0) >= cap:
            d += dt.timedelta(days=1)
        load[owner][d] = load[owner].get(d, 0) + 1
        x["owner"], x["due"] = owner, d
        lim, n = today, 0
        while n < x["group"]["within_days"]:
            lim = pc.next_workday(lim + dt.timedelta(days=1), hol)
            n += 1
        if d > lim:
            late.append(f"{x['company']} ({x['group']['name']}): {d}, promised until {lim}")
    return {"rows": keep, "left": left, "late": late, "load": {k: {d.isoformat(): n for d, n in sorted(v.items())} for k, v in load.items()}, "calendar": [w for w in warn if any(str(x["due"].year) in w for x in keep)]}


def write(S, out, lang):
    os.makedirs(out, exist_ok=True)
    tr = lang == "tr"
    p = os.path.join(out, "fuar-sonrasi-liste.csv" if tr else "after-the-event.csv")
    st = lambda s: T.get(s, s) if tr else s
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";" if tr else ",")
        w.writerow(["Sıra", "Grup", "Ad soyad", "Firma", "E-posta", "Sahip", "İlk temas günü", "Neden", "Not", "Bizdeki durumu"] if tr else ["No", "Group", "Name", "Company", "E-mail", "Owner", "First contact on", "Why", "Note", "With us"])
        for i, x in enumerate(S["rows"], 1):
            w.writerow([i, x["group"]["name"], x["name"], x["company"], x["mail"], x["owner"], x["due"].isoformat(), ", ".join(x["why"]), x["note"], st(x["status"])])
    return p


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    try:
        if argv[0] == "calendar":
            r = calendar(v("--day"), int(v("--days", 1)), v("--kind", "fair"), v("--country", "TR"), dt.date.fromisoformat(v("--today")) if v("--today") else None)
        elif argv[0] == "staff":
            r = staff(json.load(open(argv[1], encoding="utf-8")))
        elif argv[0] == "sort":
            S = sort(spec.table(argv[1]), json.load(open(argv[2], encoding="utf-8")), json.load(open(argv[3], encoding="utf-8")), v("--day"), spec.table(v("--crm")) if v("--crm") else None, spec.table(v("--optout")) if v("--optout") else None, v("--country", "TR"), v("--lang", "tr"))
            G = {}
            for x in S["rows"]:
                G[x["group"]["name"]] = G.get(x["group"]["name"], 0) + 1
            r = {"contacts": len(S["rows"]) + len(S["left"]), "to_be_contacted": len(S["rows"]), "groups": G, "left_out": [f"line {x['line']} {x['name']}, {x['company']}: {w}" for x, w in S["left"]], "known": [f"{x['company']}: {x['status']}, {x['known']['owner']}" for x in S["rows"] if x["known"]], "later_than_promised": S["late"], "load": S["load"], "calendar": S["calendar"],
                 "list": [f"{x['group']['name']} | {x['name']}, {x['company']} | {x['owner']} {x['due']} | {x['points']}: {', '.join(x['why'])}" for x in S["rows"]]}
            if v("--out"):
                r = {"file": write(S, v("--out"), v("--lang", "tr")), **r}
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError, TypeError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
