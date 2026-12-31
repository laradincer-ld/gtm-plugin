#!/usr/bin/env python3
"""Self-test for scripts/play_check.py; core/build.py runs it before packaging."""
import copy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import play_check as c  # noqa: E402

E = copy.deepcopy(c.EXAMPLE)
E["people"].append({"id": "R4", "role": "Purchasing", "part": "checks", "known": "role only", "status": "open", "cares_about": {"text": "terms", "status": "assumed"}})
x = c.check(E)
assert not x["flags"], x["flags"]
assert x["hours"] == {"total": 6.5, "by": {"Senior rep": 1.5, "Sales director": 1, "SOC manager": 4}} and (x["people_reached"], x["touches"]) == (3, 4) and not any("2028" in n for n in x["notes"]), x


def flags(change):
    d = copy.deepcopy(E)
    change(d)
    out = c.check(d)
    assert "errors" not in out, out
    return " | ".join(out["flags"])


T = lambda d, i: d["touches"][i]
assert "nobody on the map for: who can stop it" in " | ".join(c.check(c.EXAMPLE)["flags"])
# why now
assert "hold: Tender" in flags(lambda d: d["signals"][0].update(hold=True))
assert "another company of the group" in flags(lambda d: d["signals"][0].update(about="group"))
# waiting: the incident needs a gate; with one it is a note; the same play begun ten working days later
inc = {"id": "W2", "what": "portal down", "date": "2027-01-08", "source": "news", "about": "account", "hold": True}
assert "write the gate" in flags(lambda d: d["signals"].append(inc))
g = copy.deepcopy(E); g["signals"].append(inc); g["gate"] = {"what": "closed publicly", "who": "BDR", "look_on": ["2027-01-15"], "latest_start": "2027-02-01"}
out = c.check(g)
assert not out["flags"] and any(n.startswith("waiting: closed publicly") for n in out["notes"]), out
assert "W2 is their trouble" in " | ".join(c.check(dict(g, touches=[dict(t, reason="W2") if t["id"] == "T4" else t for t in g["touches"]]))["flags"])
z = c.later(g, "2027-02-01")
assert [t["date"] for t in z["touches"]] == ["2027-02-02", "2027-02-09", "2027-02-16", "2027-02-23"] and (z["end"], z["decide_on"]) == ("2027-03-05", "2027-03-17"), z   # 26 February is 29 working days after 18 January; from 1 February that is 17 March, 9-11 March being a holiday
assert "T4: W1 will be 131 days old on 2027-02-09 (limit 90)" in flags(lambda d: d["signals"][0].update(date="2026-10-01"))      # 1 October to 9 February
assert "cold list" in flags(lambda d: (d.update(signals=[]), T(d, 0).update(reason="hello"), T(d, 3).update(reason="hello")))
# opt-out, holiday, weekend, past
assert "T2 goes to R1 CISO, who is 'opted out'" in flags(lambda d: d["people"][0].update(status="opted out"))
f = flags(lambda d: (T(d, 0).update(date="2027-01-23"), T(d, 3).update(date="2027-01-08")))
assert "T1 on 2027-01-23: Saturday" in f and "T4 on 2027-01-08: in the past" in f and "outside the play" in f, f
assert "Ramazan" in flags(lambda d: (d.update(end="2027-03-31", decide_on="2027-04-09"), T(d, 3).update(date="2027-03-10")))
# too close: Tuesday to Thursday is two working days; two senders; the same reason again
f = flags(lambda d: T(d, 1).update(date="2027-01-21", by="BDR", reason="W1", uses=[]))
assert "T1 and T2 are 2 working days apart (at least 3), from two people of ours (Senior rep, BDR)" in f and "T2 gives the same reason as T1" in f and "made and never used" not in f, f
assert "needs A1, which is ready on 2027-01-26" in flags(lambda d: d["things"][0].update(ready_by="2027-01-26"))
assert "comes after T1, but" not in flags(lambda d: None) and "is meant to come after T1, but T1 is on 2027-01-27" in flags(lambda d: T(d, 0).update(date="2027-01-27"))
assert "last contacted on 2026-12-20, 30 days before T1" in flags(lambda d: d["people"][0].update(last_contact="2026-12-20"))
# everybody at once
def push(d):
    for i, day in enumerate(("2027-01-19", "2027-01-20", "2027-01-21", "2027-01-22")):
        d["touches"].append({"id": f"X{i}", "date": day, "to": f"R{i + 1}", "by": "BDR", "channel": "e-mail", "reason": f"r{i}", "gives": "x"})
assert "4 people of the same company at once" in flags(push)
assert "everything goes through one person" in flags(lambda d: d.update(touches=d["touches"][:2]))
def twins(d):
    T(d, 2).update(date="2027-01-19", reason="W1", gives="a question about night cover for two sites")
assert "T1 and T3 say the same thing to two people on the same day" in flags(twins)
assert "4 working days after the last touch: leave five" in flags(lambda d: d.update(decide_on="2027-02-15")) and "no day on which" in flags(lambda d: d.pop("decide_on"))

# a contract that ends on 3 April: 30 days back is 4 March, 60 is 2 February, 90 is 3 January, which is before the first touch
o = c.check(dict(copy.deepcopy(E), contract_end={"date": "2027-04-03", "source": "a phone call"}))
assert any("2027-03-04 at 30 days, 2027-02-02 at 60 days, 2027-01-03 at 90 days" in n for n in o["notes"]) and "at 90 days' notice the last day is before our first touch (2027-01-19)" in o["flags"][0], o
assert any(n.startswith("in Ramazan: T4;") for n in x["notes"]), x["notes"]      # 9 February; Ramazan began on the 8th
assert "last contacted" not in flags(lambda d: (d["people"][0].update(last_contact="2026-12-20"), T(d, 0).update(follows_on=True)))
assert "T1 on 2027-01-19 falls into school holiday" in flags(lambda d: d.update(quiet=[{"start": "2027-01-18", "end": "2027-01-22", "what": "school holiday"}]))
assert "Senior rep: 2.5 hours in the week of 2027-01-18, there are 2" in flags(lambda d: d.update(tasks=[{"day": "2027-01-20", "who": "Senior rep", "what": "ask", "hours": 2}], hours_per_week={"Senior rep": 2}))
# told in confidence: only for the one who said it; hours in one week; a person with two parts; a month is not a day
assert "T4 to R3 Deputy General Manager rests on W1, which is only for R1 CISO" in flags(lambda d: d["signals"][0].update(only_for=["R1"]))
assert "SOC manager: 4 hours in the week of 2027-01-18, there are 3" in flags(lambda d: d.update(hours_per_week={"SOC manager": 3, "Senior rep": 1}))
assert not flags(lambda d: (d["people"].pop(), d["people"][1].update(part=["uses", "checks"])))
m = copy.deepcopy(E); m["signals"][0]["date"] = "2026-12"
assert "is not a day" in c.check(m)["errors"][0]

# after reactions
s = copy.deepcopy(E)
s["touches"] += [{"id": "T5", "date": "2027-02-11", "to": "R1", "by": "Senior rep", "channel": "call", "reason": "x", "gives": "y"}, {"id": "T6", "date": "2027-02-12", "to": "R4", "by": "BDR", "channel": "e-mail", "reason": "z", "gives": "y"}]
s["happened"] = [{"touch": "T1", "date": "2027-01-20", "result": "not now", "what": "in April", "until": "2027-04-05"}, {"touch": "T3", "date": "2027-02-03", "result": "referred", "to": "Finance Manager", "what": "write to finance"}]
r = c.status(s, "2027-02-08")
assert [t["id"] for t in r["falls_away"]] == ["T2", "T5"] and [t["id"] for t in r["still_stands"]] == ["T4", "T6"] and r["paused"] == {"R1 CISO": "2027-04-05"} and r["referred"][0]["to"] == "Finance Manager", r
s["happened"] = [{"touch": "T1", "date": "2027-01-20", "result": "opted out"}]
r = c.status(s, "2027-01-28")
assert {t["id"] for t in r["falls_away"]} == {"T2", "T5"} and any("every sender stops for them" in f for f in r["flags"]) and "R1 CISO" in r["closed"], r
s["happened"][0]["whole_company"] = True
r = c.status(s, "2027-01-28")
assert not r["still_stands"] and "the play ends today" in r["flags"][0], r
s["happened"] = [{"touch": "T1", "date": "2027-01-20", "result": "nothing"}, {"touch": "T3", "date": "2027-02-02", "result": "nothing"}]
r = c.status(s, "2027-02-10")
assert any("2 people, no answer from any" in f for f in r["flags"]) and [t["id"] for t in r["late"]] == ["T2", "T4"] and len(r["silent"]) == 2, r
s["happened"] = [{"touch": "T1", "date": "2027-01-20", "result": "reply", "what": "tell me more"}]
r = c.status(s, "2027-01-21")
assert "rewrite it" in next(t for t in r["still_stands"] if t["id"] == "T2")["check"], r
# "write to finance": the call to the one who said it falls away; five working days without a word to finance are too many
s["happened"] = [{"touch": "T3", "date": "2027-01-21", "result": "referred", "to": "Finance Manager", "what": "write to finance"}]
s["touches"].append({"id": "T7", "date": "2027-02-04", "to": "R2", "by": "Senior rep", "channel": "call", "reason": "again", "gives": "y"})
r = c.status(s, "2027-01-28")
assert "T7" in [t["id"] for t in r["falls_away"]] and r["referred"][0]["working_days_since"] == 5 and any("this comes first" in f for f in r["flags"]), r
# the thank-you after "not now" stands; the day in April is outside the play and does not move the decision
s["happened"] = [{"touch": "T1", "date": "2027-01-20", "result": "not now", "until": "2027-04-05"}]
s["touches"] += [{"id": "T8", "date": "2027-01-29", "to": "R1", "by": "Senior rep", "channel": "e-mail", "reason": "thanks", "gives": "a day in April", "answers": True}]
assert "T8" in [t["id"] for t in c.status(s, "2027-01-28")["still_stands"]]
assert not flags(lambda d: d["touches"].append({"id": "T9", "date": "2027-04-06", "to": "R1", "by": "Senior rep", "channel": "e-mail", "reason": "April", "gives": "x", "later": True}))
# refusals
bad = copy.deepcopy(E); bad["signals"][0].pop("source"); bad["touches"][0]["to"] = "R9"; bad["people"][1]["cares_about"]["status"] = "said"
e = " | ".join(c.check(bad)["errors"])
assert "date and source" in e and "nobody called R9" in e and "'said' needs a source" in e, e
print("play_check self-test OK")
