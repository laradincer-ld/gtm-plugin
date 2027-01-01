#!/usr/bin/env python3
"""Check the specification of an automation, run its rules over past records, count what it costs and how long a result takes.
Standard library only. Builds nothing, switches nothing on, changes no record.

Usage
  spec.py check  SPEC.json
        what blocks it, what is needed before it is switched on, what is good to have
  spec.py replay SPEC.json RECORDS.csv [--date COLUMN] [--id COLUMN] [--list FILE.csv[:COLUMN]=NAME ...]
        the rules of the specification over records of the past: how many would have gone through, which rule stopped the others,
        what the pause and the key against doing twice held back, who would have got how many, the busiest day and week
  spec.py volume SPEC.json [--per-month N] [--through 0.6] [--plan-limit N] [--seconds 20] [--account workspace|consumer]
        what a month uses in the tool named in the specification, and whether the plan is enough
  spec.py effect --base 0.08 --hoped 0.12 --per-month 120 [--share 0.5]
        how many records each group needs before a difference of that size can be told from chance, and how many months that is
  spec.py --example
        an example specification (a firm that hires out machines)

Rules (leave_out, and "if" in routing): {"field": "...", "op": "...", "value": ...}
  op: empty, filled, equals, not_equals, contains, not_contains, in, not_in, free_mail, older_than_days, within_days, over, under
  value of in / not_in: a list, or "@NAME" for a list given with --list (compared as written, as an address, and by its domain)
Percentages are shares (0.08). Dates YYYY-MM-DD, DD.MM.YYYY or with a time.
"""
import csv, datetime as dt, json, math, re, sys
from collections import Counter

FREE = {"gmail.com", "hotmail.com", "outlook.com", "yahoo.com", "icloud.com", "live.com", "msn.com", "yandex.com", "proton.me", "protonmail.com", "gmx.de", "web.de", "googlemail.com", "hotmail.com.tr", "yahoo.com.tr", "outlook.com.tr", "windowslive.com", "mynet.com", "yandex.com.tr", "aol.com"}
OUTSIDE = {"message_outside", "money"}
KINDS = {"read", "write", "message_inside", "message_outside", "draft", "decide", "ai", "wait", "money"}
NEVER = r"(fiyat|indirim|iskonto|sözleşme|taahhüt|iade|kredi tanı|price|discount|contract|refund|credit)"
DOES = r"(offer|give|grant|approve|sign|accept|change|set |apply|promise|quote|send|uygula|onayla|ver|tanımla|imzala|öner|teklif|gönder|yaz|değiştir|belirle)"
EXAMPLE = {
    "name": "Word before a hired machine is due back", "purpose": "Fewer machines come back late", "tool": "zapier",
    "owner": "Head of hire", "stand_in": "Workshop", "runs_as": "shared account of the hire desk",
    "trigger": {"what": "every morning at 8, contracts that end tomorrow", "how": "by the clock", "key": "contract number and end date", "watches": ["end date"]},
    "leave_out": [{"field": "Returned", "op": "filled", "why": "already back"}, {"field": "Mobile", "op": "empty", "why": "no number: the desk calls"}, {"field": "Mobile", "op": "in", "value": "@stop", "why": "asked not to be written to"}],
    "steps": [
        {"do": "read tomorrow's contracts", "app": "Hire list", "kind": "read", "on_failure": "tell the head of hire at 8:15"},
        {"do": "note 'reminded on' beside the contract", "app": "Hire list", "kind": "write", "writes": ["reminded on"], "on_failure": "try twice, then tell the desk"},
        {"do": "prepare the message with machine, place and hour", "app": "Messages", "kind": "draft", "on_failure": "tell the desk"},
        {"do": "send the message", "app": "Messages", "kind": "message_outside", "approval": "Hire desk, one look at the list at 8:30", "on_failure": "stays a draft, the desk calls"}],
    "routing": [{"if": [{"field": "Yard", "op": "equals", "value": "Westlea"}], "to": "Desk West"}, {"to": "Desk North"}],
    "pause": {"per": "Mobile", "days": 1}, "limits": {"per_day": 20, "stop_if": "more than 20 in a day"}, "log": "sheet 'Reminders', one line each",
    "measure": {"what": "machines back on the day agreed", "now": 0.71, "target": 0.85, "compare_with": "the six weeks before", "look_on": "2026-06-15", "who": "Head of hire"},
    "off": {"how": "switch in the tool", "who": "Head of hire, Workshop", "undo": "delete the lines of that day from the sheet; what was sent stays sent"},
    "tests": [{"case": "a normal contract", "expect": "one line, one draft"}, {"case": "the same contract twice", "expect": "still one line"}, {"case": "a number on the stop list", "expect": "nothing"}]}


def fold(s):
    return str(s or "").replace("İ", "i").replace("I", "ı").lower().replace("ı", "i").translate(str.maketrans("şğüöçâîû", "sguocaiu")).strip()


def day(s):
    s = str(s or "").strip()
    m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = map(int, m.groups())
    else:
        m = re.match(r"(\d{1,2})[./](\d{1,2})[./](\d{4})", s)
        if not m:
            return None
        d, mo, y = map(int, m.groups())
    try:
        return dt.date(y, mo, d)
    except ValueError:
        return None


def num(s):
    s = re.sub(r"[^\d,.\-]", "", str(s or ""))
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".") if len(s.split(",")[-1]) != 3 else s.replace(",", "")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    try:
        return float(s)
    except ValueError:
        return None


def table(path):
    raw = open(path, "rb").read()
    for enc in ("utf-8-sig", "cp1254", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    head = text.split("\n", 1)[0]
    sep = max(";,\t", key=head.count)
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if k is not None} for r in csv.DictReader(text.splitlines(), delimiter=sep)]


def column(row, name):
    for k in row:
        if fold(k) == fold(name):
            return row[k]
    raise KeyError(f"no column '{name}'; there are: {', '.join(row)}")


def holds(rule, row, today, lists):
    op, v, x = rule["op"], rule.get("value"), column(row, rule["field"])
    f = fold(x)
    if op == "empty":
        return not f
    if op == "filled":
        return bool(f)
    if op == "free_mail":
        return f.split("@")[-1] in FREE
    if op in ("in", "not_in"):
        L = lists.get(v[1:]) if isinstance(v, str) and v.startswith("@") else {fold(i) for i in (v if isinstance(v, list) else [v])}
        if L is None:
            raise KeyError(f"list {v} is not given: --list FILE.csv:COLUMN={v[1:]}")
        hit = bool(f) and (f in L or ("@" in f and (f.split("@")[-1] in L or "@" + f.split("@")[-1] in L)))
        return hit if op == "in" else not hit
    if op in ("contains", "not_contains"):
        hit = any(fold(i) in f for i in (v if isinstance(v, list) else [v]))
        return hit if op == "contains" else not hit
    if op in ("equals", "not_equals"):
        return (f == fold(v)) == (op == "equals")
    if op in ("older_than_days", "within_days"):
        d = day(x)
        if not d:
            return op == "older_than_days"
        return ((today - d).days > float(v)) == (op == "older_than_days")
    if op in ("over", "under"):
        n = num(x)
        return n is not None and (n > float(v) if op == "over" else n < float(v))
    raise ValueError(f"unknown op '{op}'")


def check(S):
    block, before, nice = [], [], []
    T, steps = S.get("trigger") or {}, S.get("steps") or []
    txt = lambda s: f"step {s.get('_n')} ({s.get('do', '?')})"
    for i, s in enumerate(steps, 1):
        s["_n"] = i
        k = s.get("kind")
        if k not in KINDS:
            before.append(f"{txt(s)}: no kind, or an unknown one ({k}); one of {', '.join(sorted(KINDS))}")
        decides = re.search(NEVER, s.get("do", "").lower()) and re.search(DOES, s.get("do", "").lower())
        if k == "money" or (decides and k in ("decide", "ai", "write", "message_outside") and not s.get("approval")):
            if not s.get("approval"):
                block.append(f"{txt(s)}: decides or promises money or terms without a person; that is never automated")
        if k == "message_outside" and not s.get("approval"):
            block.append(f"{txt(s)}: goes to somebody outside without a person looking at it; make it a draft, or name who approves")
        if k in ("write", "message_outside", "message_inside", "draft", "ai") and not s.get("on_failure"):
            before.append(f"{txt(s)}: nothing says what happens when it fails")
        hit = {fold(w) for w in s.get("writes", [])} & {fold(w) for w in T.get("watches", [])}
        if hit:
            (before if S.get("loop_guard") else block).append(f"{txt(s)}: writes {', '.join(sorted(hit))}, which is what starts it: it would start itself again" + (f" (guard given: {S['loop_guard']}; test it)" if S.get("loop_guard") else ""))
        if k == "ai" and not any(t.get("approval") for t in steps[i - 1:]) and any(t.get("kind") in OUTSIDE | {"write"} for t in steps[i:]):
            before.append(f"{txt(s)}: what the model writes goes on without anybody reading it")
    if not T.get("what"):
        block.append("nothing says what starts it")
    if not steps:
        block.append("no steps")
    if not T.get("key"):
        before.append("no key against doing it twice: by what is a record recognised that has been through already?")
    if not S.get("owner"):
        block.append("nobody owns it")
    elif not S.get("stand_in"):
        before.append("no stand-in for the owner")
    if not (S.get("off") or {}).get("how"):
        block.append("nothing says how it is switched off")
    elif not S["off"].get("undo"):
        before.append("nothing says how to undo what it has written")
    contact = [s for s in steps if s.get("kind") in ("message_outside", "draft")]
    words = " ".join(fold(json.dumps(r, ensure_ascii=False)) for r in S.get("leave_out", []))
    if contact and not re.search(r"ret |ret\b|istemiyor|yazma|opt|stop|unsub|do not|not to be|refus|abonelik", words):
        block.append("people are written to, but those who asked not to be are not left out")
    if contact and not S.get("pause"):
        before.append("people are written to, but there is no pause before the same person or company is written to again")
    if not S.get("leave_out"):
        before.append("nobody and nothing is left out: customers, colleagues, tests, competitors?")
    if re.search(r"person|kişisel|private|@gmail|benim hesab|my account", fold(S.get("runs_as", "")) + S.get("runs_as", "").lower()):
        before.append("it runs on somebody's own account: it stops when the person leaves or changes the password")
    elif not S.get("runs_as"):
        before.append("nothing says on whose account it runs")
    L = S.get("limits") or {}
    if not L.get("per_day") and not L.get("stop_if"):
        before.append("no limit: a wrong import would go through it in full")
    if not S.get("log"):
        before.append("no log: afterwards nobody can say what it did to whom")
    M = S.get("measure") or {}
    for k, w in (("what", "what should get better"), ("now", "the value today"), ("look_on", "the day on which it is looked at"), ("who", "who looks at it")):
        if M.get(k) in (None, ""):
            before.append(f"measure: {w} is missing")
    if not M.get("compare_with"):
        nice.append("measure: compared with what? A group without it, or the weeks before")
    tests = " ".join(fold(t.get("case", "")) for t in S.get("tests", []))
    for w, pat in (("the same record twice", r"twice|iki kez|tekrar|ayni|ikinci|same|again"), ("an empty or broken field", r"empty|bos|eksik|broken|bozuk|missing|gecersiz|without"), ("somebody who must be left out", r"stop|ret|musteri|customer|left out|opt|istemey|rakip|competitor|outside"), ("a tool that does not answer", r"fail|hata|down|kapali|cevap verm|answer|cok|error|timeout|unreach")):
        if not re.search(pat, tests):
            nice.append(f"no test for {w}")
    if S.get("routing") and S["routing"][-1].get("if"):
        before.append("routing: no last line for everything that fits no rule")
    ends = {fold(r.get("to", "")) for r in S.get("routing", [])}
    if S.get("routing") and not S.get("when_nobody_reacts") and ends:
        nice.append("routing: what happens when the person it goes to does not react or is away")
    for s in steps:
        s.pop("_n", None)
    return {"blocks_it": block, "before_it_is_switched_on": before, "good_to_have": nice, "ready": not block and not before}


def replay(S, rows, date=None, rid=None, lists=None):
    lists, T = lists or {}, S.get("trigger") or {}
    dates = [day(column(r, date)) for r in rows] if date else [None] * len(rows)
    order = sorted(range(len(rows)), key=lambda i: (dates[i] or dt.date.min, i))
    stop, through, seen, last, to, held = Counter(), [], set(), {}, Counter(), Counter()
    P, key = S.get("pause") or {}, S.get("key_columns") or []
    first = {}
    for i in order:
        r, d = rows[i], dates[i]
        today = d or dt.date.today()
        why = next((x for x in S.get("leave_out", []) if holds(x, r, today, lists)), None)
        label = column(r, rid) if rid else f"line {i + 2}"
        if why:
            w = why.get("why") or f"{why['field']} {why['op']} {why.get('value', '')}"
            stop[w] += 1
            first.setdefault(w, label)
            continue
        if key:
            k = tuple(fold(column(r, c)) for c in key)
            if k in seen:
                held["the same record again"] += 1
                continue
            seen.add(k)
        if P.get("per") and d:
            k = fold(column(r, P["per"]))
            if P.get("by_domain") and "@" in k and k.split("@")[-1] not in FREE:
                k = k.split("@")[-1]
            if k and k in last and (d - last[k]).days < P["days"]:
                held[f"pause of {P['days']} days"] += 1
                continue
            last[k] = d
        who = next((x["to"] for x in S.get("routing", []) if all(holds(c, r, today, lists) for c in x.get("if", []))), None)
        to[who or "nobody"] += 1 if S.get("routing") else 0
        through.append((label, d, who))
    days = Counter(d for _, d, _ in through if d)
    weeks = Counter(f"{d.isocalendar()[0]}-W{d.isocalendar()[1]:02d}" for _, d, _ in through if d)
    span = (max(x for x in dates if x) - min(x for x in dates if x)).days + 1 if any(dates) else None
    out = {"records": len(rows), "period": [min(x for x in dates if x).isoformat(), max(x for x in dates if x).isoformat()] if span else None,
           "left_out": [{"why": w, "records": n, "first": first[w]} for w, n in stop.most_common()], "held_back": dict(held), "through": len(through),
           "share_through": round(len(through) / len(rows), 3) if rows else None, "without_a_date": sum(d is None for d in dates) if date else None}
    if span:
        out["per_month"] = round(len(through) / span * 30.4, 1)
        out["busiest_day"] = max(days.items(), key=lambda x: x[1]) if days else None
        out["busiest_week"] = max(weeks.items(), key=lambda x: x[1]) if weeks else None
        lim = (S.get("limits") or {}).get("per_day")
        if lim:
            out["days_over_the_limit"] = [d.isoformat() for d, n in sorted(days.items()) if n > lim]
    if S.get("routing"):
        out["goes_to"] = dict(to.most_common())
    out["first_ten_through"] = [x[0] for x in through[:10]]
    return json.loads(json.dumps(out, default=str))


def volume(S, per_month, through, limit, seconds, account):
    tool = fold(S.get("tool", "")).replace(" ", "-")
    steps = S.get("steps", [])
    acts = [s for s in steps if s.get("kind") not in ("wait", "decide") and not s.get("free")]
    passed = per_month * through
    r = {"tool": S.get("tool"), "starts_per_month": per_month, "through": round(passed)}
    if "zapier" in tool:
        r["tasks_per_month"] = round(passed * len(acts))
        r["how"] = f"{len(acts)} actions for each record that goes through; the start, filters, paths and steps of Zapier's own helpers (Formatter, Delay, Tables) are not counted, failed steps neither; AI steps can count more than one"
        r["unit"] = "tasks"
    elif "make" in tool:
        r["credits_per_month"] = round(per_month + passed * len(acts))
        r["how"] = f"one for each start that brings a record, {len(acts)} for each record that goes through; routers, filters and error handlers are free; a start that looks every few minutes costs one each time it looks, also when nothing is there; AI modules cost more"
        r["unit"] = "credits"
    elif "n8n" in tool:
        r["executions_per_month"] = round(per_month)
        r["how"] = "one for each start, however many steps; also for those left out, unless they are filtered before"
        r["unit"] = "executions"
    elif "apps" in tool:
        cap = (360, 1500) if account == "workspace" else (90, 100)
        r["minutes_per_day"] = round(per_month / 30.4 * seconds / 60, 1)
        mails = sum(s.get("kind") in ("message_outside", "message_inside") for s in steps)
        r["mail_recipients_per_day"] = round(passed / 30.4 * mails, 1)
        r["allowed"] = {"trigger_minutes_per_day": cap[0], "mail_recipients_per_day": cap[1], "minutes_per_run": 6}
        r["enough"] = r["minutes_per_day"] <= cap[0] and r["mail_recipients_per_day"] <= cap[1]
        r["how"] = f"{seconds} seconds for each run is an assumption: measure it in the test"
        return r
    else:
        r["how"] = "the tool is not known to this script: look up how it counts"
        return r
    used = next(v for k, v in r.items() if k.endswith("_per_month") and k != "starts_per_month")
    if limit:
        r["plan_limit"], r["share_of_plan"], r["enough"] = limit, round(used / limit, 2), used <= limit
    return r


def effect(base, hoped, per_month, share=0.5):
    if not (0 < base < 1 and 0 < hoped < 1) or base == hoped:
        raise ValueError("base and hoped are shares between 0 and 1, and different")
    p = (base + hoped) / 2
    n = math.ceil((1.96 * math.sqrt(2 * p * (1 - p)) + 0.84 * math.sqrt(base * (1 - base) + hoped * (1 - hoped))) ** 2 / (hoped - base) ** 2)
    small = per_month * min(share, 1 - share)
    m = n / small if small else float("inf")
    return {"each_group_needs": n, "months": round(m, 1), "how": "a difference of this size would be found four times out of five, and chance alone would show one in twenty times",
            "worth_it": "yes" if m <= 3 else "a comparison with the weeks before is more sensible: a group without it would take " + (f"{m:.0f} months" if m < 60 else "years")}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    try:
        c = argv[0]
        if c == "effect":
            r = effect(float(v("--base")), float(v("--hoped")), float(v("--per-month")), float(v("--share", 0.5)))
        else:
            S = json.load(open(argv[1], encoding="utf-8"))
            if c == "check":
                r = check(S)
            elif c == "replay":
                L = {}
                for i, a in enumerate(argv):
                    if a == "--list":
                        src, n = argv[i + 1].rsplit("=", 1)
                        f, _, col = src.partition(":")
                        t = table(f)
                        L[n] = {fold(column(x, col) if col else next(iter(x.values()), "")) for x in t} - {""}
                r = replay(S, table(argv[2]), v("--date"), v("--id"), L)
            elif c == "volume":
                r = volume(S, float(v("--per-month", (S.get("volume") or {}).get("per_month", 0))), float(v("--through", 1)), float(v("--plan-limit")) if v("--plan-limit") else None, float(v("--seconds", 20)), v("--account", "workspace"))
            else:
                print(__doc__)
                return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError, json.JSONDecodeError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
