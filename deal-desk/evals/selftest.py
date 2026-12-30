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
assert (a["contract_value"], a["margin"], a["margin_pct"], a["room_to_margin_floor"]) == (14000, 5300, 37.86, 2400), a
b = S["As asked: 10% and free setup"]             # 10800 of 14000; margin 2100; floor needs 8700 / 0.75 = 11600
assert (b["contract_value"], b["effective_discount_pct"], b["margin"], b["room_to_margin_floor"]) == (10800, 22.86, 2100, -800), b
assert [x["approver"] for x in b["approvals"]] == ["Sales director", "CEO", "CEO", "CFO"], b["approvals"]
assert any("nothing is asked in return" in f for f in b["flags"]) and any("below cost: Setup" in f for f in b["flags"]), b["flags"]
assert b["to_earn_the_reference_margin"]["more_of_the_same_volume_pct"] == 152.38
c = S["24 months, 8%"]                            # 24 x 920 + 2000 = 24080; cost 15900; the 8% is the standard commitment discount
assert (c["contract_value"], c["margin"], c["lines"][0]["beyond_standard_pct"]) == (24080, 8180, 0), c
assert not any("in return" in f for f in c["flags"])

# free months are a discount: 5% on paper and 3 of 12 months free is 9 x 950 = 8550 of 12000, 28.75% off
d = copy.deepcopy(dm.EX_SCEN)
d["scenarios"] = [d["scenarios"][0], {"label": "free months", "term_months": 12, "free_months": 3, "gets": ["reference call"],
                  "lines": [{"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000", "discount_pct": "5"}]}]
f = by(dm.scenarios(d))["free months"]
assert (f["contract_value"], f["effective_discount_pct"], f["margin"]) == (8550, 28.75, 1350), f   # the free months still cost 600 each
assert f["approvals"][0]["approver"] == "CEO" and any("5.0% on paper is 28.75%" in x for x in f["flags"]), f
assert "_note" in dm.export(d, "free months") and "8550" in dm.export(d, "free months")["_note"]

# waiting for payment: 10800 x 12% x 30 / 365 = 106.52
e = copy.deepcopy(dm.EX_SCEN); e["cost_of_money_pct"] = 12
g = by(dm.scenarios(e))["As asked: 10% and free setup"]
assert g["cost_of_waiting_for_payment"] == 106.52 and g["margin"] == 1993.48, g

# no costs: no margin and a note; no rules: the approver is a question
h = copy.deepcopy(dm.EX_SCEN); del h["costs"]; h["approval_rules"] = []
r = dm.scenarios(h)
assert "margin" not in by(r)["List"] and any("never estimate it" in n for n in r["notes"]), r["notes"]
assert any("no discount rule" in x for x in by(r)["As asked: 10% and free setup"]["flags"])

# refusals
bad = copy.deepcopy(dm.EX_SCEN); bad["scenarios"] = bad["scenarios"][:1]
assert "errors" in dm.scenarios(bad)
bad = copy.deepcopy(dm.EX_SCEN); bad["scenarios"][1]["lines"][0]["currency"] = "TRY"
assert any("TRY in a USD deal" in x for x in dm.scenarios(bad)["errors"])
assert "errors" in dm.export(dm.EX_SCEN, "no such")

# the exported scenario gives the same total in the proposal's engine
import price_engine as pe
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
assert "never" in dm.outcome(p)["break_even_value"]
p = copy.deepcopy(dm.EX_OUT); p.update(variable={"type": "per_unit", "amount": 50}, attribution_pct=100, cap=None, floor=None)
p["cases"] = [{"name": "x", "value": 60000, "units": 200}]
q = dm.outcome(p)                                                     # 6000 + 200 x 50 = 16000; break-even 6000 / 50 = 120 units
assert q["cases"][0]["fee"] == 16000 and q["break_even_units"] == 120, q
print("deal_model self-test OK")
