#!/usr/bin/env python3
"""The arithmetic of a pipeline campaign: can the goal be reached, who may be contacted, what did it bring.
Standard library only. Public holidays come from plan_check.py next to this file.

Usage
  campaign.py plan plan.json             the funnel per channel in a low, expected and high case; the goal against it; the
                                         accounts it would take; which rate matters most; working days, capacity, meeting
                                         slots, cost, wins needed to pay it back, and when results can be read
  campaign.py audience audience.json     cleans a target list: duplicates, customers, open deals, opt-outs, accounts outside
                                         the rules; writes the clean and the removed list; sets a holdout group aside
  campaign.py results results.json       each step against the plan with its range; where the funnel broke; what was already
                                         moving before the campaign; channels compared; campaign against holdout
  campaign.py size 0.033 0.066           accounts needed in each of two groups to see the first rate against the second
  campaign.py --example plan|audience|results

plan.json: "past_pace": {"accounts": 160, "weeks": 13} on a channel sets what was really done last time against what this plan
asks for. "days_to_goal" is the usual time from first touch to the goal's stage: touches after the goal's date minus these days
come too late. deal.cycle_days runs from the end of the campaign, or from the goal's date with "cycle_from": "opportunity".
"lang": "tr" writes weekdays in Turkish. Channels share the same accounts unless "own_accounts": true is set on a channel; then its results are added.
"meeting_step" names the step that takes a meeting slot (default "meeting"). A test needs "base_rate" and "accounts"; "hoped_rate"
only when there is one.
audience.json: "lang": "tr" writes the reasons in Turkish; "mark": [{"file", "label", "account", "domain", "only_if"}] keeps an account
and writes the label next to it (a deal lost before, a past customer); "order_by": [{"column", "first": ["Energy", "Finance"]},
{"column", "desc": true}] puts the list in calling order; "add_columns": ["first_touch", "channel"] adds empty columns to fill in later. With "tr" the files are separated by semicolons, as Turkish Excel expects ("delimiter" overrides).
results.json: "plan" holds the planned rate of each step per channel; "changes": [{"date", "what"}] cuts each channel into
accounts first touched before and after that day; "balance_by": ["sector"] shows whether the groups are alike.

A rate is {"k": 34, "n": 210} (our own counts; the 80% range becomes low and high) or {"low", "expected", "high"} as
fractions, always with "status" (measured, reported, assumption) and "source". Nothing is assumed for a missing rate.
"""
import csv, datetime as dt, hashlib, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

CASES = ("low", "expected", "high")
STATUS = ("measured", "reported", "assumption")
EX_PLAN = {
    "today": "2027-01-05", "country": "TR", "currency": "USD", "start": "2027-01-18", "end": "2027-02-26",
    "goal": {"stage": "opportunity", "count": 6, "by": "2027-03-31"}, "accounts_available": 120, "holdout_accounts": 0,
    "channels": [
        {"name": "Webinar", "accounts": 120, "steps": [
            {"to": "registered", "rate": {"k": 34, "n": 210, "status": "measured", "source": "webinar, October 2026"}},
            {"to": "attended", "rate": {"k": 13, "n": 34, "status": "measured", "source": "webinar, October 2026"}},
            {"to": "meeting", "rate": {"low": 0.15, "expected": 0.3, "high": 0.4, "status": "assumption", "source": "our guess"}},
            {"to": "opportunity", "rate": {"low": 0.3, "expected": 0.5, "high": 0.6, "status": "assumption", "source": "our guess"}}],
         "cost": 3000, "cost_status": "quote", "units": 240, "units_per_day": 40, "days_per_week": 5, "owner": "BDR"}],
    "meeting_slots_per_week": 4, "budget": 5000,
    "deal": {"value": 57600, "win_rate": {"k": 8, "n": 14, "status": "measured", "source": "CRM Q1-Q3"}, "cycle_days": 90, "margin_pct": None},
    "event": "2027-02-17", "calendar": [{"name": "Invitation", "workdays_before_event": 15, "owner": "Marketing"}, {"name": "Follow-up calls", "workdays_after_event": 1, "owner": "BDR"}],
    "test": {"what": "two subject lines", "base_rate": 0.16, "hoped_rate": 0.24, "accounts": 120},
}
EX_AUD = {
    "list": "targets.csv", "account": "company", "domain": "domain", "contact": "email", "owner": "owner",
    "exclude": [{"file": "opt-outs.csv", "reason": "opted out", "account": "company", "domain": "domain", "contact": "email"},
                {"file": "customers.csv", "reason": "existing customer", "account": "company", "domain": "domain"},
                {"file": "open-deals.csv", "reason": "open deal", "account": "company", "domain": "domain", "only_if": {"column": "status", "in": ["open"]}}],
    "rules": [{"column": "employees", "min": 200, "max": 5000}, {"column": "sector", "in": ["Finance", "Energy"]}],
    "count_by": ["sector"], "holdout_pct": 0, "name": "SOC webinar February 2027", "out": "clean.csv", "removed": "removed.csv",
}
EX_RES = {
    "as_of": "2027-03-31", "goal_stage": "opportunity", "cycle_days": 60,
    "accounts": {"file": "campaign-accounts.csv", "account": "company", "channel": "channel", "group": "group", "holdout": "holdout",
                 "first_touch": "invited_on", "stages": [["invited", "invited_on"], ["replied", "replied_on"], ["meeting", "met_on"], ["opportunity", "opp_created_on"]], "amount": "amount"},
    "country": "TR", "changes": [{"date": "2027-02-10", "what": "new subject line"}], "balance_by": ["sector"],
    "plan": {"E-mail": {"replied": 0.08, "meeting": 0.5, "opportunity": 0.4}}, "goal": 8, "costs": {"E-mail": 500, "LinkedIn ads": 4000},
}


def r(x, n=2):
    return None if x is None else round(x + 0.0, n)


def wilson(k, n, z=1.96):
    """Range for a rate k of n: 1.96 for 95%, 1.2816 for 80%."""
    if not n:
        return (None, None)
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


# ---------- plan ----------
def rate_of(x, where, errs):
    if not isinstance(x, dict):
        errs.append(f"{where}: a rate is {{\"k\", \"n\"}} or {{\"low\", \"expected\", \"high\"}} with status and source")
        return None
    if x.get("status") not in STATUS:
        errs.append(f"{where}: status is measured, reported or assumption")
    if not x.get("source"):
        errs.append(f"{where}: source missing")
    if "k" in x:
        if not (isinstance(x.get("n"), (int, float)) and x["n"] > 0 and 0 <= x["k"] <= x["n"]):
            errs.append(f"{where}: k of n, with 0 <= k <= n and n above 0")
            return None
        lo, hi = wilson(x["k"], x["n"], 1.2816)
        return {"low": lo, "expected": x["k"] / x["n"], "high": hi}
    if any(not isinstance(x.get(c), (int, float)) for c in CASES) or not 0 <= x["low"] <= x["expected"] <= x["high"] <= 1:
        errs.append(f"{where}: low <= expected <= high, as fractions between 0 and 1")
        return None
    return {c: float(x[c]) for c in CASES}


def workdays(a, b, hol, per_week=5):
    n, d = 0, a
    while d <= b:
        n += not pc.not_working(d, hol)
        d += dt.timedelta(days=1)
    return n * per_week / 5


def end_of(p):
    return max([pc.day(p["end"])] + [pc.day(c["end"]) for c in p["channels"] if c.get("end")])


def move(d, n, hol):
    """n working days after d (before it when n is negative)."""
    one = dt.timedelta(days=1 if n > 0 else -1)
    while n:
        d += one
        if not pc.not_working(d, hol):
            n -= 1 if n > 0 else -1
    return d


def sample(p1, p2):
    """Accounts per group to see p1 against p2 with 80% power at the 5% level."""
    m = (p1 + p2) / 2
    return math.ceil((1.96 * math.sqrt(2 * m * (1 - m)) + 0.8416 * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p1 - p2) ** 2)


def plan(p):
    errs, flags, notes = [], [], []
    goal = p.get("goal") or {}
    if not goal.get("stage"):
        errs.append("goal: stage is needed (count and by when there is a target)")
    for k in ("start", "end"):
        if not p.get(k):
            errs.append(f"{k} (YYYY-MM-DD) missing")
    if not p.get("channels"):
        errs.append("give at least one channel")
    rates = {}
    for c in p.get("channels", []):
        if not isinstance(c.get("accounts"), int):
            errs.append(f"{c.get('name')}: accounts (how many it reaches) missing")
        if not c.get("steps") or c["steps"][-1]["to"] != goal.get("stage"):
            errs.append(f"{c.get('name')}: the steps have to end at the goal's stage ({goal.get('stage')})")
        rates[c.get("name")] = [rate_of(s.get("rate"), f"{c.get('name')} / {s.get('to')}", errs) for s in c.get("steps", [])]
    deal = p.get("deal") or {}
    win = rate_of(deal["win_rate"], "deal / win_rate", errs) if deal.get("win_rate") else None
    if errs:
        return {"errors": errs}
    a, b = pc.day(p["start"]), pc.day(p["end"])
    hol, warn = pc.holidays(p.get("country", "TR"), range(a.year, max(b, pc.day(goal["by"]) if goal.get("by") else b).year + 1), p.get("holidays", []))
    notes += warn
    avail = p.get("accounts_available")
    chans, per_acc = [], {c: [] for c in CASES}
    for c in p["channels"]:
        R, n = rates[c["name"]], c["accounts"]
        if avail is not None and n > avail - p.get("holdout_accounts", 0):
            flags.append(f"{c['name']}: {n} accounts planned, {avail - p.get('holdout_accounts', 0)} are on the clean list after the holdout")
        out = {"name": c["name"], "accounts": n, "cases": {}}
        for case in CASES:
            x, row = n, {}
            for s, q in zip(c["steps"], R):
                x *= q[case]
                row[s["to"]] = r(x, 1)
            out["cases"][case] = row
            per_acc[case].append((n, x / n if n else 0, bool(c.get("own_accounts"))))
        whole = math.prod(q["expected"] for q in R)
        out["accounts_for_one_" + goal["stage"]] = math.ceil(r(1 / whole, 6)) if whole else None
        out["not_measured"] = [s["to"] for s in c["steps"] if s["rate"]["status"] != "measured"]
        small = [f"{s['to']} ({s['rate']['k']} of {s['rate']['n']})" for s in c["steps"] if "k" in s["rate"] and (s["rate"]["n"] < 30 or s["rate"]["k"] < 5)]
        if small:
            out["thin_counts"] = small
        if c.get("cost") is not None:
            out["cost"] = c["cost"]
            out[f"cost_per_{goal['stage']}_expected"] = r(c["cost"] / (whole * n)) if whole and n else None
            x, buys = n, {}
            for s, q in zip(c["steps"], R):
                x *= q["expected"]
                buys[s["to"]] = {"expected": r(x, 1), "cost_each": r(c["cost"] / x) if x else None}
            out["what_the_money_buys"] = buys
        if c.get("units") and c.get("units_per_day"):
            need = math.ceil(c["units"] / c["units_per_day"])
            have = workdays(pc.day(c.get("start", p["start"])), pc.day(c.get("end", p["end"])), hol, c.get("days_per_week", 5))
            out["work"] = {"owner": c.get("owner"), "days_needed": need, "days_there_are": r(have, 1), "fits": need <= have}
            if n:
                each = c["units"] / n
                out["work"]["accounts_reachable_in_its_days"] = math.floor(have * c["units_per_day"] / each + 1e-9)
                a0 = pc.day(p["today"]) if p.get("today") else a
                last = pc.day(goal["by"]) if goal.get("by") else end_of(p)
                if p.get("days_to_goal"):
                    last = pc.last_workday(last - dt.timedelta(days=p["days_to_goal"]), hol)
                    out["work"]["last_useful_day"] = str(last)
                out["work"]["accounts_reachable_from_today_to_the_goal_date"] = math.floor(workdays(a0, last, hol, c.get("days_per_week", 5)) * c["units_per_day"] / each + 1e-9)
                idle = workdays(a0, pc.day(c.get("start", p["start"])) - dt.timedelta(days=1), hol, c.get("days_per_week", 5))
                if idle >= 3:
                    out["work"]["unused_days_before_it_starts"] = r(idle, 1)
            pp = c.get("past_pace")
            if pp and have and n:
                asked, was = n / (have / c.get("days_per_week", 5)), pp["accounts"] / pp["weeks"]
                out["work"]["accounts_a_week"] = {"this_plan": r(asked, 1), "last_time": r(was, 1), "accounts_at_last_time_s_pace": math.floor(was * have / c.get("days_per_week", 5) + 1e-9)}
                if asked > was * 1.1:
                    flags.append(f"{c['name']}: {r(asked, 1)} accounts a week, last time it was {r(was, 1)}; at that pace {out['work']['accounts_a_week']['accounts_at_last_time_s_pace']} of the {n} are reached. Plan with the old pace, or say what makes it faster")
            if need > have:
                flags.append(f"{c['name']}: {c['units']} units at {c['units_per_day']} a day take {need} days; {c.get('owner') or 'the owner'} has {r(have, 1)}")
        chans.append(out)
    # channels that reach the same accounts are not added up, an account becomes one opportunity; "own_accounts" are added
    raw = {}
    shared = [n for n, _, own in per_acc["expected"] if not own]
    top = max(shared, default=0)
    reach = top + sum(n for n, _, own in per_acc["expected"] if own)
    for case in CASES:
        miss = math.prod(1 - q * n / top for n, q, own in per_acc[case] if not own and top)
        raw[case] = top * (1 - miss) + sum(n * q for n, q, own in per_acc[case] if own)
    total = {c: r(v, 1) for c, v in raw.items()}
    if len(shared) > 1:
        notes.append("channels that reach the same accounts are not added up; the total assumes one channel does not change the other")
    exp = raw["expected"]
    aim = goal.get("count")
    g = {"goal": goal, "total": total}
    if reach:
        g["per_100_accounts"] = {c: r(100 * raw[c] / reach, 2) for c in CASES}
    if aim:
        g.update({"in_reach": {c: raw[c] >= aim for c in CASES}, "gap_expected": r(aim - exp, 1)})
    if exp and aim:
        g["accounts_needed_at_expected_rates"] = math.ceil(r(goal["count"] * reach / exp, 6))
        if avail is not None:
            g["accounts_available"] = avail
    if aim and raw["high"] < aim:
        flags.append(f"the goal is out of reach even in the high case: {total['high']} against {goal['count']}")
    elif aim and exp < aim:
        flags.append(f"the goal is reached only above the expected case: {total['expected']} expected against {goal['count']}")
    # which rate matters most: each one alone from expected to low and to high
    sens = []
    for c in p["channels"]:
        R = rates[c["name"]]
        base = c["accounts"] * math.prod(q["expected"] for q in R)
        for s, q in zip(c["steps"], R):
            if q["expected"]:
                sens.append({"channel": c["name"], "rate": s["to"], "status": s["rate"]["status"], "from": r(base * q["low"] / q["expected"], 1), "to": r(base * q["high"] / q["expected"], 1)})
    sens.sort(key=lambda x: x["from"] - x["to"])
    res = {"goal": g, "channels": chans, "most_sensitive": sens[:3]}
    end = end_of(p)
    if p.get("meeting_slots_per_week"):
        weeks = workdays(a, max(end, pc.day(goal["by"])) if goal.get("by") else end, hol) / 5
        slots = p["meeting_slots_per_week"] * weeks
        ms = p.get("meeting_step", "meeting")
        if not any(ms in ch["cases"]["expected"] for ch in chans):
            notes.append(f"meeting slots not checked: no step is called {ms!r}; name it in \"meeting_step\"")
        def joined(case):
            miss, own = 1.0, 0.0
            for c in p["channels"]:
                to = [s["to"] for s in c["steps"]]
                if ms in to:
                    q = math.prod(v[case] for v in rates[c["name"]][:to.index(ms) + 1])
                    if c.get("own_accounts"):
                        own += c["accounts"] * q
                    else:
                        miss *= 1 - q * c["accounts"] / top
            return r(top * (1 - miss) + own, 1)
        m = {case: joined(case) for case in CASES}
        res["meetings"] = {"expected_and_high": [m["expected"], m["high"]], "low": m["low"], "slots": r(slots, 1), "fits": m["high"] <= slots}
        if m["high"] > slots:
            flags.append(f"{m['high']} meetings in the high case, {r(slots, 1)} slots: follow-up would wait")
    cost = [c.get("cost") for c in p["channels"]]
    if any(x is not None for x in cost):
        tot = sum(x or 0 for x in cost)
        money = {"currency": p.get("currency"), "cost": tot}
        if None in cost:
            money["cost_missing_for"] = [c["name"] for c in p["channels"] if c.get("cost") is None]
            notes.append("no overall cost per result: " + ", ".join(money["cost_missing_for"]) + " has no cost entered, so its results would look free; use each channel's own figure")
        else:
            money["cost_per_" + goal["stage"]] = {c: r(tot / raw[c]) if raw[c] else None for c in CASES}
        if p.get("budget") is not None:
            money["over_budget_by"] = r(max(0, tot - p["budget"]))
            if tot > p["budget"]:
                flags.append(f"cost {tot} is over the budget of {p['budget']}")
        if deal.get("value"):
            mg = deal.get("margin_pct")
            money["wins_to_pay_it_back"] = r(tot / (deal["value"] * (mg / 100 if mg else 1)), 2)
            money["counted_on"] = f"{mg}% margin" if mg else "revenue, not margin: no margin was given"
            if win and goal["stage"] != "won":
                money["wins_from_expected_result"] = {c: r(exp * win[c], 1) for c in CASES}
        res["money"] = money
    if goal.get("by"):
        by = pc.day(goal["by"])
        if by < end:
            flags.append(f"the goal's date {by} is before the campaign ends ({end})")
        if deal.get("cycle_days"):
            ready = (max(by, end) if deal.get("cycle_from") == "opportunity" else end) + dt.timedelta(days=deal["cycle_days"])
            res["readable"] = {"wins_settle_by": str(ready), "goal_date": str(by)}
            if goal["stage"] == "won" and ready > by:
                flags.append(f"wins from the last touches come around {ready}, after the goal's date {by}: set the goal on an earlier stage")
    # calendar
    wd = lambda d: ("Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar")[d.weekday()] if p.get("lang") == "tr" else d.strftime("%A")
    ev = pc.day(p["event"]) if p.get("event") else None
    today = pc.day(p["today"]) if p.get("today") else None
    if ev:
        why = pc.not_working(ev, hol) or pc.TR_HALF.get(str(ev)) if p.get("country", "TR") == "TR" else pc.not_working(ev, hol)
        res["event"] = {"date": str(ev), "weekday": wd(ev), "problem": why}
        near = sorted({n for d, n in hol.items() if 0 < abs((d - ev).days) <= 3})
        if why:
            flags.append(f"the event is on {ev}: {why}")
        fast = [pc.day(v[0][0]) for v in pc.TR_MOVING.values()] if p.get("country", "TR") == "TR" else []
        if any(0 < (d - ev).days <= 29 for d in fast):
            res["event"]["note"] = "in Ramazan: not at lunch time, not late in the afternoon"
        if near and not why:
            flags.append(f"the event is within three days of {', '.join(near)}: people may be away")
    cal = []
    for c in p.get("calendar", []):
        if c.get("date"):
            d = pc.day(c["date"])
        elif ev and "workdays_before_event" in c:
            d = move(ev, -c["workdays_before_event"], hol)
        elif ev and "workdays_after_event" in c:
            d = move(ev, c["workdays_after_event"], hol)
        else:
            return {"errors": [f"calendar / {c.get('name')}: date, or workdays_before_event / workdays_after_event with an event"]}
        x = {"name": c["name"], "date": str(d), "weekday": wd(d), "owner": c.get("owner")}
        bad = pc.not_working(d, hol)
        if bad:
            x["problem"] = bad
        if today and d < today:
            x["problem"] = "in the past"
        if x.get("problem"):
            flags.append(f"{c['name']} on {d}: {x['problem']}")
        if not c.get("owner"):
            x["owner"] = "nobody named"
        cal.append(x)
    if cal:
        res["calendar"] = sorted(cal, key=lambda x: x["date"])
    t = p.get("test")
    if t:
        n = sample(t["base_rate"], t["hoped_rate"]) if t.get("hoped_rate") else None
        half = t["accounts"] // 2
        seen = next((x / 1000 for x in range(int(t["base_rate"] * 1000) + 1, 1000) if sample(t["base_rate"], x / 1000) <= half), None)
        res["test"] = {"what": t.get("what"), "accounts_needed_per_group": n, "accounts_there_are_per_group": half, "can_be_read": half >= n if n else None,
                       "smallest_rate_that_could_be_seen": seen, "formula": "two groups, 80% power, 5% level"}
        if n and half < n:
            flags.append(f"test '{t.get('what')}': needs {n} accounts in each group, there are {half}; run it as a choice, not as a test")
    ass = sorted({f"{c['name']}: {s['to']}" for c in p["channels"] for s in c["steps"] if s["rate"]["status"] == "assumption"})
    if ass:
        notes.append("rates nobody has measured: " + "; ".join(ass))
    res["flags"], res["notes"] = flags, notes
    res["formulas"] = {"low_and_high_from_counts": "80% range (Wilson) of our own k of n; the low case takes every rate at its low at once, the high case every rate at its high", "total": "accounts x (1 - product of (1 - rate per account) over the channels)",
                       "wins_to_pay_it_back": "cost / (deal value x margin)"}
    return res


# ---------- audience ----------
LEGAL = r"\b(anonim sirketi|limited sirketi|a s|as|ltd sti|ltd|limited|sti|san ve tic|sanayi ve ticaret|sanayi|ticaret|san|tic|ve|inc|llc|plc|gmbh|bv|b v|corp|co|company|holding)\b"
FREE_MAIL = {"gmail.com", "hotmail.com", "outlook.com", "yahoo.com", "icloud.com", "yandex.com", "windowslive.com", "live.com"}
GENERIC = {"info", "bilgi", "iletisim", "contact", "hello", "office", "sales", "satis", "destek", "support", "admin", "mail", "muhasebe", "ik", "hr"}
TR = str.maketrans("ıİşŞğĞüÜöÖçÇâÂîÎûÛ", "iissgguuooccaaiiuu")


def norm_name(s):
    s = re.sub(r"[^a-z0-9 ]", " ", (s or "").translate(TR).lower())
    s = re.sub(r"\s+", " ", s).strip()
    t = re.sub(r"\s+", " ", re.sub(LEGAL, " ", s)).strip()
    return t or s


def norm_domain(s):
    s = re.sub(r"^https?://", "", (s or "").strip().lower()).split("/")[0].split("@")[-1]
    s = s[4:] if s.startswith("www.") else s
    return "" if s in FREE_MAIL else s


def read_csv(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1254"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    head = text.split("\n", 1)[0]
    return list(csv.DictReader(text.splitlines(), delimiter=max(",;\t", key=head.count)))


def number(v):
    v = re.sub(r"[^\d.,-]", "", str(v or ""))
    v = re.sub(r"[.,](?=\d{3}(\D|$))", "", v).replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return None


def audience(a, base="."):
    P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    rows = read_csv(P(a["list"]))
    need = [a[k] for k in ("account", "domain", "contact", "owner") if a.get(k)] + [x["column"] for x in a.get("rules", [])] + a.get("count_by", [])
    errs = [f"{a['list']}: no column {c!r}" for c in need if rows and c not in rows[0]]
    if not rows or errs:
        return {"errors": errs or [f"{a['list']}: no rows"]}
    ex, tr = [], a.get("lang") == "tr"
    T = lambda en, t: t if tr else en
    for e in a.get("exclude", []) + [dict(m, reason=m["label"], mark=True) for m in a.get("mark", [])]:
        s = {"reason": e["reason"], "mark": e.get("mark", False), "names": {}, "domains": set(), "contacts": set()}
        got = read_csv(P(e["file"]))
        miss = [e[k] for k in ("account", "domain", "contact") if e.get(k) and got and e[k] not in got[0]]
        if miss:
            return {"errors": [f"{e['file']}: no column {', '.join(miss)}"]}
        only = e.get("only_if")
        for x in got:
            if only and (x.get(only["column"]) or "").strip().lower() not in [str(v).lower() for v in only["in"]]:
                continue
            if e.get("account") and norm_name(x[e["account"]]):
                s["names"][norm_name(x[e["account"]])] = norm_domain(x[e["domain"]]) if e.get("domain") else ""
            if e.get("domain") and norm_domain(x[e["domain"]]):
                s["domains"].add(norm_domain(x[e["domain"]]))
            if e.get("contact") and x[e["contact"]].strip():
                s["contacts"].add(x[e["contact"]].strip().lower())
        ex.append(s)
    seen, clean, removed, check = {}, [], [], []
    for i, x in enumerate(rows, 2):
        nm, dm = norm_name(x[a["account"]]), norm_domain(x[a["domain"]]) if a.get("domain") else ""
        ct = x[a["contact"]].strip().lower() if a.get("contact") else ""
        why, tags = [], []
        for s in ex:
            if (ct and ct in s["contacts"]) or (dm and dm in s["domains"]) or nm in s["names"]:
                (tags if s["mark"] else why).append(s["reason"])
                if nm in s["names"] and dm and s["names"][nm] and s["names"][nm] != dm:
                    check.append(f"line {i}, {x[a['account']]}: same name as an account marked '{s['reason']}', another domain ({dm} / {s['names'][nm]})")
        for q in a.get("rules", []):
            v = x[q["column"]]
            if "in" in q:
                if (v or "").strip().lower().translate(TR) not in [str(k).lower().translate(TR) for k in q["in"]]:
                    why.append(f"{q['column']}: {v or T('empty', 'boş')}" + T(", not in the target", ", hedefte değil"))
            else:
                n = number(v)
                if n is None:
                    why.append(f"{q['column']}: " + T("empty", "boş"))
                elif (q.get("min") is not None and n < q["min"]) or (q.get("max") is not None and n > q["max"]):
                    why.append(f"{q['column']}: {v}, " + T("outside", "sınır dışı") + f" ({q.get('min', '')}-{q.get('max', '')})")
        key = dm or nm
        twin = seen.get(key) or seen.get(nm)
        if not why and twin and (not ct or ct in twin["contacts"]):
            if clean[twin["at"]][0][a["account"]].isupper() and not x[a["account"]].isupper():   # keep the row that is written properly
                old, clean[twin["at"]] = clean[twin["at"]][0], (x, twin["key"], tags)
                removed.append((twin["line"], old, [T(f"duplicate of line {i}", f"tekrar: {i}. satır")]))
                twin["line"] = i
                continue
            why.append(T(f"duplicate of line {twin['line']}", f"tekrar: {twin['line']}. satır"))
        elif not why and twin:
            twin["contacts"].add(ct)
            clean.append((x, twin["key"], tags))
            continue
        if why:
            removed.append((i, x, why))
            continue
        seen[key] = seen[nm] = {"line": i, "contacts": {ct}, "key": key, "at": len(clean)}
        clean.append((x, key, tags))
    # stable holdout by account, never by person: the same account always falls on the same side for a given name
    keys = sorted({k for _, k, _ in clean}, key=lambda k: hashlib.sha256(f"{a.get('name', '')}|{k}".encode()).hexdigest())
    hold = set(keys[:round(len(keys) * a.get("holdout_pct", 0) / 100)])
    cols, more = list(rows[0]), a.get("add_columns", [])
    for o in reversed(a.get("order_by", [])):      # who comes first in the list: a value list, or a number from high to low
        if "first" in o:
            f = [str(v).lower().translate(TR) for v in o["first"]]
            clean.sort(key=lambda v: f.index(z) if (z := (v[0][o["column"]] or "").strip().lower().translate(TR)) in f else len(f))
        else:
            clean.sort(key=lambda v: number(v[0][o["column"]]) or 0, reverse=bool(o.get("desc")))
    said, kin = set(), []
    if ex and not ex[0]["mark"]:      # a sister company of one that opted out: same first word, another name
        said = {n.split(" ")[0] for n in ex[0]["names"] if len(n.split(" ")[0]) > 3}
        for x, _, g in clean:
            if norm_name(x[a["account"]]).split(" ")[0] in said:
                kin.append(x[a["account"]])
                g.append(T(f"same name as an account marked '{ex[0]['reason']}': look first", f"'{ex[0]['reason']}' kaydındaki bir firmayla aynı ad: önce bakın"))
    noted = bool(a.get("mark") or kin)
    if a.get("order_by"):
        clean.sort(key=lambda v: bool(v[2]))      # rows that need a look first do not lead the list
    sep = a.get("delimiter") or (";" if tr else ",")      # Turkish Excel opens a comma file in one column
    if a.get("out"):
        with open(P(a["out"]), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=sep)
            w.writerow(cols + ([T("note", "not")] if noted else []) + (["group"] if hold else []) + more)
            for x, k, g in clean:
                w.writerow([x[c] for c in cols] + (["; ".join(g)] if noted else []) + ((["holdout"] if k in hold else ["campaign"]) if hold else []) + [""] * len(more))
    if a.get("removed"):
        with open(P(a["removed"]), "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f, delimiter=sep)
            w.writerow(cols + [T("why_removed", "cikarma_nedeni")])
            for _, x, why in removed:
                w.writerow([x[c] for c in cols] + ["; ".join(why)])
    first = {}
    for _, _, why in removed:
        k = re.sub(r" of line \d+|: \d+\. satır", "", why[0])
        k = re.sub(r"^([^:]+): [^,]*, (outside|sınır dışı)", r"\1: \2", k)
        first[k] = first.get(k, 0) + 1
    res = {"rows": len(rows), "clean_rows": len(clean), "clean_accounts": len(keys), "removed_rows": len(removed), "removed_by_first_reason": first,
           "campaign_accounts": len(keys) - len(hold), "holdout_accounts": len(hold), "check_by_hand": check}
    kin = sorted(set(kin))
    if kin:
        res["same_first_word_as_" + re.sub(r"\W+", "_", ex[0]["reason"])] = {"count": len(kin), "accounts": kin[:30], "note": "may belong to the same group: look before writing"}
    for c in a.get("count_by", []):
        t, done = {}, set()
        for x, k, _ in clean:
            if k not in done:
                done.add(k)
                t[x[c]] = t.get(x[c], 0) + 1
        res[f"clean_by_{c}"] = dict(sorted(t.items(), key=lambda v: -v[1]))
    if a.get("owner"):
        t = {}
        for x, k, _ in clean:
            t[x[a["owner"]] or "nobody"] = t.get(x[a["owner"]] or "nobody", 0) + 1
        res["clean_rows_by_owner"] = t
    if a.get("contact"):
        res["clean_rows_without_contact"] = sum(1 for x, _, _ in clean if not x[a["contact"]].strip())
        gen = sum(1 for x, _, _ in clean if x[a["contact"]].strip().lower().split("@")[0] in GENERIC)
        if gen:
            res["clean_rows_with_a_general_mailbox"] = gen
    if a.get("mark"):
        res["marked"] = {m["label"]: sum(m["label"] in g for _, _, g in clean) for m in a["mark"]}
    return res


# ---------- results ----------
def results(q, base="."):
    acc = q["accounts"]
    path = acc["file"] if os.path.isabs(acc["file"]) else os.path.join(base, acc["file"])
    rows = read_csv(path)
    stages = acc["stages"]
    names = [s[0] for s in stages]
    need = [acc["account"], acc["channel"], acc["first_touch"]] + [s[1] for s in stages] + [acc[k] for k in ("group", "amount") if acc.get(k)] + q.get("balance_by", [])
    errs = [f"no column {c!r}" for c in need if rows and c not in rows[0]]
    if q["goal_stage"] not in names:
        errs.append("goal_stage is not one of the stages")
    if not rows or errs:
        return {"errors": errs or ["no rows"]}
    as_of, flags, notes = pc.day(q["as_of"]), [], []
    D = lambda v: pc.day(v.strip()) if v and v.strip() else None
    gi, seen = names.index(q["goal_stage"]), set()
    ch, before, hold, dup, gaps = {}, [], [0, 0], 0, 0
    mix, cuts, held, first_touch = {b: {} for b in q.get("balance_by", [])}, {}, [], None
    last_touch = None
    for x in rows:
        k = norm_name(x[acc["account"]])
        if k in seen:
            dup += 1
            continue
        seen.add(k)
        d = [D(x[s[1]]) for s in stages]
        d = [v if v and v <= as_of else None for v in d]
        if acc.get("group") and x[acc["group"]].strip().lower() == str(acc.get("holdout", "holdout")).lower():
            held.append(d[gi])
            for b in mix:
                g = mix[b].setdefault("holdout", {})
                g[x[b]] = g.get(x[b], 0) + 1
            continue
        c = ch.setdefault(x[acc["channel"]].strip(), {"n": [0] * len(stages), "amount": 0.0, "before": 0})
        touch = D(x[acc["first_touch"]])
        last_touch = max(filter(None, [last_touch, touch]), default=None)
        first_touch = min(filter(None, [first_touch, touch]), default=None)
        c["last"] = max(filter(None, [c.get("last"), touch]), default=None)
        if touch and d[gi] and d[gi] < touch:
            before.append({"account": x[acc["account"]], "channel": x[acc["channel"]], q["goal_stage"]: str(d[gi]), "first_touch": str(touch), "amount": number(x[acc["amount"]]) if acc.get("amount") else None})
            c["before"] += 1
            for i in range(gi):
                c.setdefault("old", [0] * len(stages))[i] += any(v for v in d[i:gi])
            continue  # not the campaign's account: out of every count, the earlier steps too
        top = max((i for i, v in enumerate(d) if v), default=-1)
        gaps += any(d[i] is None for i in range(top)) if top > 0 else 0
        for i in range(top + 1):
            c["n"][i] += 1
        for b in mix:
            g = mix[b].setdefault(x[acc["channel"]].strip(), {})
            g[x[b]] = g.get(x[b], 0) + 1
        for k in sorted({v["date"] for v in q.get("changes", [])}):
            if touch:
                g = cuts.setdefault((k, x[acc["channel"]].strip()), {"before": [0] * len(stages), "after": [0] * len(stages)})
                for i in range(top + 1):
                    g["before" if touch < pc.day(k) else "after"][i] += 1
        if d[gi] and acc.get("amount"):
            c["amount"] += number(x[acc["amount"]]) or 0
    old = [v for v in held if v and first_touch and v < first_touch]
    hold = [len(held) - len(old), sum(v is not None for v in held) - len(old)]
    if old:
        flags.append(f"{len(old)} holdout accounts had their {q['goal_stage']} before the campaign began: out of the comparison, by the same rule as the campaign accounts")
    if dup:
        notes.append(f"{dup} repeated account rows counted once")
    if gaps:
        notes.append(f"{gaps} accounts skip a step in the file; the earlier steps were counted as passed")
    out, tot = [], [0] * len(stages)
    for name, c in sorted(ch.items(), key=lambda v: -v[1]["n"][gi]):
        tot = [a + b for a, b in zip(tot, c["n"])]
        pl, steps, worst = (q.get("plan") or {}).get(name, {}), [], None
        for i in range(1, len(stages)):
            k, n = c["n"][i], c["n"][i - 1]
            lo, hi = wilson(k, n)
            s = {"step": names[i], "count": k, "of": n, "rate_pct": r(100 * k / n, 1) if n else None, "range_pct": [r(100 * lo, 1), r(100 * hi, 1)] if n else None}
            if names[i] in pl and n:
                t = pl[names[i]]
                s["plan_pct"] = r(100 * t, 1)
                read = lambda m: "below plan" if wilson(m, n)[1] < t else "above plan" if wilson(m, n)[0] > t else "within the range of the plan"
                s["against_plan"] = read(k)
                if any(0 <= m <= n and read(m) != read(k) for m in (k - 1, k + 1)):
                    s["fragile"] = "one result more or fewer would change this reading"
                if hi < t and i <= gi and k:
                    lost = c["n"][gi] * (t * n / k - 1)
                    if worst is None or lost > worst["results_it_cost"]:
                        worst = {"step": names[i], "results_it_cost": r(lost, 1)}
                elif hi < t and i <= gi:
                    worst = {"step": names[i], "results_it_cost": None}
            old = c.get("old")
            if old and i < gi and (old[i] or old[i - 1]) and n:
                k2, n2 = k + old[i], n + old[i - 1]
                s["if_the_old_deals_accounts_are_counted"] = {"count": k2, "of": n2, "rate_pct": r(100 * k2 / n2, 1)}
                if names[i] in pl:
                    lo2, hi2 = wilson(k2, n2)
                    if ("below plan" if hi2 < t else "above plan" if lo2 > t else "within the range of the plan") != s["against_plan"]:
                        s["fragile"] = "the accounts with old deals did take this step; counting them changes the reading"
            steps.append(s)
        n0, g = c["n"][0], c["n"][gi]
        lo, hi = wilson(g, n0)
        o = {"channel": name, "accounts": n0, "counts": dict(zip(names, c["n"])), q["goal_stage"] + "_per_account_pct": r(100 * g / n0, 1) if n0 else None,
             "range_pct": [r(100 * lo, 1), r(100 * hi, 1)] if n0 else None, "steps": steps, "already_moving_before_first_touch": c["before"]}
        if worst:
            o["broke_at"] = worst
        if acc.get("amount"):
            o["amount"] = r(c["amount"])
        cost = (q.get("costs") or {}).get(name)
        if cost is not None:
            o["cost"], o["cost_per_" + q["goal_stage"]] = cost, r(cost / g) if g else "no result yet"
        out.append(o)
    pairs = []
    for i, x in enumerate(out):
        for y in out[i + 1:]:
            d = diff(x["counts"][q["goal_stage"]], x["accounts"], y["counts"][q["goal_stage"]], y["accounts"])
            pairs.append({"channels": [x["channel"], y["channel"]], "difference_points": d[0], "range_points": d[1:], "reading": "a difference shows" if d[1] > 0 or d[2] < 0 else "no difference can be shown with these counts"})
    res = {"as_of": q["as_of"], "channels": out, "total": dict(zip(names, tot)), "channels_compared": pairs, "taken_out_already_moving": before}
    if before:
        flags.append(f"{len(before)} {q['goal_stage']} records were opened before the first touch: those accounts are out of every count, they are not the campaign's result")
    given = 0.0
    for name, c in ch.items():
        pl = (q.get("plan") or {}).get(name, {})
        given = None if given is None or any(s not in pl for s in names[1:gi + 1]) else given + (c["n"][0] + c["before"]) * math.prod(pl[s] for s in names[1:gi + 1])
    if q.get("goal") is not None:
        res["goal"] = {"planned": q["goal"], "reached": tot[gi], "with_those_already_moving": tot[gi] + len(before)}
        if given is not None and ch:
            res["goal"]["the_plan_s_own_rates_gave"] = r(given, 1)
            if given < q["goal"]:
                flags.append(f"the goal of {q['goal']} was never in the plan: its own rates gave {r(given, 1)}")
    if cuts:
        res["before_and_after_a_change"] = [{"date": k[0], "what": "; ".join(v.get("what", "") for v in q["changes"] if v["date"] == k[0]), "channel": k[1],
                                              "before": dict(zip(names, g["before"])), "after": dict(zip(names, g["after"]))} for k, g in sorted(cuts.items())]
        same = [d for d in {v["date"] for v in q["changes"]} if sum(v["date"] == d for v in q["changes"]) > 1]
        notes.append("before and after are different weeks and different accounts: a hint, not a test" + ("; several things changed on " + ", ".join(sorted(same)) + ", so none of them can be credited" if same else ""))
    if mix:
        res["groups_alike"] = mix
    elif hold[0]:
        notes.append("nothing here shows that the holdout is like the campaign accounts (sector, size, owner): check how it was chosen, or give balance_by")
    if hold[0]:
        d = diff(tot[gi], tot[0], hold[1], hold[0])
        res["holdout"] = {"accounts": hold[0], q["goal_stage"]: hold[1], "campaign_pct": r(100 * tot[gi] / tot[0], 1), "campaign_range_pct": [r(100 * v, 1) for v in wilson(tot[gi], tot[0])],
                          "holdout_pct": r(100 * hold[1] / hold[0], 1), "holdout_range_pct": [r(100 * v, 1) for v in wilson(hold[1], hold[0])], "difference_points": d[0], "range_points": d[1:],
                          "extra_results_from_campaign": r(tot[gi] - tot[0] * hold[1] / hold[0], 1),
                          "reading": "the campaign brought more than would have come anyway" if d[1] > 0 else "it cannot be shown that the campaign brought more than would have come anyway"}
    else:
        notes.append("no holdout: what would have come without the campaign is not known")
    if q.get("cycle_days") and last_touch:
        gone, ends = (as_of - last_touch).days, last_touch + dt.timedelta(days=q["cycle_days"])
        hol = pc.holidays(q.get("country", "TR"), (ends.year, ends.year + 1), q.get("holidays", []))[0]
        res["maturity"] = {"last_first_touch": str(last_touch), "days_since": gone, "cycle_days": q["cycle_days"], "cycle_ends_on": str(ends), "read_again_on": str(pc.next_workday(ends, hol))}
        res["maturity"]["by_channel"] = {n: str(c["last"] + dt.timedelta(days=q["cycle_days"])) for n, c in ch.items() if c.get("last")}
        if gone < q["cycle_days"]:
            flags.append(f"{gone} of {q['cycle_days']} days of the usual cycle have passed since the last account was contacted: later stages are not finished")
    if tot[gi] < 5:
        flags.append(f"only {tot[gi]} {q['goal_stage']} results: name them one by one, do not read rates from them")
    res["flags"], res["notes"] = flags, notes
    res["formulas"] = {"ranges": "95% (Wilson)", "differences": "95% (Newcombe)", "broke_at": "results that would have come had this step met the plan, the later steps unchanged"}
    return res


def diff(k1, n1, k2, n2):
    """Difference of two rates in points with its 95% range (Newcombe)."""
    if not n1 or not n2:
        return (None, None, None)
    p1, p2, (l1, u1), (l2, u2) = k1 / n1, k2 / n2, wilson(k1, n1), wilson(k2, n2)
    d = p1 - p2
    return (r(100 * d, 1), r(100 * (d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)), 1), r(100 * (d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)), 1))


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if "--example" in argv:
        print(json.dumps(EX_AUD if "audience" in argv else EX_RES if "results" in argv else EX_PLAN, ensure_ascii=False, indent=1))
        return 0
    if argv[0] == "size" and len(argv) == 3:
        a, b = float(argv[1]), float(argv[2])
        print(json.dumps({"rates": [a, b], "accounts_per_group": sample(a, b), "level": "80% power, 5%"}) if 0 < a < 1 and 0 < b < 1 and a != b else "two different rates between 0 and 1")
        return 0
    if argv[0] not in ("plan", "audience", "results") or len(argv) < 2:
        print(__doc__)
        return 2
    cfg = json.load(open(argv[1], encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(argv[1]))
    res = plan(cfg) if argv[0] == "plan" else audience(cfg, base) if argv[0] == "audience" else results(cfg, base)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
