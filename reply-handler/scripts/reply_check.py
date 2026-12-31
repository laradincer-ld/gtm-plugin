#!/usr/bin/env python3
"""Sorts incoming replies, works out what stops, pauses or moves in the plan because of them, checks offered meeting times
and drafts, turns "in April" into a working day, and lists who is due for a return. Standard library only. Public holidays
come from plan_check.py next to this file.

Usage
  reply_check.py plan replies.json [--steps steps.csv]   the order to answer in, the last sensible day for each, planned steps
                                                         that stop, pause or move (also those of colleagues at the same company),
                                                         days to come back, clashes in offered times, simple checks of the drafts
  reply_check.py due returns.json --as-of 2027-04-05 [--days 7]     who is due, overdue or blocked, and which return has no new reason
  reply_check.py verify replies.json --steps old.csv --after new.csv    the tracker copy we give back: is everything stopped or
                                                         moved that has to be, is any row lost, anything new for somebody who said stop
  reply_check.py when --month 2027-04 | --done-in 2027-04 (something is finished in that month) | --quarter 2027-Q2 | --weeks 3 --from 2027-01-06 | --after 2027-05-19 | --day 2027-04-23
                      [--country TR]                     the working day that such words stand for
  reply_check.py --example

replies.json     dates are YYYY-MM-DD, times YYYY-MM-DDTHH:MM in our own time zone
  "as_of", "country" (ours, TR or GB), "tz" (ours, "Europe/Istanbul"), "holidays" [{"date", "name"}]
  "replies"  [{"id": "Y1", "account", "person": role or name as in the steps, "received", "said": their words,
      "class": one of CLASSES below, "also": [other classes in the same message, e.g. "question"],
      "asked": how many things they asked, a proposed time included, when more than one;   "keep_out": [roles] they asked us not to write to for now;
      "replaced_by": id of a later message of the same person that says something else;
      "whole_company": true when they spoke for the company ("nobody from you, please"),
      "back_on": first day back, for away;  "come_back": day, for not now;  "to": role, for referral;
      "tz_theirs", "country_theirs" when they sit elsewhere;
      "slots": ["2027-01-08T14:00"] what we offer and what they proposed, "minutes": 30;   "draft": the text we would send}]
  "steps"    planned touches: [{"account", "person", "step", "date", "channel", "status", "by"}]; or --steps with the
             tracker's sheet as CSV (Hesap, Kişi (rol), Adım, Tarih, Kanal, Durum; or Account, Contact (role), Step, Date, Channel,
             Status). Open statuses: bekliyor, taslak hazır, pending, draft ready
  "suppression"  [{"account", "person", "date"}]          "days_between_steps": 2
  "busy"     {"BDR": [["2027-01-15T14:00", "2027-01-15T15:00"]]}    of everybody of ours who has to be in the talk; offered times are
             compared with all of them
  "free"     the same with the free times, when that is what the notes give
  "limits"   {"words": 90, "questions": 1}    20 words more for each further thing they asked

returns.json
  "as_of", "country", "holidays", "reason_max_age_days": 90, "per_day": 5
  "returns"  [{"id": "D1", "account", "person", "said", "said_on", "come_back", "reason": what is new since then, "reason_date",
      "condition": what they were waiting for, "condition_met": true, false or null when unknown, "condition_day": when it is due,
      "promised": {"what", "by": day, "done_on"} what we said we would send in between;   "postponed": how many times they said not now;
      "blocked": "opted out", "left", "open deal", "customer" or "with a colleague";   "draft": the text;   "done_on"}]
  "suppression" [{"account", "person", "date"}]
"""
import csv, datetime as dt, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

# class: (rank, what happens to this person's open steps, working days until we should have acted, other people at the company)
CLASSES = {
    "opt out": (0, "stop", 0, "hold until the owner of the account decides"),
    "complaint": (0, "stop", 0, "pause"),
    "customer": (1, "stop", 0, "stop"),          # an existing customer got a prospecting message
    "meeting": (1, "stop", 0, "pause"),
    "question": (1, "stop", 0, "pause"),         # a real question, also about price
    "aside": (1, None, 0, None),                 # a word to us alone ("between us"); with "keep_out"
    "send info": (2, "stop", 1, None),
    "referral": (2, "stop", 1, None),
    "left": (3, "stop", 2, None),
    "not now": (3, "stop", 1, None),
    "no": (4, "stop", 1, None),
    "away": (5, "move", 2, None),
    "bounced": (5, "stop e-mail", 2, None),
}
OPEN = ("bekliyor", "taslak hazir", "pending", "draft ready")
MAIL = ("e-posta", "eposta", "e-mail", "email")
HEAD = {"account": ("hesap", "account"), "person": ("kişi (rol)", "kişi", "contact (role)", "contact", "person"), "step": ("adım", "step"),
        "date": ("tarih", "date"), "channel": ("kanal", "channel"), "status": ("durum", "status"), "by": ("gönderen", "sahibi", "by", "owner", "rep")}
D = pc.day
ONE = dt.timedelta(days=1)

EXAMPLE = {
    "as_of": "2027-01-06", "country": "TR", "tz": "Europe/Istanbul",
    "replies": [
        {"id": "Y1", "account": "Example Foods", "person": "IT Manager", "received": "2027-01-06", "class": "meeting", "said": "Friday afternoon works, what does it cost?",
         "also": ["question"], "slots": ["2027-01-08T14:00", "2027-01-08T16:00"], "minutes": 30, "draft": "Friday works for us too. Does 14:00 or 16:00 suit you?"},
        {"id": "Y2", "account": "Example Steel", "person": "CIO", "received": "2027-01-05", "class": "opt out", "said": "Please do not write to me again."},
        {"id": "Y3", "account": "Example Retail", "person": "Data Lead", "received": "2027-01-05", "class": "away", "back_on": "2027-01-18", "said": "Out of office until 15 January."}],
    "steps": [
        {"account": "Example Foods", "person": "IT Manager", "step": 2, "date": "2027-01-08", "channel": "E-mail", "status": "pending", "by": "BDR"},
        {"account": "Example Foods", "person": "CFO", "step": 1, "date": "2027-01-11", "channel": "E-mail", "status": "pending", "by": "BDR"},
        {"account": "Example Steel", "person": "CIO", "step": 2, "date": "2027-01-07", "channel": "Call", "status": "pending", "by": "Colleague"},
        {"account": "Example Retail", "person": "Data Lead", "step": 2, "date": "2027-01-08", "channel": "E-mail", "status": "pending", "by": "BDR"},
        {"account": "Example Retail", "person": "Data Lead", "step": 3, "date": "2027-01-12", "channel": "Call", "status": "pending", "by": "BDR"}],
    "suppression": [], "limits": {},
}


def low(s):
    """For comparing only: all four letters i become one, so that KIRIKKALE, Kırıkkale and kirikkale are the same company."""
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "").strip()


def cal(p, *dates):
    years = {d.year for d in dates}
    hol, warn = pc.holidays(p.get("country", "TR"), range(min(years), max(years) + 2), p.get("holidays", []))
    late = any(d.month >= 11 for d in dates)
    return hol, [w for w in warn if not w[:4].isdigit() or int(w[:4]) in years or late]


def add(d, n, hol):
    """n working days after d; 0 is d itself or the next working day."""
    d = pc.next_workday(d, hol)
    for _ in range(n):
        d = pc.next_workday(d + ONE, hol)
    return d


def between(a, b, hol):
    n = 0
    while a < b:
        a += ONE
        n += not pc.not_working(a, hol)
    return n


def named(d):
    return f"{d} {d.strftime('%A')}"


def seasons(d, hol):
    """Weeks in which a first message or a return lands badly."""
    fasts = [k for k, v in hol.items() if v == "Ramazan Bayramı" and hol.get(k - ONE) != v]
    out = [f"in Ramazan (ends {k - ONE})" for k in fasts if 0 < (k - d).days <= 29]
    near = [k for k in (d + dt.timedelta(days=i) for i in range(-3, 4)) if k in hol]
    return out + ([f"{hol[near[0]]} on {near[0]} is in the same days"] if near else [])


def read_steps(path):
    rows = list(csv.reader(open(path, encoding="utf-8-sig", newline="")))
    if rows and len(rows[0]) == 1 and ";" in rows[0][0]:
        rows = list(csv.reader(open(path, encoding="utf-8-sig", newline=""), delimiter=";"))
    if not rows:
        sys.exit(f"{path}: empty")
    head, col = [low(h) for h in rows[0]], {}
    for k, names in HEAD.items():
        for n in names:
            if low(n) in head:
                col[k] = head.index(low(n))
                break
    miss = [k for k in ("account", "person", "date", "channel", "status") if k not in col]
    if miss:
        sys.exit(f"{path}: no column for {', '.join(miss)}; found {', '.join(rows[0])}")
    return [{k: r[i].strip() if i < len(r) else "" for k, i in col.items()} for r in rows[1:] if any(r)]


def check_input(p, steps):
    errs, ids = [], set()
    if not p.get("as_of"):
        errs.append("as_of missing")
    for y in p.get("replies", []):
        w = f"reply {y.get('id')}"
        if y.get("id") in ids:
            errs.append(f"{w}: this id is used twice")
        ids.add(y.get("id"))
        for k in ("account", "person", "received", "said"):
            if not y.get(k):
                errs.append(f"{w}: {k} missing")
        errs += [f"{w}: class {c!r} is not one of {', '.join(CLASSES)}" for c in [y.get("class")] + y.get("also", []) if c not in CLASSES]
        for k in ("received", "back_on", "come_back"):
            if y.get(k):
                try:
                    D(y[k])
                except ValueError:
                    errs.append(f"{w}: {k} {y[k]!r} is not a day; work it out with 'when'")
        for s in y.get("slots", []):
            try:
                dt.datetime.fromisoformat(s)
            except ValueError:
                errs.append(f"{w}: slot {s!r} is not YYYY-MM-DDTHH:MM")
    for s in steps:
        try:
            D(s["date"])
        except (ValueError, KeyError):
            errs.append(f"step {s.get('step')} for {s.get('person')} at {s.get('account')}: date {s.get('date')!r} is not YYYY-MM-DD")
    return errs


def draft(who, text, most, asks_max, said_no=False):
    """Simple checks of a text we would send: length, questions, figures of money, claims."""
    words, asks, flags = len(text.split()), len(re.findall(r"\?+", text)), []
    if words > most:
        flags.append(f"{who}: the draft has {words} words (limit {most})")
    if asks > asks_max:
        flags.append(f"{who}: the draft asks {asks} questions (limit {asks_max})")
    if asks and said_no:
        flags.append(f"{who}: the draft asks something of somebody who said no")
    money = re.findall(r"%\s?\d+|\d+\s?%|yüzde \w+|\d+ per ?cent|[€$£₺]\s?\d[\d.,]*|\d[\d.,]*\s?(?:bin |milyon )?(?:TL|TRY|USD|EUR|GBP|lira|dolar|euro|avro)\b", text, re.I)
    if money:
        flags.append(f"{who}: the draft names {', '.join(money)}; is it in the context and within the sender's authority?")
    claims = sorted({m.lower() for m in re.findall(r"certifi\w*|guarante\w*|SOC ?2|ISO ?\d+|sertifika\w*|garanti\w*|belgeli", text, re.I)})
    if claims:
        flags.append(f"{who}: the draft speaks of {', '.join(claims)}; compare it word for word with the context, its date too")
    if re.search(r"\b(ekte|ekteki|ekledim|attached|enclosed)\b", text, re.I):
        flags.append(f"{who}: the draft says something is attached; does it exist?")
    return {"words": words, "questions": asks}, flags


def plan(p, steps=None):
    steps = steps if steps is not None else p.get("steps", [])
    errs = check_input(p, steps)
    if errs:
        return {"errors": errs}
    today = D(p["as_of"])
    hol, warn = cal(p, today)
    lim = {"words": 90, "questions": 1, **p.get("limits", {})}
    gap = p.get("days_between_steps", 2)
    same = lambda a, b: low(a["account"]) == low(b["account"]) and low(a["person"]) == low(b["person"])
    open_ = [s for s in steps if low(s.get("status")) in OPEN]
    flags, notes, out, changed = [], list(warn), [], {}

    # several messages of one person: an automatic one falls away beside something they wrote; written ones are read together
    use, dropped = [], []
    for y in p.get("replies", []):
        others = [z for z in p["replies"] if z is not y and same(y, z)]
        if y.get("replaced_by") or (y["class"] == "away" and any(z["class"] != "away" for z in others)):
            dropped.append(y["id"])
            continue
        use.append(y)
        later = [z["id"] for z in others if z["class"] not in ("away", "aside") and z["id"] > y["id"]]
        if y["class"] not in ("away", "aside") and later:
            notes.append(f"{y['id']} and {', '.join(later)} are from the same person: read them together; where they contradict each other the later one counts (\"replaced_by\")")

    def rank(y):
        return min(CLASSES[c][0] for c in [y["class"]] + y.get("also", []))

    order = sorted(use, key=lambda y: (rank(y), y["received"]))
    stop_all = {low(y["account"]): y for y in use if y.get("whole_company") or y["class"] == "customer"}
    for y in order:
        classes = [y["class"]] + y.get("also", [])
        main = min(classes, key=lambda c: CLASSES[c][0])
        got = D(y["received"])
        by = add(got, CLASSES[main][2], hol)
        row = {"id": y["id"], "account": y["account"], "person": y["person"], "class": " + ".join(classes), "act_by": named(max(by, pc.next_workday(today, hol)))}
        late = between(got, today, hol)
        if by < today:
            row["waiting"] = f"{late} working day{'s' if late > 1 else ''} since {got}"
            if CLASSES[main][0] <= 1 and late > 1:
                flags.append(f"{y['id']}: {main}, waiting for {late} working days; answer it first and do not explain the delay at length")
        effect = "stop" if "opt out" in classes else CLASSES[y["class"]][1]
        mine = sorted((s for s in open_ if same(s, y)), key=lambda s: s["date"])
        prev, shift_from = None, None
        for s in mine:
            key = (low(s["account"]), low(s["person"]), str(s.get("step")), s["channel"])
            if effect == "stop" or (effect == "stop e-mail" and low(s["channel"]) in MAIL):
                changed[key] = (s, "stop", y["id"], None)
            elif effect == "move":
                if not y.get("back_on"):
                    changed[key] = (s, "pause", y["id"], None)
                    continue
                first = add(D(y["back_on"]), 1, hol)
                keep = between(D(prev["date"]), D(s["date"]), hol) if prev else 0
                new = max(D(s["date"]), first) if not prev else max(D(s["date"]), add(shift_from, max(keep, gap), hol))
                new = pc.next_workday(new, hol)
                if str(new) != s["date"]:
                    changed[key] = (s, "move", y["id"], new)
                prev, shift_from = s, new
        if y["class"] == "bounced" and any(low(s["channel"]) not in MAIL for s in mine):
            notes.append(f"{y['id']}: the call or LinkedIn step stays and is now the first contact; nothing about an earlier e-mail")
        if y["class"] == "away" and not y.get("back_on"):
            flags.append(f"{y['id']}: no day given for the return; steps are paused, look again in five working days ({named(add(today, 5, hol))})")
        if y["class"] == "not now":
            if not y.get("come_back"):
                flags.append(f"{y['id']}: not now without a day to come back; use the day they gave ('when'), or ask in the thank-you")
            else:
                c, h2 = D(y["come_back"]), cal(p, D(y["come_back"]))[0]
                n = pc.next_workday(c, h2)
                row["come_back"] = named(n) + (f" (moved from {c}, {pc.not_working(c, h2)})" if n != c else "")
                row["come_back_notes"] = seasons(n, h2)
                if n <= today:
                    flags.append(f"{y['id']}: come back on {n} is not in the future")
        if "referral" in classes:
            if y.get("to"):
                notes.append(f"{y['id']}: a new row for {y['to']} at {y['account']}, first message today; one follow-up about five working days later ({named(add(today, 5, hol))})")
            if not y.get("to"):
                flags.append(f"{y['id']}: a referral without the role we were sent to")
            else:
                there = [s for s in steps if low(s["account"]) == low(y["account"]) and low(s["person"]) == low(y["to"])]
                if there:
                    flags.append(f"{y['id']}: {y['to']} at {y['account']} is already in the plan ({len(there)} steps); one thread, not two")
        # the others at the same company
        others = sorted({s["person"] for s in open_ if low(s["account"]) == low(y["account"]) and not same(s, y)} - {s["person"] for s in open_ for z in use for w in z.get("keep_out", []) if low(z["account"]) == low(y["account"]) and low(w) == low(s["person"])})
        rule = "stop" if low(y["account"]) in stop_all else next((CLASSES[c][3] for c in sorted(classes, key=lambda c: CLASSES[c][0]) if CLASSES[c][3]), None)
        if others and rule:
            row["others_there"] = {"who": others, "do": rule}
            for s in open_:
                if low(s["account"]) == low(y["account"]) and not same(s, y):
                    changed.setdefault((low(s["account"]), low(s["person"]), str(s.get("step")), s["channel"]), (s, rule, y["id"], None))
            if rule not in ("stop", "pause"):
                flags.append(f"{y['id']}: {', '.join(others)} at {y['account']} in the plan: {rule}")
        # somebody they asked us to leave out: held until they say otherwise
        for who in y.get("keep_out", []):
            for s in open_:
                if low(s["account"]) == low(y["account"]) and low(s["person"]) == low(who):
                    changed[(low(s["account"]), low(s["person"]), str(s.get("step")), s["channel"])] = (s, f"hold until {y['person']} agrees", y["id"], None)
                    if s.get("by"):
                        notes.append(f"{y['id']}: tell {s['by']} to hold the {s['channel']} to {who}, without {y['person']}'s reason")
        # steps already sent after a refusal
        if "opt out" in classes:
            row["suppression"] = {"account": y["account"], "person": y["person"], "date": y["received"], "channels": "all"}
            who = sorted({s["by"] for s in mine if s.get("by")})
            if len(who) > 1:
                notes.append(f"{y['id']}: steps of {' and '.join(who)} stop; tell each of them")
        for s in p.get("suppression", []):
            if same(s, y) and s.get("date", "") < y["received"]:
                flags.append(f"{y['id']}: {y['person']} at {y['account']} had already asked us to stop on {s.get('date')}; find out what went out after that and why")
        # the draft
        if y.get("draft"):
            row["draft"], f = draft(y["id"], y["draft"], lim["words"] + 20 * (max(y.get("asked", 1), 1) - 1), lim["questions"], "opt out" in classes or y["class"] == "no")
            flags += f
        out.append(row)

    # nobody on the suppression list still in the plan
    for s in open_:
        if any(same(s, z) for z in p.get("suppression", [])):
            changed[(low(s["account"]), low(s["person"]), str(s.get("step")), s["channel"])] = (s, "stop", "suppression list", None)
            flags.append(f"step {s.get('step')} on {s['date']} is for {s['person']} at {s['account']}, who is on the suppression list")
    flags += slots(p, use, hol, today)
    keyed = sorted(changed.values(), key=lambda c: (c[0]["date"], c[0]["account"]))
    return {"as_of": named(today),
            "do_not_send_today": [f"{s['account']}, {s['person']}: {s['channel']} of {s['date']}" + (f", now {named(new)}" if new else "") for s, what, why, new in keyed if D(s["date"]) <= today],
            "answer_in_this_order": out, "same_person_twice": dropped,
            "steps": [{"account": s["account"], "person": s["person"], "step": s.get("step"), "channel": s["channel"], "planned": s["date"], "by": s.get("by"),
                       "do": what + (f" to {named(new)}" if new else ""), "because": why} for s, what, why, new in keyed],
            "come_back": [{"account": r["account"], "person": r["person"], "day": r["come_back"]} for r in out if r.get("come_back")],
            "flags": flags, "notes": notes}


def verify(p, old, new):
    """Compares the tracker we give back with what plan() says about the one we got."""
    res = plan(p, old)
    if res.get("errors"):
        return res
    key = lambda s: (low(s["account"]), low(s["person"]), str(s.get("step") or ""), low(s["channel"]))
    now, bad = {key(s): s for s in new}, []
    for s in old:
        if key(s) not in now:
            bad.append(f"row lost: {s['account']}, {s['person']}, step {s.get('step')} ({s['channel']})")
    for c in res["steps"]:
        s = now.get((low(c["account"]), low(c["person"]), str(c.get("step") or ""), low(c["channel"])))
        if not s:
            continue
        is_open = low(s["status"]) in OPEN
        if c["do"].startswith("move"):
            to = c["do"].split()[2]
            if not is_open or s["date"] != to:
                bad.append(f"{c['account']}, {c['person']}, step {c['step']}: should be open on {to}, is {s['status']} on {s['date']}")
        elif is_open:
            bad.append(f"{c['account']}, {c['person']}, step {c['step']} ({c['channel']}, {s['date']}): should {c['do']}, is still {s['status']}")
    had = {key(s) for s in old}
    said_stop = [y for y in p.get("replies", []) if "opt out" in [y["class"]] + y.get("also", [])] + p.get("suppression", [])
    for s in new:
        if key(s) not in had and low(s["status"]) in OPEN:
            if any(low(s["account"]) == low(z["account"]) and low(s["person"]) == low(z["person"]) for z in said_stop):
                bad.append(f"new row for {s['person']} at {s['account']}, who asked us to stop")
            w = pc.not_working(D(s["date"]), cal(p, D(s["date"]))[0])
            if w:
                bad.append(f"new row for {s['person']} at {s['account']} on {s['date']}: {w}")
    return {"ok": not bad, "problems": bad, "rows": {"before": len(old), "after": len(new)}}


def slots(p, replies, hol, today):
    from zoneinfo import ZoneInfo
    flags, taken = [], []
    ours = ZoneInfo(p.get("tz", "Europe/Istanbul"))
    for y in replies:
        if not y.get("slots"):
            continue
        theirs = ZoneInfo(y.get("tz_theirs") or p.get("tz", "Europe/Istanbul"))
        land = y.get("country_theirs") or p.get("country", "TR")
        shown = []
        for s in y["slots"]:
            a = dt.datetime.fromisoformat(s).replace(tzinfo=ours)
            b = a + dt.timedelta(minutes=y.get("minutes", 30))
            t = a.astimezone(theirs)
            shown.append(f"{t.strftime('%A %d %B %H:%M')} their time ({a.strftime('%H:%M')} ours)" if theirs.key != ours.key else a.strftime("%A %d %B %H:%M"))
            hol2 = pc.holidays(land, [a.year], p.get("holidays_theirs", []))[0] if land != p.get("country", "TR") else hol
            for d, h, side in ((a.date(), hol, "ours"), (t.date(), hol2, "theirs")):
                w = pc.not_working(d, h)
                if w and not (side == "theirs" and hol2 is hol):
                    flags.append(f"{y['id']}: {s} is not a working day ({w}, {side})")
            for who, blocks in p.get("busy", {}).items():
                for u, v in blocks:
                    if a < dt.datetime.fromisoformat(v).replace(tzinfo=ours) and dt.datetime.fromisoformat(u).replace(tzinfo=ours) < b:
                        flags.append(f"{y['id']}: {s} clashes with {who} ({u[11:]}-{v[11:]})")
            for who, blocks in p.get("free", {}).items():
                if not any(dt.datetime.fromisoformat(u).replace(tzinfo=ours) <= a and b <= dt.datetime.fromisoformat(v).replace(tzinfo=ours) for u, v in blocks):
                    flags.append(f"{y['id']}: {s} is not in the free times of {who}")
            if a.date() <= today:
                flags.append(f"{y['id']}: {s} is today or past; offer a later one unless they asked for today")
            for x, z, side in ((a, b, "our"), (t, b.astimezone(theirs), "their")):
                if x.hour < 9 or z.hour > 18 or (z.hour == 18 and z.minute):
                    flags.append(f"{y['id']}: {s} is {x.strftime('%H:%M')}-{z.strftime('%H:%M')} in {side} time, outside 9-18")
                    if theirs.key == ours.key:
                        break
            for a2, b2, other in taken:
                if a < b2 and a2 < b and other != y["id"]:
                    flags.append(f"{y['id']} and {other} are offered the same time ({s}); whoever answers second gets a no")
            taken.append((a, b, y["id"]))
        y["_shown"] = shown
    return flags


def due(p, as_of, days=7):
    today = D(as_of)
    hol, warn = cal(p, today, today + dt.timedelta(days=days))
    age, per_day = p.get("reason_max_age_days", 90), p.get("per_day", 5)
    end = today + dt.timedelta(days=days)
    errs = [f"return {r.get('id')}: {k} missing" for r in p.get("returns", []) for k in ("account", "person", "said", "come_back") if not r.get(k)]
    if errs:
        return {"errors": errs}
    go, blocked, wait, later, promises, flags, seen, load = [], [], [], [], [], [], {}, {}
    lim = {"words": 90, "questions": 1, **p.get("limits", {})}
    for r in sorted(p["returns"], key=lambda r: r["come_back"]):
        if r.get("done_on"):
            continue
        c = D(r["come_back"])
        line = {"id": r.get("id"), "account": r["account"], "person": r["person"], "said": r["said"], "said_on": r.get("said_on"), "agreed_day": r["come_back"]}
        no = next((z for z in p.get("suppression", []) if low(z["account"]) == low(r["account"]) and low(z["person"]) == low(r["person"])), None)
        if no or r.get("blocked"):
            blocked.append({**line, "why": f"opted out on {no.get('date')}" if no else r["blocked"]})
            if r.get("draft"):
                flags.append(f"{r.get('id')} {r['account']}: there is a draft for somebody who is not to be written to")
            continue
        due_thing = r.get("promised")
        if due_thing and not due_thing.get("done_on"):
            by = D(due_thing["by"]) if due_thing.get("by") else today
            if by <= end:
                promises.append({"id": r.get("id"), "account": r["account"], "person": r["person"], "what": due_thing["what"], "send_by": named(pc.next_workday(max(by, today + ONE), hol)), "late": by < today or None})
        if c > end:
            later.append({"id": r.get("id"), "account": r["account"], "agreed_day": r["come_back"]})
            continue
        if r.get("condition") and r.get("condition_met") is False:
            w = {**line, "why": f"{r['condition']}: has not happened"}
            if r.get("condition_day"):
                k = D(r["condition_day"])
                w["new_day"] = named(add(k + ONE, 1, cal(p, k)[0]))
            else:
                flags.append(f"{r.get('id')} {r['account']}: no day known for '{r['condition']}'; find out when, otherwise the row has no return day")
            wait.append(w)
            continue
        d = max(pc.next_workday(c, hol), pc.next_workday(today, hol))
        while load.get(d, 0) >= per_day:
            d = pc.next_workday(d + ONE, hol)
        load[d] = load.get(d, 0) + 1
        line["write_on"] = named(d)
        if c < today:
            line["overdue"] = f"{between(c, today, hol)} working days"
        w = seasons(d, hol)
        if w:
            line["notes"] = w
        if r.get("postponed", 1) > 1:
            flags.append(f"{r.get('id')} {r['account']}: not now for the {r['postponed']}. time; ask whether to come back at all, or close it")
        elif not r.get("reason"):
            flags.append(f"{r.get('id')} {r['account']}: nothing new to say yet; find a reason, or write only that the day they named has come")
        elif not r.get("reason_date"):
            flags.append(f"{r.get('id')} {r['account']}: the new reason has no date")
        elif (d - D(r["reason_date"])).days > age:
            flags.append(f"{r.get('id')} {r['account']}: the reason is {(d - D(r['reason_date'])).days} days old (limit {age})")
        elif r.get("said_on") and r["reason_date"] <= r["said_on"]:
            flags.append(f"{r.get('id')} {r['account']}: the reason is older than their answer; they knew it when they said not now")
        if r.get("condition") and r.get("condition_met") is None:
            flags.append(f"{r.get('id')} {r['account']}: whether '{r['condition']}' has happened is not known; ask it as the question")
        a = low(r["account"])
        if a in seen:
            flags.append(f"{r.get('id')} and {seen[a]}: two people at {r['account']} in the same days; first the one with the new reason or the nearer date of their own, the other after the answer or five working days later ({named(add(d, 5, hol))})")
        seen[a] = r.get("id")
        if r.get("draft"):
            line["draft"], f = draft(f"{r.get('id')} {r['account']}", r["draft"], lim["words"], lim["questions"])
            flags += f
        go.append(line)
    return {"as_of": named(today), "until": str(end), "write": go, "promised": promises, "blocked": blocked, "waiting_for_a_condition": wait, "later": later, "flags": flags, "notes": warn}


def when(argv):
    def v(k):
        return argv[argv.index(k) + 1] if k in argv else None
    p = {"country": v("--country") or "TR"}
    if v("--month"):
        y, m = map(int, v("--month").split("-"))
        base, how = dt.date(y, m, 1), "the first week that begins after the 1st: the days before are for closing the last month"
    elif v("--done-in"):
        y, m = map(int, v("--done-in").split("-"))
        base, how = dt.date(y + m // 12, m % 12 + 1, 1) - ONE, "the last full week of the month: at its beginning it is not finished"
    elif v("--quarter"):
        y, q = v("--quarter").upper().split("-Q")
        base, how = dt.date(int(y), 3 * int(q) - 2, 1), "the first week of the quarter that begins after the 1st"
    elif v("--weeks"):
        base, how = D(v("--from")) + dt.timedelta(weeks=int(v("--weeks"))), "that many weeks later"
    elif v("--after"):
        base, how = D(v("--after")), "two working days after it, so that they are back at their desk"
    else:
        base, how = D(v("--day")), "the day itself, or the next working day"
    hol, warn = cal(p, base)
    if v("--month") or v("--quarter"):
        base += dt.timedelta(days=(7 - base.weekday()) % 7 or 7)       # the Monday after the 1st
        d = pc.next_workday(base + ONE, hol)                                # not on the Monday
        d = add(d, 1, hol) if d != base + ONE else d                        # nor on the first day after a holiday
    elif v("--done-in"):
        d = pc.next_workday(base - dt.timedelta(days=(base.weekday() - 4) % 7 + 3), hol)       # Tuesday of the last week whose Friday is in the month
    elif v("--after"):
        d = add(base + ONE, 1, hol)
    else:
        d = pc.next_workday(base, hol)
    return {"day": named(d), "how": how, "notes": seasons(d, hol) + warn}


def main(argv):
    if "--example" in argv:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    if argv and argv[0] == "when" and any(k in argv for k in ("--month", "--done-in", "--quarter", "--weeks", "--after", "--day")):
        res = when(argv)
    elif len(argv) > 1 and argv[0] == "plan":
        p = json.load(open(argv[1], encoding="utf-8"))
        res = plan(p, read_steps(argv[argv.index("--steps") + 1]) if "--steps" in argv else None)
        for r in res.get("answer_in_this_order", []):
            y = next(y for y in p["replies"] if y["id"] == r["id"])
            if y.get("_shown"):
                r["times"] = y["_shown"]
    elif len(argv) > 5 and argv[0] == "verify" and "--steps" in argv and "--after" in argv:
        res = verify(json.load(open(argv[1], encoding="utf-8")), read_steps(argv[argv.index("--steps") + 1]), read_steps(argv[argv.index("--after") + 1]))
    elif len(argv) > 3 and argv[0] == "due" and "--as-of" in argv:
        res = due(json.load(open(argv[1], encoding="utf-8")), argv[argv.index("--as-of") + 1], int(argv[argv.index("--days") + 1]) if "--days" in argv else 7)
    else:
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
