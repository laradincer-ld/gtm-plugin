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
  deal_model.py --example scenarios|outcome  print an example input

deal.json: {"currency", "locale", "approval_rules": [{"max_pct", "approver"}], "payment_rule": {"standard_days": 30,
"approver": "CFO"}, "cost_of_money_pct": 12, "margin_floor_pct": 25, "costs": {"<item>": <cost per unit and period>},
"scenarios": [{"label", "term_months", "lines": [as in price_engine], "free_months": 0, "payment_days": 30,
"gets": ["what the customer gives in return"]}]}
The first scenario is the reference (normally list price, standard terms). A line given away stays in with
"discount_pct": 100. "standard_pct" on a line is the part the context grants by rule (a commitment discount).
Costs, margin floor and cost of money are used only when given; nothing is assumed for them.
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


def cost_of(line, costs, term):
    c = costs.get(line["item"])
    if c is None:
        return None
    n = {"once": 1, "monthly": term, "annual": max(1, -(-term // 12))}[line.get("freq", "once")]
    return D(str(c)) * D(str(line["qty"])) * n


def figures(cfg, s, term=None):
    """Value at list, net value, margin and per-line effective discount of a scenario, for its own or another term."""
    term = term or int(s.get("term_months", 12))
    free = int(s.get("free_months", 0))
    opt = pe.run({"currency": cfg.get("currency", "USD"), "locale": cfg.get("locale", "en"), "approval_rules": [],
                  "options": [{"label": s["label"], "term_months": term, "lines": s["lines"]}]})["options"][0]
    lst, net, cost, lines, unknown = D(0), D(0), D(0), [], []
    for src, l in zip(s["lines"], opt["lines"]):
        n = {"once": 1, "monthly": term, "annual": opt["years"]}[l["freq"]]
        at_list = pe.money(D(l["list_price"]) * D(l["qty"])) * n
        got = D(l["per_contract"]) - (D(l["per_period"]) * free if l["freq"] == "monthly" else 0)
        c = cost_of(src, cfg.get("costs", {}), term)
        if c is None:
            unknown.append(l["item"])
        else:
            cost += c
        eff = (1 - got / at_list) * 100 if at_list else D(0)
        std = D(str(src.get("standard_pct", 0)))
        lines.append({"item": l["item"], "freq": l["freq"], "net_unit": l["net_unit"], "at_list": at_list, "net": got, "headline_pct": D(l["discount_pct"]),
                      "effective_pct": eff, "standard_pct": std, "beyond_standard_pct": max(D(0), eff - std), "cost": c})
        lst += at_list
        net += got
    known = bool(cfg.get("costs")) and not unknown
    return {"term": term, "list": lst, "net": net, "cost": cost if known else None, "margin": net - cost if known else None, "lines": lines, "unknown": unknown}


def check_deal(cfg):
    errs = []
    ss = cfg.get("scenarios") or []
    if len(ss) < 2:
        errs.append("give at least two scenarios: the reference first, then what is being considered")
    if len({s.get("label") for s in ss}) != len(ss):
        errs.append("every scenario needs its own label")
    for s in ss:
        t, f = s.get("term_months", 12), s.get("free_months", 0)
        if not isinstance(f, int) or not 0 <= f < t:
            errs.append(f"{s.get('label')}: free_months must be a whole number below the term")
        for l in s.get("lines", []):
            if l.get("currency") and l["currency"] != cfg.get("currency"):
                errs.append(f"{s.get('label')} / {l.get('item')}: {l['currency']} in a {cfg.get('currency')} deal; convert at a rate the user gives, or model it apart")
    try:
        pe.validate({"approval_rules": cfg.get("approval_rules", []), "options": [{"label": s.get("label"), "term_months": s.get("term_months", 12), "lines": s.get("lines")} for s in ss]})
    except pe.ConfigError as e:
        errs += e.errors
    return errs


def scenarios(cfg):
    errs = check_deal(cfg)
    if errs:
        return {"errors": errs}
    rules, pay = cfg.get("approval_rules", []), cfg.get("payment_rule") or {}
    rate, floor = cfg.get("cost_of_money_pct"), cfg.get("margin_floor_pct")
    ref = figures(cfg, cfg["scenarios"][0])
    out, notes = [], []
    if ref["margin"] is None:
        miss = sorted({u for s in cfg["scenarios"] for u in figures(cfg, s)["unknown"]})
        notes.append("margin not computed: no cost for " + ", ".join(miss) + "; ask whoever holds the cost figures, never estimate it")
    for s in cfg["scenarios"]:
        f = figures(cfg, s)
        eff = (1 - f["net"] / f["list"]) * 100 if f["list"] else D(0)
        days = int(s.get("payment_days", pay.get("standard_days", 30)))
        extra = days - int(pay.get("standard_days", 30))
        wait = f["net"] * D(str(rate)) / 100 * extra / 365 if rate is not None and extra > 0 else None
        appr, flags = [], []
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
            appr.append({"what": f"payment in {days} days (standard {days - extra})", "approver": pay.get("approver"), "above_every_limit": False})
            if rate is None:
                notes.append("longer payment has a cost that is not in the figures: no cost of money was given")
        if any(a["approver"] is None for a in appr):
            flags.append("no approver in the context for part of this; ask who decides")
        if not rules and eff > D("0.001"):
            flags.append("the context has no discount rule: the approver is a question, not an assumption")
        beyond = [l["item"] for l in f["lines"] if l["beyond_standard_pct"] > D("0.001")]
        if (beyond or extra > 0) and not s.get("gets"):
            flags.append("something is given and nothing is asked in return")
        months = D(f["term"])
        r = {"label": s["label"], "term_months": f["term"], "free_months": int(s.get("free_months", 0)), "payment_days": days,
             "value_at_list": num(f["list"]), "contract_value": num(f["net"]), "given_away": num(f["list"] - f["net"]),
             "effective_discount_pct": num(eff), "cost_of_waiting_for_payment": num(wait), "value_per_month": num(f["net"] / months),
             "lines": [{"item": l["item"], "net_unit": l["net_unit"], "net_total": num(l["net"]), "headline_pct": num(l["headline_pct"]), "effective_pct": num(l["effective_pct"]),
                        "standard_pct": num(l["standard_pct"]), "beyond_standard_pct": num(l["beyond_standard_pct"]),
                        "margin_pct": num((l["net"] - l["cost"]) / l["net"] * 100) if l["cost"] is not None and l["net"] else None,
                        "below_cost": bool(l["cost"] is not None and l["net"] < l["cost"])} for l in f["lines"]],
             "approvals": appr, "gets": s.get("gets", []), "flags": flags,
             "vs_reference": {"contract_value": num(f["net"] - ref["net"]), "same_term": f["term"] == ref["term"]}}
        if f["margin"] is not None:
            m = f["margin"] - (wait or 0)
            r["margin"], r["margin_pct"], r["margin_per_month"] = num(m), num(m / f["net"] * 100) if f["net"] else None, num(m / months)
            r["vs_reference"]["margin"] = num(m - ref["margin"])
            r["vs_reference"]["margin_per_month"] = num(m / months - ref["margin"] / D(ref["term"]))
            below = [l["item"] for l in f["lines"] if l["cost"] is not None and l["net"] < l["cost"]]
            if below:
                flags.append("sold below cost: " + ", ".join(below))
            if floor is not None:
                need = f["cost"] / (1 - D(str(floor)) / 100) + (wait or 0)
                r["room_to_margin_floor"] = num(f["net"] - need)
                if f["net"] < need:
                    flags.append(f"margin {r['margin_pct']}% is under the {floor}% floor")
            if s is not cfg["scenarios"][0] and ref["margin"] > 0:
                if m <= 0:
                    r["to_earn_the_reference_margin"] = "not possible at this price: the deal earns nothing"
                elif m / months < ref["margin"] / D(ref["term"]):
                    r["to_earn_the_reference_margin"] = {"more_of_the_same_volume_pct": num(((ref["margin"] / D(ref["term"])) / (m / months) - 1) * 100),
                                                         "reading": "how much larger the deal has to be, at this price, to bring the reference's margin per month"}
        out.append(r)
    return {"currency": cfg.get("currency"), "reference": cfg["scenarios"][0]["label"], "scenarios": out, "notes": sorted(set(notes)),
            "formulas": {"effective_discount_pct": "1 - contract value / value at list for the same scope and term, free months and free lines included",
                         "margin": "contract value - cost over the whole term (free months cost us too) - cost of waiting for payment when a rate is given",
                         "room_to_margin_floor": "contract value - cost / (1 - floor): what can still be given before the floor, negative when below it"}}


def export(cfg, label):
    errs = check_deal(cfg)
    if errs:
        return {"errors": errs}
    s = next((x for x in cfg["scenarios"] if x["label"] == label), None)
    if s is None:
        return {"errors": [f"no scenario called {label!r}; there are: " + ", ".join(x["label"] for x in cfg["scenarios"])]}
    lines = [{k: v for k, v in l.items() if k in ("item", "qty", "unit", "freq", "list_price", "discount_pct", "unit_price", "above_list")} for l in s["lines"]]
    res = {"currency": cfg.get("currency"), "locale": cfg.get("locale", "en"), "approval_rules": cfg.get("approval_rules", []),
           "options": [{"label": s["label"], "term_months": s.get("term_months", 12), "lines": lines}]}
    if s.get("free_months"):
        res["_note"] = f"{s['free_months']} free months are not in this config: price_engine has no field for them. Write them in the proposal as their own line, and quote the contract value from deal_model ({num(figures(cfg, s)['net'])})."
    return res


def outcome(o):
    errs = []
    v = o.get("variable") or {}
    if v.get("type") not in ("share_of_value", "per_unit"):
        errs.append("variable.type is share_of_value (with pct) or per_unit (with amount)")
    elif v["type"] == "share_of_value" and not 0 < v.get("pct", 0) <= 100:
        errs.append("variable.pct is between 0 and 100")
    elif v["type"] == "per_unit" and not v.get("amount", 0) > 0:
        errs.append("variable.amount is above 0")
    for a in AREAS:
        st = (o.get("areas", {}).get(a) or {}).get("status")
        if st not in ("defined", "partly", "missing"):
            errs.append(f"areas.{a}.status is defined, partly or missing")
    if not o.get("cases"):
        errs.append("give at least one case")
    for c in o.get("cases", []):
        if v.get("type") == "per_unit" and "units" not in c:
            errs.append(f"case {c.get('name')}: units missing")
        if "value" not in c:
            errs.append(f"case {c.get('name')}: value (to the customer) missing")
    if errs:
        return {"errors": errs}
    att, fixed = D(str(o.get("attribution_pct", 100))) / 100, D(str(o.get("fixed_fee", 0)))
    cap = D(str(o["cap"])) if o.get("cap") is not None else None
    low = D(str(o["floor"])) if o.get("floor") is not None else None
    cost = D(str(o["our_cost"])) if o.get("our_cost") is not None else None
    side = D(str(o.get("side_effect_pct_of_value", 0))) / 100

    def fee(value, units):
        var = value * att * D(str(v["pct"])) / 100 if v["type"] == "share_of_value" else units * att * D(str(v["amount"]))
        raw = fixed + var
        f = max(raw, low) if low is not None else raw
        return (min(f, cap) if cap is not None else f), raw

    def row(name, value, units):
        f, raw = fee(value, units)
        r = {"case": name, "customer_value": num(value), "attributed_to_us": num(value * att), "fee": num(f), "customer_keeps": num(value - f),
             "fee_share_of_value_pct": num(f / value * 100) if value else None, "cap_reached": bool(cap is not None and raw > cap), "floor_applied": bool(low is not None and raw < low)}
        if side:
            r["effect_on_our_other_revenue"] = num(-value * side)
        if cost is not None:
            r["our_margin"] = num(f - cost - value * side)
        if f > value:
            r["warning"] = "the customer pays more than it gains" if value else "the customer pays this for no result"
        return r

    rows = [row(c["name"], D(str(c["value"])), D(str(c.get("units", 0)))) for c in o["cases"]]
    zero = row("nothing happens", D(0), D(0))
    res = {"currency": o.get("currency"), "period_months": o.get("period_months"), "cases": rows, "if_nothing_happens": zero}
    if cost is None:
        res["note"] = "our margin not computed: our cost was not given; ask, never estimate it"
    elif v["type"] == "share_of_value":
        slope = att * D(str(v["pct"])) / 100 - side
        if zero["our_margin"] >= 0:
            res["break_even_value"] = 0
        elif slope <= 0:
            res["break_even_value"] = "never: what we lose elsewhere grows as fast as the fee"
        else:
            x = (cost - fixed) / slope
            res["break_even_value"] = num(x) if cap is None or fee(x, D(0))[1] <= cap else "never: the cap is under our cost"
    elif not side:
        x = max(D(0), (cost - fixed) / (att * D(str(v["amount"]))))
        res["break_even_units"] = 0 if zero["our_margin"] >= 0 else num(x) if cap is None or cost <= cap else "never: the cap is under our cost"
    open_a = {a: o["areas"][a] for a in AREAS if o["areas"][a]["status"] != "defined"}
    res["ready_to_offer"] = not open_a
    res["still_open"] = open_a
    res["formulas"] = {"fee": "fixed + variable on the value attributed to us, not below the floor, not above the cap",
                       "our_margin": "fee - our cost - what the outcome takes from our other revenue"}
    return res


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--example":
        print(json.dumps(EX_OUT if argv[1:] == ["outcome"] else EX_SCEN, ensure_ascii=False, indent=1))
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
