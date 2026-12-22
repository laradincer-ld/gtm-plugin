#!/usr/bin/env python3
"""Self-test for plan_check.py: hand-checked dates, progress shares and contradictions."""
import copy, datetime as dt, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import plan_check as pc

ex = pc.EXAMPLE
assert pc.check(ex)["problems"] == [], pc.check(ex)

# holidays: Kurban 2027 runs Sunday 16 to Wednesday 19 May; Christmas 2027 is a Saturday
tr, _ = pc.holidays("TR", [2027])
assert str(pc.next_workday(dt.date(2027, 5, 14), tr)) == "2027-05-14"
assert str(pc.next_workday(dt.date(2027, 5, 15), tr)) == "2027-05-20"
gb, _ = pc.holidays("GB", [2027])
assert gb[dt.date(2027, 12, 27)] == "Christmas Day" and gb[dt.date(2027, 12, 28)] == "Boxing Day"
assert gb[dt.date(2027, 3, 26)] == "Good Friday" and gb[dt.date(2027, 5, 31)] == "Spring bank holiday"
assert pc.holidays("TR", [2029])[1], "an unknown year must warn"

# progress: 120 to 15 minutes, now 20: 100/105 = 95.2% of the way, 241 of 364 days = 66.2% of the time
g = pc.progress(ex, "2026-12-20")["goals"][0]
assert g["share_of_the_way_pct"] == 95.2 and g["share_of_time_at_measurement_pct"] == 66.2 and g["reading"] == "on pace", g

def changed(f):
    p = copy.deepcopy(ex)
    f(p)
    return p

def reading(**kw):
    p = changed(lambda q: q["goals"][0].update(kw))
    return pc.progress(p, "2026-12-20")["goals"][0]["reading"]

assert reading(current=100) == "behind"
assert reading(current=130) == "moving the wrong way"
assert reading(current=15) == "met"
assert reading(current=None) == "cannot be measured: current value missing", reading(current=None)

def problems(f, **kw):
    return " | ".join(pc.check(changed(f), **kw)["problems"])

assert "no owner on the customer's side" in problems(lambda p: p["initiatives"][0].update(owner_customer=""))
assert "not a working day (Ramazan Bayramı)" in problems(lambda p: p["initiatives"][0].update(end="2027-03-10"))
assert "marked agreed without who" in problems(lambda p: p["initiatives"][0].update(status="agreed"))
assert "no baseline and no date" in problems(lambda p: p["goals"][0].update(baseline=None))
assert "no initiative serves" in problems(lambda p: p["initiatives"][0].update(status="dropped"))

def two(p):
    b = dict(p["initiatives"][0], id="I2", start="2027-03-01", end="2027-06-01", first_milestone="2027-03-31", depends_on=["I1"])
    p["initiatives"].append(b)
assert "depends on I1, which ends 2027-03-15" in problems(two)

def many(p):
    p["initiatives"] = [dict(p["initiatives"][0], id=f"I{k}") for k in range(1, 9)]
pr = problems(many)
assert "8 live initiatives" in pr and "carries 8 initiatives in 2027-Q1" in pr, pr

p = changed(lambda q: q["initiatives"][0].update(start="2027-06-01", end="2027-07-30", first_milestone="2027-06-15"))
assert any("runs past the contract end" in w for w in pc.check(p)["warnings"])
p = changed(lambda q: q["initiatives"][0].update(first_milestone="2027-03-01"))
assert any("blackout" in w for w in pc.check(p)["warnings"])

# overdue and never started
p = changed(lambda q: q["initiatives"][0].update(status="in progress"))
assert "31 days late" in pc.progress(p, "2027-04-15")["initiatives"]["overdue"][0]
assert "should have started" in pc.progress(ex, "2027-01-25")["initiatives"]["overdue"][0]
p = changed(lambda q: q["initiatives"][0].update(status="done", actual_end="2027-03-29"))
assert "14 days after the plan" in pc.progress(p, "2027-04-15")["initiatives"]["done"][0]
assert any("what closes the rest" in w for w in pc.check(p)["warnings"])
p = changed(lambda q: q["initiatives"][0].update(blocked_by="customer: no owner named"))
assert "no owner named; was due 2027-03-15" in pc.progress(p, "2027-04-15")["initiatives"]["blocked"][0]
p = changed(lambda q: q["initiatives"][0].update(end="2027-03-31"))
assert any("no time to see the effect" in w for w in pc.check(p)["warnings"]), pc.check(p)["warnings"]
p = changed(lambda q: (q["goals"].append(dict(q["goals"][0], id="G2", status="later", owner_customer="")), q["initiatives"].append(dict(q["initiatives"][0], id="I2", goal="G2", status="later", owner_us=""))))
assert pc.check(p)["problems"] == [] and pc.check(p)["counts"]["goals_live"] == 1, pc.check(p)
assert "deadline" in problems(lambda q: q["deadlines"].append({"name": "x", "date": "2027-05-17"}))
# notice: 60 days before Wednesday 31 March 2027 is Saturday 30 January, so Friday 29 January
p = changed(lambda q: q.update(contract_end="2027-03-31"))
n = pc.check(p)["notice"]
assert n["last_day_for_notice"] == "2027-01-30" and n["last_working_day_for_notice"] == "2027-01-29", n
p = changed(lambda q: q["initiatives"][0].update(first_milestone="2027-03-01", in_production=False, owner_customer="To be named"))
w = pc.check(p)["warnings"]
assert not any("blackout" in x for x in w) and any("still open" in x for x in w), w
p = changed(lambda q: (q["initiatives"][0].update(first_milestone="2027-03-01"), q["blackouts"][0].update(applies_to=["I9"]), q["goals"][0].update(still_open="baseline")))
r = pc.check(p)
assert not any("blackout" in x for x in r["warnings"]) and r["counts"]["goals_agreed"] == 0 and r["counts"]["agreed_in_part"] == ["G1: baseline"], r
# desk work inside the freeze, production after it; a customer goal with no joint work needs no baseline
p = changed(lambda q: (q["initiatives"][0].update(end="2027-03-16", production_from="2027-03-12", milestones=[{"name": "design", "date": "2027-02-26"}]),
                       q["goals"].append({"id": "G2", "name": "Carbon", "status": "proposed", "no_joint_work": True})))
r = pc.check(p)
assert r["problems"] == [] and not any("blackout" in x for x in r["warnings"]), r
p["initiatives"][0]["production_from"] = "2027-03-05"
assert any("first production change 2027-03-05 falls in a blackout" in x for x in pc.check(p)["warnings"])
# one initiative for two goals; one small team behind two owners; an internal idea is not checked
def teams(p):
    p["goals"].append(dict(p["goals"][0], id="G2"))
    base = p["initiatives"][0]
    p["initiatives"] = [dict({k: v for k, v in base.items() if k != "goal"}, goals=["G1", "G2"], team_customer="IT team (3 people)")]
    p["initiatives"] += [dict(base, id=f"I{k}", owner_customer=f"Owner {k}", owner_us=f"Us {k}", team_customer="IT team (3 people)") for k in (2, 3, 4)]
    p["initiatives"].append({"id": "I9", "name": "Three-year term", "status": "internal"})
r = pc.check(changed(teams))
assert r["problems"] == ["IT team (3 people) (customer) carries 4 initiatives in 2027-Q1: I1, I2, I3, I4"], r["problems"]
# the old host's contract ends 30 June 2027: 90 days before is Thursday 1 April; 60 days before is Saturday 1 May, so 30 April
p = changed(lambda q: q.update(contracts_to_end=[{"name": "hosting", "end": "2027-06-30"}, {"name": "backup", "end": "2027-06-30", "notice_days": 60}]))
r = pc.check(p)
assert any("notice period unknown" in w and "2027-04-01" in w for w in r["warnings"]), r["warnings"]
assert r["contracts_to_end"][1]["last_working_day_for_notice"] == "2027-04-30", r["contracts_to_end"]
print("plan_check self-test OK")
