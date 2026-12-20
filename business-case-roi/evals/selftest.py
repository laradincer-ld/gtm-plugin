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
print("roi_model self-test OK")
