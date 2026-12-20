#!/usr/bin/env python3
"""Figures for a QBR or EBR from a usage or billing export. Standard library only.

Commands
  usage   monthly totals, by service (or any group column), month-on-month, top movers, the last
          quarter against the one before
  commit  spend against a commitment: consumed share against time elapsed, pace, a run-rate
          projection to the end date (labelled as a run rate, not a forecast) and the gap
  seats   licences bought against active users per month (for seat-based offers)

Input: CSV (comma or semicolon, detected), a header row. Amounts accept 1.234,56 / 1,234.56 / ₺ / $.
Months are YYYY-MM, or dates from which the month is taken (YYYY-MM-DD, DD.MM.YYYY, DD/MM/YYYY).
Mixed currencies are refused: one currency per call, or pass --currency to filter.

Examples
  qbr_metrics.py usage billing.csv --month ay --amount tutar --group servis --currency USD
  qbr_metrics.py commit billing.csv --month ay --amount tutar --commit 600000 --start 2026-04 \
      --end 2027-03 --as-of 2026-12 --credits kredi
  qbr_metrics.py seats seats.csv --month month --bought licences --active active_users
"""
import argparse, csv, io, json, re, sys
from collections import defaultdict


def num(s):
    if s is None:
        return None
    s = str(s).strip().replace("₺", "").replace("$", "").replace("€", "").replace("TL", "").replace(" ", "")
    if s in ("", "-"):
        return None
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()")
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".") if s.rfind(",") > s.rfind(".") else s.replace(",", "")
    elif "," in s:
        a, b = s.rsplit(",", 1)
        s = s.replace(",", "") if len(b) == 3 and a.replace("-", "").isdigit() else s.replace(",", ".")
    elif s.count(".") == 1:
        a, b = s.split(".")
        if len(b) == 3 and a.replace("-", "").isdigit() and len(a.replace("-", "")) <= 3:
            s = s.replace(".", "")
    elif s.count(".") > 1:
        s = s.replace(".", "")
    try:
        v = float(s)
    except ValueError:
        return None
    return -v if neg else v


def month(s):
    s = (s or "").strip()
    m = re.match(r"^(\d{4})-(\d{1,2})", s)
    if m:
        return f"{m.group(1)}-{int(m.group(2)):02d}"
    m = re.match(r"^(\d{1,2})[./](\d{1,2})[./](\d{4})", s)
    if m:
        return f"{m.group(3)}-{int(m.group(2)):02d}"
    return None


def read(path):
    raw = open(path, encoding="utf-8-sig").read()
    first = raw.splitlines()[0] if raw else ""
    delim = ";" if first.count(";") > first.count(",") else ","
    return list(csv.DictReader(io.StringIO(raw), delimiter=delim))


def mrange(a, b):
    y, m = map(int, a.split("-"))
    y2, m2 = map(int, b.split("-"))
    out = []
    while (y, m) <= (y2, m2):
        out.append(f"{y}-{m:02d}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def r2(x):
    return None if x is None else round(x, 2)


def pct(a, b):
    return None if not b else round(100.0 * a / b, 1)


def load(args):
    rows = read(args.file)
    cur = getattr(args, "currency_col", None)
    if cur:
        curs = {r.get(cur, "").strip() for r in rows if r.get(cur, "").strip()}
        if args.currency:
            rows = [r for r in rows if r.get(cur, "").strip() == args.currency]
        elif len(curs) > 1:
            sys.exit(f"mixed currencies {sorted(curs)}: pass --currency to pick one; never convert without a rate the user gives")
    bad, out = 0, []
    for r in rows:
        mo, v = month(r.get(args.month)), num(r.get(args.amount))
        if mo is None or v is None:
            bad += 1
            continue
        out.append((mo, v, r))
    return out, bad


def cmd_usage(args):
    data, bad = load(args)
    if not data:
        sys.exit("no usable rows")
    tot, grp = defaultdict(float), defaultdict(lambda: defaultdict(float))
    for mo, v, r in data:
        tot[mo] += v
        if args.group:
            grp[(r.get(args.group) or "(boş)").strip()][mo] += v
    months = mrange(min(tot), max(tot))
    series = [{"month": m, "total": r2(tot.get(m, 0.0))} for m in months]
    for i in range(1, len(series)):
        p = series[i - 1]["total"]
        series[i]["mom_pct"] = pct(series[i]["total"] - p, p)
    res = {"rows_used": len(data), "rows_skipped": bad, "months": months, "monthly": series,
           "missing_months": [m for m in months if m not in tot]}
    if len(months) >= 6:
        last, prev = months[-3:], months[-6:-3]
        a, b = sum(tot.get(m, 0) for m in last), sum(tot.get(m, 0) for m in prev)
        res["last_quarter"] = {"months": last, "total": r2(a), "previous_months": prev, "previous_total": r2(b),
                               "change_pct": pct(a - b, b)}
    if args.group:
        last, prev = months[-3:], months[-6:-3] if len(months) >= 6 else []
        g = []
        for k, s in grp.items():
            a, b = sum(s.get(m, 0) for m in last), sum(s.get(m, 0) for m in prev)
            g.append({"group": k, "total": r2(sum(s.values())), "last3": r2(a), "prev3": r2(b) if prev else None,
                      "change": r2(a - b) if prev else None, "change_pct": pct(a - b, b) if prev else None,
                      "share_last3_pct": pct(a, sum(tot.get(m, 0) for m in last))})
        g.sort(key=lambda x: -x["total"])
        res["by_group"] = g
        if prev:
            movers = sorted([x for x in g if x["change"] is not None], key=lambda x: -abs(x["change"]))
            res["top_movers"] = movers[:5]
    print(json.dumps(res, ensure_ascii=False, indent=2))


def cmd_commit(args):
    data, bad = load(args)
    months = mrange(args.start, args.end)
    elapsed = [m for m in months if m <= args.as_of]
    if not elapsed:
        sys.exit("--as-of is before --start")
    spend = defaultdict(float)
    for mo, v, r in data:
        if args.start <= mo <= args.as_of:
            spend[mo] += v
    credits = 0.0
    if args.credits:
        for mo, v, r in data:
            if args.start <= mo <= args.as_of:
                c = num(r.get(args.credits))
                credits += c or 0.0
    used = sum(spend.values())
    counted = used - credits if args.credits_reduce else used
    n = args.runrate_months
    recent = [spend.get(m, 0.0) for m in elapsed[-n:]]
    rr = sum(recent) / len(recent)
    left = len(months) - len(elapsed)
    projected = counted + rr * left
    res = {
        "commit": args.commit, "period": [args.start, args.end], "as_of": args.as_of,
        "months_total": len(months), "months_elapsed": len(elapsed), "months_left": left,
        "spend_to_date": r2(used), "credits_to_date": r2(credits) if args.credits else None,
        "counted_against_commit": r2(counted),
        "consumed_pct": pct(counted, args.commit), "time_elapsed_pct": pct(len(elapsed), len(months)),
        "pace": None, "monthly_needed_to_reach_commit": r2((args.commit - counted) / left) if left else None,
        "run_rate": {"months_used": elapsed[-n:], "monthly_average": r2(rr),
                     "projected_at_end": r2(projected), "gap_to_commit": r2(projected - args.commit),
                     "label": "run rate (last %d months carried forward), not a forecast" % len(recent)},
        "rows_skipped": bad, "missing_months": [m for m in elapsed if m not in spend],
    }
    ce, te = res["consumed_pct"], res["time_elapsed_pct"]
    res["pace"] = "behind" if ce < te - 5 else ("ahead" if ce > te + 5 else "on pace")
    print(json.dumps(res, ensure_ascii=False, indent=2))


def cmd_seats(args):
    rows = read(args.file)
    out = []
    for r in rows:
        mo, b, a = month(r.get(args.month)), num(r.get(args.bought)), num(r.get(args.active))
        if mo and b:
            out.append({"month": mo, "bought": b, "active": a, "active_pct": pct(a or 0, b), "idle": r2(b - (a or 0))})
    out.sort(key=lambda x: x["month"])
    print(json.dumps({"monthly": out}, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("usage", "commit"):
        p = sp.add_parser(name)
        p.add_argument("file")
        p.add_argument("--month", required=True)
        p.add_argument("--amount", required=True)
        p.add_argument("--currency-col", dest="currency_col")
        p.add_argument("--currency")
    sp.choices["usage"].add_argument("--group")
    c = sp.choices["commit"]
    c.add_argument("--commit", type=float, required=True)
    c.add_argument("--start", required=True)
    c.add_argument("--end", required=True)
    c.add_argument("--as-of", dest="as_of", required=True)
    c.add_argument("--credits", help="column of credits applied, if any")
    c.add_argument("--credits-reduce", action="store_true", help="credits do not count toward the commit")
    c.add_argument("--runrate-months", type=int, default=3)
    s = sp.add_parser("seats")
    s.add_argument("file")
    s.add_argument("--month", required=True)
    s.add_argument("--bought", required=True)
    s.add_argument("--active", required=True)
    a = ap.parse_args()
    {"usage": cmd_usage, "commit": cmd_commit, "seats": cmd_seats}[a.cmd](a)


if __name__ == "__main__":
    main()
