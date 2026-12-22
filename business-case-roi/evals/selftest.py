#!/usr/bin/env python3
"""Self-test for scripts/roi_model.py; core/build.py runs it before packaging."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import roi_model as rm  # noqa: E402

# 1. hand-checked model: 12 months, 1000/month licence from month 1, 3000 one-off in month 1;
#    a current cost of 1500/month (verified) replaced from month 2; a time benefit 10 people x 4 h x 50 x 0.5 = 1000/month,
#    estimated, from month 1 with no ramp.
m = {"currency": "TRY", "months": 12,
     "investment": [{"name": "lic", "monthly": 1000, "source": "s"}, {"name": "setup", "one_off": 3000, "month": 1, "source": "s"}],
     "current_costs": [{"name": "old", "monthly": 1500, "replaced_from_month": 2, "status": "verified", "source": "s"}],
     "benefits": [{"name": "time", "people": 10, "hours_per_person_month": 4, "value_per_hour": 50, "improvement": 0.5, "status": "estimated", "source": "s"}]}
r = rm.run(m)
c, e, o = r["scenarios"]["conservative"], r["scenarios"]["expected"], r["scenarios"]["optimistic"]
assert c["total_investment"] == 15000 and c["total_benefit"] == 16500 and c["net"] == 1500, c   # 1500 x 11 months
assert e["total_benefit"] == 22500 and o["total_benefit"] == 28500, (e, o)                     # + 500 x 12, + 1000 x 12
# conservative cumulative: m1 -4000, then +500 a month -> 0 at month 9
assert c["payback_month"] == 9 and c["roi_pct"] == 10.0, c
assert r["tco"]["status_quo"] == 18000 and r["tco"]["proposal"] == 16500 and r["tco"]["difference"] == 1500, r["tco"]
assert c["break_even_benefit_factor"] == round(15000 / 16500, 2)
sens = {s["without"]: s for s in r["sensitivity_expected"]["rows"]}
assert sens["old"]["roi_pct"] == round(100 * (6000 - 15000) / 15000, 2), sens

# 2. ramp: 1200/month at full over 3 months from month 1 -> 400, 800, 1200 ...
m2 = {"currency": "USD", "months": 4, "investment": [{"name": "x", "one_off": 100, "source": "s"}],
      "benefits": [{"name": "b", "monthly": 1200, "ramp_months": 3, "status": "verified", "source": "s"}]}
r2 = rm.run(m2)
assert r2["scenarios"]["expected"]["total_benefit"] == 400 + 800 + 1200 + 1200

# 3. refusals: missing source, bad status, another currency
bad = {"currency": "TRY", "months": 12, "investment": [{"name": "x", "monthly": 1}],
       "benefits": [{"name": "y", "monthly": 5, "status": "hoped", "source": "s", "currency": "USD"}]}
errs = rm.run(bad)["errors"]
assert any("no source" in x for x in errs) and any("status must be" in x for x in errs) and any("currency USD" in x for x in errs), errs

# 4. all-estimate warning
assert "warning" in rm.run({"currency": "TRY", "months": 6, "investment": [{"name": "x", "one_off": 10, "source": "s"}],
                            "benefits": [{"name": "y", "monthly": 5, "status": "estimated", "source": "s"}]})
# 5. the example runs
assert "errors" not in rm.run(rm.EXAMPLE)

# 6. compare: renewal 1,000,000 TRY one-off vs cloud 3,000 USD/month + 2,000 TRY/month over 12 months
import tempfile
d = tempfile.mkdtemp()
def w(name, obj):
    json.dump(obj, open(os.path.join(d, name), "w"))
w("ren.json", {"currency": "TRY", "months": 12, "investment": [{"name": "servers", "one_off": 1000000, "source": "quote"}]})
w("cu.json", {"currency": "USD", "months": 12, "investment": [{"name": "consumption", "monthly": 3000, "source": "sizing"}]})
w("ct.json", {"currency": "TRY", "months": 12, "investment": [{"name": "support", "monthly": 2000, "source": "s"}]})
w("spec.json", {"months": 12, "options": [{"name": "Renewal", "parts": ["ren.json"]}, {"name": "Cloud", "parts": ["cu.json", "ct.json"]}]})
c = rm.compare(json.load(open(os.path.join(d, "spec.json"))), d)
assert c["options"][1]["cash_cost"] == {"USD": 36000, "TRY": 24000}, c
assert c["break_even_rates"][0]["break_even_rate"] == f"{rm.r2((1000000 - 24000) / 36000)} TRY/USD", c["break_even_rates"]

# 7. margin, revenue warning, extra benefit to break even
mm = {"currency": "GBP", "months": 12, "investment": [{"name": "licence", "monthly": 1000, "source": "list"}],
      "benefits": [{"name": "orders", "kind": "revenue", "monthly": 500, "status": "verified", "source": "GA"}]}
o = rm.run(mm)
assert "revenue_warning" in o, o.keys()
c = o["scenarios"]["conservative"]
assert c["extra_benefit_to_break_even"] == 6000 and c["extra_monthly_benefit_to_break_even"] == 500, c
mm["benefits"][0]["margin"] = 0.4
o = rm.run(mm)
assert "revenue_warning" not in o and o["scenarios"]["conservative"]["total_benefit"] == 2400, o["scenarios"]["conservative"]
mm["benefits"][0]["margin"] = 40
assert rm.validate(mm), "margin above 1 must be refused"
# 8. an event once a year: month 9, 21 and 33 of 36; position at the end of a 12-month first term
y = {"currency": "TRY", "months": 36, "first_term_months": 12,
     "investment": [{"name": "cloud", "monthly": 100, "status": "estimated", "source": "sizing"}],
     "benefits": [{"name": "outage avoided", "yearly": 1200, "first_month": 9, "status": "estimated", "source": "x"}]}
assert not rm.validate(y), rm.validate(y)
o = rm.run(y)
assert o["scenarios"]["optimistic"]["total_benefit"] == 3600 and o["scenarios"]["expected"]["total_benefit"] == 1800, o["scenarios"]
assert o["at_first_term_end"]["net"] == {"conservative": -1200, "expected": -600, "optimistic": 0}, o["at_first_term_end"]
assert "investment_note" in o
del y["benefits"][0]["first_month"]
assert rm.validate(y), "a yearly benefit without its month must be refused"
# 9. payback must hold: month 1 brings 500, the monthly cost of 100 eats it by month 6, the next event comes in month 13
z = {"currency": "TRY", "months": 18, "investment": [{"name": "c", "monthly": 100, "source": "s"}],
     "benefits": [{"name": "e", "yearly": 1000, "first_month": 1, "status": "verified", "source": "s"}]}
c = rm.run(z)["scenarios"]["conservative"]
assert c["net"] == 200 and c["payback_month"] == 13, c  # positive from month 1 to 10, negative in 11 and 12
print("roi_model self-test OK")
