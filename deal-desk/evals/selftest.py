#!/usr/bin/env python3
"""Self-test for deal_model.py: every expected figure below was worked out by hand."""
import copy, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import deal_model as dm

def by(r):
    assert "errors" not in r, r
    return {s["label"]: s for s in r["scenarios"]}

S = by(dm.scenarios(dm.EX_SCEN))
a = S["List"]                                     # 12 x 1000 + 2000; cost 12 x 600 + 1500 = 8700
assert (a["contract_value"], a["gross_margin"], a["gross_margin_pct"], a["room_to_margin_floor"]) == (14000, 5300, 37.86, 2400), a
b = S["As asked: 10% and free setup"]             # 10800 of 14000; margin 2100; floor needs 8700 / 0.75 = 11600
assert (b["contract_value"], b["effective_discount_pct"], b["gross_margin"], b["room_to_margin_floor"]) == (10800, 22.86, 2100, -800), b
assert [x["approver"] for x in b["approvals"]] == ["Sales director", "CEO", "CEO", "CFO", None], b["approvals"]
assert any("nothing is asked in return" in f for f in b["flags"]) and any("below cost: Setup" in f for f in b["flags"]), b["flags"]
assert b["to_earn_the_reference_margin"]["more_of_the_same_volume_pct"] == 152.38
c = S["24 months, 8%"]                            # 24 x 920 + 2000 = 24080; cost 15900; the 8% is the standard commitment discount
assert (c["contract_value"], c["gross_margin"], c["lines"][0]["beyond_standard_pct"]) == (24080, 8180, 0), c
assert not any("in return" in f for f in c["flags"])

# free months are a discount: 5% on paper and 3 of 12 months free is 9 x 950 = 8550 of 12000, 28.75% off
d = copy.deepcopy(dm.EX_SCEN)
d["scenarios"] = [d["scenarios"][0], {"label": "free months", "term_months": 12, "free_months": 3, "gets": ["reference call"],
                  "lines": [{"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000", "discount_pct": "5"}]}]
f = by(dm.scenarios(d))["free months"]
assert (f["contract_value"], f["effective_discount_pct"], f["gross_margin"]) == (8550, 28.75, 1350), f   # the free months still cost 600 each
assert f["approvals"][0]["approver"] == "CEO" and any("5.0% on paper is 28.75%" in x for x in f["flags"]), f
import price_engine as pe
x = pe.run(dm.export(d, "free months"))["options"][0]
assert x["contract_total"] == "8550.00" and x["approvals_needed"] == ["CEO"], x

# waiting for payment: 10800 x 12% x 30 / 365 = 106.52
e = copy.deepcopy(dm.EX_SCEN); e["cost_of_money_pct"] = 12
g = by(dm.scenarios(e))["As asked: 10% and free setup"]
assert g["cost_of_waiting_for_payment"] == 106.52 and g["gross_margin"] == 2100 and g["after_waiting_for_payment"]["margin"] == 1993.48, g

# no costs: no margin and a note; no rules: the approver is a question
h = copy.deepcopy(dm.EX_SCEN); del h["costs"]; h["approval_rules"] = []
r = dm.scenarios(h)
assert "gross_margin" not in by(r)["List"] and any("never estimate it" in n for n in r["notes"]), r["notes"]
assert any("no discount rule" in x for x in by(r)["As asked: 10% and free setup"]["flags"])

# refusals
bad = copy.deepcopy(dm.EX_SCEN); bad["scenarios"] = bad["scenarios"][:1]
assert "errors" in dm.scenarios(bad)
bad = copy.deepcopy(dm.EX_SCEN); bad["scenarios"][1]["lines"][0]["currency"] = "TRY"
assert any("TRY in a USD deal" in x for x in dm.scenarios(bad)["errors"])
assert "errors" in dm.export(dm.EX_SCEN, "no such")

# the exported scenario gives the same total in the proposal's engine
x = dm.export(dm.EX_SCEN, "24 months, 8%")
assert pe.run(x)["options"][0]["contract_total"] == "24080.00"

# outcome fee: expected 60000 x 80% x 30% = 14400 + 6000 = 20400; margin 8400; break-even (12000 - 6000) / 0.24 = 25000
o = dm.outcome(dm.EX_OUT)
k = {c["case"]: c for c in o["cases"]}
assert (k["expected"]["fee"], k["expected"]["our_margin"], k["expected"]["customer_keeps"]) == (20400, 8400, 39600), k["expected"]
assert k["high"]["cap_reached"] and k["high"]["fee"] == 30000 and o["break_even_value"] == 25000, o
assert not o["ready_to_offer"] and set(o["still_open"]) == {"attribution", "contract"}
assert "no result" in o["if_nothing_happens"]["warning"]
p = copy.deepcopy(dm.EX_OUT); p["side_effect_pct_of_value"] = 25      # we lose 25% of the value elsewhere, earn 24%
assert "never" in dm.outcome(p)["we_earn_when"], dm.outcome(p)
p = copy.deepcopy(dm.EX_OUT); p.update(variable={"type": "per_unit", "amount": 50}, attribution_pct=100, cap=None, floor=None)
p["cases"] = [{"name": "x", "value": 60000, "units": 200}]
q = dm.outcome(p)                                                     # 6000 + 200 x 50 = 16000; break-even 6000 / 50 = 120 units
assert q["cases"][0]["fee"] == 16000 and q["break_even_units"] == 120, q
# the floor is on gross margin; the wait for payment is flagged apart: 11600 of 14000 at list leaves exactly 25%
w = copy.deepcopy(dm.EX_SCEN); w.update(cost_of_money_pct=12, margin_floor_approver="CEO", budget={"amount": 11000, "basis": "first_year"}, also_compare_to="24 months, 8%")
w["scenarios"][1]["lines"] = [{"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000", "discount_pct": "20"}, {"item": "Setup", "qty": 1, "freq": "once", "list_price": "2000"}]
z = by(dm.scenarios(w))["As asked: 10% and free setup"]
assert z["gross_margin_pct"] == 25 and z["room_to_margin_floor"] == 0 and any("once the wait for payment is counted" in x for x in z["flags"]), z
assert z["vs_budget"] == {"basis": "first_year", "over_or_under": 600, "fits": False} and "vs_24 months, 8%" in z
# a retainer from year two and a published "2 months free": 499 x 10 = 4990, nothing beyond the published offer
v = {"currency": "USD", "scenarios": [{"label": "list", "term_months": 12, "lines": [{"item": "Plan", "qty": 1, "freq": "monthly", "list_price": "499"}]},
     {"label": "annual", "term_months": 12, "lines": [{"item": "Plan", "qty": 1, "freq": "monthly", "list_price": "499", "free_months": 2, "standard_free_months": 2}]},
     {"label": "asked", "term_months": 12, "lines": [{"item": "Plan", "qty": 1, "freq": "monthly", "list_price": "499", "discount_pct": "20", "free_months": 2, "standard_free_months": 2}]}]}
V = by(dm.scenarios(v))
assert (V["annual"]["contract_value"], V["annual"]["effective_discount_pct"], V["annual"]["flags"]) == (4990, 16.67, []), V["annual"]
assert (V["asked"]["contract_value"], V["asked"]["effective_discount_pct"]) == (3992, 33.33) and V["asked"]["payment_days"] is None and len(V["asked"]["flags"]) == 2, V["asked"]
# a fixed price while we resell what we cut: 8000 fixed, cost 6000, we lose 10% of the value: we earn until 20000
u = copy.deepcopy(dm.EX_OUT); u.update(variable={"type": "none"}, fixed_fee=8000, cap=None, floor=None, our_cost=6000, side_effect_pct_of_value=10, margin_floor_pct=30)
q = dm.outcome(u)
assert q["earn_until_value"] == 20000 and not q["cases"][0]["cap_reached"] and "after_the_period" in q and "25.0% on the fee" in q["cases"][0]["under_margin_floor"], q
# rises to the cap, then the side effect wins: 30% fee, 10% lost, cost 6000, cap 9000: earns from 30000 to 30000 (peak 9000 - 6000 - 3000 = 0)
u.update(variable={"type": "share_of_value", "pct": 30}, fixed_fee=0, cap=12000, attribution_pct=100)
q = dm.outcome(u)                                 # 0.3x - 6000 - 0.1x = 0 at 30000; past the cap 12000 - 6000 - 0.1x = 0 at 60000
assert q["break_even_value"] == 30000 and "under 60000.0" in q["we_earn_when"], q
# a growing bill: 100 a month, +10% a month for 2 months is 110 + 121 = 231; 10% saved is 23.10, yet the bill is 7.90 over 200
u.update(baseline={"monthly": 100, "months": 2, "growth_pct_per_month": 10}, cases=[{"name": "x", "saving_pct": 10}])
q = dm.outcome(u)
assert q["cases"][0]["customer_value"] == 23.1 and q["cases"][0]["total_bill_against_old_level"] == 7.9 and "measure_warning" in q, q
# year one of the 24-month deal: 12 x 920 + 2000 = 13040, cost 7200 + 1500 = 8700, margin 4340 = 33.28%
y1 = by(dm.scenarios(dm.EX_SCEN))["24 months, 8%"]["if_it_ends_after_year_one"]
assert (y1["value"], y1["gross_margin"], y1["gross_margin_pct"]) == (13040, 4340, 33.28), y1
# a published "2 months free" replaced by 20% off: 9600 against 10000 = 4% on top of the offer, 20% off list
L = {"item": "Suite", "qty": 1, "freq": "monthly", "list_price": "1000", "standard_free_months": 2}
rp = by(dm.scenarios({"also_compare_to": "Offer", "scenarios": [{"label": "List", "term_months": 12, "lines": [dict(L)]},
    {"label": "Offer", "term_months": 12, "lines": [dict(L, free_months=2)]}, {"label": "20% instead", "term_months": 12, "lines": [dict(L, discount_pct="20")]},
    {"label": "Longer", "term_months": 24, "lines": [dict(L, discount_pct="20")]}]}))
assert (rp["20% instead"]["vs_Offer"]["change_pct"], rp["20% instead"]["vs_reference"]["change_pct"]) == (-4.0, -20.0), rp["20% instead"]
assert "change_pct" not in rp["Longer"]["vs_Offer"], "different terms are not compared by percentage"
# the fee read on the total bill: 100 a month for 12 months, 10% saved, flat = 120 less, 30% = 36; growing 4% a month the bill rises, so no fee
b = copy.deepcopy(dm.EX_OUT); b.update(variable={"type": "share_of_bill_drop", "pct": 30}, fixed_fee=0, cap=None, floor=None, attribution_pct=100, our_cost=20,
    side_effect_pct_of_value=0, baseline={"monthly": 100, "months": 12}, cases=[{"name": "x", "saving_pct": 10}])
q = dm.outcome(b)
assert (q["cases"][0]["fee"], q["cases"][0]["our_margin"], q["we_earn_when"]) == (36, 16, "in these cases only: x"), q
b["baseline"]["growth_pct_per_month"] = 4
q = dm.outcome(b)
assert q["cases"][0]["fee"] == 0 and q["we_earn_when"] == "in none of the cases", q
assert "errors" in dm.outcome(dict(b, cases=[{"name": "x", "value": 5}]))
# how much must be ours: 30% of 42600 x a has to cover 5760 plus the 12% we lose on all of it (5112): 85.07%, so 86; on our part only: 75.1%, so 76
b = copy.deepcopy(dm.EX_OUT); b.update(variable={"type": "share_of_value", "pct": 30}, fixed_fee=0, cap=None, floor=None, attribution_pct=100, our_cost=5760, side_effect_pct_of_value=12, margin_floor_pct=30, cases=[{"name": "x", "value": 42600}])
assert dm.outcome(b)["cases"][0]["share_that_must_be_ours_pct"] == 86
assert dm.outcome(dict(b, side_effect_on="attributed"))["cases"][0]["share_that_must_be_ours_pct"] == 76
# a fixed price at the 30% floor loses it once the lost resale is counted: (8229 - 5760 - 5112) / 8229 = -32.12%
q = dm.outcome(dict(b, variable={"type": "none"}, fixed_fee=8229))
assert "-32.12% once what we lose elsewhere" in q["cases"][0]["under_margin_floor"], q
assert (q["cases"][0]["fixed_price_that_holds_the_floor"], q["if_nothing_happens"]["fixed_price_that_holds_the_floor"]) == (15531.43, 8228.57), q    # (5760 + 5112) / 0.7; 5760 / 0.7
# an item that carries the margin, and the payment term the floor allows: 1000/600 and 1000/900 a month = 25%; without the first 10%
m = {"cost_of_money_pct": 12, "payment_rule": {"standard_days": 30, "approver": "CFO"}, "margin_floor_pct": 20, "costs": {"A": 600, "B": 900}, "scenarios": [
    {"label": s, "term_months": 12, "lines": [{"item": i, "qty": 1, "freq": "monthly", "list_price": "1000"} for i in "AB"]} for s in ("one", "two")]}
r1 = by(dm.scenarios(m))["one"]
assert (r1["room_to_margin_floor"], r1["cost_may_rise_by"]) == (1500, {"amount": 1200, "pct": 6.67}), r1    # 24000 - 18000 / 0.8; 24000 x 0.8 - 18000
assert r1["longest_payment_days_within_floor"] == 182 and [x for x in r1["flags"] if x.startswith("without A the gross margin is 10.0%")] and not [x for x in r1["flags"] if "without B" in x], r1
# no currency in the source: never filled in
c0 = copy.deepcopy(dm.EX_SCEN); del c0["currency"]
r0 = dm.scenarios(c0)
assert r0["currency"] is None and any("currency is not named" in n for n in r0["notes"])
e0 = pe.run(dm.export(c0, "List"))
assert e0["currency"] is None and e0["options"][0]["fmt"]["contract_total"] == "14,000.00" and any("currency is not named" in x for x in e0["warnings"]), e0["warnings"]
assert not any("currency" in n for n in dm.scenarios(dm.EX_SCEN)["notes"])
# a wait that takes the margin under the floor names the floor's approver too; a check comes back apart
assert ("CEO", True) in [(a["approver"], "read that way" in a["what"]) for a in z["approvals"]], z["approvals"]
w["scenarios"].append(dict(copy.deepcopy(w["scenarios"][1]), label="what if", check=True))
zz = dm.scenarios(w)
assert [c["label"] for c in zz["checks"]] == ["what if"] and zz["checks"][0]["gross_margin_pct"] == 25 and "what if" not in by(zz)
print("deal_model self-test OK")
