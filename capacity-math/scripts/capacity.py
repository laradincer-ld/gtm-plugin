#!/usr/bin/env python3
"""From a goal back to the people and the days it takes, and from the people forward to what they can bring. Standard library only.

Usage
  capacity.py plan    plan.json [--draws 4000]
        what this team brings by the end of the period (low, middle, high; chance of the goal), what the goal would take, by
        when it has to start, where it does not fit (sellers, market, days), what each input moves, and the options. If the list of
        people runs out, the result is also given for a list that does not grow ("market": "stop_when_used_up": true uses only that)
  capacity.py hire    plan.json [--ramp 0.2,0.5,0.8,1]
        what one more person brings inside the period, by the month in which they start
  capacity.py check   plan.json actuals.json
        part of the period is over: each step against the plan, whether the difference is more than chance, where the gap comes
        from, and the rest of the period with the rates as they are now
  capacity.py deals   FILE.csv --status COL --won VALUE --lost VALUE --amount COL [--opened COL --closed COL] [--where COL=VALUE]
        win rate, deal sizes and days to close from a list of closed deals, ready for plan.json
  capacity.py rate    FILE.csv --base COL=VALUE|all --hit COL=VALUE [--where COL=VALUE] [--date COL --until 2027-03-31]
        one rate as k of n from any list; --until leaves out what is too young to have an outcome
  capacity.py --example [plan|actuals]

A rate is {"k": 9, "n": 60} (counted), {"low": .., "expected": .., "high": ..} (an assumption with a range) or a number (an
assumption; read as 30% up or down). Counted rates carry their own doubt: 1 of 60 can be almost anything. Nothing here is a
benchmark, and the result is a range, not a promise.
"""
import csv, datetime as dt, io, json, math, os, random, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

D = dt.date.fromisoformat
STEPS = ("contact_to_meeting", "meeting_to_opp", "opp_to_won")
EXAMPLE = {
    "today": "2027-01-04", "country": "TR",
    "goal": {"amount": 900000, "currency": "EUR", "from": "2027-01-01", "to": "2027-12-31", "what": "new contracts signed"},
    "won": {"amount": 0, "deals": 0},
    "pipeline": [{"name": "Depot A", "amount": 60000, "chance": 0.3, "close": "2027-03-31"}],
    "deal": {"list": [22000, 35000, 41000, 30000, 28000, 90000]},
    "rates": {"contact_to_meeting": {"k": 24, "n": 600}, "meeting_to_opp": {"k": 11, "n": 24}, "opp_to_won": {"k": 6, "n": 26}},
    "lag_days": {"contact_to_meeting": 14, "meeting_to_opp": 10, "opp_to_won": {"p25": 60, "median": 90, "p75": 140}},
    "team": {"contacts_per_day": 6, "leave_days": 20,
             "people": [{"name": "caller 1"}, {"name": "caller 2", "from": "2027-02-01", "ramp": [0.2, 0.5, 0.8, 1]}],
             "history": {"meetings": 24, "person_months": 8}},
    "channels": [{"name": "trade fair", "meetings": [{"month": "2027-04", "count": 12}], "rates": {"meeting_to_opp": 0.3}},
                 {"name": "resellers", "opps_per_month": 1, "rates": {"opp_to_won": {"k": 4, "n": 9}}}],
    "sellers": {"people": 2, "first_meetings_per_week": 4, "open_deals": 15},
    "market": {"accounts": 800, "people_per_account": 2, "already_contacted": 600},
    "options": [{"name": "third caller from March", "add_people": [{"from": "2027-03-01", "ramp": [0.2, 0.5, 0.8, 1]}], "cost": 30000},
                {"name": "six of ten meetings become an opportunity", "set": {"rates.meeting_to_opp": 0.6}}],
}
ACTUALS = {"as_of": "2027-04-30", "contacts": 700, "meetings": 26, "opps": 7, "won": {"deals": 1, "amount": 30000},
           "pipeline": [{"name": "Depot A", "amount": 60000, "chance": 0.4, "close": "2027-06-30"}]}


# --- small helpers ---------------------------------------------------------------------------------------------------------
def wilson(k, n, z=1.96):
    if not n:
        return [0.0, 1.0]
    p, d = k / n, 1 + z * z / n
    m, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0, m - h), 3), round(min(1, m + h), 3)]


def fisher(a, n1, b, n2):
    f = math.lgamma
    c = lambda n, k: f(n + 1) - f(k + 1) - f(n - k + 1)
    t, tot = a + b, n1 + n2
    p = lambda x: math.exp(c(n1, x) + c(n2, t - x) - c(tot, t))
    p0 = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, t - n2), min(t, n1) + 1) if p(x) <= p0 * (1 + 1e-9)))


class Num:
    """A number with its doubt: counted (k of n), a range, or one number."""

    def __init__(self, s, where, unit=True):
        self.where, self.warn = where, None
        if isinstance(s, dict) and "k" in s:
            k, n = s["k"], s["n"]
            if not 0 <= k <= n or n <= 0:
                raise ValueError(f"{where}: {k} of {n} is not a rate")
            self.kind, self.mid, self.k, self.n = "counted", k / n, k, n
            self.text = f"{k} of {n}"
            self.range = wilson(k, n)
            if k < 5 or n < 30:
                self.warn = f"{where}: only {k} of {n}; the true value can lie between {self.range[0]:.1%} and {self.range[1]:.1%}"
        elif isinstance(s, dict):
            a, b, c = s["low"], s["expected"], s["high"]
            if not a <= b <= c:
                raise ValueError(f"{where}: low, expected and high are not in order")
            self.kind, self.mid, self.range, self.text = "assumption", b, [a, c], f"assumed {b:g} ({a:g} to {c:g})"
        else:
            self.kind, self.mid = "assumption", float(s)
            self.range = [self.mid * 0.7, self.mid * 1.3]
            self.text = f"assumed {self.mid:g}"
            self.warn = f"{where}: one assumed number without a base; read as 30% up or down"
        if unit and not 0 <= self.mid <= 1:
            raise ValueError(f"{where}: {self.mid} is not a share between 0 and 1")
        self.unit = unit

    def draw(self, r):
        if self.kind == "counted":
            return r.betavariate(self.k + 0.5, self.n - self.k + 0.5)
        a, c = self.range
        x = r.triangular(a, c, min(max(self.mid, a), c)) if c > a else a
        return min(1.0, x) if self.unit else x


def lags(x):
    """[(days, weight)]: a median alone, or quartiles."""
    if isinstance(x, dict):
        return [(x["p25"], 0.25), (x["median"], 0.5), (x["p75"], 0.25)]
    return [(x, 1.0)]


def both(a, b):
    return [(x + y, p * q) for x, p in a for y, q in b]


def median_of(l):
    l, s = sorted(l), 0
    for d, w in l:
        s += w
        if s >= 0.5:
            return d


def month(d):
    return f"{d.year}-{d.month:02d}"


def months(a, b):
    out, d = [], a.replace(day=1)
    while d <= b:
        out.append(month(d))
        d = (d.replace(day=28) + dt.timedelta(days=5)).replace(day=1)
    return out


def poisson(lam, r):
    if lam <= 0:
        return 0
    if lam > 60:
        return max(0, round(r.gauss(lam, math.sqrt(lam))))
    l, k, p = math.exp(-lam), 0, r.random()
    while p > l:
        k += 1
        p *= r.random()
    return k


def put(obj, path, value):
    *way, last = path.split(".")
    for w in way:
        obj = obj.setdefault(w, {}) if isinstance(obj, dict) else obj[int(w)]
    obj[last] = value


def rnd(x):
    return round(x, 1) if abs(x) < 20 else round(x)


# --- the model -------------------------------------------------------------------------------------------------------------
class Plan:
    def __init__(self, p):
        self.p, self.warn = p, []
        g = p["goal"]
        self.a, self.b = D(g["from"]), D(g["to"])
        self.start = max(self.a, D(p.get("today", g["from"])))
        self.kind = next(k for k in ("amount", "deals", "opps", "meetings") if k in g)
        self.goal = g[self.kind]
        self.hol, w = pc.holidays(p.get("country", "TR"), set(range(self.a.year - 1, self.b.year + 1)), p.get("holidays", []))
        self.warn += w
        self.days = [d for d in (self.start + dt.timedelta(days=i) for i in range((self.b - self.start).days + 1)) if not pc.not_working(d, self.hol)]
        self.months = months(self.start, self.b)
        d = p.get("deal", 1)
        self.sizes = d.get("list") if isinstance(d, dict) and "list" in d else None
        self.size = Num(d if not self.sizes else sum(self.sizes) / len(self.sizes), "deal size", unit=False)
        if self.sizes:
            self.size.warn, top = None, max(self.sizes)
            self.size.text = f"average of {len(self.sizes)} deals"
            rest = one_large(self.sizes)
            if self.kind == "amount" and rest:
                self.warn.append(f"deal size: one deal of {top:,.0f} makes {top / sum(self.sizes):.0%} of the total; without it the average is {rest:,.0f} instead of {self.size.mid:,.0f}")
            if self.kind == "amount" and len(self.sizes) < 8:
                self.warn.append(f"deal size: only {len(self.sizes)} deals")
        self.rates = {k: Num(v, k) for k, v in p.get("rates", {}).items()}
        self.lag = {k: lags(v) for k, v in p.get("lag_days", {}).items()}
        self.ch = []
        t = p.get("team")
        if t and t.get("people"):
            self.ch.append({**self.channel({"name": "team"}, "contact", self.contacts(t)), "team": True})
        for c in p.get("channels", []):
            if "contacts" in c or "contacts_per_month" in c:
                self.ch.append(self.channel(c, "contact", self.spread(c, "contacts")))
            elif "meetings" in c or "meetings_per_month" in c:
                self.ch.append(self.channel(c, "meeting", self.spread(c, "meetings")))
            elif "opps" in c or "opps_per_month" in c:
                self.ch.append(self.channel(c, "opp", self.spread(c, "opps")))
            else:
                self.ch.append({"name": c["name"], "entry": "deal", "fixed": Num(c["deals"], c["name"], unit=False), "size": Num(c["size"], c["name"] + " size", unit=False) if "size" in c else None})
        for x in list(self.rates.values()) + [self.size] * (self.kind == "amount"):
            if x.warn:
                self.warn.append(x.warn)
        self.pipe, self.late = [], []
        for q in p.get("pipeline", []):
            (self.late if q.get("close") and D(q["close"]) > self.b else self.pipe).append(q)
        self.won = p.get("won", {})

    # contacts by day: working days x pace x share x ramp, less leave
    def contacts(self, t, people=None):
        out = {}
        keep = 1 - t.get("leave_days", 0) / 230
        for x in people if people is not None else t["people"]:
            f = max(self.start, D(x["from"])) if x.get("from") else self.start
            to = D(x["to"]) if x.get("to") else self.b
            ramp = x.get("ramp", [1]) if x.get("from") or x.get("ramp") else [1]
            first = D(x["from"]) if x.get("from") else self.start
            for d in self.days:
                if f <= d <= to:
                    k = (d - first).days // 30
                    out[d] = out.get(d, 0) + x.get("contacts_per_day", t.get("contacts_per_day", 0)) * x.get("share", 1) * ramp[min(k, len(ramp) - 1)] * keep
        return out

    def spread(self, c, what):
        out, per = {}, c.get(what + "_per_month")
        want = {m["month"]: m["count"] for m in c.get(what, [])} if what in c else {m: per for m in self.months}
        for m, n in want.items():
            if isinstance(n, dict):
                n = n["expected"]
            ds = [d for d in self.days if month(d) == m and (not c.get("from") or d >= D(c["from"]))]
            for d in ds:
                out[d] = out.get(d, 0) + n / len(ds)
        return out

    def channel(self, c, entry, by_day):
        at = {"contact": 0, "meeting": 1, "opp": 2}[entry]
        rates = []
        for s in STEPS[at:]:
            if s in c.get("rates", {}):
                n = Num(c["rates"][s], f"{c['name']}: {s}")
                if n.warn:
                    self.warn.append(n.warn)
            elif s in self.rates:
                n = self.rates[s]
                if c["name"] != "team":
                    self.warn.append(f"{c['name']}: no own rate for {s}, the team's was used")
            else:
                raise ValueError(f"{c['name']}: no rate for {s}")
            rates.append(n)
        if c["name"] == "team" and self.p.get("market", {}).get("stop_when_used_up"):
            m = self.p["market"]
            have, used = m["accounts"] * m.get("people_per_account", 1) - m.get("already_contacted", 0) + m.get("new_per_month", 0) * len(self.months), 0
            for d in sorted(by_day):
                by_day[d] = max(0.0, min(by_day[d], have - used))
                used += by_day[d]
        # where a day's work lands: {step: {month: units}} inside the period
        land, cur = {}, [(0, 1.0)]
        for i, s in enumerate(STEPS[at:]):
            cur = both(cur, lags(c["lag_days"][s]) if s in c.get("lag_days", {}) else self.lag.get(s, [(0, 1.0)]))
            m = {}
            for d, n in by_day.items():
                for days, w in cur:
                    e = d + dt.timedelta(days=days)
                    if e <= self.b:
                        m[month(e)] = m.get(month(e), 0) + n * w
            land[s] = m
        return {"name": c["name"], "entry": entry, "units": sum(by_day.values()), "by_day": by_day, "rates": rates, "land": land, "way": cur, "size": None}

    # expected numbers, by step and month
    def table(self, scale=1.0):
        T = {k: {m: 0.0 for m in self.months} for k in ("contacts", "meetings", "opps", "won")}
        for c in self.ch:
            f = scale if c.get("team") else 1.0
            if c["entry"] == "deal":
                for m in self.months:
                    T["won"][m] += c["fixed"].mid / len(self.months)
                continue
            key = {"contact": "contacts", "meeting": "meetings", "opp": "opps"}[c["entry"]]
            for d, n in c["by_day"].items():
                T[key][month(d)] += n * f
            p = 1.0
            for s, r in zip(STEPS[-len(c["rates"]):], c["rates"]):
                p *= r.mid
                for m, n in c["land"][s].items():
                    if m in T["won"]:
                        T[{"contact_to_meeting": "meetings", "meeting_to_opp": "opps", "opp_to_won": "won"}[s]][m] += n * p * f
        return T

    def simulate(self, draws=4000, scale=1.0, seed=11):
        r, out = random.Random(seed), []
        amount = self.kind == "amount"
        step = {"amount": "opp_to_won", "deals": "opp_to_won", "opps": "meeting_to_opp", "meetings": "contact_to_meeting"}[self.kind]
        for _ in range(draws):
            R = {id(x): x.draw(r) for x in {id(q): q for c in self.ch for q in c.get("rates", [])}.values()}
            total = self.won.get(self.kind, 0)
            if self.kind in ("amount", "deals"):
                for q in self.pipe:
                    c = q.get("chance")
                    c = c if c is not None else self.rates["opp_to_won"].mid
                    if r.random() < c:
                        total += q["amount"] if amount else 1
            s = self.size.draw(r) if not self.sizes else None
            boot = [r.choice(self.sizes) for _ in self.sizes] if self.sizes and amount else None
            for c in self.ch:
                f = scale if c.get("team") else 1.0
                if c["entry"] == "deal":
                    lam = c["fixed"].draw(r)
                    if self.kind not in ("amount", "deals"):
                        continue
                else:
                    steps = STEPS[-len(c["rates"]):]
                    if step not in steps:
                        # a channel that enters after the step counted: its entries count themselves
                        lam = c["units"] if STEPS.index(step) + 1 == {"meeting": 1, "opp": 2}.get(c["entry"], 9) else 0
                    else:
                        p = 1.0
                        for st, q in zip(steps, c["rates"]):
                            p *= R[id(q)]
                            if st == step:
                                break
                        lam = sum(c["land"][step].values()) * p * f
                n = poisson(lam, r)
                if amount:
                    own = c.get("size")
                    total += sum((own.draw(r) if own else r.choice(boot) if boot else s) for _ in range(n))
                else:
                    total += n
            out.append(total)
        return sorted(out)

    def mean_others(self):
        """What comes without the team's new contacts: won, open deals, other channels."""
        v = self.won.get(self.kind, 0)
        if self.kind in ("amount", "deals"):
            for q in self.pipe:
                v += (q.get("chance") if q.get("chance") is not None else self.rates["opp_to_won"].mid) * (q["amount"] if self.kind == "amount" else 1)
        for c in self.ch:
            if not c.get("team"):
                v += self.mean_of(c)
        return v

    def mean_of(self, c):
        if c["entry"] == "deal":
            n = c["fixed"].mid
            return n * (c["size"].mid if c.get("size") else self.size.mid) if self.kind == "amount" else n if self.kind == "deals" else 0
        step = {"amount": "opp_to_won", "deals": "opp_to_won", "opps": "meeting_to_opp", "meetings": "contact_to_meeting"}[self.kind]
        steps = STEPS[-len(c["rates"]):]
        if step not in steps:
            return c["units"] if STEPS.index(step) + 1 == {"meeting": 1, "opp": 2}.get(c["entry"], 9) else 0
        p = 1.0
        for st, q in zip(steps, c["rates"]):
            p *= q.mid
            if st == step:
                break
        return sum(c["land"][step].values()) * p * (self.size.mid if self.kind == "amount" else 1)

    def team(self):
        return next((c for c in self.ch if c.get("team")), None)


def one_large(l):
    """The average without the largest deal, if that deal is a large part of all and far above the others."""
    if len(l) < 3:
        return None
    rest = (sum(l) - max(l)) / (len(l) - 1)
    return rest if rest > 0 and max(l) > 0.3 * sum(l) and max(l) > 2 * rest else None


def pct(l, q):
    return l[min(len(l) - 1, int(q * len(l)))]


def outcome(P, draws, scale=1.0):
    l = P.simulate(draws, scale)
    return {"low": rnd(pct(l, 0.1)), "middle": rnd(pct(l, 0.5)), "high": rnd(pct(l, 0.9)), "average": rnd(sum(l) / len(l)), "chance_of_goal": round(sum(x >= P.goal for x in l) / len(l), 2)}


def seller_load(P, T):
    """The fullest week and the most deals open at once against what the sellers can carry."""
    s = P.p["sellers"]
    cap = s["people"] * s["first_meetings_per_week"]
    wk = {m: T["meetings"][m] / (sum(1 for d in P.days if month(d) == m) / 5 or 1) for m in P.months}
    top = max(wk, key=wk.get)
    row = {"first_meetings_a_week_at_most": f"{wk[top]:.1f} of {cap} in {top}", "fits": wk[top] <= cap}
    if s.get("open_deals"):
        n = max(1, round(median_of(P.lag.get("opp_to_won", [(0, 1)])) / 30.4))
        load = {m: sum(T["opps"][x] for x in P.months[max(0, i - n + 1):i + 1]) + (len(P.pipe) + len(P.late) if i < n else 0) for i, m in enumerate(P.months)}
        lt = max(load, key=load.get)
        row["open_deals_at_once"] = f"{load[lt]:.0f} of {s['open_deals'] * s['people']} in {lt}"
        row["fits"] = row["fits"] and load[lt] <= s["open_deals"] * s["people"]
    return row


def scale_for(P, chance, draws):
    lo, hi = 0.0, 1.0
    ok = lambda f: sum(x >= P.goal for x in P.simulate(draws, f)) / draws >= chance
    while not ok(hi):
        hi *= 2
        if hi > 64:
            return None
    for _ in range(12):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if ok(m) else (m, hi)
    return hi


def plan(p, draws=4000, options=True):
    P = Plan(p)
    T, team, out = P.table(), P.team(), {}
    res = outcome(P, draws)
    others = P.mean_others()
    out["goal"] = {**p["goal"], "counted_from": str(P.start), "working_days_left": len(P.days)}
    out["with_this_team"] = {**res, "read": "8 of 10 cases lie between low and high",
                             "from": {"already": P.won.get(P.kind, 0), "open_deals": rnd(others - P.won.get(P.kind, 0) - sum(P.mean_of(c) for c in P.ch if not c.get("team"))),
                                      **{c["name"]: rnd(P.mean_of(c)) for c in P.ch}}}
    gap = P.goal - others
    take = {"left_for_the_team": rnd(gap)}
    if team and gap > 0 and P.mean_of(team) > 0:
        way = median_of(team["way"])
        unit = {"amount": P.size.mid}.get(P.kind, 1)
        c3 = gap / unit
        chain = {}
        need = gap / P.mean_of(team)
        N = P.table(need)
        R = [q.mid for q in team["rates"]]
        if P.kind in ("amount", "deals"):
            chain = {"deals": rnd(c3), "opportunities": rnd(c3 / R[2]), "first_meetings": rnd(c3 / R[2] / R[1]), "people_contacted": rnd(c3 / R[2] / R[1] / R[0])}
        take["simple_division"] = {**chain, "note": "these people have to be contacted before the last useful day below; who is contacted later counts for the next period"}
        last = P.b - dt.timedelta(days=way)
        while pc.not_working(last, P.hol):
            last -= dt.timedelta(days=1)
        take["time"] = {"days_from_first_contact_to_signature": way, "last_first_contact_that_counts": str(last), "work_that_lands_after_the_period": f"{1 - sum(team['land'][STEPS[-1]].values()) / team['units']:.0%}" if team["units"] else None}
        full = (p["team"].get("contacts_per_day", 0) or 1) * (1 - p["team"].get("leave_days", 0) / 230)
        for name, f in (("on_average", need), ("for_even_chances", scale_for(P, 0.5, 1500)), ("for_8_in_10", scale_for(P, 0.8, 1500))):
            if f is None:
                take[name] = "not reachable by more contacts alone"
                continue
            con = team["units"] * f
            take[name] = {"times_the_planned_contacts": round(f, 2), "people_contacted": round(con), "a_working_day": rnd(con / len(P.days)), "people_at_full_pace_from_the_first_day": round(con / len(P.days) / full, 1)}
    elif team:
        take["note"] = "the goal is covered by what comes without new contacts" if gap <= 0 else "the team's contacts bring nothing inside the period"
    rest = one_large(P.sizes) if P.kind == "amount" and P.sizes else None
    if rest:
        take["one_large_deal"] = {"amount": rnd(max(P.sizes)), "share_of_all": f"{max(P.sizes) / sum(P.sizes):.0%}", "average_with_it": rnd(P.size.mid), "average_without_it": rnd(rest),
                                  "deals_for_the_whole_goal": {"with_it": round(P.goal / P.size.mid), "without_it": round(P.goal / rest)}}
    out["what_the_goal_takes"] = take
    out["by_month"] = [{"month": m, **{k: rnd(T[k][m]) for k in T}} for m in P.months]

    fit = []
    if p.get("sellers"):
        for label, t in (("with this team", T),) + ((("at the pace the goal takes", P.table(gap / P.mean_of(team))),) if team and gap > 0 and P.mean_of(team) > 0 else ()):
            fit.append({"who": "sellers", "case": label, **seller_load(P, t)})
    m = p.get("market")
    if m and team:
        have = m["accounts"] * m.get("people_per_account", 1) - m.get("already_contacted", 0)
        run, used = None, 0
        for d in sorted(team["by_day"]):
            used += team["by_day"][d]
            if used >= have:
                run = str(d)
                break
        fit.append({"who": "market", "people_left_to_contact": have, "planned": round(team["units"]), "fits": run is None, **({"used_up_on": run} if run else {}),
                    **({"at_the_pace_the_goal_takes": f"{take['on_average']['people_contacted']} of {have}"} if isinstance(take.get("on_average"), dict) else {})})
        if run and not m.get("stop_when_used_up"):
            q = json.loads(json.dumps(p))
            q["market"]["stop_when_used_up"] = True
            out["if_the_list_does_not_grow"] = {k: v for k, v in outcome(Plan(q), draws).items()}
    h = (p.get("team") or {}).get("history")
    if h and team:
        was = h["meetings"] / h["person_months"]
        full = p["team"].get("contacts_per_day", 0) * 21 * team["rates"][0].mid
        fit.append({"who": "one person", "meetings_a_month_in_the_plan": rnd(full), "so_far": f"{was:.1f} ({h['meetings']} in {h['person_months']} months of work)", "fits": full <= 1.25 * was})
    out["does_it_fit"] = fit

    # what moves the result
    if team and P.mean_of(team) > 0:
        base, L = P.mean_others() + P.mean_of(team), []
        names = {"contact_to_meeting": "contact to meeting", "meeting_to_opp": "meeting to opportunity", "opp_to_won": "opportunity to signature"}
        def with_(path, v):
            q = json.loads(json.dumps(p))
            put(q, path, v)
            X = Plan(q)
            return X.mean_others() + sum(X.mean_of(c) for c in X.ch if c.get("team"))
        for k in STEPS:
            if k in P.rates:
                v = P.rates[k].mid
                L.append({"what": names[k], "now": round(v, 3), "20%_better_brings": rnd(with_(f"rates.{k}", min(1, v * 1.2)) - base)})
        L.append({"what": "contacts a day", "now": p["team"].get("contacts_per_day"), "20%_better_brings": rnd(0.2 * P.mean_of(team))})
        if P.kind == "amount":
            L.append({"what": "deal size", "now": rnd(P.size.mid), "20%_better_brings": rnd(0.2 * (P.mean_of(team) + sum(P.mean_of(c) for c in P.ch if not c.get("team") and not c.get("size"))))})
        if "opp_to_won" in p.get("lag_days", {}):
            x = p["lag_days"]["opp_to_won"]
            y = {a: round(b * 0.8) for a, b in x.items()} if isinstance(x, dict) else round(x * 0.8)
            L.append({"what": "days from opportunity to signature", "now": x if not isinstance(x, dict) else x["median"], "20%_better_brings": rnd(with_("lag_days.opp_to_won", y) - base)})
        if gap > 0:
            f = gap / P.mean_of(team)
            for row in L:
                if row["what"] in names.values():
                    v = row["now"] * f
                    row["alone_would_have_to_be"] = round(v, 3) if v <= 1 else "more than 100%"
                elif row["what"] == "deal size":
                    row["alone_would_have_to_be"] = rnd(row["now"] * f)
        out["what_moves_it"] = sorted(L, key=lambda x: -x["20%_better_brings"])

    if options and p.get("options"):
        O = []
        for o in p["options"]:
            q = json.loads(json.dumps(p))
            q.pop("options")
            for x in o.get("add_people", []):
                q["team"]["people"].append(x)
            for x in o.get("add_channels", []):
                q.setdefault("channels", []).append(x)
            for k, v in o.get("set", {}).items():
                put(q, k, v)
            X = Plan(q)
            r = outcome(X, draws)
            more = (X.mean_others() + sum(X.mean_of(c) for c in X.ch if c.get("team"))) - (others + (P.mean_of(team) if team else 0))
            O.append({"option": o["name"], **r, "more_than_now_on_average": rnd(more), **({"cost": o["cost"], "cost_per_unit_gained": round(o["cost"] / more, 2) if more > 0 else None} if "cost" in o else {}),
                      **({"sellers": seller_load(X, X.table())} if q.get("sellers") else {})})
        out["options"] = O
    if P.late:
        out["open_deals_that_close_after_the_period"] = [q["name"] for q in P.late]
    out["inputs"] = {**{k: v.text for k, v in P.rates.items()}, **({"deal size": P.size.text} if P.kind == "amount" else {}), **{f"{c['name']}": [q.text for q in c["rates"]] for c in P.ch if c["entry"] != "deal" and not c.get("team")}}
    out["careful"] = list(dict.fromkeys(P.warn))
    return out


def hire(p, ramp):
    P, out = Plan(p), []
    t = p["team"]
    for m in P.months:
        f = max(D(m + "-01"), P.start)
        q = json.loads(json.dumps(p))
        q["team"]["people"] = [{"from": str(f), "ramp": ramp}]
        q["channels"], q["pipeline"], q["won"] = [], [], {}
        X = Plan(q)
        c = X.team()
        T = X.table()
        first = next((k for k in X.months if T["won"][k] > 0.05), None)
        out.append({"starts": str(f), "contacts": round(c["units"]), "meetings": rnd(sum(T["meetings"].values())), "opps": rnd(sum(T["opps"].values())), "deals_inside_the_period": rnd(sum(T["won"].values())),
                    **({"amount_inside_the_period": rnd(X.mean_of(c))} if P.kind == "amount" else {}), "first_signatures": first})
    left = P.goal - P.mean_others() - (P.mean_of(P.team()) if P.team() else 0)
    for o, m in zip(out, P.months):
        v = o.get("amount_inside_the_period", o["deals_inside_the_period"] if P.kind == "deals" else o["opps"] if P.kind == "opps" else o["meetings"])
        o["such_people_needed_for_what_is_missing"] = round(left / v, 1) if left > 0 and v > 0 else 0 if left <= 0 else None
    return {"ramp": ramp, "missing_on_average": rnd(max(0, left)), "one_person": out, "note": "averages; what this person starts late in the period closes after it and is not lost, only later"}


def check(p, a):
    P, as_of = Plan(p), D(a["as_of"])
    team = P.team()
    if not team:
        return {"errors": ["the plan has no team"]}
    done = sum(n for d, n in team["by_day"].items() if d <= as_of)
    f = a["contacts"] / done if done else 0
    ripe, prev, rows = {}, [(0, 1.0)], []
    for s in STEPS:
        prev = both(prev, P.lag.get(s, [(0, 1.0)]))
        ripe[s] = sum(n * w for d, n in team["by_day"].items() for k, w in prev if d + dt.timedelta(days=k) <= as_of)
    act = {"contact_to_meeting": a["meetings"], "meeting_to_opp": a["opps"], "opp_to_won": a["won"]["deals"] if isinstance(a.get("won"), dict) else a.get("won", 0)}
    R = {s: q for s, q in zip(STEPS, team["rates"])}
    plan_n = {"contact_to_meeting": ripe["contact_to_meeting"] * R["contact_to_meeting"].mid}
    plan_n["meeting_to_opp"] = ripe["meeting_to_opp"] * R["contact_to_meeting"].mid * R["meeting_to_opp"].mid
    plan_n["opp_to_won"] = ripe["opp_to_won"] * R["contact_to_meeting"].mid * R["meeting_to_opp"].mid * R["opp_to_won"].mid
    rows.append({"step": "people contacted", "plan_to_date": rnd(done), "actual": a["contacts"], "share_of_plan": f"{f:.0%}"})
    # how many could have got this far by now: what came before, less what is too young
    could = {"contact_to_meeting": a["contacts"] * (ripe["contact_to_meeting"] / done if done else 0)}
    could["meeting_to_opp"] = a["meetings"] * (ripe["meeting_to_opp"] / ripe["contact_to_meeting"] if ripe["contact_to_meeting"] else 0)
    could["opp_to_won"] = a["opps"] * (ripe["opp_to_won"] / ripe["meeting_to_opp"] if ripe["meeting_to_opp"] else 0)
    label = {"contact_to_meeting": "first meetings held", "meeting_to_opp": "opportunities", "opp_to_won": "signed"}
    worst, new = None, json.loads(json.dumps(p))
    for s in STEPS:
        n, k, q = max(act[s], round(could[s])), act[s], R[s]
        exp = n * q.mid
        if q.kind == "counted":
            pv = fisher(k, n, q.k, q.n) if n else 1
        else:
            pv = 1.0 if not n else min(1.0, 2 * min(sum(math.comb(n, i) * q.mid ** i * (1 - q.mid) ** (n - i) for i in range(0, k + 1)), sum(math.comb(n, i) * q.mid ** i * (1 - q.mid) ** (n - i) for i in range(k, n + 1))))
        row = {"step": label[s], "plan_to_date": rnd(plan_n[s]), "actual": k, "rate_in_the_plan": q.text, "rate_now": f"{k} of {n} old enough", "expected_from_what_came_before": rnd(exp),
               "p": round(pv, 3), "say": "too few to say" if n < 10 else "below the plan, more than chance" if pv < 0.1 and k < exp else "above the plan, more than chance" if pv < 0.1 else "can be chance"}
        rows.append(row)
        if k < exp and n >= 10 and (worst is None or k / exp < worst[1]):
            worst = (label[s], k / exp, row["say"])
        if n:
            put(new, f"rates.{s}", {"k": q.k + k, "n": q.n + n} if q.kind == "counted" else {"k": k, "n": n} if n >= 30 else p["rates"][s])
    vol = f < 0.9
    out = {"as_of": str(as_of), "steps": rows, "where_the_gap_comes_from": ([f"fewer people contacted than planned ({f:.0%})"] if vol else []) + ([f"{worst[0]}: {worst[1]:.0%} of what the step before should have given ({worst[2]})"] if worst and worst[1] < 0.9 else []) or ["no step is clearly behind"]}
    new["today"] = str(as_of + dt.timedelta(days=1))
    new["won"] = a["won"] if isinstance(a.get("won"), dict) else {"deals": a.get("won", 0)}
    if "pipeline" in a:
        new["pipeline"] = a["pipeline"]
    if "already_contacted" in new.get("market", {}):
        new["market"]["already_contacted"] += a["contacts"]
    # on the way: people contacted whose meeting is still to come, meetings whose outcome is still to come
    w1, w2 = lags(p.get("lag_days", {}).get("contact_to_meeting", 0)), lags(p.get("lag_days", {}).get("meeting_to_opp", 0))
    r1, r2 = new["rates"]["contact_to_meeting"], new["rates"]["meeting_to_opp"]
    r1, r2 = Num(r1, "contact_to_meeting").mid, Num(r2, "meeting_to_opp").mid
    later = lambda way, by: {m: sum(n * w for d, n in by.items() if d <= as_of for k, w in way if d + dt.timedelta(days=k) > as_of and month(d + dt.timedelta(days=k)) == m) for m in months(as_of + dt.timedelta(days=1), P.b)}
    meet = {m: n * f * r1 for m, n in later(w1, team["by_day"]).items()}
    held = {}
    for d, n in team["by_day"].items():
        for k, w in w1:
            e = d + dt.timedelta(days=k)
            if e <= as_of:
                held[e] = held.get(e, 0) + n * w
    tot = sum(held.values()) or 1
    opps = {m: n * a["meetings"] / tot * r2 for m, n in later(w2, held).items()}
    rest = {s: new["rates"][s] for s in STEPS[1:] if s in new["rates"]}
    new.setdefault("channels", [])
    for nm, key, by in (("already contacted", "meetings", meet), ("meetings held, outcome open", "opps", opps)):
        if sum(by.values()) > 0.05:
            new["channels"].append({"name": nm, key: [{"month": m, "count": n} for m, n in by.items() if n > 0], "rates": rest if key == "meetings" else {"opp_to_won": rest.get("opp_to_won", 1)}})
    if "pipeline" not in a and a["opps"] > act["opp_to_won"]:
        new["pipeline"] = []
        P.warn.append("no open deals were given for the day of the check: what is open now is missing from the outlook")
    for k, v in a.get("set", {}).items():
        put(new, k, v)
    keep = {"start": new["today"], "rates": {s: new["rates"][s] for s in STEPS if s in new["rates"]}}
    r = plan(new)
    out["rest_of_the_period"] = {**keep, "with_this_team": r["with_this_team"], "what_the_goal_takes": r["what_the_goal_takes"], "does_it_fit": r["does_it_fit"], **({"what_moves_it": r["what_moves_it"]} if "what_moves_it" in r else {}), **({"options": r["options"]} if "options" in r else {}), "careful": P.warn[-1:] * ("pipeline" not in a) + r["careful"],
                                 "note": "rates: the plan's base and the new numbers together"}
    return out


# --- from lists ------------------------------------------------------------------------------------------------------------
def low(s):
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "").strip()


def read(path):
    raw = open(path, encoding="utf-8-sig", newline="").read()
    f = raw.split("\n")[0]
    return list(csv.DictReader(io.StringIO(raw), delimiter=";" if f.count(";") > f.count(",") else ","))


def num(s):
    s = re.sub(r"[^\d.,\-]", "", str(s or ""))
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif re.match(r"^-?\d{1,3}([.,]\d{3})+$", s):
        s = re.sub(r"[.,]", "", s)
    else:
        s = s.replace(",", ".")
    return float(s)


def date(s):
    s = str(s or "").strip()[:10]
    for f in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return dt.datetime.strptime(s, f).date()
        except ValueError:
            pass


def where(rows, conds):
    for c in conds:
        k, v = c.split("=", 1)
        rows = [r for r in rows if low(r.get(k)) in [low(x) for x in v.split("|")]]
    return rows


def deals(rows, status, won, lost, amount, opened=None, closed=None):
    W, L = [r for r in rows if low(r[status]) in [low(x) for x in won.split("|")]], [r for r in rows if low(r[status]) in [low(x) for x in lost.split("|")]]
    sizes = [x for x in (num(r[amount]) for r in W) if x]
    days = sorted((date(r[closed]) - date(r[opened])).days for r in W if opened and closed and date(r[opened]) and date(r[closed]))
    q = lambda l, p: l[min(len(l) - 1, int(p * len(l)))]
    out = {"closed": len(W) + len(L), "opp_to_won": {"k": len(W), "n": len(W) + len(L)}, "range": wilson(len(W), len(W) + len(L)), "other_status_left_out": len(rows) - len(W) - len(L), "deal": {"list": sizes}}
    if sizes:
        s = sorted(sizes)
        out["size"] = {"average": rnd(sum(s) / len(s)), "middle": rnd(s[len(s) // 2] if len(s) % 2 else (s[len(s) // 2 - 1] + s[len(s) // 2]) / 2), "largest": s[-1], "largest_is": f"{s[-1] / sum(s):.0%} of the total", "average_without_it": rnd((sum(s) - s[-1]) / (len(s) - 1)) if len(s) > 1 else None}
    if days:
        out["lag_days"] = {"p25": q(days, 0.25), "median": q(days, 0.5), "p75": q(days, 0.75)}
    return out


def one_rate(rows, base, hit, col=None, until=None):
    old = [r for r in rows if not (col and until) or (date(r[col]) and date(r[col]) <= D(until))]
    b = old if base == "all" else where(old, [base])
    k = len(where(b, [hit]))
    return {"k": k, "n": len(b), "rate": round(k / len(b), 3) if b else None, "range": wilson(k, len(b)), **({"left_out_as_too_young": len(rows) - len(old)} if until else {})}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    cond = [argv[i + 1] for i, x in enumerate(argv) if x == "--where"]
    js = lambda f: json.load(open(f, encoding="utf-8"))
    try:
        c = argv[0]
        if c == "--example":
            res = ACTUALS if argv[1:] == ["actuals"] else EXAMPLE
        elif c == "plan":
            res = plan(js(argv[1]), int(v("--draws", 4000)))
        elif c == "hire":
            res = hire(js(argv[1]), [float(x) for x in v("--ramp", "0.2,0.5,0.8,1").split(",")])
        elif c == "check":
            res = check(js(argv[1]), js(argv[2]))
        elif c == "deals":
            res = deals(where(read(argv[1]), cond), v("--status"), v("--won"), v("--lost"), v("--amount"), v("--opened"), v("--closed"))
        elif c == "rate":
            res = one_rate(where(read(argv[1]), cond), v("--base", "all"), v("--hit"), v("--date"), v("--until"))
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError) as e:
        res = {"errors": [f"{type(e).__name__}: {e}"]}
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if "errors" in res else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
