#!/usr/bin/env python3
"""python3 capacity-math/evals/selftest.py: the capacity script on small made-up plans."""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import capacity as c

D = c.D
E = c.EXAMPLE
near = lambda a, b, t=0.02: abs(a - b) <= t * max(1, abs(b))
# no time in between, certain rates: the sum is the simple product
S = {"today": "2027-02-01", "country": "TR", "goal": {"deals": 10, "from": "2027-02-01", "to": "2027-02-26"}, "rates": {k: {"low": v, "expected": v, "high": v} for k, v in zip(c.STEPS, (0.5, 0.5, 0.5))},
     "lag_days": {k: 0 for k in c.STEPS}, "team": {"contacts_per_day": 4, "people": [{"name": "a"}]}}
P = c.Plan(S)
assert len(P.days) == 20 and near(P.team()["units"], 80) and near(P.mean_of(P.team()), 10), P.team()["units"]
r = c.plan(S)
assert near(r["with_this_team"]["average"], 10, 0.05) and 0.45 < r["with_this_team"]["chance_of_goal"] < 0.65, r["with_this_team"]
assert r["what_the_goal_takes"]["simple_division"]["people_contacted"] == 80 and near(r["what_the_goal_takes"]["on_average"]["times_the_planned_contacts"], 1), r
# time: what starts too late does not count, and the last useful day is a working day
L = copy.deepcopy(S)
L["lag_days"]["opp_to_won"] = 14
assert near(c.Plan(L).mean_of(c.Plan(L).team()), 5), c.Plan(L).mean_of(c.Plan(L).team())
assert c.plan(L)["what_the_goal_takes"]["time"]["last_first_contact_that_counts"] == "2027-02-12"
# quartiles: 1, 2, 1 of four
L["lag_days"]["opp_to_won"] = {"p25": 0, "median": 14, "p75": 100}
assert near(c.Plan(L).mean_of(c.Plan(L).team()), 0.25 * 10 + 0.5 * 5)
# holidays (Ramazan Bayrami 9-11 March 2027), ramp, leave
M = copy.deepcopy(S)
M["goal"].update({"from": "2027-03-01", "to": "2027-03-31"})
M["today"] = "2027-03-01"
assert len(c.Plan(M).days) == 20, len(c.Plan(M).days)
M["team"] = {"contacts_per_day": 10, "leave_days": 23, "people": [{"from": "2027-03-01", "ramp": [0.5, 1]}]}
u = c.Plan(M).team()["units"]
assert near(u, (19 * 5 + 1 * 10) * 0.9), u       # the 31st is day 30: second month of the ramp
# what comes anyway is not asked of the team
A = copy.deepcopy(S)
A["won"], A["pipeline"] = {"deals": 2}, [{"name": "x", "chance": 0.5, "close": "2027-02-20"}, {"name": "late", "chance": 0.9, "close": "2027-06-01"}]
A["channels"] = [{"name": "partner", "opps_per_month": 4, "rates": {"opp_to_won": 0.5}, "lag_days": {"opp_to_won": 0}}]
r = c.plan(A)
assert near(r["what_the_goal_takes"]["left_for_the_team"], 5.5) and r["open_deals_that_close_after_the_period"] == ["late"], r["what_the_goal_takes"]
# sellers, market, one person's pace
A["sellers"], A["market"] = {"people": 1, "first_meetings_per_week": 2, "open_deals": 50}, {"accounts": 50, "already_contacted": 10}
A["team"]["history"] = {"meetings": 10, "person_months": 1}
f = {x["who"] + x.get("case", ""): x["fits"] for x in c.plan(A)["does_it_fit"]}
assert f == {"sellerswith this team": False, "sellersat the pace the goal takes": False, "market": False, "one person": False}, f
Z = copy.deepcopy(S)
Z["market"] = {"accounts": 40}
z = c.plan(Z)
assert near(z["if_the_list_does_not_grow"]["average"], 5, 0.1) and near(z["with_this_team"]["average"], 10, 0.05), z["if_the_list_does_not_grow"]
# a second kind of contacts with its own rates is not scaled with the team
B = copy.deepcopy(S)
B["channels"] = [{"name": "list", "contacts_per_month": 16, "rates": {k: 0.5 for k in c.STEPS}, "lag_days": {k: 0 for k in c.STEPS}}]
X = c.Plan(B)
assert near(X.mean_others(), 2) and near(X.mean_of(X.team()), 10)
# small bases make wide ranges
W = copy.deepcopy(S)
W["rates"]["opp_to_won"] = {"k": 1, "n": 2}
a, b = c.plan(S)["with_this_team"], c.plan(W)["with_this_team"]
assert b["high"] - b["low"] > a["high"] - a["low"] and any("only 1 of 2" in x for x in c.plan(W)["careful"])
# goals in other units
for k, v in (("meetings", 40), ("opps", 20)):
    G = copy.deepcopy(S)
    G["goal"] = {k: v, "from": "2027-02-01", "to": "2027-02-26"}
    assert near(c.plan(G)["with_this_team"]["average"], v, 0.05), (k, c.plan(G)["with_this_team"])
r = c.plan(E)
assert r["options"][0]["more_than_now_on_average"] > 0 and any("one deal of 90,000" in x for x in r["careful"]) and r["with_this_team"]["low"] < r["with_this_team"]["middle"] < r["with_this_team"]["high"]
assert all("first_meetings_a_week_at_most" in o["sellers"] and "open_deals_at_once" in o["sellers"] for o in r["options"]), r["options"]
b = r["what_the_goal_takes"]["one_large_deal"]
assert b["average_without_it"] == 31200 and b["deals_for_the_whole_goal"] == {"with_it": 22, "without_it": 29}, b
h = c.hire(E, [0.2, 0.5, 0.8, 1])["one_person"]
assert h[0]["amount_inside_the_period"] > h[5]["amount_inside_the_period"] and h[0]["such_people_needed_for_what_is_missing"] < h[5]["such_people_needed_for_what_is_missing"]
# along the way: a weak step is found, a weak start by time is not blamed
K = {"today": "2027-01-04", "country": "TR", "goal": {"deals": 30, "from": "2027-01-01", "to": "2027-12-31"}, "rates": {"contact_to_meeting": {"k": 50, "n": 1000}, "meeting_to_opp": {"k": 40, "n": 80}, "opp_to_won": {"k": 20, "n": 50}},
     "lag_days": {"contact_to_meeting": 10, "meeting_to_opp": 5, "opp_to_won": 90}, "team": {"contacts_per_day": 20, "people": [{"name": "a"}]}}
done = round(sum(n for d, n in c.Plan(K).team()["by_day"].items() if d <= D("2027-03-31")))
k = c.check(K, {"as_of": "2027-03-31", "contacts": done, "meetings": 60, "opps": 11, "won": {"deals": 0}, "pipeline": []})
assert k["steps"][2]["say"].startswith("below the plan, more than chance") and k["where_the_gap_comes_from"][0].startswith("opportunities") and k["steps"][3]["plan_to_date"] < 1, k["steps"]
k = c.check(K, {"as_of": "2027-03-31", "contacts": done // 2, "meetings": 26, "opps": 12, "won": {"deals": 0}, "pipeline": []})
assert k["where_the_gap_comes_from"][0].startswith("fewer people contacted"), k["where_the_gap_comes_from"]
assert "already contacted" in k["rest_of_the_period"]["with_this_team"]["from"]
# lists
T = [dict(zip(("S", "T", "A", "K"), x)) for x in (("Kazanıldı", "1.500.000", "2026-01-01", "2026-03-02"), ("KAZANILDI", "300.000,00", "01.02.2026", "03.03.2026"), ("Kaybedildi", "", "", ""), ("Beklemede", "5", "", ""))]
d = c.deals(T, "S", "kazanıldı", "kaybedildi", "T", "A", "K")
assert d["opp_to_won"] == {"k": 2, "n": 3} and d["deal"]["list"] == [1500000.0, 300000.0] and d["lag_days"]["median"] in (30, 60) and d["other_status_left_out"] == 1, d
assert c.one_rate([{"D": "2027-01-01", "X": "a", "Y": "ja"}, {"D": "2027-03-01", "X": "a", "Y": "ja"}, {"D": "2027-01-02", "X": "a", "Y": "nein"}], "X=a", "Y=ja", "D", "2027-02-01") == {"k": 1, "n": 2, "rate": 0.5, "range": c.wilson(1, 2), "left_out_as_too_young": 1}
assert near(c.fisher(3, 20, 12, 20), 0.0079, 0.05) and c.num("407.273") == 407273 and c.num("12,5") == 12.5
print("capacity self-test OK")
