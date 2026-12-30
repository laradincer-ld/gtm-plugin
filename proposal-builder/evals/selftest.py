#!/usr/bin/env python3
"""Self-test for scripts/price_engine.py; core/build.py runs it before packaging."""
import json, os, subprocess, sys, tempfile
from decimal import Decimal as D

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import price_engine as pe  # noqa: E402


def opt(lines, term=12, label="O"):
    return {"label": label, "term_months": term, "lines": lines}


def errors_of(cfg):
    try:
        pe.run(cfg)
    except pe.ConfigError as e:
        return e.errors
    return []


# 1. a known figure: 142.40 x 0.90 x 120 x 12 + 3 x 20,000 = 244,550.40
cfg = {"currency": "TRY", "locale": "tr", "options": [opt([
    {"item": "Plan", "qty": 120, "freq": "monthly", "list_price": "142.40", "discount_pct": "10"},
    {"item": "Taşıma", "qty": 3, "freq": "once", "list_price": "20000"}])]}
r = pe.run(cfg)
assert r["options"][0]["first_year"] == "244550.40", r["options"][0]["first_year"]
assert r["options"][0]["fmt"]["first_year"] == "₺244.550,40"
assert r["options"][0]["lines"][1]["fmt"]["per_period"] == "60.000,00"  # whole amounts keep two decimals

# 2. approver: rules given unsorted; a discount above every limit is flagged, not given to the lowest approver
rules = [{"max_pct": 15, "approver": "Sales director"}, {"max_pct": 5, "approver": "Sales rep"}]
assert pe.approver_for(D(3), rules) == ("Sales rep", False)
assert pe.approver_for(D(5), rules) == ("Sales rep", False)
assert pe.approver_for(D(10), rules) == ("Sales director", False)
assert pe.approver_for(D(20), rules) == ("Sales director", True)
r = pe.run({"currency": "USD", "approval_rules": rules, "options": [opt([
    {"item": "Plan", "qty": 10, "freq": "monthly", "list_price": "100", "discount_pct": "20"}])]})
line = r["options"][0]["lines"][0]
assert line["exceeds_all_limits"] and line["approver_needed"] == "Sales director"
assert r["options"][0]["exceeds_all_limits"] and len(r["warnings"]) == 1 and "above every approval limit" in r["warnings"][0]
# no currency given: nothing is filled in, and the user is told
r = pe.run({"options": [opt([{"item": "Plan", "qty": 1, "freq": "once", "list_price": "100"}])]})
assert r["currency"] is None and r["options"][0]["fmt"]["contract_total"] == "100.00" and "currency is not named" in r["warnings"][0], r["warnings"]
# an open-ended top rule covers everything
assert pe.approver_for(D(40), rules + [{"max_pct": None, "approver": "CEO"}]) == ("CEO", False)

# 3. input problems are refused with readable messages, all at once
bad = {"options": [opt([
    {"item": "A", "qty": 1, "freq": "monthly", "list_price": "100", "discount_pct": "10", "unit_price": "50"},
    {"item": "B", "qty": 1, "freq": "monthly", "list_price": "100", "unit_price": "110"},
    {"item": "C", "qty": 1, "freq": "weekly", "list_price": "100"},
    {"item": "D", "qty": "abc", "freq": "once", "list_price": "100"},
    {"item": "E", "qty": 1, "freq": "once", "list_price": "100", "discount_pct": "120"}])]}
errs = errors_of(bad)
joined = " | ".join(errs)
assert len(errs) == 5, errs
assert "not both" in joined and "above list_price" in joined and "freq must be one of" in joined
assert "qty is not a number" in joined and "between 0 and 100" in joined
# a deliberate surcharge is allowed and needs no approval
r = pe.run({"currency": "USD", "approval_rules": rules, "options": [opt([
    {"item": "B", "qty": 1, "freq": "once", "list_price": "100", "unit_price": "110", "above_list": True}])]})
l = r["options"][0]["lines"][0]
assert l["above_list"] and l["approver_needed"] is None and l["fmt"]["discount"] == "-"
assert errors_of({"approval_rules": [{"max_pct": "x"}], "options": [opt([
    {"item": "A", "qty": 1, "list_price": "1"}])]}) == [
    "approval_rules[0]: approver is missing", "approval_rules[0]: max_pct is not a number ('x')"]

# 4. comparisons over the whole contract, and a warning when lengths differ
r = pe.run({"budget": 100000, "budget_basis": "contract", "options": [
    opt([{"item": "P", "qty": 10, "freq": "monthly", "list_price": "100"}], 12, "1y"),
    opt([{"item": "P", "qty": 10, "freq": "monthly", "list_price": "100", "discount_pct": "10"}], 36, "3y")]})
o2 = r["options"][1]
assert o2["delta_vs_first_option"] == "-1200.00" and o2["contract_delta_vs_first_option"] == "20400.00"
assert o2["vs_budget"] == "-67600.00" and o2["vs_budget_basis"] == "contract"
assert any("different contract lengths" in w for w in r["warnings"])

# 5. the command line prints errors as JSON and exits 1, no traceback
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
    json.dump(bad, f)
p = subprocess.run([sys.executable, os.path.join(HERE, "..", "scripts", "price_engine.py"), f.name],
                   capture_output=True, text=True)
os.unlink(f.name)
assert p.returncode == 1 and "Traceback" not in p.stderr and len(json.loads(p.stdout)["errors"]) == 5

# later start, last year, free months: 36 months, 100 a month at 12% off, the retainer of 900 a year from year two
r = pe.run({"approval_rules": [{"max_pct": 15, "approver": "Director"}, {"max_pct": None, "approver": "CEO"}], "options": [opt([
    {"item": "SOC", "qty": 1, "freq": "monthly", "list_price": "100", "discount_pct": "12"},
    {"item": "Retainer", "qty": 1, "freq": "annual", "list_price": "900", "from_year": 2}], term=36)]})["options"][0]
assert r["year_totals"] == ["1056.00", "1956.00", "1956.00"] and r["contract_total"] == "4968.00", r["year_totals"]
r = pe.run({"approval_rules": [{"max_pct": 15, "approver": "Director"}, {"max_pct": None, "approver": "CEO"}], "options": [opt([
    {"item": "SOC", "qty": 1, "freq": "monthly", "list_price": "100", "discount_pct": "10", "free_months": 2}])]})["options"][0]
assert r["contract_total"] == "900.00" and r["lines"][0]["effective_discount_pct"] == "25.00" and r["lines"][0]["approver_needed"] == "CEO", r["lines"][0]
r = pe.run({"options": [opt([  # 20% off in year one only
    {"item": "P", "qty": 1, "freq": "monthly", "list_price": "100", "discount_pct": "20", "to_year": 1},
    {"item": "P", "qty": 1, "freq": "monthly", "list_price": "100", "from_year": 2}], term=24)]})["options"][0]
assert r["year_totals"] == ["960.00", "1200.00"], r["year_totals"]
assert errors_of({"options": [opt([{"item": "x", "qty": 1, "freq": "monthly", "list_price": "1", "from_year": 2}])]})
assert errors_of({"options": [opt([{"item": "x", "qty": 1, "freq": "annual", "list_price": "1", "free_months": 1}])]})
assert errors_of({"options": [opt([{"item": "x", "qty": 1, "freq": "monthly", "list_price": "1", "free_months": 12}])]})

print("price_engine self-test OK")
