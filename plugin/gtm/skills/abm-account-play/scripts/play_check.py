#!/usr/bin/env python3
"""Checks a play for one target account: who is reached, why now, in what order, how often, with whose hours; and what is
left of it once people have reacted. Standard library only. Public holidays come from plan_check.py next to this file.

Usage
  play_check.py check play.json                       before it starts: stale or foreign signals, people nobody has thought of,
                                                      touches too close together or on a holiday, the same reason used twice, things
                                                      that are not ready in time, hours per person, the calendar week by week
  play_check.py check play.json --start 2027-02-01    the same play begun later: every date moves by working days (for a play that
                                                      waits: does the latest start still work?)
  play_check.py status play.json --as-of 2027-02-10   after reactions ("happened"): what still stands, what falls away, who is due,
                                                      who is silent, whether to go on
  play_check.py --example

play.json
  "account", "country", "today", "start", "end", "decide_on"      dates are YYYY-MM-DD
  "gate"       {"what": "the company has closed the incident publicly", "who": "BDR", "look_on": ["2027-01-18", "2027-01-25"],
                "latest_start": "2027-02-01"}    for a play that waits; "start" is then the earliest day
  "signals"    [{"id": "W1", "what", "date", "source", "about": "account", "group" or "sector", "hold": true when nobody should
                write now (an incident still open, layoffs), "only_for": ["R1"] when it was told in confidence or known from
                inside: nobody else hears it}]                    "signal_max_age_days": 90
  "people"     [{"id": "R1", "role", "part": one or a list of "signs", "decides with", "uses", "checks", "opens
                the door", "unknown",
                "known": "met", "named" or "role only", "status": "open", "opted out" or "not to be contacted",
                "cares_about": {"text", "status": "said" or "assumed", "source"}, "last_contact": "2026-11-02"}]
  "things"     what we bring: [{"id": "A1", "what", "owner", "hours", "ready_by"}]
  "touches"    [{"id": "T1", "date", "to": "R1", "by": "BDR", "channel", "reason": "W1" (or a sentence), "gives": "what the reader
                has from it", "uses": ["A1"], "after": ["T0"], "only_if": "R2 agreed to introduce us", "hours": 0.5}]
               "follows_on": true when it continues the last contact with that person;
               "answers": true for a short reply to what they said; "later": true for a day agreed after the play ends
  "contract_end" {"date": "2027-04-03", "source", "notice_days": 60 when known}    of the one who is in there now
  "quiet"      [{"start", "end", "what": "school holiday"}]    weeks in which nobody should get a first message
  "tasks"      [{"day", "who", "what", "hours"}]    our own work, this week and later; counted in the hours
  "hours_per_week" {"Senior rep": 3}    what each of ours has for this account
  "limits"     {"touches_per_person": 5, "workdays_between": 3, "people_per_week": 3, "last_contact_days": 90}
  "happened"   [{"touch": "T1", "date", "result": "reply", "meeting", "not now", "referred", "no", "opted out", "bounced" or "nothing",
                "what": "their words", "until": "2027-04-01" for not now, "to": "R3" for referred, "whole_company": true}]
"""
import datetime as dt, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

PARTS = ("signs", "decides with", "uses", "checks", "opens the door", "unknown")
KNOWN = ("met", "named", "role only")
RESULTS = ("reply", "meeting", "not now", "referred", "no", "opted out", "bounced", "nothing")
LIMITS = {"touches_per_person": 5, "workdays_between": 3, "people_per_week": 3, "last_contact_days": 90}
EXAMPLE = {
    "account": "Example Energy", "country": "TR", "today": "2027-01-11", "start": "2027-01-18", "end": "2027-02-19", "decide_on": "2027-02-26",
    "signal_max_age_days": 90,
    "signals": [{"id": "W1", "what": "Tender for a second control centre", "date": "2026-12-14", "source": "company announcement", "about": "account"}],
    "people": [
        {"id": "R1", "role": "CISO", "part": "decides with", "known": "named", "status": "open", "cares_about": {"text": "night shifts without cover", "status": "assumed", "source": "context, Messaging"}},
        {"id": "R2", "role": "Operations Director", "part": "uses", "known": "role only", "status": "open", "cares_about": {"text": "", "status": "assumed"}},
        {"id": "R3", "role": "Deputy General Manager", "part": "signs", "known": "role only", "status": "open", "cares_about": {"text": "", "status": "assumed"}}],
    "things": [{"id": "A1", "what": "One page: what a second control centre means for monitoring", "owner": "SOC manager", "hours": 4, "ready_by": "2027-01-22"}],
    "touches": [
        {"id": "T1", "date": "2027-01-19", "to": "R1", "by": "Senior rep", "channel": "e-mail", "reason": "W1", "gives": "a question about night cover for two sites", "hours": 0.5},
        {"id": "T2", "date": "2027-01-26", "to": "R1", "by": "Senior rep", "channel": "call", "reason": "the one-page note", "gives": "the note", "uses": ["A1"], "after": ["T1"], "hours": 0.5},
        {"id": "T3", "date": "2027-02-02", "to": "R2", "by": "Senior rep", "channel": "e-mail", "reason": "who runs the second site at night", "gives": "a question only they can answer", "hours": 0.5},
        {"id": "T4", "date": "2027-02-09", "to": "R3", "by": "Sales director", "channel": "letter", "reason": "W1", "gives": "the note, two sentences on cost", "uses": ["A1"], "only_if": "R1 or R2 has answered", "hours": 1}],
    "limits": {}, "happened": [],
}


def parts_of(x):
    v = x.get("part")
    return v if isinstance(v, list) else [v]


def base(p):
    errs = []
    for where, items, keys in (("signal", p.get("signals", []), ("date",)), ("touch", p.get("touches", []), ("date",)), ("person", p.get("people", []), ("last_contact",)), ("thing", p.get("things", []), ("ready_by",)), ("happened", p.get("happened", []), ("date", "until"))):
        for x in items:
            for k in keys:
                if x.get(k):
                    try:
                        pc.day(x[k])
                    except ValueError:
                        errs.append(f"{where} {x.get('id') or x.get('touch')}: {k} {x[k]!r} is not a day (YYYY-MM-DD); when only the month is known, take its first day and say so in 'what'")
    for k in ("account", "start", "end"):
        if not p.get(k):
            errs.append(f"{k} missing")
    people, things = {x.get("id"): x for x in p.get("people", [])}, {x.get("id"): x for x in p.get("things", [])}
    signals, touches = {x.get("id"): x for x in p.get("signals", [])}, {x.get("id"): x for x in p.get("touches", [])}
    for s in signals.values():
        if not s.get("date") or not s.get("source"):
            errs.append(f"signal {s.get('id')}: date and source are both needed; without them it is not a reason to write")
        if s.get("about", "account") not in ("account", "group", "sector"):
            errs.append(f"signal {s.get('id')}: about is account, group or sector")
    for x in people.values():
        if any(v not in PARTS for v in parts_of(x)):
            errs.append(f"{x.get('id')} {x.get('role')}: part is one of {', '.join(PARTS)}")
        if x.get("known") not in KNOWN:
            errs.append(f"{x.get('id')} {x.get('role')}: known is one of {', '.join(KNOWN)}")
        c = x.get("cares_about") or {}
        if c.get("status") == "said" and not c.get("source"):
            errs.append(f"{x.get('id')} {x.get('role')}: 'said' needs a source")
    for t in p.get("touches", []):
        w = f"touch {t.get('id')}"
        if t.get("to") not in people:
            errs.append(f"{w}: nobody called {t.get('to')}")
        for k in ("date", "by", "channel", "reason"):
            if not t.get(k):
                errs.append(f"{w}: {k} missing")
        errs += [f"{w}: no thing called {u}" for u in t.get("uses", []) if u not in things]
        errs += [f"{w}: comes after {u}, which is not in the plan" for u in t.get("after", []) if u not in touches]
    if len(touches) != len(p.get("touches", [])):
        errs.append("a touch id is used twice")
    for h in p.get("happened", []):
        if h.get("touch") not in touches:
            errs.append(f"happened: no touch called {h.get('touch')}")
        if h.get("result") not in RESULTS:
            errs.append(f"happened, {h.get('touch')}: result is one of {', '.join(RESULTS)}")
    return errs, people, things, signals


def gap(a, b, hol):
    """Working days from a to b."""
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        n += not pc.not_working(d, hol)
    return n


def later(p, start):
    """The play begun on another day: every date keeps its distance in working days."""
    old, new = pc.day(p["start"]), pc.day(start)
    hol, _ = pc.holidays(p.get("country", "TR"), {old.year, new.year, new.year + 1}, p.get("holidays", []))

    def move(s):
        n, d = gap(old, pc.day(s), hol), pc.next_workday(new, hol)
        while n > 0:
            d = pc.next_workday(d + dt.timedelta(days=1), hol)
            n -= 1
        return str(d)
    q = dict(p, start=start, end=move(p["end"]), touches=[t if t.get("later") else dict(t, date=move(t["date"])) for t in p.get("touches", [])])
    if p.get("decide_on"):
        q["decide_on"] = move(p["decide_on"])
    return q


def check(p):
    errs, people, things, signals = base(p)
    if errs:
        return {"errors": errs}
    lim, D = {**LIMITS, **p.get("limits", {})}, pc.day
    a, b = D(p["start"]), D(p["end"])
    hol, notes = pc.holidays(p.get("country", "TR"), {a.year, b.year} | ({D(p["decide_on"]).year} if p.get("decide_on") else set()), p.get("holidays", []))
    flags, name = [], lambda i: f"{i} {people[i]['role']}"
    T = sorted(p.get("touches", []), key=lambda t: (t["date"], t["id"]))
    today = D(p["today"]) if p.get("today") else None

    # why now
    if not signals:
        flags.append("no dated reason to come now: this is a cold list, not a play")
    for s in signals.values():
        if s.get("hold"):
            g = p.get("gate") or {}
            if not g.get("what") or not g.get("look_on") or not g.get("who"):
                flags.append(f"hold: {s['what']} ({s['date']}); nobody writes until it is over: write the gate (what has to be true, who looks, on which days)")
            else:
                notes.append(f"waiting: {g['what']}; {g['who']} looks on {', '.join(g['look_on'])}; the dates below hold only if it is open by {p['start']}")
                if D(min(g["look_on"])) >= a:
                    flags.append(f"the first look is on {min(g['look_on'])}, the play starts on {p['start']}: look before")
                if not g.get("latest_start"):
                    flags.append("the gate has no latest start: until when does the plan still make sense?")
            if any(t["reason"] == s["id"] for t in T):
                flags.append(f"{s['id']} is their trouble, not a reason to write")
        if s.get("about") == "group" and any(t["reason"] == s["id"] for t in T):
            flags.append(f"{s['id']} is about another company of the group: a question, not a reason for this one")
        use = [t for t in T if t["reason"] == s["id"]]
        for t in use:
            age = (D(t["date"]) - D(s["date"])).days
            if age > p.get("signal_max_age_days", 90):
                flags.append(f"{t['id']}: {s['id']} will be {age} days old on {t['date']} (limit {p.get('signal_max_age_days', 90)})")
            if s.get("only_for") and t["to"] not in s["only_for"]:
                flags.append(f"{t['id']} to {name(t['to'])} rests on {s['id']}, which is only for {', '.join(name(v) for v in s['only_for'])}: another reason, or their agreement first")
        if not use and not s.get("hold"):
            notes.append(f"{s['id']} is not used in any touch")

    # who
    parts = {v for x in people.values() for v in parts_of(x)}
    for need, why in (("signs", "who signs"), ("uses", "who lives with the problem"), ("checks", "who can stop it (security, legal, purchasing)")):
        if need not in parts:
            flags.append(f"nobody on the map for: {why}")
    reached = {t["to"] for t in T}
    if len(reached) == 1:
        flags.append(f"everything goes through one person ({name(next(iter(reached)))}): when they are silent the play is over")
    for i, x in people.items():
        if {"signs", "decides with"} & set(parts_of(x)) and i not in reached:
            notes.append(f"{name(i)} is not reached in this play: say how they come in later")
        if not (x.get("cares_about") or {}).get("text"):
            notes.append(f"{name(i)}: nothing known about what they care about; the first contact asks")
    fast = [pc.day(v[0][0]) for v in pc.TR_MOVING.values()] if p.get("country", "TR") == "TR" else []
    ram = [t["id"] for t in T if any(0 < (d - D(t["date"])).days <= 29 for d in fast)]
    if ram:
        notes.append("in Ramazan: " + ", ".join(ram) + "; no lunch, no late afternoon")
    if "quiet" not in p:
        notes.append("school holidays are not built in: look them up for these weeks and put them under \"quiet\" (an empty list when there are none)")
    for w in p.get("quiet", []):
        for t in T:
            if D(w["start"]) <= D(t["date"]) <= D(w["end"]) and not t.get("answers"):
                flags.append(f"{t['id']} on {t['date']} falls into {w['what']} ({w['start']} to {w['end']})")
    # touches
    by_person, week, week_people = {}, {}, {}
    for t in T:
        d, x = D(t["date"]), people[t["to"]]
        why = pc.not_working(d, hol)
        if why:
            flags.append(f"{t['id']} on {t['date']}: {why}")
        if today and d < today:
            flags.append(f"{t['id']} on {t['date']}: in the past")
        if t.get("later"):
            continue      # a day agreed after the play ends ("write in April")
        if d < a or d > b:
            flags.append(f"{t['id']} on {t['date']}: outside the play ({p['start']} to {p['end']})")
        if x.get("status", "open") != "open":
            flags.append(f"{t['id']} goes to {name(t['to'])}, who is '{x['status']}': take it out")
        if not t.get("gives"):
            flags.append(f"{t['id']}: the reader gets nothing from it")
        for u in t.get("uses", []):
            if things[u].get("ready_by") and D(things[u]["ready_by"]) >= d:
                flags.append(f"{t['id']} on {t['date']} needs {u}, which is ready on {things[u]['ready_by']}")
        for u in t.get("after", []):
            q = next(v for v in T if v["id"] == u)
            if q["date"] >= t["date"]:
                flags.append(f"{t['id']} is meant to come after {u}, but {u} is on {q['date']}")
        prev = by_person.setdefault(t["to"], [])
        if prev:
            n = gap(D(prev[-1]["date"]), d, hol)
            if n < lim["workdays_between"]:
                flags.append(f"{name(t['to'])}: {prev[-1]['id']} and {t['id']} are {n} working days apart (at least {lim['workdays_between']})" + ("" if prev[-1]["by"] == t["by"] else f", from two people of ours ({prev[-1]['by']}, {t['by']})"))
            same = [v["id"] for v in prev if v["reason"] == t["reason"]]
            if same:
                flags.append(f"{name(t['to'])}: {t['id']} gives the same reason as {', '.join(same)}")
        elif x.get("last_contact") and not t.get("follows_on") and (d - D(x["last_contact"])).days < lim["last_contact_days"]:
            flags.append(f"{name(t['to'])} was last contacted on {x['last_contact']}, {(d - D(x['last_contact'])).days} days before {t['id']} (window {lim['last_contact_days']}): it has to follow on from that")
        prev.append(t)
        k = d.isocalendar()[:2]
        week.setdefault(k, []).append(t)
        week_people.setdefault(k, set()).add(t["to"])
    for i, v in by_person.items():
        if len(v) > lim["touches_per_person"]:
            flags.append(f"{name(i)}: {len(v)} touches (at most {lim['touches_per_person']})")
    for k, v in week_people.items():
        if len(v) > lim["people_per_week"]:
            flags.append(f"week {k[1]}: {len(v)} people of the same company at once (at most {lim['people_per_week']}): it will be talked about")
    seen = {}
    for t in T:
        key = (t["date"], t["reason"], t.get("gives"))
        if key in seen and seen[key]["to"] != t["to"]:
            flags.append(f"{seen[key]['id']} and {t['id']} say the same thing to two people on the same day")
        seen.setdefault(key, t)
    # hours
    hours = {}
    for t in T:
        hours[t["by"]] = hours.get(t["by"], 0) + (t.get("hours") or 0)
    for x in p.get("tasks", []):
        hours[x["who"]] = hours.get(x["who"], 0) + (x.get("hours") or 0)
    for x in things.values():
        o = x.get("owner") or "nobody named"
        hours[o] = hours.get(o, 0) + (x.get("hours") or 0)
        if not x.get("owner"):
            flags.append(f"{x['id']} {x['what']}: nobody makes it")
        if not any(x["id"] in t.get("uses", []) for t in T):
            flags.append(f"{x['id']} {x['what']}: made and never used")
    for who, most in (p.get("hours_per_week") or {}).items():
        load = {}
        for t in T:
            if t["by"] == who:
                k = D(t["date"]).isocalendar()[:2]
                load[k] = load.get(k, 0) + (t.get("hours") or 0)
        for x in p.get("tasks", []):
            if x["who"] == who:
                k = D(x["day"]).isocalendar()[:2]
                load[k] = load.get(k, 0) + (x.get("hours") or 0)
        for x in things.values():
            if x.get("owner") == who and x.get("ready_by"):
                k = D(x["ready_by"]).isocalendar()[:2]
                load[k] = load.get(k, 0) + (x.get("hours") or 0)
        for k, h in sorted(load.items()):
            if h > most:
                flags.append(f"{who}: {round(h, 1)} hours in the week of {dt.date.fromisocalendar(*k, 1)}, there are {most}")
    c = p.get("contract_end")
    if c:
        res_days = {n: str(D(c["date"]) - dt.timedelta(days=n)) for n in ([c["notice_days"]] if c.get("notice_days") else [30, 60, 90])}
        first = min((t["date"] for t in T), default=p["start"])
        notes.append(f"their contract ends about {c['date']} ({c.get('source', 'no source')}); last day to give notice: " + ", ".join(f"{v} at {n} days" for n, v in res_days.items()) + ("" if c.get("notice_days") else "; the notice period is not known: ask in the first conversation"))
        gone = [str(n) for n, v in res_days.items() if v < first]
        if gone:
            flags.append(f"at {' or '.join(gone)} days' notice the last day is before our first touch ({first}): say what the play is worth then")
    if p.get("decide_on"):
        last = max((D(t["date"]) for t in T if not t.get("later")), default=b)
        n = gap(last, D(p["decide_on"]), hol)
        if n < 5:
            flags.append(f"the decision to go on or stop is on {p['decide_on']}, {n} working days after the last touch: leave five")
    else:
        flags.append("no day on which it is decided to go on or stop")
    days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
    return {"account": p["account"], "start": p["start"], "end": p["end"], "decide_on": p.get("decide_on"), "people_reached": len(reached), "people_on_the_map": len(people), "touches": len(T),
            "hours": {"total": round(sum(hours.values()), 1), "by": {k: round(v, 1) for k, v in hours.items()}},
            "weeks": [{"week_of": str(dt.date.fromisocalendar(*k, 1)), "touches": [f"{t['date']} {days[D(t['date']).weekday()]} · {t['id']} · {people[t['to']]['role']} · {t['channel']} · {t['by']}" + (f" · only if: {t['only_if']}" if t.get("only_if") else "") for t in v]} for k, v in sorted(week.items())],
            "flags": flags, "notes": notes}


def status(p, as_of):
    errs, people, things, signals = base(p)
    if errs:
        return {"errors": errs}
    lim, D, now = {**LIMITS, **p.get("limits", {})}, pc.day, pc.day(as_of)
    notes = []
    T = {t["id"]: t for t in p["touches"]}
    name = lambda i: f"{i} {people[i]['role']}"
    done = {h["touch"]: h for h in p.get("happened", [])}
    closed, paused, stop_all, moved, last_by, sent_on = {}, {}, None, [], {}, {}
    hol, _ = pc.holidays(p.get("country", "TR"), {now.year - 1, now.year}, p.get("holidays", []))
    for h in sorted(p.get("happened", []), key=lambda h: h["date"]):
        who = T[h["touch"]]["to"]
        last_by[who] = h
        if h["result"] == "opted out":
            if h.get("whole_company"):
                stop_all = f"{name(who)} asked that nobody from us writes to the company ({h['date']})"
            closed[who] = f"opted out on {h['date']}"
        elif h["result"] == "no":
            closed[who] = f"said no on {h['date']}"
        elif h["result"] == "not now":
            paused[who] = h.get("until")
            if not h.get("until"):
                notes.append(f"{name(who)} said not now without a date: ask for one, or set one and say so")
        elif h["result"] == "referred":
            waited = gap(D(h["date"]), now, hol)
            moved.append({"from": name(who), "to": name(h["to"]) if h.get("to") in people else (h.get("to") or "nobody named"), "words": h.get("what"), "working_days_since": waited})
            sent_on[who] = moved[-1]["to"]
        elif h["result"] in ("reply", "meeting"):
            paused.pop(who, None)
    for x in people.values():
        if x.get("status", "open") != "open":
            closed.setdefault(x["id"], x["status"])
    met = [h for h in done.values() if h["result"] == "meeting"]
    stands, falls, late = [], [], []
    for t in sorted(T.values(), key=lambda t: t["date"]):
        if t["id"] in done:
            continue
        why = None
        if stop_all:
            why = "the company asked us to stop"
        elif t["to"] in closed:
            why = f"{name(t['to'])} {closed[t['to']]}"
        elif t["to"] in sent_on:
            why = f"{name(t['to'])} sent us to {sent_on[t['to']]}: that person is written to instead"
        elif t.get("answers"):
            why = None      # the short reply to "not now" is not a new touch
        elif t["to"] in paused and (not paused[t["to"]] or D(t["date"]) < D(paused[t["to"]])):
            why = f"{name(t['to'])} said not now" + (f", until {paused[t['to']]}" if paused[t["to"]] else "")
        row = {"id": t["id"], "date": t["date"], "to": name(t["to"]), "by": t["by"], "channel": t["channel"], "reason": t["reason"]}
        if t.get("only_if"):
            row["only_if"] = t["only_if"]
        if why:
            falls.append(dict(row, why=why))
        elif D(t["date"]) < now:
            late.append(row)
        else:
            last = last_by.get(t["to"])
            if last and last["result"] in ("reply", "meeting"):
                row["check"] = f"written before {name(t['to'])} answered on {last['date']}: rewrite it from what they said"
            stands.append(row)
    answered = {T[h["touch"]]["to"] for h in done.values() if h["result"] in ("reply", "meeting", "referred", "not now")}
    tried = {}
    for h in done.values():
        tried[T[h["touch"]]["to"]] = tried.get(T[h["touch"]]["to"], 0) + 1
    silent = [{"who": name(i), "touches": n, "last": max(h["date"] for h in done.values() if T[h["touch"]]["to"] == i)} for i, n in tried.items() if i not in answered and i not in closed]
    left = [i for i in people if i not in closed and i not in paused]
    res = {"as_of": as_of, "done": len(done), "answered": sorted(name(i) for i in answered), "silent": silent, "closed": {name(k): v for k, v in closed.items()},
           "paused": {name(k): v or "no date" for k, v in paused.items()}, "referred": moved, "still_stands": stands, "falls_away": falls, "late": late,
           "people_still_open": [name(i) for i in left], "notes": notes}
    flags = []
    if stop_all:
        flags.append(stop_all + ": the play ends today, for every sender and channel, and the opt-out is recorded")
    for m in moved:
        if m["working_days_since"] > 2 and not any(T[h["touch"]]["to"] == m["to"].split(" ")[0] for h in done.values()):
            flags.append(f"{m['from']} sent us to {m['to']} {m['working_days_since']} working days ago and nobody has written yet: this comes first")
    if met and stands:
        flags.append("a meeting is booked: the other touches wait until it has taken place, unless they prepare it")
    if any(h["result"] == "opted out" for h in done.values()) and not stop_all:
        flags.append("one person opted out: every channel and every sender stops for them; whether colleagues may still be written to is the owner's decision")
    if late:
        flags.append(f"{len(late)} planned touches were not made: move them or drop them, do not send them all at once")
    for s in silent:
        if s["touches"] >= lim["touches_per_person"]:
            flags.append(f"{s['who']}: {s['touches']} touches without an answer; no more")
    if len(tried) >= 2 and not answered:
        flags.append(f"{len(tried)} people, no answer from any: the reason is wrong or the time is; change the route or stop, do not add touches")
    if p.get("decide_on") and now >= D(p["decide_on"]):
        flags.append(f"the day to decide has come ({p['decide_on']})")
    if not left and not stop_all:
        flags.append("nobody is left to write to: the play is over until a new reason or a new person")
    res["flags"] = flags
    return res


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if "--example" in argv:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    if argv[0] not in ("check", "status") or len(argv) < 2 or (argv[0] == "status" and "--as-of" not in argv):
        print(__doc__)
        return 2
    p = json.load(open(argv[1], encoding="utf-8"))
    if argv[0] == "check" and "--start" in argv:
        p = later(p, argv[argv.index("--start") + 1])
    res = check(p) if argv[0] == "check" else status(p, argv[argv.index("--as-of") + 1])
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
