#!/usr/bin/env python3
"""Deterministic ROI / TCO model for the business-case-roi skill. Standard library only.

Input: one JSON file (see the example in references/model.md). Output: JSON with the cost of the status quo,
the cost of the proposal, benefits per scenario, payback month, ROI, NPV, a year-by-year table and a
sensitivity check, each with its formula. One currency per model; amounts are per month unless named.

Usage
  roi_model.py model.json            print the results
  roi_model.py --example             print an example input
Rules the script enforces
  - every item has a source; every benefit has a status: verified, customer-stated or estimated
  - one currency; no item without an amount
  - scenarios weigh benefits by status (default: conservative counts only verified and half of
    customer-stated; expected counts verified, customer-stated and half of estimated; optimistic counts all)
"""
import json, sys
from decimal import Decimal, ROUND_HALF_UP

STATUSES = ("verified", "customer-stated", "estimated")
DEFAULT_SCENARIOS = {
    "conservative": {"verified": 1.0, "customer-stated": 0.5, "estimated": 0.0},
    "expected": {"verified": 1.0, "customer-stated": 1.0, "estimated": 0.5},
    "optimistic": {"verified": 1.0, "customer-stated": 1.0, "estimated": 1.0},
}

EXAMPLE = {
    "currency": "TRY", "months": 36, "annual_discount_rate": 0.0,
    "investment": [
        {"name": "Licences, 120 users", "monthly": 18960, "from_month": 1, "source": "price list 2026-10, Standart Commit 158 x 120"},
        {"name": "Mail migration, 8 person-days", "one_off": 64000, "month": 1, "source": "proposal v1"}],
    "current_costs": [
        {"name": "Mail server maintenance", "monthly": 9000, "replaced_from_month": 3, "source": "buyer, call 12.12", "status": "customer-stated"},
        {"name": "Backup software", "monthly": 2500, "replaced_from_month": 3, "source": "buyer's invoice 2026-11", "status": "verified"},
        {"name": "IT staff time on mail", "monthly": 6000, "source": "buyer estimate", "status": "estimated"}],
    "benefits": [
        {"name": "Less time searching shared files", "people": 120, "hours_per_person_month": 2, "value_per_hour": 300,
         "improvement": 0.25, "from_month": 3, "ramp_months": 3, "status": "estimated", "source": "buyer estimate, call 12.12"}],
}


def r2(x):
    return float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def validate(m):
    errs = []
    if not m.get("currency"):
        errs.append("currency missing: one currency per model")
    if not isinstance(m.get("months"), int) or not 1 <= m["months"] <= 120:
        errs.append("months must be a whole number from 1 to 120")
    for sec in ("investment", "current_costs", "benefits"):
        for i, it in enumerate(m.get(sec, [])):
            tag = f"{sec}[{i}] {it.get('name', '?')}"
            if not it.get("source"):
                errs.append(f"{tag}: no source")
            if sec != "investment" and it.get("status") not in STATUSES:
                errs.append(f"{tag}: status must be one of {STATUSES}")
            if it.get("currency") and it["currency"] != m.get("currency"):
                errs.append(f"{tag}: currency {it['currency']} differs from the model's {m.get('currency')}; convert only with a rate the user gives")
            if sec == "benefits":
                if "monthly" not in it and not all(k in it for k in ("people", "hours_per_person_month", "value_per_hour", "improvement")):
                    errs.append(f"{tag}: give monthly, or people, hours_per_person_month, value_per_hour and improvement")
            elif "monthly" not in it and "one_off" not in it:
                errs.append(f"{tag}: give monthly or one_off")
    return errs


def series_investment(m):
    n = m["months"]
    s = [0.0] * n
    for it in m.get("investment", []):
        if "one_off" in it:
            k = it.get("month", 1)
            if 1 <= k <= n:
                s[k - 1] += it["one_off"]
        if "monthly" in it:
            for k in range(it.get("from_month", 1), min(n, it.get("to_month", n)) + 1):
                s[k - 1] += it["monthly"]
    return s


def benefit_monthly(it):
    if "monthly" in it:
        return it["monthly"]
    return it["people"] * it["hours_per_person_month"] * it["value_per_hour"] * it["improvement"]


def series_benefits(m, weights, skip=None):
    """Avoided current costs (from their replacement month) plus benefits, ramped linearly, weighted by status."""
    n = m["months"]
    s = [0.0] * n
    for it in m.get("current_costs", []):
        if it is skip or it.get("replaced_from_month") is None:
            continue
        w = weights[it["status"]]
        for k in range(it["replaced_from_month"], n + 1):
            s[k - 1] += it["monthly"] * w
    for it in m.get("benefits", []):
        if it is skip:
            continue
        w = weights[it["status"]]
        full = benefit_monthly(it)
        start, ramp = it.get("from_month", 1), max(1, it.get("ramp_months", 1))
        for k in range(start, n + 1):
            share = min(1.0, (k - start + 1) / ramp)
            s[k - 1] += full * share * w
    return s


def summarise(m, inv, ben):
    n = m["months"]
    rate = m.get("annual_discount_rate", 0.0) or 0.0
    mr = (1 + rate) ** (1 / 12) - 1
    cum, payback = 0.0, None
    for k in range(n):
        cum += ben[k] - inv[k]
        if payback is None and cum >= 0 and any(ben[: k + 1]):
            payback = k + 1
    ti, tb = sum(inv), sum(ben)
    npv = sum((ben[k] - inv[k]) / ((1 + mr) ** (k + 1)) for k in range(n))
    years = []
    for y in range(0, n, 12):
        i, b = sum(inv[y:y + 12]), sum(ben[y:y + 12])
        years.append({"year": y // 12 + 1, "months": f"{y + 1}-{min(n, y + 12)}", "investment": r2(i), "benefit": r2(b), "net": r2(b - i)})
    return {"total_investment": r2(ti), "total_benefit": r2(tb), "net": r2(tb - ti),
            "roi_pct": r2(100 * (tb - ti) / ti) if ti else None, "payback_month": payback,
            "npv": r2(npv), "by_year": years,
            "break_even_benefit_factor": r2(ti / tb) if tb else None}


def tco(m):
    n = m["months"]
    cur = sum(it["monthly"] * n for it in m.get("current_costs", []))
    kept = sum(it["monthly"] * (n if it.get("replaced_from_month") is None else max(0, min(n, it["replaced_from_month"] - 1)))
               for it in m.get("current_costs", []))
    inv = sum(series_investment(m))
    return {"status_quo": r2(cur), "proposal": r2(kept + inv), "difference": r2(cur - kept - inv),
            "formula": "status quo = every current cost for the whole period; proposal = investment + current costs until they are replaced (or for the whole period if never replaced). Time and productivity benefits are not in TCO."}


def run(m):
    errs = validate(m)
    if errs:
        return {"errors": errs}
    scen = m.get("scenarios") or DEFAULT_SCENARIOS
    inv = series_investment(m)
    out = {"currency": m["currency"], "months": m["months"], "tco": tco(m), "scenarios": {},
           "weights": scen,
           "formulas": {"roi_pct": "(total benefit - total investment) / total investment x 100 over the period",
                        "payback_month": "first month in which cumulative benefit minus cumulative investment is zero or more",
                        "npv": "monthly net discounted at the annual rate converted to monthly",
                        "break_even_benefit_factor": "share of the scenario's benefits needed to cover the investment over the period (below 1 means room to spare)",
                        "time_benefit": "people x hours per person per month x value per hour x improvement, ramped linearly over ramp_months"},
           "items": {"investment": [{"name": it["name"], "source": it["source"]} for it in m.get("investment", [])],
                     "current_costs": [{"name": it["name"], "monthly": it["monthly"], "status": it["status"], "source": it["source"],
                                        "replaced_from_month": it.get("replaced_from_month")} for it in m.get("current_costs", [])],
                     "benefits": [{"name": it["name"], "monthly_at_full": r2(benefit_monthly(it)), "status": it["status"], "source": it["source"]} for it in m.get("benefits", [])]}}
    for name, w in scen.items():
        out["scenarios"][name] = summarise(m, inv, series_benefits(m, w))
    exp = scen.get("expected") or list(scen.values())[0]
    sens = []
    for sec in ("current_costs", "benefits"):
        for it in m.get(sec, []):
            if sec == "current_costs" and it.get("replaced_from_month") is None:
                continue
            s = summarise(m, inv, series_benefits(m, exp, skip=it))
            sens.append({"without": it["name"], "status": it["status"], "payback_month": s["payback_month"], "roi_pct": s["roi_pct"]})
    out["sensitivity_expected"] = {"reading": "the expected case recomputed without each benefit in turn; the item whose removal moves payback most is the one to verify first", "rows": sens}
    statuses = [it["status"] for sec in ("current_costs", "benefits") for it in m.get(sec, []) if not (sec == "current_costs" and it.get("replaced_from_month") is None)]
    if statuses and all(s == "estimated" for s in statuses):
        out["warning"] = "every benefit is an estimate: the conservative case counts none of them; say so wherever the ROI is quoted"
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--example":
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    res = run(json.load(open(argv[0], encoding="utf-8")))
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
