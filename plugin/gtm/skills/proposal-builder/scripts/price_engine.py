#!/usr/bin/env python3
"""Proposal price engine. Usage: python3 price_engine.py config.json > prices.json

Every number in a proposal (tables, totals, scenarios in the approval summary) comes from here.
Config:
{
  "currency": "TRY", "locale": "tr",
  "approval_rules": [{"max_pct": 5, "approver": "Sales rep"}, {"max_pct": 15, "approver": "Sales director"},
                     {"max_pct": null, "approver": "CEO"}],          max_pct null = no upper limit
  "budget": 150000, "budget_basis": "first_year",                    optional; basis "first_year" (default) or "contract"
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
"from_year": 2 on a line starts it in the second contract year (a once line falls in that year); "to_year" is its last
year, so a price that changes after year one is two lines. "free_months": 2 on a
monthly line leaves its first two months unbilled; the line's effective discount, free months included, decides the approver.
Discount per line: discount_pct OR unit_price, never both (the other is derived). Omit both for list price.
A unit_price above list_price is refused unless the line says "above_list": true (a surcharge, no approval).

Rules applied to every input; the engine refuses the whole config and lists every problem (exit code 1) when:
  a number is missing or not a number; qty is not above 0; a price is below 0; discount_pct is outside 0-100;
  a line has both discount_pct and unit_price; unit_price is above list_price without "above_list";
  freq is not once/monthly/annual; an approval rule has no approver or a max_pct that is not a number or null.

Approvals: each discounted line gets the approver of the lowest rule whose max_pct covers it. A discount above every
limit gets "exceeds_all_limits": true and the approver of the highest rule as the nearest owner; it is listed under
"warnings" and must be raised with the user before any document is written.

Comparisons: delta_vs_first_option and contract_delta_vs_first_option (first year and whole contract against the
first option), vs_budget on the stated basis. Money is always formatted with two decimals.
"""
import json, sys
from decimal import Decimal as D, ROUND_HALF_UP, InvalidOperation

SYMBOL = {"TRY": ("₺", "prefix"), "EUR": ("€", "prefix"), "USD": ("USD", "suffix"), "GBP": ("£", "prefix"), "$": ("$", "prefix")}
FREQS = ("once", "monthly", "annual")


class ConfigError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


def money(x):
    return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)


def fmt(x, locale):
    s = f"{money(x):,.2f}"
    if locale == "tr":
        s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def fmt_cur(x, cur, locale):
    sym, pos = SYMBOL.get(cur, (cur, "suffix"))
    n = fmt(x, locale)
    return n if not sym else f"{sym}{n}" if pos == "prefix" else f"{n} {sym}"


def pct_str(p, locale):
    s = f"{money(p):.2f}".rstrip("0").rstrip(".")
    return ("%" + s.replace(".", ",")) if locale == "tr" else (s + "%")


def _num(v, field, where, errors):
    if v is None or isinstance(v, bool):
        errors.append(f"{where}: {field} is missing or not a number ({v!r})")
        return None
    try:
        d = D(str(v).strip())
    except InvalidOperation:
        errors.append(f"{where}: {field} is not a number ({v!r})")
        return None
    if not d.is_finite():
        errors.append(f"{where}: {field} is not a finite number ({v!r})")
        return None
    return d


def _rule_max(r):
    return D("Infinity") if r.get("max_pct") is None else D(str(r["max_pct"]))


def validate(cfg):
    errors = []
    if not cfg.get("options"):
        errors.append("config: no options")
    for i, r in enumerate(cfg.get("approval_rules", [])):
        where = f"approval_rules[{i}]"
        if not r.get("approver"):
            errors.append(f"{where}: approver is missing")
        if r.get("max_pct") is not None:
            m = _num(r.get("max_pct"), "max_pct", where, errors)
            if m is not None and m < 0:
                errors.append(f"{where}: max_pct is below 0")
    if cfg.get("budget") is not None:
        _num(cfg["budget"], "budget", "config", errors)
    if cfg.get("budget_basis", "first_year") not in ("first_year", "contract"):
        errors.append(f"config: budget_basis must be first_year or contract ({cfg.get('budget_basis')!r})")
    for oi, opt in enumerate(cfg.get("options") or []):
        term = _num(opt.get("term_months", 12), "term_months", f"options[{oi}]", errors)
        if term is not None and (term <= 0 or term != term.to_integral_value()):
            errors.append(f"options[{oi}]: term_months must be a whole number above 0 ({opt.get('term_months')!r})")
        if not opt.get("lines"):
            errors.append(f"options[{oi}]: no lines")
        for li, l in enumerate(opt.get("lines") or []):
            where = f"options[{oi}].lines[{li}] ({l.get('item', '?')})"
            if not l.get("item"):
                errors.append(f"{where}: item is missing")
            qty = _num(l.get("qty"), "qty", where, errors)
            if qty is not None and qty <= 0:
                errors.append(f"{where}: qty must be above 0 ({l.get('qty')!r})")
            lp = _num(l.get("list_price"), "list_price", where, errors)
            if lp is not None and lp < 0:
                errors.append(f"{where}: list_price is below 0")
            f = l.get("freq", "once")
            if f not in FREQS:
                errors.append(f"{where}: freq must be one of {', '.join(FREQS)} ({f!r})")
            fy, fm = l.get("from_year", 1), l.get("free_months", 0)
            if isinstance(fy, bool) or not isinstance(fy, int) or fy < 1 or (term is not None and term > 0 and fy > -(-int(term) // 12)):
                errors.append(f"{where}: from_year must be a contract year of this term ({fy!r})")
            elif l.get("to_year") is not None and (isinstance(l["to_year"], bool) or not isinstance(l["to_year"], int) or l["to_year"] < fy or f == "once"
                                                   or (term is not None and term > 0 and l["to_year"] > -(-int(term) // 12))):
                errors.append(f"{where}: to_year must be a contract year from from_year on, on a monthly or annual line ({l['to_year']!r})")
            elif isinstance(fm, bool) or not isinstance(fm, int) or fm < 0:
                errors.append(f"{where}: free_months must be a whole number, 0 or more ({fm!r})")
            elif fm and (f != "monthly" or (term is not None and fm >= min(12, int(term) - 12 * (fy - 1)))):
                errors.append(f"{where}: free_months belongs to a monthly line and must leave billed months in its first year ({fm!r})")
            has_disc, has_unit = l.get("discount_pct") is not None, l.get("unit_price") is not None
            if has_disc and has_unit:
                errors.append(f"{where}: give discount_pct or unit_price, not both")
            if has_disc:
                dp = _num(l["discount_pct"], "discount_pct", where, errors)
                if dp is not None and not (D(0) <= dp <= D(100)):
                    errors.append(f"{where}: discount_pct must be between 0 and 100 ({l['discount_pct']!r})")
            if has_unit:
                up = _num(l["unit_price"], "unit_price", where, errors)
                if up is not None and up < 0:
                    errors.append(f"{where}: unit_price is below 0")
                if up is not None and lp is not None and up > lp and not l.get("above_list"):
                    errors.append(f"{where}: unit_price {up} is above list_price {lp}; "
                                  "set \"above_list\": true if a surcharge is meant")
                if up is not None and lp is not None and lp == 0 and up > 0 and not l.get("above_list"):
                    errors.append(f"{where}: list_price is 0 but unit_price is not")
    if errors:
        raise ConfigError(errors)


def approver_for(pct, rules):
    """(approver, exceeds_all_limits) for a discount percentage."""
    if not rules:
        return None, False
    ordered = sorted(rules, key=_rule_max)
    for r in ordered:
        if pct <= _rule_max(r):
            return r["approver"], False
    return ordered[-1]["approver"], True


def run(cfg):
    validate(cfg)
    cur, loc = cfg.get("currency"), cfg.get("locale", "en")
    rules = cfg.get("approval_rules", [])
    top_limit = max((_rule_max(r) for r in rules), default=None)
    out = {"currency": cur, "locale": loc, "options": [], "warnings": []}
    if cur in (None, "", "$"):
        out["warnings"].append("the currency is not named in the source: ask which one it is before a price goes out" + (" (\"$\" is used by several)" if cur == "$" else ""))
    for opt in cfg["options"]:
        term = int(D(str(opt.get("term_months", 12))))
        years = max(1, -(-term // 12))
        months_in_year = [min(12, term - 12 * y) for y in range(years)]
        lines_out, year_totals = [], [D(0)] * years
        one_time = monthly = annual = D(0)
        for l in opt["lines"]:
            lp = money(str(l["list_price"]))
            if l.get("unit_price") is not None:
                net = money(str(l["unit_price"]))
                disc = (D(1) - net / lp) * 100 if lp else D(0)
            elif l.get("discount_pct") is not None:
                disc = D(str(l["discount_pct"]))
                net = money(lp * (D(1) - disc / 100))
            else:
                net, disc = lp, D(0)
            qty = D(str(l["qty"]))
            per_period = money(net * qty)
            f = l.get("freq", "once")
            first, free = l.get("from_year", 1) - 1, l.get("free_months", 0)
            last = (l.get("to_year") or years) - 1
            per_year = []
            for y in range(years):
                if y < first or y > last:
                    per_year.append(D(0))
                elif f == "monthly":
                    per_year.append(money(per_period * (months_in_year[y] - (free if y == first else 0))))
                elif f == "annual":
                    per_year.append(per_period)
                else:
                    per_year.append(per_period if y == first else D(0))
            active = sum(months_in_year[first:last + 1]) if f == "monthly" else 0
            eff = (D(1) - (D(1) - disc / 100) * (active - free) / active) * 100 if free else disc
            for y in range(years):
                year_totals[y] += per_year[y]
            if f == "monthly": monthly += per_period
            elif f == "annual": annual += per_period
            else: one_time += per_period
            needs, exceeds = approver_for(eff, rules) if eff > D("0.001") and rules else (None, False)
            if exceeds:
                out["warnings"].append(
                    f"{opt.get('label', '')} / {l['item']}: discount {pct_str(eff, loc)} is above every approval limit "
                    f"(highest {pct_str(top_limit, loc)}, {needs}); the context names no approver for it")
            surcharge = disc < D("-0.001")
            lines_out.append({
                "item": l["item"], "unit": l.get("unit", ""), "freq": f, "qty": str(l["qty"]),
                "list_price": str(lp), "discount_pct": str(money(disc)), "net_unit": str(net),
                "from_year": first + 1, "to_year": last + 1, "free_months": free, "effective_discount_pct": str(money(eff)),
                "per_period": str(per_period), "per_year": [str(v) for v in per_year], "per_contract": str(sum(per_year, D(0))),
                "approver_needed": needs, "exceeds_all_limits": exceeds, "above_list": surcharge,
                "fmt": {"list_price": fmt(lp, loc), "net_unit": fmt(net, loc),
                        "discount": pct_str(disc, loc) if disc > D("0.001") else "-",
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
            "exceeds_all_limits": any(l["exceeds_all_limits"] for l in lines_out),
        })
    # comparisons: every difference quoted anywhere (budget gap, v1 -> v2, option vs option) comes from here too
    first_fy, first_ct = D(out["options"][0]["first_year"]), D(out["options"][0]["contract_total"])
    budget = D(str(cfg["budget"])) if cfg.get("budget") is not None else None
    basis = cfg.get("budget_basis", "first_year")
    for o in out["options"]:
        fy, ct = D(o["first_year"]), D(o["contract_total"])
        o["delta_vs_first_option"] = str(fy - first_fy)
        o["contract_delta_vs_first_option"] = str(ct - first_ct)
        o["fmt"]["delta_vs_first_option"] = fmt_cur(fy - first_fy, cur, loc)
        o["fmt"]["contract_delta_vs_first_option"] = fmt_cur(ct - first_ct, cur, loc)
        if budget is not None:
            base = fy if basis == "first_year" else ct
            o["vs_budget"] = str(base - budget)
            o["vs_budget_basis"] = basis
            o["fmt"]["vs_budget"] = fmt_cur(base - budget, cur, loc)
    if any(o["years"] != out["options"][0]["years"] for o in out["options"]):
        out["warnings"].append("options have different contract lengths: compare contract totals "
                               "(contract_delta_vs_first_option), not only the first year")
    return out


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); sys.exit(0 if len(sys.argv) > 1 else 2)
    try:
        result = run(json.load(open(sys.argv[1], encoding="utf8")))
    except ConfigError as e:
        print(json.dumps({"errors": e.errors}, ensure_ascii=False, indent=1))
        sys.exit(1)
    print(json.dumps(result, ensure_ascii=False, indent=1))
