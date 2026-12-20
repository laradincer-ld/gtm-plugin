#!/usr/bin/env python3
"""Figures for a QBR or EBR from a usage or billing export. Standard library only.

Commands
  usage   monthly totals, by service (or any group column), month-on-month, top movers, the last
          quarter against the one before
  commit  spend against a commitment: consumed share against time elapsed, pace, a run-rate
          projection to the end date (labelled as a run rate, not a forecast) and the gap; with
          --shortfall-pct the shortfall billed under the contract's clause, with --size-months a
          run-rate sizing for the next term
  seats   licences bought against active users per month (for seat-based offers)

Input: CSV (comma or semicolon, detected), a header row. Amounts accept 1.234,56 / 1,234.56 / ₺ / $.
Months are YYYY-MM, or dates from which the month is taken (YYYY-MM-DD, DD.MM.YYYY, DD/MM/YYYY).
Mixed currencies are refused: one currency per call, or pass --currency to filter.
Partial months: the current month (today's date, or --today YYYY-MM-DD) is left out of every figure and listed
as partial_month_left_out; --include-partial keeps it, --to YYYY-MM cuts earlier. A half month read as a whole
one makes a false drop. Negative amounts (refunds, corrections) are counted and flagged, and a change against a
zero or negative base is not given as a percentage.

Examples
  qbr_metrics.py usage billing.csv --month ay --amount tutar --group servis --currency USD
  qbr_metrics.py usage billing.csv --month ay --amount tutar --filter servis=BigQuery --today 2026-12-20
  qbr_metrics.py commit billing.csv --month ay --amount tutar --commit 600000 --start 2026-04 \
      --end 2027-03 --as-of 2026-11 --today 2026-12-20 --credits kredi --shortfall-pct 50 --size-months 12
  qbr_metrics.py seats seats.csv --month month --bought licences --active active_users
"""
import argparse, csv, datetime, io, json, re, sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP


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
    return None if x is None else float(Decimal(repr(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def pct(a, b):
    return None if not b or b <= 0 else round(100.0 * a / b, 1)


def load(args):
    rows = read(args.file)
    for f in getattr(args, "filter", None) or []:
        col, _, val = f.partition("=")
        if not _:
            sys.exit(f"--filter takes column=value, got {f!r}")
        if rows and col not in rows[0]:
            sys.exit(f"--filter: no column {col!r} (columns: {', '.join(rows[0].keys())})")
        rows = [r for r in rows if (r.get(col) or "").strip() == val]
    cur = getattr(args, "currency_col", None)
    if cur:
        curs = {r.get(cur, "").strip() for r in rows if r.get(cur, "").strip()}
        if args.currency:
            rows = [r for r in rows if r.get(cur, "").strip() == args.currency]
        elif len(curs) > 1:
            sys.exit(f"mixed currencies {sorted(curs)}: pass --currency to pick one; never convert without a rate the user gives")
    cut = getattr(args, "to", None)
    today = getattr(args, "today", None)
    args.partial = None
    args.today_used = None
    if not getattr(args, "include_partial", False):
        d = datetime.date.fromisoformat(today) if today else datetime.date.today()
        args.partial = f"{d.year}-{d.month:02d}"
        args.today_used = d.isoformat() + ("" if today else " (system date; pass --today to set it)")
    bad, out, dropped, future, neg = 0, [], set(), set(), []
    for r in rows:
        mo, v = month(r.get(args.month)), num(r.get(args.amount))
        if mo is None or v is None:
            bad += 1
            continue
        if (cut and mo > cut) or (args.partial and mo == args.partial):
            dropped.add(mo)
            continue
        if args.partial and mo > args.partial:
            future.add(mo)
        if v < 0:
            neg.append((mo, v))
        out.append((mo, v, r))
    args.dropped = sorted(dropped)
    args.notes = {}
    if args.today_used:
        args.notes["today_used"] = args.today_used
    if args.dropped:
        args.notes["partial_month_left_out"] = args.dropped
    if future:
        args.notes["months_after_today"] = sorted(future)
        args.notes["months_after_today_note"] = "rows dated after today: check the export or pass --today"
    if neg:
        args.notes["negative_rows"] = {"rows": len(neg), "months": sorted({m for m, _ in neg}), "total": r2(sum(v for _, v in neg)),
                                       "note": "refunds or corrections: say what they are before reading a month's change; a change against a zero or negative base has no percentage"}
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
           "missing_months": [m for m in months if m not in tot], **args.notes}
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
    if args.partial and args.as_of == args.partial:
        sys.exit(f"--as-of {args.as_of} is the current, partial month ({args.partial}); use the last complete month")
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
    res.update(args.notes)

    if args.credits and not args.credits_reduce:
        res["credits_note"] = ("credits are counted toward the commitment; check in the contract whether they count, "
                               "and whether the amount column is before or after credits (run again with --credits-reduce to compare)")
    if args.shortfall_pct is not None:
        short = max(0.0, args.commit - projected)
        res["shortfall_at_end"] = {"shortfall": r2(short), "billed_pct": args.shortfall_pct,
                                   "billed": r2(short * args.shortfall_pct / 100.0),
                                   "label": "from the run-rate projection, not a forecast"}
    if args.size_months:
        res["sizing"] = {"months": args.size_months, "run_rate_total": r2(rr * args.size_months),
                         "label": "run rate x %d months: a sizing reference for the next term, not a forecast or a quote" % args.size_months}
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
        p.add_argument("--today", help="YYYY-MM-DD (default: the system date); the month it falls in is partial and left out")
        p.add_argument("--include-partial", action="store_true", help="keep the current, partial month")
        p.add_argument("--to", help="last month to include, YYYY-MM")
        p.add_argument("--filter", action="append", help="keep only rows where column=value (repeatable), e.g. --filter servis=BigQuery")
    sp.choices["usage"].add_argument("--group")
    c = sp.choices["commit"]
    c.add_argument("--commit", type=float, required=True)
    c.add_argument("--start", required=True)
    c.add_argument("--end", required=True)
    c.add_argument("--as-of", dest="as_of", required=True)
    c.add_argument("--credits", help="column of credits applied, if any")
    c.add_argument("--credits-reduce", action="store_true", help="credits do not count toward the commit")
    c.add_argument("--runrate-months", type=int, default=3)
    c.add_argument("--shortfall-pct", type=float, help="share of the unused commitment billed at the end, per the contract")
    c.add_argument("--size-months", type=int, help="months for a run-rate sizing of the next term")
    s = sp.add_parser("seats")
    s.add_argument("file")
    s.add_argument("--month", required=True)
    s.add_argument("--bought", required=True)
    s.add_argument("--active", required=True)
    a = ap.parse_args()
    {"usage": cmd_usage, "commit": cmd_commit, "seats": cmd_seats}[a.cmd](a)


if __name__ == "__main__":
    main()
