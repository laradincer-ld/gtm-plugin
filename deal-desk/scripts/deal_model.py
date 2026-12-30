#!/usr/bin/env python3
"""Compare deal scenarios before a proposal, and model an outcome-based fee. Standard library only.
Prices come from price_engine.py (the proposal's own engine), so the figures match the proposal to the cent.

Usage
  deal_model.py scenarios deal.json          every scenario: contract value, the discount with everything counted (free
                                             months, free services), who has to approve it, margin when costs are given,
                                             difference to the first scenario, what it takes to earn the same margin
  deal_model.py export deal.json "LABEL"     the chosen scenario as a price_engine config for proposal-builder
  deal_model.py outcome outcome.json         an outcome-based fee in several cases: fee, our margin, the customer's net
                                             value, the break-even outcome, and whether the five areas are defined
  deal_model.py --example scenarios|outcome  print an example input (the word order does not matter)

deal.json: {"currency" (as the source writes it: "USD", or "$" when it does not say which dollar), "locale", "approval_rules": [{"max_pct", "approver"}], "payment_rule": {"standard_days": 30,
"approver": "CFO"}, "cost_of_money_pct": 12, "margin_floor_pct": 25, "margin_floor_approver": "CEO",
"costs": {"<item>": <cost per unit and period>}, "budget": {"amount": 112000, "basis": "first_year" or "contract"},
"also_compare_to": "<label of a second baseline: the published annual offer, or the request>",
"scenarios": [{"label", "term_months", "lines": [as in price_engine, with from_year, to_year and free_months],
"free_months": 0 (for every monthly line without its own), "payment_days": 30, "gets": ["what the customer gives"],
"check": true for a what-if that is not an option; it comes back apart and short}]}
The first scenario is the reference (normally list price, standard terms). A line given away stays in with
"discount_pct": 100. What the context grants by rule is not a concession: "standard_pct" (a commitment discount) or
"standard_free_months" (a published "2 months free") on the line. When a scenario replaces the published free months
with a discount, keep "standard_free_months" on the line and leave "free_months" out.
Costs, margin floor, cost of money and payment terms are used only when given; nothing is assumed for them.

outcome.json: see --example outcome. "variable" may be {"type": "none"} for a plain fixed price, or {"type":
"share_of_bill_drop", "pct"} when the fee is read on the total bill (needs "baseline" and "saving_pct"). A case gives "value"
(to the customer) or, with "baseline": {"monthly", "months", "growth_pct_per_month"}, a "saving_pct"; the output then also
shows what the total bill alone would say. "side_effect_on" is "whole" (default) or "attributed".
"""
import json, os, sys
from decimal import Decimal as D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import price_engine as pe

EX_SCEN = {
    "currency": "USD", "locale": "en",
    "approval_rules": [{"max_pct": 5, "approver": "Sales rep"}, {"max_pct": 15, "approver": "Sales director"}, {"max_pct": None, "approver": "CEO"}],
    "payment_rule": {"standard_days": 30, "approver": "CFO"},
    "margin_floor_pct": 25, "costs": {"Monitoring": 600, "Setup": 1500},
    "scenarios": [
        {"label": "List", "term_months": 12, "lines": [
            {"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000"}, {"item": "Setup", "qty": 1, "freq": "once", "list_price": "2000"}]},
        {"label": "As asked: 10% and free setup", "term_months": 12, "payment_days": 60, "gets": [], "lines": [
            {"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000", "discount_pct": "10"}, {"item": "Setup", "qty": 1, "freq": "once", "list_price": "2000", "discount_pct": "100"}]},
        {"label": "24 months, 8%", "term_months": 24, "gets": ["24-month term"], "lines": [
            {"item": "Monitoring", "qty": 1, "freq": "monthly", "list_price": "1000", "discount_pct": "8", "standard_pct": "8"}, {"item": "Setup", "qty": 1, "freq": "once", "list_price": "2000"}]},
    ],
}
AREAS = ("outcome", "attribution", "cost", "customer_value", "contract")
EX_OUT = {
    "currency": "USD", "period_months": 12, "fixed_fee": 6000, "variable": {"type": "share_of_value", "pct": 30},
    "attribution_pct": 80, "cap": 30000, "floor": 6000, "our_cost": 12000, "side_effect_pct_of_value": 0,
    "cases": [{"name": "low", "value": 20000}, {"name": "expected", "value": 60000}, {"name": "high", "value": 120000}],
    "areas": {"outcome": {"status": "defined", "note": "monthly storage bill, same data volume"},
              "attribution": {"status": "partly", "note": "customer also deletes data; split not agreed"},
              "cost": {"status": "defined", "note": "20 person-days"}, "customer_value": {"status": "defined", "note": "bill, monthly"},
              "contract": {"status": "missing", "note": "no cap, no dispute rule"}},
}


def num(x):
    """Money and percentages as numbers with two decimals."""
    return None if x is None else float(D(x).quantize(D("0.01"), rounding=pe.ROUND_HALF_UP))


def lines_of(s):
    """The scenario's lines with its free months written on every monthly line that has none of its own."""
    f = s.get("free_months", 0)
    return [dict(l, free_months=l.get("free_months", f)) if l.get("freq", "once") == "monthly" and (f or l.get("free_months")) else dict(l) for l in s["lines"]]


def periods(line, term):
    """How many times the line is delivered in the term; free months count, we deliver them."""
    years = max(1, -(-term // 12))
    first, last = line.get("from_year", 1), line.get("to_year") or years
    f = line.get("freq", "once")
    return 1 if f == "once" else last - first + 1 if f == "annual" else min(term, 12 * last) - 12 * (first - 1)


def figures(cfg, s):
    """Value at list, net value, cost, gross margin and per-line effective discount of a scenario."""
    term, src = int(s.get("term_months", 12)), lines_of(s)
    opt = pe.run({"currency": cfg.get("currency"), "locale": cfg.get("locale", "en"),
                  "options": [{"label": s["label"], "term_months": term, "lines": src}]})["options"][0]
    lst, cost, cost1, lines, unknown = D(0), D(0), D(0), [], []
    for l0, l in zip(src, opt["lines"]):
        n, got = periods(l0, term), D(l["per_contract"])
        at_list = pe.money(D(l["list_price"]) * D(l["qty"])) * n
        c = cfg.get("costs", {}).get(l["item"])
        if c is None:
            unknown.append(l["item"])
        else:
            unit = D(str(c)) * D(l["qty"])
            c = unit * n
            cost += c
            if l["from_year"] == 1:
                cost1 += unit * (min(12, term) if l["freq"] == "monthly" else 1)
        eff = (1 - got / at_list) * 100 if at_list else D(0)
        std = D(str(l0.get("standard_pct", 0)))
        if l0.get("standard_free_months"):
            std = (1 - (1 - std / 100) * (n - l0["standard_free_months"]) / n) * 100
        lines.append({"item": l["item"], "net_unit": l["net_unit"], "free_months": l["free_months"], "at_list": at_list, "net": got, "headline_pct": D(l["discount_pct"]),
                      "effective_pct": eff, "standard_pct": std, "beyond_standard_pct": max(D(0), eff - std) if eff - std > D("0.005") else D(0), "cost": c})
        lst += at_list
    known, net = bool(cfg.get("costs")) and not unknown, D(opt["contract_total"])
    return {"term": term, "list": lst, "net": net, "first_year": D(opt["first_year"]), "cost": cost if known else None, "cost_first_year": cost1 if known else None,
            "margin": net - cost if known else None, "lines": lines, "unknown": unknown}


def check_deal(cfg):
    errs = []
    ss = cfg.get("scenarios") or []
    if len(ss) < 2:
        errs.append("give at least two scenarios: the reference first, then what is being considered")
    if len({s.get("label") for s in ss}) != len(ss):
        errs.append("every scenario needs its own label")
    if cfg.get("also_compare_to") and cfg["also_compare_to"] not in [s.get("label") for s in ss]:
        errs.append(f"also_compare_to: no scenario called {cfg['also_compare_to']!r}")
    if cfg.get("budget") and cfg["budget"].get("basis") not in ("first_year", "contract"):
        errs.append("budget.basis is first_year or contract")
    for s in ss:
        for l in s.get("lines", []):
            if l.get("currency") and l["currency"] != cfg.get("currency"):
                errs.append(f"{s.get('label')} / {l.get('item')}: {l['currency']} in a {cfg.get('currency')} deal; convert at a rate the user gives, or model it apart")
    try:
        pe.validate({"approval_rules": cfg.get("approval_rules", []), "options": [{"label": s.get("label"), "term_months": s.get("term_months", 12), "lines": lines_of(s) if s.get("lines") else []} for s in ss]})
    except pe.ConfigError as e:
        errs += e.errors
    return errs


def scenarios(cfg):
    errs = check_deal(cfg)
    if errs:
        return {"errors": errs}
    rules, pay = cfg.get("approval_rules", []), cfg.get("payment_rule") or {}
    rate, floor, budget = cfg.get("cost_of_money_pct"), cfg.get("margin_floor_pct"), cfg.get("budget")
    F = {s["label"]: figures(cfg, s) for s in cfg["scenarios"]}
    first = cfg["scenarios"][0]["label"]
    out, checks, notes = [], [], []
    if cfg.get("currency") in (None, "", "$"):
        notes.append("the currency is not named in the source: write amounts as the source does and ask which one it is")
    miss = sorted({u for f in F.values() for u in f["unknown"]})
    if miss:
        notes.append("margin not computed where a cost is missing: " + ", ".join(miss) + "; ask whoever holds the cost figures, never estimate it")

    def against(f, label):
        r = F[label]
        d = {"contract_value": num(f["net"] - r["net"]), "first_year": num(f["first_year"] - r["first_year"]), "same_term": f["term"] == r["term"]}
        if d["same_term"] and r["net"]:
            d["change_pct"] = num((f["net"] / r["net"] - 1) * 100)
        if f["margin"] is not None and r["margin"] is not None:
            d["margin"], d["margin_per_month"] = num(f["margin"] - r["margin"]), num(f["margin"] / f["term"] - r["margin"] / r["term"])
        return d

    for s in cfg["scenarios"]:
        f, ref = F[s["label"]], F[first]
        eff = (1 - f["net"] / f["list"]) * 100 if f["list"] else D(0)
        std_days, days = pay.get("standard_days"), s.get("payment_days", pay.get("standard_days"))
        extra = days - std_days if days is not None and std_days is not None else 0
        wait = f["net"] * D(str(rate)) / 100 * extra / 365 if rate is not None and extra > 0 else None
        appr, flags = [], []
        beyond = [l["item"] for l in f["lines"] if l["beyond_standard_pct"] > 0]
        for l in f["lines"]:
            if l["effective_pct"] > D("0.001") and rules:
                who, over = pe.approver_for(l["effective_pct"], rules)
                head = pe.approver_for(l["headline_pct"], rules)[0] if l["headline_pct"] > D("0.001") else None
                appr.append({"what": f"{l['item']}: {num(l['effective_pct'])}% off list with everything counted", "approver": who, "above_every_limit": over})
                if head != who:
                    flags.append(f"{l['item']}: {num(l['headline_pct'])}% on paper is {num(l['effective_pct'])}% with the free months, so the approver is {who}, not {head or 'nobody'}")
        if rules and eff > D("0.001"):
            who, over = pe.approver_for(eff, rules)
            appr.append({"what": f"whole deal: {num(eff)}% off list", "approver": who, "above_every_limit": over})
        if extra > 0:
            appr.append({"what": f"payment in {days} days (standard {std_days})", "approver": pay.get("approver"), "above_every_limit": False})
            if rate is None:
                notes.append("longer payment has a cost that is not in the figures: no cost of money was given")
        if s.get("payment_days") is not None and std_days is None:
            flags.append(f"payment in {s['payment_days']} days: the context gives no standard term to compare with; ask")
        if not rules and beyond:
            flags.append("more than the published offer, and the context has no discount rule: the approver is a question, not an assumption")
        if (beyond or extra > 0) and not s.get("gets"):
            flags.append("something is given and nothing is asked in return")
        r = {"label": s["label"], "term_months": f["term"], "payment_days": days, "value_at_list": num(f["list"]), "contract_value": num(f["net"]),
             "first_year": num(f["first_year"]), "given_away": num(f["list"] - f["net"]), "effective_discount_pct": num(eff),
             "cost_of_waiting_for_payment": num(wait), "value_per_month": num(f["net"] / f["term"]),
             "lines": [{"item": l["item"], "net_unit": l["net_unit"], "free_months": l["free_months"], "net_total": num(l["net"]), "headline_pct": num(l["headline_pct"]),
                        "effective_pct": num(l["effective_pct"]), "standard_pct": num(l["standard_pct"]), "beyond_standard_pct": num(l["beyond_standard_pct"]),
                        "margin_pct": num((l["net"] - l["cost"]) / l["net"] * 100) if l["cost"] is not None and l["net"] else None,
                        "below_cost": bool(l["cost"] is not None and l["net"] < l["cost"])} for l in f["lines"]],
             "approvals": appr, "gets": s.get("gets", []), "flags": flags, "vs_reference": against(f, first)}
        if cfg.get("also_compare_to"):
            r["vs_" + cfg["also_compare_to"]] = against(f, cfg["also_compare_to"])
        if budget:
            got = f["first_year"] if budget["basis"] == "first_year" else f["net"]
            r["vs_budget"] = {"basis": budget["basis"], "over_or_under": num(got - D(str(budget["amount"]))), "fits": got <= D(str(budget["amount"]))}
        if f["margin"] is not None:
            m = f["margin"]
            pct = m / f["net"] * 100 if f["net"] else None
            r["cost"], r["gross_margin"], r["gross_margin_pct"], r["gross_margin_per_month"] = num(f["cost"]), num(m), num(pct), num(m / f["term"])
            if f["term"] > 12:
                m1 = f["first_year"] - f["cost_first_year"]
                r["if_it_ends_after_year_one"] = {"value": num(f["first_year"]), "gross_margin": num(m1), "gross_margin_pct": num(m1 / f["first_year"] * 100) if f["first_year"] else None}
                if floor is not None and f["first_year"] and m1 / f["first_year"] * 100 < D(str(floor)):
                    flags.append(f"year one alone earns {r['if_it_ends_after_year_one']['gross_margin_pct']}%, under the {floor}% floor: the longer term carries this deal, so an early exit needs a rule")
            if wait:
                r["after_waiting_for_payment"] = {"margin": num(m - wait), "margin_pct": num((m - wait) / f["net"] * 100)}
            below = [l["item"] for l in f["lines"] if l["cost"] is not None and l["net"] < l["cost"]]
            if below:
                flags.append("sold below cost: " + ", ".join(below))
            if floor is not None:
                fl = D(str(floor))
                r["room_to_margin_floor"] = num(f["net"] - f["cost"] / (1 - fl / 100))
                spare = f["net"] * (1 - fl / 100) - f["cost"]
                r["cost_may_rise_by"] = {"amount": num(spare), "pct": num(spare / f["cost"] * 100) if f["cost"] else None}
                if r["room_to_margin_floor"] < 0:
                    flags.append(f"gross margin {num(pct)}% is under the {floor}% floor")
                    appr.append({"what": f"gross margin under the {floor}% floor", "approver": cfg.get("margin_floor_approver"), "above_every_limit": False})
                elif wait and (m - wait) / f["net"] * 100 < fl:
                    flags.append(f"gross margin holds the {floor}% floor, but falls to {r['after_waiting_for_payment']['margin_pct']}% once the wait for payment is counted")
                    appr.append({"what": f"margin under the {floor}% floor once the wait for payment is counted; needed if the floor is read that way", "approver": cfg.get("margin_floor_approver"), "above_every_limit": False})
                if rate and r["room_to_margin_floor"] >= 0 and f["net"]:
                    r["longest_payment_days_within_floor"] = int((std_days or 0) + (m / f["net"] - fl / 100) * 365 / (D(str(rate)) / 100))
                    for l in f["lines"]:
                        n1, c1 = f["net"] - l["net"], f["cost"] - l["cost"]
                        if n1 > 0 and (n1 - c1) / n1 * 100 < fl:
                            flags.append(f"without {l['item']} the gross margin is {num((n1 - c1) / n1 * 100)}%, under the {floor}% floor: this item carries the deal, so the price depends on it staying in")
            if s["label"] != first and ref["margin"] is not None and ref["margin"] > 0:
                if m <= 0:
                    r["to_earn_the_reference_margin"] = "not possible at this price: the deal earns nothing"
                elif m / f["term"] < ref["margin"] / ref["term"]:
                    r["to_earn_the_reference_margin"] = {"more_of_the_same_volume_pct": num(((ref["margin"] / ref["term"]) / (m / f["term"]) - 1) * 100),
                                                         "reading": "how much larger the deal has to be, at this price, to bring the reference's margin per month"}
        if any(a["approver"] is None for a in appr):
            flags.append("no approver in the context for: " + "; ".join(a["what"] for a in appr if a["approver"] is None))
        if s.get("check"):
            checks.append({k: r[k] for k in ("label", "contract_value", "first_year", "effective_discount_pct", "gross_margin", "gross_margin_pct", "after_waiting_for_payment", "vs_budget", "flags") if k in r})
        else:
            out.append(r)
    return {"currency": cfg.get("currency"), "reference": first, "scenarios": out, "checks": checks, "notes": sorted(set(notes)),
            "formulas": {"effective_discount_pct": "1 - contract value / value at list for the same scope and term, free months and free lines included",
                         "gross_margin": "contract value - cost of everything delivered over the term (free months cost us too); the wait for payment is shown apart",
                         "room_to_margin_floor": "contract value - cost / (1 - floor): how far the PRICE can fall before the floor, negative when below it",
                         "cost_may_rise_by": "contract value x (1 - floor) - cost: how far our COST can rise over the term before the floor"}}


def export(cfg, label):
    errs = check_deal(cfg)
    if errs:
        return {"errors": errs}
    s = next((x for x in cfg["scenarios"] if x["label"] == label), None)
    if s is None:
        return {"errors": [f"no scenario called {label!r}; there are: " + ", ".join(x["label"] for x in cfg["scenarios"])]}
    keep = ("item", "qty", "unit", "freq", "list_price", "discount_pct", "unit_price", "above_list", "from_year", "to_year", "free_months")
    return {"currency": cfg.get("currency"), "locale": cfg.get("locale", "en"), "approval_rules": cfg.get("approval_rules", []),
            "options": [{"label": s["label"], "term_months": s.get("term_months", 12), "lines": [{k: v for k, v in l.items() if k in keep} for l in lines_of(s)]}]}


def outcome(o):
    errs = []
    v = o.get("variable") or {}
    if v.get("type") not in ("share_of_value", "share_of_bill_drop", "per_unit", "none"):
        errs.append("variable.type is share_of_value (with pct), share_of_bill_drop (with pct), per_unit (with amount) or none (a plain fixed price)")
    elif v["type"] in ("share_of_value", "share_of_bill_drop") and not 0 < v.get("pct", 0) <= 100:
        errs.append("variable.pct is between 0 and 100")
    elif v["type"] == "per_unit" and not v.get("amount", 0) > 0:
        errs.append("variable.amount is above 0")
    if o.get("side_effect_on", "whole") not in ("whole", "attributed"):
        errs.append("side_effect_on is whole or attributed")
    for a in AREAS:
        st = (o.get("areas", {}).get(a) or {}).get("status")
        if st not in ("defined", "partly", "missing"):
            errs.append(f"areas.{a}.status is defined, partly or missing")
    if not o.get("cases"):
        errs.append("give at least one case")
    base = o.get("baseline")
    for c in o.get("cases", []):
        if v.get("type") == "per_unit" and "units" not in c:
            errs.append(f"case {c.get('name')}: units missing")
        if v.get("type") == "share_of_bill_drop" and not (base and "saving_pct" in c):
            errs.append(f"case {c.get('name')}: a fee on the total bill needs baseline and saving_pct")
        if "value" not in c and not (base and "saving_pct" in c):
            errs.append(f"case {c.get('name')}: value (to the customer) missing, or baseline with saving_pct")
    if errs:
        return {"errors": errs}
    att, fixed = D(str(o.get("attribution_pct", 100))) / 100, D(str(o.get("fixed_fee", 0)))
    cap = D(str(o["cap"])) if o.get("cap") is not None else None
    low = D(str(o["floor"])) if o.get("floor") is not None else None
    cost = D(str(o["our_cost"])) if o.get("our_cost") is not None else None
    side = D(str(o.get("side_effect_pct_of_value", 0))) / 100 * (att if o.get("side_effect_on") == "attributed" else 1)
    mfl = o.get("margin_floor_pct")

    def clamp(x):
        x = max(x, low) if low is not None else x
        return min(x, cap) if cap is not None else x

    def variable(value, units, drop, a):
        if v["type"] in ("share_of_value", "share_of_bill_drop"):
            return (value if v["type"] == "share_of_value" else drop) * a * D(str(v["pct"])) / 100
        return units * a * D(str(v["amount"])) if v["type"] == "per_unit" else D(0)

    def attribution_needed(value, units, drop):
        """The smallest share of the result that has to count as ours for this case to earn; None when even all of it is not enough."""
        lost = lambda a: value * D(str(o.get("side_effect_pct_of_value", 0))) / 100 * (a if o.get("side_effect_on") == "attributed" else 1)
        ok = lambda a: clamp(fixed + variable(value, units, drop, a)) - cost - lost(a) >= 0
        return next((k for k in range(0, 101) if ok(D(k) / 100)), None)

    def row(name, value, units, extra=None, drop=D(0)):
        var = variable(value, units, drop, att)
        raw = fixed + var
        f = clamp(raw)
        r = {"case": name, "customer_value": num(value), "attributed_to_us": num(value * att), "fee": num(f), "customer_keeps": num(value - f),
             "fee_share_of_value_pct": num(f / value * 100) if value else None, "cap_reached": bool(cap is not None and raw > cap), "floor_applied": bool(low is not None and raw < low)}
        r.update(extra or {})
        if side:
            r["effect_on_our_other_revenue"] = num(-value * side)
        if cost is not None:
            r["our_margin"] = num(f - cost - value * side)
            if v["type"] != "none" and value:
                k = attribution_needed(value, units, drop)
                r["share_that_must_be_ours_pct"] = k if k is not None else "never: all of it would not be enough"
            if mfl is not None:
                r["fixed_price_that_holds_the_floor"] = num((cost + value * side) / (1 - D(str(mfl)) / 100))
            if mfl is not None and f and (f - cost - value * side) / f * 100 < D(str(mfl)):
                r["under_margin_floor"] = f"{num((f - cost) / f * 100)}% on the fee" + (f", {num((f - cost - value * side) / f * 100)}% once what we lose elsewhere is counted" if side and value else "") + f", floor {mfl}%"
        if f > value:
            r["warning"] = "the customer pays more than it gains" if value else "the customer pays this for no result"
        return r

    rows = []
    for c in o["cases"]:
        extra, drop = None, D(0)
        if "value" in c and v["type"] != "share_of_bill_drop":
            val = D(str(c["value"]))
        else:
            b, n, g, s = D(str(base["monthly"])), int(base["months"]), D(str(base.get("growth_pct_per_month", 0))) / 100, D(str(c["saving_pct"])) / 100
            grown = sum((b * (1 + g) ** k for k in range(1, n + 1)), D(0))
            val = grown * s
            change = grown * (1 - s) - b * n
            drop = max(D(0), -change)
            extra = {"saving_pct": c["saving_pct"], "total_bill_against_old_level": num(change)}
        rows.append(row(c["name"], val, D(str(c.get("units", 0))), extra, drop))
    zero = row("nothing happens", D(0), D(0))
    res = {"currency": o.get("currency"), "period_months": o.get("period_months"), "cases": rows, "if_nothing_happens": zero}
    if base and base.get("growth_pct_per_month"):
        res["measure_warning"] = "volume grows: total_bill_against_old_level shows the bill next to the old level times the months; a positive figure means the total bill rose although we saved, so measure cost per unit"
    if cost is None:
        res["note"] = "our margin not computed: our cost was not given; ask, never estimate it"
    elif v["type"] == "share_of_bill_drop":
        good = [r["case"] for r in rows if r["our_margin"] >= 0]
        res["we_earn_when"] = "in these cases only: " + ", ".join(good) if good else "in none of the cases"
    elif v["type"] == "per_unit":
        if not side:
            x = max(D(0), (cost - fixed) / (att * D(str(v["amount"]))))
            res["break_even_units"] = 0 if zero["our_margin"] >= 0 else num(x) if cap is None or cost <= cap else "never: the cap is under our cost"
    else:
        # where our margin is positive: the fee is flat, then rises, then flat again, while the side effect always pulls down
        p = att * D(str(v["pct"])) / 100 if v["type"] == "share_of_value" else D(0)
        m = lambda x: clamp(fixed + p * x) - cost - side * x
        pts = sorted({D(0)} | {(lim - fixed) / p for lim in (low, cap) if lim is not None and p and lim > fixed})
        far = max(pts[-1], (cost + fixed + (cap or 0) + 1) / (p or 1), D(1)) * 1000 + 1
        zeros, xs = [], pts + [far]
        for x0, x1 in zip(xs, xs[1:]):
            m0, m1 = m(x0), m(x1)
            if (m0 < 0) != (m1 < 0):
                zeros.append(x0 + (x1 - x0) * m0 / (m0 - m1))
        if not zeros:
            res["we_earn_when"] = "at any result" if m(D(0)) >= 0 else "never: the fee does not cover our cost" + (" and what we lose elsewhere" if side else "")
        elif m(D(0)) >= 0:
            res["we_earn_when"] = f"the customer's gain stays under {num(zeros[0])}; above it, what we lose elsewhere is more than the fee"
            res["earn_until_value"] = num(zeros[0])
        else:
            res["break_even_value"] = num(zeros[0])
            res["we_earn_when"] = f"the customer's gain is above {num(zeros[0])}" + (f" and under {num(zeros[1])}" if len(zeros) > 1 else "")
    if cost is not None and side:
        res["after_the_period"] = "the fee stops at the end of the period; what the result takes from our other revenue goes on"
    open_a = {a: o["areas"][a] for a in AREAS if o["areas"][a]["status"] != "defined"}
    res["ready_to_offer"] = not open_a
    res["still_open"] = open_a
    res["formulas"] = {"fee": "fixed + variable on the value attributed to us (or on the fall of the total bill), not below the floor, not above the cap",
                       "our_margin": "fee - our cost - what the outcome takes from our other revenue",
                       "fixed_price_that_holds_the_floor": "(our cost + what the outcome takes from our other revenue) / (1 - floor): the least a plain fixed price has to be in that case",
                       "customer_value": "with a baseline: the grown monthly bill times the saving, summed over the months"}
    return res


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if "--example" in argv:
        print(json.dumps(EX_OUT if "outcome" in argv else EX_SCEN, ensure_ascii=False, indent=1))
        return 0
    if argv[0] not in ("scenarios", "export", "outcome") or len(argv) < (3 if argv[0] == "export" else 2):
        print(__doc__)
        return 2
    cfg = json.load(open(argv[1], encoding="utf-8"))
    res = scenarios(cfg) if argv[0] == "scenarios" else export(cfg, argv[2]) if argv[0] == "export" else outcome(cfg)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
