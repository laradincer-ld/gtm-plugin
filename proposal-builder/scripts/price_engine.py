#!/usr/bin/env python3
"""Proposal price engine. Usage: python3 price_engine.py config.json > prices.json

Every number in a proposal (tables, totals, scenarios in the approval summary) comes from here.
Config (optional "budget": 150000 adds vs_budget; the first option is the baseline for delta_vs_first_option):
{
  "currency": "TRY", "locale": "tr",
  "approval_rules": [{"max_pct": 5, "approver": "Sales rep"}, {"max_pct": 15, "approver": "Sales director"}],
  "options": [
    {"label": "Option 1: 1-year commitment", "term_months": 12,
     "lines": [
       {"item": "Plan X", "qty": 120, "unit": "user/month", "freq": "monthly", "list_price": "142.40", "discount_pct": "10"},
       {"item": "Setup", "qty": 1, "freq": "once", "list_price": "18000"},
       {"item": "Licence", "qty": 800, "freq": "annual", "list_price": "35", "unit_price": "32"},
       {"item": "Migration", "qty": 3, "unit": "person-day", "freq": "once", "list_price": "20000"}
     ]}
  ]
}
freq: "once" (year 1 only), "monthly" (x months in each contract year), "annual" (each contract year).
Discount per line: discount_pct OR unit_price (the other is derived). Omit both for list price.
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP

SYMBOL = {"TRY": ("₺", "prefix"), "EUR": ("€", "prefix"), "USD": ("USD", "suffix"), "GBP": ("£", "prefix")}

def money(x):
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)

def fmt(x, locale):
    x = money(x)
    whole = x == x.to_integral_value()
    s = f"{x:,.0f}" if whole else f"{x:,.2f}"
    if locale == "tr":
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return s

def fmt_cur(x, cur, locale):
    sym, pos = SYMBOL.get(cur, (cur, "suffix"))
    n = fmt(x, locale)
    return f"{sym}{n}" if pos == "prefix" else f"{n} {sym}"

def pct_str(p, locale):
    s = f"{money(p):.2f}".rstrip("0").rstrip(".")
    return ("%" + s.replace(".", ",")) if locale == "tr" else (s + "%")

def approver_for(pct, rules):
    for r in sorted(rules, key=lambda r: D(str(r["max_pct"]))):
        if pct <= D(str(r["max_pct"])):
            return r["approver"]
    return rules[-1]["approver"] if rules else None

def run(cfg):
    cur, loc = cfg.get("currency", "USD"), cfg.get("locale", "en")
    rules = cfg.get("approval_rules", [])
    out = {"currency": cur, "locale": loc, "options": []}
    for opt in cfg["options"]:
        term = int(opt.get("term_months", 12))
        years = max(1, -(-term // 12))
        months_in_year = [min(12, term - 12 * y) for y in range(years)]
        lines_out, year_totals = [], [D(0)] * years
        one_time = monthly = annual = D(0)
        for l in opt["lines"]:
            lp = money(l["list_price"])
            if l.get("unit_price") is not None:
                net = money(l["unit_price"])
                disc = (D(1) - net / lp) * 100 if lp else D(0)
            elif l.get("discount_pct") is not None:
                disc = D(str(l["discount_pct"]))
                net = money(lp * (D(1) - disc / 100))
            else:
                net, disc = lp, D(0)
            qty = D(str(l["qty"]))
            per_period = money(net * qty)
            f = l.get("freq", "once")
            per_year = []
            for y in range(years):
                if f == "monthly":
                    per_year.append(money(per_period * months_in_year[y]))
                elif f == "annual":
                    per_year.append(per_period)
                else:
                    per_year.append(per_period if y == 0 else D(0))
            for y in range(years):
                year_totals[y] += per_year[y]
            if f == "monthly": monthly += per_period
            elif f == "annual": annual += per_period
            else: one_time += per_period
            needs = approver_for(disc, rules) if disc > D("0.001") and rules else None
            lines_out.append({
                "item": l["item"], "unit": l.get("unit", ""), "freq": f, "qty": str(l["qty"]),
                "list_price": str(lp), "discount_pct": str(money(disc)), "net_unit": str(net),
                "per_period": str(per_period), "per_year": [str(v) for v in per_year], "per_contract": str(sum(per_year, D(0))),
                "approver_needed": needs,
                "fmt": {"list_price": fmt(lp, loc), "net_unit": fmt(net, loc), "discount": pct_str(disc, loc) if disc > D("0.001") else "-",
                        "per_period": fmt(per_period, loc), "per_year": [fmt(v, loc) for v in per_year],
                        "per_contract": fmt(sum(per_year, D(0)), loc)},
            })
        contract = sum(year_totals, D(0))
        out["options"].append({
            "label": opt.get("label", ""), "term_months": term, "years": years,
            "one_time": str(one_time), "monthly_recurring": str(monthly), "annual_recurring": str(annual),
            "year_totals": [str(v) for v in year_totals], "first_year": str(year_totals[0]), "contract_total": str(contract),
            "fmt": {"one_time": fmt_cur(one_time, cur, loc), "monthly_recurring": fmt_cur(monthly, cur, loc),
                    "annual_recurring": fmt_cur(annual, cur, loc), "year_totals": [fmt_cur(v, cur, loc) for v in year_totals],
                    "first_year": fmt_cur(year_totals[0], cur, loc), "contract_total": fmt_cur(contract, cur, loc)},
            "lines": lines_out,
            "approvals_needed": sorted({l["approver_needed"] for l in lines_out if l["approver_needed"]}),
        })
    # comparisons: every difference quoted anywhere (budget gap, v1 -> v2, option vs option) comes from here too
    first = D(out["options"][0]["first_year"])
    budget = D(str(cfg["budget"])) if cfg.get("budget") is not None else None
    for o in out["options"]:
        fy = D(o["first_year"])
        o["delta_vs_first_option"] = str(fy - first)
        o["fmt"]["delta_vs_first_option"] = fmt_cur(fy - first, cur, loc)
        if budget is not None:
            o["vs_budget"] = str(fy - budget)
            o["fmt"]["vs_budget"] = fmt_cur(fy - budget, cur, loc)
    return out

if __name__ == "__main__":
    print(json.dumps(run(json.load(open(sys.argv[1], encoding="utf8"))), ensure_ascii=False, indent=1))
