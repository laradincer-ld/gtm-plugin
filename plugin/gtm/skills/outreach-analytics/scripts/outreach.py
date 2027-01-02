#!/usr/bin/env python3
"""Reads outreach trackers and says what was done, what came back and what can be concluded. Standard library only. Public
holidays come from plan_check.py next to this file.

Usage
  outreach.py check  --steps a.csv [b.csv ...] [--stop stop.csv] --as-of 2027-01-22
        whether the data can be used: outcomes nobody can read, dates, repeated rows, touches after somebody said stop or had
        already said yes, automatic answers, rows due and not done
  outreach.py week   --steps ... [--stop ...] --from 2027-01-18 --to 2027-01-22
        the week: done by channel, new people, answers that came in (whatever week they were written to), meetings booked,
        who is waiting for us (as far as the record shows), what is overdue, next week day by day against the busiest day and
        week so far, people never written to, calls that reached nobody, the four weeks before
  outreach.py groups --steps ... --as-of 2027-01-22 [--day 14]
        people by the week in which they were first written to, all looked at on the same day of their life (day 14), so that a
        young group is not called worse than an old one
  outreach.py by FIELD --steps ... --as-of 2027-01-22 [--within FIELD2] [--ripe 14] [--small 30]
        FIELD: persona, message, channel, cadence, who, size, sector or any column name. Per person (channel: per person
        reached on it): answered, positive, meeting, stop, each with its base and range; against the rest, corrected for the
        number of comparisons; how unevenly the groups are filled with the other fields; with --within the same inside FIELD2
  outreach.py size --base 0.08 --times 2 [--per-week 28] [--have 110] [--groups 2]
        how many people a test needs to see a rate of 8% double, in how many weeks; with --have, how far apart two groups of that
        size must end before it is more than chance (the rule for the decision, written down before the start)
  outreach.py size --wanted 12 --answered 5 --of 40
        how many new people that many answers would take at our own rate, with the range
  Every command takes --personas personas.json   {"CISO": "security", "BT Müdürü": "IT"}: role to persona

Tracker (Turkish or English headings): Kadans/Cadence, Hesap/Account, Kişi (rol)/Contact (role), Adım/Step, Tarih/Date, Kanal/Channel,
Durum/Status, Sonuç/Outcome; optional Konu/Subject, Mesaj/Message, Persona, Gönderen/Sender, Cevap tarihi/Reply date, Güncelleme/Updated.
Outcome is free text; the words below are looked for, and a date in it (YYYY-MM-DD) is the day of the answer.
"""
import csv, datetime as dt, json, math, os, re, statistics, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

HEAD = {"cadence": ("kadans", "cadence", "sequence"), "account": ("hesap", "account", "company"), "person": ("kişi (rol)", "kişi", "contact (role)", "contact", "person"),
        "role": ("rol", "role", "title"), "step": ("adım", "step"), "date": ("tarih", "date", "ret tarihi", "stop date"), "channel": ("kanal", "channel"), "status": ("durum", "status"),
        "outcome": ("sonuç", "outcome", "result"), "subject": ("konu", "subject"), "message": ("mesaj", "message", "variant", "varyant", "kanca türü"), "persona": ("persona",),
        "who": ("gönderen", "sender", "rep", "owner"), "replied": ("cevap tarihi", "reply date"), "updated": ("güncelleme", "updated"), "size": ("büyüklük", "size"), "sector": ("sektör", "sector")}
DONE = ("gönderildi", "yapildi", "sent", "done", "ulaşmadi", "bounced")
OPEN = ("bekliyor", "taslak hazir", "pending", "draft ready")
# what an outcome says; several can be true ("olumlu ... toplantı ..."), the first of ORDER is the main one
WORDS = {
    "stop": r"\bret\b|aramayin|yazmayin|opt.?out|unsubscribe|listeden çik|do not contact|\bstop\b",
    "meeting": r"toplanti(?! ?(?:yok|istem|olmad))|görüşme al|meeting (?:booked|on|set)|\bbooked\b",
    "positive": r"\bolumlu\b|positive|ilgileniyor|interested(?<!not interested)|soru sordu|asked (?:a|for)|bilgi iste",
    "referral": r"yönlendir|referral|referred|(?:müdür|arkadaş|ekib)\w* (?:ile |la |le )?(?:konuşun|görüşün|yazin)",
    "not now": r"şimdi değil|simdi degil|not now|daha sonra|sonra (?:ara|bak|konuş)|bu (?:yil|ay|dönem) olmaz",
    "negative": r"olumsuz|negative|ilgilenmiyor|not interested|ihtiyaç yok|gerek yok|\bhayir\b|no need|yetiyor|idare ediyor|memnunuz|düşünmüyor|happy with what",
    "automatic": r"otomatik|automatic|auto.?repl|ofis dişi|out of office|\booo\b|izinde",
    "bounced": r"bounce|ulaşmadi|geri dön(?:dü|en)|undeliver|adres (?:yok|bulunama)",
    "left": r"ayrilmiş|artik çalişmiyor|left the company|no longer",
    "accepted": r"kabul etti|kabul edildi|accepted",
    "other": r"\b(?:cevap|yanit|reply|replied|answer|answered) ?:",                # somebody answered, and no word above fits
    "nothing": r"cevap yok|yanit yok|ulaşilamadi|açmadi|no answer|kabul bekliyor|sesli mesaj|voicemail|istek gönderildi|meşgul",
}
ORDER = ("stop", "meeting", "positive", "referral", "not now", "negative", "left", "bounced", "automatic", "accepted", "other", "nothing")
HUMAN = ("stop", "meeting", "positive", "referral", "not now", "negative", "other")          # somebody answered
GOOD = ("meeting", "positive", "referral")
D = dt.date.fromisoformat
TWICE = []


def low(s):
    """For comparing only: all four letters i become one."""
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "").strip()


def read(paths, need=("account", "person", "date", "channel", "status")):
    out = []
    for path in paths:
        raw = open(path, encoding="utf-8-sig", newline="").read()
        first = raw.split("\n")[0]
        rows = list(csv.reader(raw.splitlines(True), delimiter=";" if first.count(";") > first.count(",") else ","))
        head = [low(h) for h in rows[0]]
        col = {}
        for k, names in HEAD.items():
            for n in names:
                if low(n) in head:
                    col[k] = head.index(low(n))
                    break
        miss = [k for k in need if k not in col]
        if miss:
            sys.exit(f"{path}: no column for {', '.join(miss)}; found {', '.join(rows[0])}")
        for i, r in enumerate(rows[1:], 2):
            if any(c.strip() for c in r):
                x = {k: r[j].strip() if j < len(r) else "" for k, j in col.items()}
                x.update({"_all": {rows[0][j]: v for j, v in enumerate(r) if j < len(rows[0])}, "_row": f"{os.path.basename(path)} row {i}"})
                out.append(x)
    return out


def classes(text):
    t = low(text)
    if not t:
        return []
    got = [k for k in ORDER if re.search(WORDS[k], t)]
    if "negative" in got and "stop" in got:
        got.remove("negative")
    if "positive" in got and re.search(r"not interested|ilgilenmiyor|olumsuz", t) and not re.search(r"\bolumlu\b|positive", t):
        got.remove("positive")
    if "other" in got and len(got) > 1:
        got.remove("other")
    return got or ["?"]


def when(x):
    """Day of the answer and where it comes from."""
    if x.get("replied"):
        return x["replied"][:10], "reply date"
    m = re.search(r"\d{4}-\d\d-\d\d", x.get("outcome", ""))
    if m:
        return m.group(), "outcome"
    m = re.search(r"\d{4}-\d\d-\d\d", x.get("updated", ""))
    return (m.group(), "last change") if m else (x["date"], "day of the touch")


def role_of(person):
    m = re.search(r"\(([^)]+)\)\s*$", person)
    return m.group(1).strip() if m else person.strip()


def load(paths, stop=None, personas=None):
    rows, bad = read(paths), []
    pers = {low(k): v for k, v in (personas or {}).items()}
    for x in rows:
        try:
            x["_d"] = D(x["date"][:10])
        except ValueError:
            bad.append(f"{x['_row']}: date {x['date']!r}")
            x["_d"] = None
        x["_c"] = classes(x.get("outcome"))
        x["_done"], x["_open"] = low(x["status"]) in DONE, low(x["status"]) in OPEN
        x["_k"] = (low(x["account"]), low(x["person"]))
        r = x.get("role") or role_of(x["person"])
        x["persona"] = x.get("persona") or pers.get(low(r)) or r
    rows, seen = [x for x in rows if x["_d"]], {}
    for x in rows:                          # the same touch twice (exports do that) counts once
        k = (x["_k"], x.get("cadence"), x.get("step"), low(x["channel"]), x["_d"], low(x["status"]))
        x["_twice"] = seen.get(k)
        seen.setdefault(k, x["_row"])
    global TWICE
    TWICE = [f"{x['_row']} repeats {x['_twice']}" for x in rows if x["_twice"]]
    rows = [x for x in rows if not x["_twice"]]
    halt, halt_names = {}, {}
    for s in (read([stop], need=("account", "person", "date")) if stop else []):
        try:
            halt[(low(s["account"]), low(s["person"]))] = D(s["date"][:10])
            halt_names[(low(s["account"]), low(s["person"]))] = f"{s['person']} at {s['account']}"
        except ValueError:
            bad.append(f"{s['_row']}: date {s['date']!r}")
    people = {}
    for x in sorted(rows, key=lambda x: (x["_d"], x.get("step", ""))):
        p = people.setdefault(x["_k"], {"account": x["account"], "person": x["person"], "rows": [], "answers": []})
        p["rows"].append(x)
        if any(c in HUMAN for c in x["_c"]):
            w, src = when(x)
            try:
                p["answers"].append((D(w), x["_c"], x, src))
            except ValueError:
                bad.append(f"{x['_row']}: day of the answer {w!r}")
    for k, p in people.items():
        p["answers"].sort(key=lambda a: a[0])
        done = [x for x in p["rows"] if x["_done"]]
        p["first"] = done[0]["_d"] if done else None
        f = done[0] if done else p["rows"][0]
        p["f"] = {"persona": f["persona"], "message": f.get("message") or f.get("subject") or "", "cadence": f.get("cadence", ""), "who": f.get("who", ""), "size": f.get("size", ""), "sector": f.get("sector", "")}
        p["channels"] = sorted({x["channel"] for x in done})
        p["bounced_only"] = bool(done) and all("bounced" in x["_c"] or low(x["status"]) in ("ulaşmadi", "bounced") for x in done)
        p["stopped"] = min([a[0] for a in p["answers"] if "stop" in a[1]] + ([halt[k]] if k in halt else []), default=None)
    accounts = {k[0] for k in people}
    bad += [f"on the stop list, but not found by that name in the tracker: {n}; the company is there, so look by hand" for k, n in halt_names.items() if k not in people and k[0] in accounts]
    return rows, people, bad


def has(p, kinds, by=None):
    return any(any(c in kinds for c in a[1]) and (by is None or a[0] <= by) for a in p["answers"])


def wilson(k, n, z=1.96):
    if not n:
        return None
    q, d = k / n, 1 + z * z / n
    c, h = (q + z * z / (2 * n)) / d, z * math.sqrt(q * (1 - q) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def share(k, n):
    return {"k": k, "n": n, "rate": round(k / n, 3) if n else None, "range": wilson(k, n)}


def fisher(a, n1, b, n2):
    t, N = a + b, n1 + n2
    p = lambda x: math.comb(n1, x) * math.comb(n2, t - x) / math.comb(N, t)
    p0 = p(a)
    return sum(p(x) for x in range(max(0, t - n2), min(n1, t) + 1) if p(x) <= p0 * (1 + 1e-9))


def check(rows, people, bad, as_of, country="TR"):
    hol = pc.holidays(country, {x["_d"].year for x in rows})[0] if rows else {}
    seen, twice, unread, wrong, after_stop, after_yes, off, late = {}, [], [], [], [], [], [], []
    for x in rows:
        k = (x["_k"], x.get("cadence"), x.get("step"), low(x["channel"]))
        if x["_done"] and k in seen:
            twice.append(f"{x['_row']} is the same step as {seen[k]}, on another day")
        seen.setdefault(k, x["_row"])
        if x["_c"] in (["?"], ["other"]):
            unread.append(f"{x['_row']}: {x['outcome'][:80]}")
        if x["_done"] and x["_d"] > as_of:
            wrong.append(f"{x['_row']}: done on {x['_d']}, which is still to come")
        if any(c in HUMAN for c in x["_c"]) and x["_open"]:
            wrong.append(f"{x['_row']}: an answer to a touch that was not sent ({x['status']})")
        if x["_done"] and pc.not_working(x["_d"], hol):
            off.append(f"{x['_row']}: {x['_d']} ({pc.not_working(x['_d'], hol)})")
        if x["_open"] and x["_d"] <= as_of:
            late.append(x)
    for p in people.values():
        for x in p["rows"]:
            who = f"{x['person']} at {x['account']}"
            if p["stopped"] and x["_d"] > p["stopped"] and (x["_done"] or x["_open"]):
                after_stop.append(f"{who}: {x['channel']} on {x['_d']} ({x['status']}) after the stop of {p['stopped']}")
            yes = next((a for a in p["answers"] if any(c in ("meeting", "positive") for c in a[1])), None)
            if yes and x["_done"] and x["_d"] > yes[0] and x is not yes[2]:
                after_yes.append(f"{who}: {x['channel']} on {x['_d']} after the yes of {yes[0]}; part of the talk or a step that ran on?")
    src = {}
    for p in people.values():
        for a in p["answers"]:
            src[a[3]] = src.get(a[3], 0) + 1
    auto = sum("automatic" in x["_c"] for x in rows)
    return {"as_of": str(as_of), "rows": len(rows), "people": len(people), "written_to": sum(p["first"] is not None for p in people.values()),
            "after_a_stop": after_stop, "after_a_yes": after_yes, "cannot_be_read": unread, "wrong": wrong + bad, "repeated_rows_counted_once": TWICE, "same_step_twice": twice, "on_a_day_off": off,
            "due_and_not_done": len(late), "oldest_not_done": str(min((x["_d"] for x in late), default="")) or None,
            "automatic_answers_not_counted": auto, "day_of_the_answer_taken_from": src}


def week(rows, people, a, b, country="TR"):
    def span(a, b):
        done = [x for x in rows if x["_done"] and a <= x["_d"] <= b]
        ch, kinds = {}, {}
        for x in done:
            ch[x["channel"]] = ch.get(x["channel"], 0) + 1
        ans = [(p, w) for p in people.values() for w in p["answers"] if a <= w[0] <= b]
        for _, w in ans:
            m = next(c for c in ORDER if c in w[1])
            kinds[m] = kinds.get(m, 0) + 1
        return {"from": str(a), "to": str(b), "done": len(done), "by_channel": ch, "people": len({x["_k"] for x in done}),
                "first_time": sum(1 for p in people.values() if p["first"] and a <= p["first"] <= b), "answers": len(ans), "answers_by_kind": kinds,
                "positive_or_meeting": sum(any(c in GOOD for c in w[1]) for _, w in ans), "meetings_booked": sum("meeting" in w[1] for _, w in ans)}, ans
    now, ans = span(a, b)
    waiting = []
    for p in people.values():
        good = [w for w in p["answers"] if any(c in GOOD for c in w[1]) and w[0] <= b]
        if good and not has(p, ("meeting",), b) and not (p["stopped"] and p["stopped"] <= b):
            later = [x for x in p["rows"] if x["_done"] and good[-1][0] < x["_d"] <= b]
            if not later:
                waiting.append({"account": p["account"], "person": p["person"], "said": good[-1][2]["outcome"], "since": str(good[-1][0]), "days": (b - good[-1][0]).days})
    n = b + dt.timedelta(days=(7 - b.weekday()))
    per_day, per_week = {}, {}
    for x in rows:
        if x["_done"] and x["_d"] <= b:
            per_day[x["_d"]] = per_day.get(x["_d"], 0) + 1
            m = x["_d"] - dt.timedelta(days=x["_d"].weekday())
            per_week[m] = per_week.get(m, 0) + 1
    due = [x for x in rows if x["_open"] and n <= x["_d"] <= n + dt.timedelta(days=6)]
    over = [x for x in rows if x["_open"] and x["_d"] <= b]
    by_day = {}
    for x in due:
        by_day[str(x["_d"])] = by_day.get(str(x["_d"]), 0) + 1
    fresh = {x["_k"] for x in rows if x["_open"] and not people[x["_k"]]["first"]}
    plan = {"due_by_day": dict(sorted(by_day.items())), "due": len(due), "overdue_on_top": len(over), "together": len(due) + len(over),
            "people_never_written_to": len(fresh)}
    if per_day:
        top = max(per_day, key=per_day.get)
        plan.update({"busiest_day_so_far": {"day": str(top), "done": per_day[top]}, "busiest_week_so_far": max(per_week.values())})
    phone = lambda c: any(w in low(c) for w in ("telefon", "arama", "call", "phone"))
    calls = lambda s: {"done": len(s), "reached_nobody": sum(classes(x["outcome"]) in ([], ["nothing"]) for x in s)}
    called = {"this_week": calls([x for x in rows if x["_done"] and phone(x["channel"]) and a <= x["_d"] <= b]), "so_far": calls([x for x in rows if x["_done"] and phone(x["channel"]) and x["_d"] <= b])}
    before = []
    for i in range(1, 5):
        s, _ = span(a - dt.timedelta(weeks=i), b - dt.timedelta(weeks=i))
        if s["done"] or s["answers"]:
            before.append({k: s[k] for k in ("from", "done", "first_time", "answers", "positive_or_meeting", "meetings_booked")})
    from_weeks = {}
    for p, w in ans:
        if p["first"]:
            m = p["first"] - dt.timedelta(days=p["first"].weekday())
            from_weeks[str(m)] = from_weeks.get(str(m), 0) + 1
    hol = pc.holidays(country, {a.year, b.year})[0]
    days = [a + dt.timedelta(days=i) for i in range((b - a).days + 1)]
    return {**now, "working_days": sum(1 for d in days if not pc.not_working(d, hol)), "answers_come_from_people_first_written_to_in_the_week_of": dict(sorted(from_weeks.items())),
            "waiting_for_us": sorted(waiting, key=lambda w: -w["days"]), "overdue": len(over), "due_next_week": len(due), "next_week": plan, "calls": called, "weeks_before": before,
            "note": "answers of this week divided by touches of this week is not a rate: they belong to different people"}


def groups(people, as_of, day=14):
    g = {}
    for p in people.values():
        if p["first"]:
            g.setdefault(p["first"] - dt.timedelta(days=p["first"].weekday()), []).append(p)
    out = []
    for m, ps in sorted(g.items()):
        age = (as_of - max(p["first"] for p in ps)).days
        ps2 = [p for p in ps if not p["bounced_only"]]
        r = {"week_of": str(m), "people": len(ps2), "undelivered": len(ps) - len(ps2), "age_in_days": age, "ripe": age >= day}
        if age >= day:
            r[f"on_day_{day}"] = {n: share(sum(has(p, k, p["first"] + dt.timedelta(days=day)) for p in ps2), len(ps2)) for n, k in (("answered", HUMAN), ("positive", GOOD), ("meeting", ("meeting",)))}
        else:
            r["so_far"] = {"answered": sum(has(p, HUMAN) for p in ps2), "positive": sum(has(p, GOOD) for p in ps2)}
        out.append(r)
    return {"as_of": str(as_of), "compared_on_day": day, "groups": out, "note": "only ripe groups are compared"}


def size(base, times, per_week=None, have=None, groups=2):
    p, q = base, min(0.95, base * times)
    m, z = (p + q) / 2, (1.959964, 0.841621)                  # 5% error, 80% chance of seeing it
    n = math.ceil((z[0] * math.sqrt(2 * m * (1 - m)) + z[1] * math.sqrt(p * (1 - p) + q * (1 - q))) ** 2 / (q - p) ** 2)
    out = {"base": p, "to_be_seen": round(q, 3), "people_in_each_group": n, "together": n * groups}
    if per_week:
        out["weeks_to_write_to_them"] = math.ceil(n * groups / per_week)
        out["then_wait_days"] = 14
    if have:
        k = round(p * have)
        need = next((x for x in range(k + 1, have + 1) if fisher(x, have, k, have) < 0.05), None)
        se = math.sqrt(p * (1 - p) / have + q * (1 - q) / have)
        out["with_the_people_there_are"] = {"in_each_group": have, "if_one_has": k, "the_other_needs_at_least": need,
                                            "chance_of_seeing_it": round(0.5 * (1 + math.erf(((q - p) / se - z[0]) / math.sqrt(2))), 2)}
    return out


def wanted(w, k, n):
    r = share(k, n)
    return {"wanted": w, "our_rate": r, "new_people_needed": math.ceil(w * n / k) if k else None,
            "range": [math.ceil(w / r["range"][1]), math.ceil(w / r["range"][0]) if r["range"][0] else None],
            "note": "they answer over the following two weeks or so, not in the week in which they are written to"}


def value(p, field):
    if field == "channel":
        return p["channels"]
    if field in p["f"]:
        return [p["f"][field] or "(empty)"]
    x = p["rows"][0]["_all"]
    k = next((c for c in x if low(c) == low(field)), None)
    return [x[k].strip() or "(empty)"] if k else ["(no such column)"]


def table(ps, field, small):
    g = {}
    for p in ps:
        for v in value(p, field):
            g.setdefault(v, []).append(p)
    out = []
    for v, xs in sorted(g.items(), key=lambda x: -len(x[1])):
        out.append({field: v, "people": len(xs), "answered": share(sum(has(p, HUMAN) for p in xs), len(xs)), "positive": share(sum(has(p, GOOD) for p in xs), len(xs)),
                    "meeting": share(sum(has(p, ("meeting",)) for p in xs), len(xs)), "stop": share(sum(p["stopped"] is not None for p in xs), len(xs)), **({"small": True} if len(xs) < small else {})})
    return out, g


def by(people, field, as_of, within=None, ripe=14, small=30):
    ps = [p for p in people.values() if p["first"] and not p["bounced_only"] and (as_of - p["first"]).days >= ripe]
    young = sum(1 for p in people.values() if p["first"] and (as_of - p["first"]).days < ripe)
    if not ps:
        return {"errors": [f"nobody was first written to at least {ripe} days ago; nothing can be compared yet"], "too_young": young}
    t, g = table(ps, field, small)
    res = {"as_of": str(as_of), "people": len(ps), "left_out_too_young": young, "all": {"positive": share(sum(has(p, GOOD) for p in ps), len(ps)), "meeting": share(sum(has(p, ("meeting",)) for p in ps), len(ps))}, "by_" + field: t}
    tests = []
    if field != "channel" and len(t) > 1:
        for r in t:
            k, n = r["positive"]["k"], r["people"]
            K, N = res["all"]["positive"]["k"], len(ps)
            tests.append([r[field], fisher(k, n, K - k, N - n) if N > n else 1.0])
        if len(tests) == 2:                 # two groups are one comparison
            tests = [[f"{tests[0][0]} against {tests[1][0]}", tests[0][1]]]
        tests.sort(key=lambda x: x[1])
        worst = 0
        for i, x in enumerate(tests):
            worst = max(worst, min(1.0, x[1] * (len(tests) - i)))
            x.append(worst)
        res["against_the_rest"] = [{field: v, "p": round(p, 3), "p_corrected": round(q, 3), "more_than_chance": q <= 0.05} for v, p, q in tests]
    # are the groups alike in the other fields?
    mix = []
    if field != "channel":
        for f in ("persona", "message", "cadence", "who", "size", "sector"):
            vals = {p["f"][f] for p in ps} - {""}
            if f == field or not 2 <= len(vals) <= 12:
                continue
            for v in sorted(vals):
                s = {k: sum(p["f"][f] == v for p in xs) / len(xs) for k, xs in g.items() if len(xs) >= 5}
                if len(s) > 1 and max(s.values()) - min(s.values()) >= 0.3:
                    hi, lo = max(s, key=s.get), min(s, key=s.get)
                    mix.append({"field": f, "value": v, "most_in": f"{hi} ({s[hi]:.0%})", "least_in": f"{lo} ({s[lo]:.0%})"})
        res["not_alike"] = mix
        if mix:
            res["reading"] = f"the groups differ in {', '.join(sorted({m['field'] for m in mix}))} too: look at it --within that field before anybody draws a conclusion"
    else:
        res["reading"] = "one person counts for every channel used; the channel on which they answered is not the one that convinced them"
        a = {}
        for p in ps:
            for w in p["answers"]:
                if any(c in GOOD for c in w[1]):
                    a[w[2]["channel"]] = a.get(w[2]["channel"], 0) + 1
                    break
        res["positive_answer_came_on"] = a
    if within:
        ins = {}
        for p in ps:
            for v in value(p, within):
                ins.setdefault(v, []).append(p)
        res["within_" + within] = {v: table(xs, field, small)[0] for v, xs in sorted(ins.items(), key=lambda x: -len(x[1]))}
    n = [w[2]["_d"] for p in ps for w in p["answers"][:1]]
    gap = [(p["answers"][0][0] - p["first"]).days for p in ps if p["answers"]]
    if gap:
        res["days_to_the_first_answer"] = {"median": statistics.median(gap), "longest": max(gap)}
    return res


def main(argv):
    if not argv or argv[0] not in ("check", "week", "groups", "by", "size"):
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2

    def v(k, d=None):
        return argv[argv.index(k) + 1] if k in argv else d
    if argv[0] == "size":
        res = wanted(int(v("--wanted")), int(v("--answered")), int(v("--of"))) if "--wanted" in argv else \
            size(float(v("--base")), float(v("--times", "2")), float(v("--per-week")) if "--per-week" in argv else None, int(v("--have")) if "--have" in argv else None, int(v("--groups", "2")))
        print(json.dumps(res, ensure_ascii=False, indent=1))
        return 0
    if "--steps" not in argv:
        print(__doc__)
        return 2
    i = argv.index("--steps") + 1
    paths = []
    while i < len(argv) and not argv[i].startswith("--"):
        paths.append(argv[i])
        i += 1
    pers = json.load(open(v("--personas"), encoding="utf-8")) if "--personas" in argv else None
    rows, people, bad = load(paths, v("--stop"), pers)
    c = v("--country", "TR")
    if argv[0] == "check":
        res = check(rows, people, bad, D(v("--as-of")), c)
    elif argv[0] == "week":
        res = week(rows, people, D(v("--from")), D(v("--to")), c)
    elif argv[0] == "groups":
        res = groups(people, D(v("--as-of")), int(v("--day", "14")))
    else:
        res = by(people, argv[1], D(v("--as-of")), v("--within"), int(v("--ripe", "14")), int(v("--small", "30")))
    un = [x for x in rows if x["_c"] in (["?"], ["other"])]
    if un and argv[0] != "check":
        res = {"warning": f"{len(un)} outcomes could not be sorted ({sum(x['_c'] == ['other'] for x in un)} of them answers that count as answered but not as positive or negative); sort them by hand before these figures are used, see check", **res}
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
