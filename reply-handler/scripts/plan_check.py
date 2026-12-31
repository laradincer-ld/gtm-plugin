#!/usr/bin/env python3
"""Check a joint business plan and measure its progress. Standard library only.

Usage
  plan_check.py check plan.json [--max-initiatives 7] [--max-per-owner 3]
        gaps and contradictions: a goal without a measure, baseline, target or owner; an initiative without a goal or
        an owner on both sides; "agreed" without who and when; dates on weekends and public holidays, outside the
        period, inside a blackout or after the contract ends; dependencies in the wrong order; who carries how many
        initiatives in each quarter; and the plan laid out by quarter
  plan_check.py progress plan.json --as-of 2027-04-15 [--tolerance 10]
        each goal's share of the way from baseline to target against the share of time gone, and the initiatives that
        are done, due in the next 30 days or overdue
  plan_check.py next-workday 2027-03-09 [--country TR]
        the date itself if it is a working day, otherwise the next one and the one before
  plan_check.py --example
        print an example plan.json

Dates are YYYY-MM-DD. Public holidays are built in for TR (moving holidays for 2026 and 2027 only) and GB (England and
Wales); add others under "holidays". The straight line between baseline and target is a reading aid, not a forecast.
"""
import datetime as dt, json, sys
from decimal import Decimal, ROUND_HALF_UP

EXAMPLE = {
    "customer": "Example Foods", "version": "0.1", "country": "TR",
    "period": {"start": "2027-01-18", "end": "2027-12-31"},
    "contract_end": "2027-06-30", "notice_days": 60,
    "holidays": [],
    "blackouts": [{"start": "2027-02-08", "end": "2027-03-11", "reason": "change freeze in Ramazan (customer)"}],
    "goals": [
        {"id": "G1", "name": "Daily delivery report before the morning shift", "priority": "P2", "metric": "minutes to run",
         "baseline": 120, "baseline_date": "2026-04-01", "baseline_status": "customer-stated", "baseline_source": "kick-off notes",
         "target": 15, "target_date": "2027-03-31", "current": 20, "current_date": "2026-11-28",
         "owner_customer": "Data team lead", "status": "agreed", "agreed_with": "Data team lead", "agreed_on": "2026-04-10"}],
    "initiatives": [
        {"id": "I1", "goal": "G1", "name": "Rebuild the last two report steps", "owner_customer": "Data team lead", "owner_us": "Technical account manager",
         "start": "2027-01-18", "end": "2027-03-15", "first_milestone": "2027-02-01", "depends_on": [], "status": "proposed"}],
    "meetings": [{"name": "Quarterly review", "date": "2027-04-14"}],
    "deadlines": [{"name": "Application owners named (customer)", "date": "2027-01-29"}],
}

BASELINE_STATUS = ("verified", "customer-stated", "estimated")
GOAL_STATUS = ("proposed", "agreed", "met", "later", "dropped", "internal")
# not in this period's plan: "later" is shown to the customer; "dropped" was in a version the customer saw and is in the
# change log; "internal" never reached the customer and never appears in anything they read
OUT = ("later", "dropped", "internal")
INIT_STATUS = ("proposed", "agreed", "in progress", "done", "later", "dropped", "internal")


def serves(i):
    """Goal numbers an initiative serves: "goal": "G1" or "goals": ["G1", "G2"], the main one first."""
    return i.get("goals") or ([i["goal"]] if i.get("goal") else [])
TR_MOVING = {  # first to last day; the half day before each is listed apart
    2026: [("2026-03-20", "2026-03-22", "Ramazan Bayramı"), ("2026-05-27", "2026-05-30", "Kurban Bayramı")],
    2027: [("2027-03-09", "2027-03-11", "Ramazan Bayramı"), ("2027-05-16", "2027-05-19", "Kurban Bayramı")],
}
TR_HALF = {"2026-03-19": "Ramazan Bayramı arifesi (half day)", "2026-05-26": "Kurban Bayramı arifesi (half day)",
           "2027-03-08": "Ramazan Bayramı arifesi (half day)"}
TR_FIXED = [(1, 1, "Yılbaşı"), (4, 23, "23 Nisan"), (5, 1, "1 Mayıs"), (5, 19, "19 Mayıs"), (7, 15, "15 Temmuz"), (8, 30, "30 Ağustos"), (10, 29, "29 Ekim")]


def r1(x):
    return float(Decimal(repr(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def day(s):
    return dt.date.fromisoformat(s)


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mo = (h + l - 7 * m + 114) // 31
    return dt.date(y, mo, (h + l - 7 * m + 114) % 31 + 1)


def holidays(country, years, extra=()):
    """{date: name} and warnings for years whose moving holidays are not known here."""
    out, warn = {}, []
    one = dt.timedelta(days=1)
    for y in sorted(years):
        if country == "TR":
            for mo, d, n in TR_FIXED:
                out[dt.date(y, mo, d)] = n
            if y in TR_MOVING:
                for a, b, n in TR_MOVING[y]:
                    k = day(a)
                    while k <= day(b):
                        out[k] = n
                        k += one
            else:
                warn.append(f"{y}: Ramazan and Kurban Bayramı dates are not built in; look them up and add them under \"holidays\"")
        elif country == "GB":
            def sub(d, n, taken=()):
                while d.weekday() >= 5 or d in taken:
                    d += one
                out[d] = n
                return d
            sub(dt.date(y, 1, 1), "New Year's Day")
            e = easter(y)
            out[e - 2 * one], out[e + one] = "Good Friday", "Easter Monday"
            k = dt.date(y, 5, 1)
            out[k + dt.timedelta(days=(7 - k.weekday()) % 7)] = "Early May bank holiday"
            for mo, n in ((5, "Spring bank holiday"), (8, "Summer bank holiday")):
                k = dt.date(y, mo, 31)
                out[k - dt.timedelta(days=k.weekday())] = n
            c = sub(dt.date(y, 12, 25), "Christmas Day")
            sub(dt.date(y, 12, 26), "Boxing Day", (c,))
        else:
            warn.append(f"no public holidays built in for {country}; add them under \"holidays\"")
            break
    for h in extra:
        d, n = (h, "holiday") if isinstance(h, str) else (h["date"], h.get("name", "holiday"))
        out[day(d)] = n
    return out, warn


def not_working(d, hol):
    if d in hol:
        return hol[d]
    if d.weekday() >= 5:
        return ("Saturday", "Sunday")[d.weekday() - 5]
    return None


OPEN_OWNER = ("tbd", "to be named", "to be confirmed", "belirlenmedi", "belirlenecek", "atanacak", "seçilecek", "?")


def last_workday(d, hol):
    while not_working(d, hol):
        d -= dt.timedelta(days=1)
    return d


def next_workday(d, hol):
    while not_working(d, hol):
        d += dt.timedelta(days=1)
    return d


def quarter(d):
    return f"{d.year}-Q{(d.month - 1) // 3 + 1}"


def quarters(a, b):
    out, y, q = [], a.year, (a.month - 1) // 3 + 1
    while (y, q) <= (b.year, (b.month - 1) // 3 + 1):
        out.append(f"{y}-Q{q}")
        y, q = (y + 1, 1) if q == 4 else (y, q + 1)
    return out


def calendar_of(p):
    a, b = day(p["period"]["start"]), day(p["period"]["end"])
    return holidays(p.get("country", "TR"), range(a.year, b.year + 1), p.get("holidays", []))


def check(p, max_init=7, max_owner=3):
    problems, warnings = [], []
    a, b = day(p["period"]["start"]), day(p["period"]["end"])
    if b < a:
        return {"problems": ["period: the end is before the start"]}
    hol, w = calendar_of(p)
    warnings += w
    end_c = day(p["contract_end"]) if p.get("contract_end") else None

    notice = None
    if end_c and p.get("notice_days"):
        n = end_c - dt.timedelta(days=p["notice_days"])
        hn, _ = holidays(p.get("country", "TR"), (n.year,), p.get("holidays", []))
        notice = {"contract_end": p["contract_end"], "notice_days": p["notice_days"], "last_day_for_notice": str(n), "last_working_day_for_notice": str(last_workday(n, hn))}

    others = []
    for c in p.get("contracts_to_end", []):  # the customer's contracts the plan closes (an old host, a rival tool)
        k = c.get("notice_days")
        n = day(c["end"]) - dt.timedelta(days=k or 90)
        hn, _ = holidays(p.get("country", "TR"), (n.year,), p.get("holidays", []))
        lw = str(last_workday(n, hn))
        others.append({"name": c["name"], "end": c["end"], "notice_days": k, "last_working_day_for_notice": lw if k else None})
        if not k:
            warnings.append(f"contract \"{c['name']}\" ends {c['end']}, notice period unknown: ask now; if it is 90 days the last working day is {lw}")

    def workday(tag, s, freeze=True, ident=None):
        d = day(s)
        why = not_working(d, hol)
        if why:
            problems.append(f"{tag} {s} is not a working day ({why}); next working day {next_workday(d, hol)}")
        elif s in TR_HALF and p.get("country", "TR") == "TR":
            warnings.append(f"{tag} {s} is a half day ({TR_HALF[s]})")
        for bl in p.get("blackouts", []) if freeze else []:
            if bl.get("applies_to") and ident not in bl["applies_to"]:  # a freeze of one team: list its initiatives
                continue
            if day(bl["start"]) <= d <= day(bl["end"]):
                warnings.append(f"{tag} {s} falls in a blackout: {bl.get('reason', '')}")

    goals = {g["id"]: g for g in p.get("goals", [])}
    if len(goals) != len(p.get("goals", [])):
        problems.append("two goals share a number")
    live_g = [g for g in goals.values() if g.get("status") not in OUT + ("met",)]
    joint = [g for g in live_g if not g.get("no_joint_work")]
    if not 1 <= len(joint) <= 4:
        warnings.append(f"{len(joint)} live goals with joint work; a plan holds two to four")
    for x in live_g + [i for i in p.get("initiatives", []) if i.get("status") not in OUT + ("done",)]:
        for k in ("owner_customer", "owner_us"):
            if x.get(k) and any(w in x[k].lower() for w in OPEN_OWNER):
                warnings.append(f"{x['id']}: {k} is still open (\"{x[k]}\"); naming it is a decision for the session, with a date")
    for g in goals.values():
        t = f"{g['id']} {g.get('name', '')}".strip()
        if g.get("status") not in GOAL_STATUS:
            problems.append(f"{t}: status must be one of {GOAL_STATUS}")
        if g.get("status") in OUT or g.get("no_joint_work"):
            continue
        for k, n in (("metric", "measure"), ("owner_customer", "owner on the customer's side")):
            if not g.get(k):
                problems.append(f"{t}: no {n}")
        if g.get("baseline") is None:
            (warnings if g.get("baseline_due") else problems).append(
                f"{t}: no baseline" + (f"; to be measured by {g['baseline_due']}" if g.get("baseline_due") else " and no date for measuring it (baseline_due)"))
        else:
            for k in ("baseline_date", "baseline_source"):
                if not g.get(k):
                    problems.append(f"{t}: baseline without {k.split('_')[1]}")
            if g.get("baseline_status") not in BASELINE_STATUS:
                problems.append(f"{t}: baseline_status must be one of {BASELINE_STATUS}")
        if g.get("target") is None or not g.get("target_date"):
            warnings.append(f"{t}: target or target date still open; the customer sets it in the session")
        if g.get("status") == "agreed" and not (g.get("agreed_with") and g.get("agreed_on")):
            problems.append(f"{t}: marked agreed without who agreed and when")

    inits = {i["id"]: i for i in p.get("initiatives", [])}
    if len(inits) != len(p.get("initiatives", [])):
        problems.append("two initiatives share a number")
    live = [i for i in inits.values() if i.get("status") not in OUT + ("done",)]
    if len(live) > max_init:
        problems.append(f"{len(live)} live initiatives; more than {max_init} is a wish list, choose or move some to later")
    for g in live_g:
        if not g.get("no_joint_work") and not any(g["id"] in serves(i) for i in inits.values() if i.get("status") not in OUT):
            problems.append(f"{g['id']}: no initiative serves this goal; add one, or mark it no_joint_work")
        elif not g.get("no_joint_work") and not any(g["id"] in serves(i) for i in live):
            warnings.append(f"{g['id']}: every initiative for this goal is done and the goal is not met; ask what closes the rest of the gap")
    load, by_q = {}, {q: {"starts": [], "ends": [], "meetings": []} for q in quarters(a, b)}
    for i in inits.values():
        t = f"{i['id']} {i.get('name', '')}".strip()
        if i.get("status") not in INIT_STATUS:
            problems.append(f"{t}: status must be one of {INIT_STATUS}")
        if i.get("status") in OUT + ("done",):
            continue
        if not serves(i) or any(k not in goals for k in serves(i)):
            problems.append(f"{t}: serves no goal in the plan")
        elif all(goals[k].get("status") in OUT + ("met",) for k in serves(i)):
            problems.append(f"{t}: its goal {serves(i)[0]} is {goals[serves(i)[0]]['status']}")
        for k, n in (("owner_customer", "owner on the customer's side"), ("owner_us", "owner on our side")):
            if not i.get(k):
                problems.append(f"{t}: no {n}")
        if i.get("status") in ("agreed", "in progress") and not (i.get("agreed_with") and i.get("agreed_on")):
            problems.append(f"{t}: marked {i['status']} without who agreed and when")
        if not i.get("start") or not i.get("end"):
            warnings.append(f"{t}: start or end still open")
            continue
        s, e = day(i["start"]), day(i["end"])
        if e < s:
            problems.append(f"{t}: ends before it starts")
            continue
        if s < a and i.get("status") != "in progress" or e > b:
            problems.append(f"{t}: {i['start']} to {i['end']} is outside the plan's period")
        # in_production false: desk work a freeze does not stop; production_from: desk work until that date
        def hits(x):
            return i.get("in_production", True) and not (i.get("production_from") and day(x) < day(i["production_from"]))
        workday(f"{t}: start", i["start"], hits(i["start"]), i["id"])
        workday(f"{t}: end", i["end"], hits(i["end"]), i["id"])
        if i.get("production_from"):
            workday(f"{t}: first production change", i["production_from"], True, i["id"])
        for m in i.get("milestones", []):
            workday(f"{t}: {m['name']}", m["date"], hits(m["date"]), i["id"])
            if not s <= day(m["date"]) <= e:
                problems.append(f"{t}: milestone \"{m['name']}\" {m['date']} is outside its own dates")
        if i.get("first_milestone"):
            workday(f"{t}: first milestone", i["first_milestone"], hits(i["first_milestone"]), i["id"])
            if not s <= day(i["first_milestone"]) <= e:
                problems.append(f"{t}: the first milestone is outside its own dates")
            elif (day(i["first_milestone"]) - s).days > 45:
                warnings.append(f"{t}: first milestone {(day(i['first_milestone']) - s).days} days after the start; bring one within 45 days")
        else:
            warnings.append(f"{t}: no first milestone")
        if end_c and e > end_c:
            warnings.append(f"{t}: runs past the contract end ({p['contract_end']}); the plan says it depends on the term continuing")
        gd = goals.get((serves(i) or [None])[0], {}).get("target_date")
        if gd and e <= day(gd) and (day(gd) - e).days < 14:
            warnings.append(f"{t}: ends {(day(gd) - e).days} days before its goal's date ({gd}); there is no time to see the effect")
        for k in i.get("depends_on", []):
            if k not in inits:
                problems.append(f"{t}: depends on {k}, which is not in the plan")
            elif inits[k].get("status") in OUT:
                problems.append(f"{t}: depends on {k}, which is {inits[k]['status']}")
            elif inits[k].get("status") != "done" and inits[k].get("end") and day(inits[k]["end"]) > s:
                problems.append(f"{t}: starts {i['start']} but depends on {k}, which ends {inits[k]['end']}")
        for q in quarters(max(s, a), min(e, b)):
            for side in ("owner_customer", "owner_us", "team_customer", "team_us"):  # a team shared by several owners
                if i.get(side):
                    load.setdefault((side, i[side]), {}).setdefault(q, []).append(i["id"])
        if quarter(s) in by_q:
            by_q[quarter(s)]["starts"].append(i["id"])
        if quarter(e) in by_q:
            by_q[quarter(e)]["ends"].append(i["id"])
    for m in p.get("meetings", []):
        workday(f"meeting \"{m['name']}\"", m["date"], False)
        if quarter(day(m["date"])) in by_q:
            by_q[quarter(day(m["date"]))]["meetings"].append(f"{m['date']} {m['name']}")
    for m in p.get("deadlines", []):
        workday(f"deadline \"{m['name']}\"", m["date"], False)
    for (side, who), qs in load.items():
        for q, ids in qs.items():
            if len(ids) > max_owner:
                problems.append(f"{who} ({'customer' if side.endswith('customer') else 'us'}) carries {len(ids)} initiatives in {q}: {', '.join(ids)}")
    return {"problems": problems, "warnings": warnings, "notice": notice, "contracts_to_end": others, "by_quarter": by_q,
            "load": [{"side": "customer" if s.endswith("customer") else "us", "owner": o, "initiatives_by_quarter": q} for (s, o), q in load.items()],
            "counts": {"goals_live": len(live_g), "goals_agreed": sum(g.get("status") == "agreed" and not g.get("still_open") for g in live_g),
                       "initiatives_live": len(live), "initiatives_agreed": sum(i.get("status") in ("agreed", "in progress") and not i.get("still_open") for i in live),
                       "agreed_in_part": [f"{x['id']}: {x['still_open']}" for x in live_g + live if x.get("still_open")]}}


def progress(p, as_of, tolerance=10.0):
    t0 = day(as_of)
    rows = []
    for g in p.get("goals", []):
        if g.get("status") in OUT:
            continue
        row = {"id": g["id"], "goal": g.get("name"), "metric": g.get("metric"), "baseline": g.get("baseline"), "target": g.get("target"),
               "current": g.get("current"), "measured_on": g.get("current_date"), "current_source": g.get("current_source")}
        b, t, c = g.get("baseline"), g.get("target"), g.get("current")
        if b is None or t is None or c is None or b == t or not g.get("baseline_date") or not g.get("target_date"):
            need = (("baseline", b), ("baseline date", g.get("baseline_date")), ("target", t), ("target date", g.get("target_date")), ("current value", c))
            gaps = [n for n, v in need if v in (None, "")]
            row["reading"] = "cannot be measured: " + (", ".join(gaps) + " missing" if gaps else "baseline equals target")
            rows.append(row)
            continue
        m = day(g["current_date"]) if g.get("current_date") else t0
        path = 100 * (c - b) / (t - b)
        time = 100 * (min(m, day(g["target_date"])) - day(g["baseline_date"])).days / max(1, (day(g["target_date"]) - day(g["baseline_date"])).days)
        row.update(share_of_the_way_pct=r1(path), share_of_time_at_measurement_pct=r1(time), still_to_go=r1(t - c))
        if path >= 100:
            row["reading"] = "met"
        elif path < 0:
            row["reading"] = "moving the wrong way"
        elif t0 > day(g["target_date"]):
            row["reading"] = "past its date, not met"
        elif path + tolerance < time:
            row["reading"] = "behind"
        else:
            row["reading"] = "on pace"
        if (t0 - m).days > 90:
            row["stale"] = f"measured {(t0 - m).days} days before {as_of}; measure again before calling it a result"
        rows.append(row)
    soon, late, done, running, blocked = [], [], [], [], []
    for i in p.get("initiatives", []):
        if i.get("status") in OUT:
            continue
        label = f"{i['id']} {i.get('name', '')}".strip()
        if i.get("status") == "done":
            a, e = i.get("actual_end"), i.get("end")
            if a and e:
                n = (day(a) - day(e)).days
                label += f": finished {a}, " + (f"{n} days after the plan" if n > 0 else "on time" if n == 0 else f"{-n} days early")
            done.append(label)
        elif i.get("blocked_by"):
            blocked.append(f"{label}: {i['blocked_by']}" + (f"; was due {i['end']}" if i.get("end") and day(i["end"]) < t0 else ""))
        elif i.get("end") and day(i["end"]) < t0:
            late.append(f"{label}: due {i['end']}, {(t0 - day(i['end'])).days} days late")
        elif i.get("end") and (day(i["end"]) - t0).days <= 30:
            soon.append(f"{label}: due {i['end']}")
        elif i.get("start") and day(i["start"]) < t0 and i.get("status") in ("proposed", "agreed"):
            late.append(f"{label}: should have started {i['start']}, status {i['status']}")
        elif i.get("status") == "in progress":
            running.append(label)
    return {"as_of": as_of, "goals": rows, "initiatives": {"done": done, "overdue": late, "blocked": blocked, "due_in_30_days": soon, "running": running},
            "how_to_read": f"share of the way = (current - baseline) / (target - baseline); share of time = days from the baseline date to the measurement over days to the target date; behind = more than {tolerance:g} points under the time share. A straight line is a reading aid, not a forecast."}


def opt(args, name, default):
    if name in args:
        i = args.index(name)
        v = args[i + 1]
        del args[i:i + 2]
        return v
    return default


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    cmd, args = argv[0], list(argv[1:])
    if cmd == "next-workday":
        c = opt(args, "--country", "TR")
        d = day(args[0])
        hol, w = holidays(c, (d.year - 1, d.year, d.year + 1))
        print(json.dumps({"date": args[0], "not_working": not_working(d, hol), "weekday": d.strftime("%A"), "next_workday": str(next_workday(d, hol)),
                          "workday_before": str(last_workday(d, hol)),
                          "warnings": [x for x in w if x.startswith(str(d.year)) or "no public" in x]}, ensure_ascii=False))
        return 0
    if cmd == "check":
        mi, mo = int(opt(args, "--max-initiatives", 7)), int(opt(args, "--max-per-owner", 3))
        res = check(json.load(open(args[0], encoding="utf-8")), mi, mo)
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 1 if res["problems"] else 0
    if cmd == "progress":
        ao, tol = opt(args, "--as-of", None), float(opt(args, "--tolerance", 10))
        if not ao:
            print("progress needs --as-of YYYY-MM-DD")
            return 2
        print(json.dumps(progress(json.load(open(args[0], encoding="utf-8")), ao, tol), ensure_ascii=False, indent=1))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
