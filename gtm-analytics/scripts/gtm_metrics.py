#!/usr/bin/env python3
"""Deterministic GTM metrics for the gtm-analytics skill. Standard library only.

Every command prints JSON with the figures, the formula used and the rows it rests on,
so the report can quote numbers that a reader can recompute.

Commands
  flatten     CSV or XLSX -> a flat CSV from a grouped CRM report (finds the header row, drops subtotal
              and footer rows, fills grouped columns down)
  map         CSV  -> a new column from a fixed keyword table on another column (first match wins), with the
              table and the number of unmatched rows in the output
  profile     CSV  -> columns, fill rate, distinct values, numeric/date ranges, ID-like columns, days with
              unusually many rows (bulk closes)
  winloss     CSV  -> win rate per value of each --by column: n, won, rate, Wilson CI, lift, small-sample flag;
              --within COL repeats every table inside each value of COL against that group's own rate;
              --amount COL adds won amount, average won amount and share of won amount per value
  rule        CSV  -> the current ICP rule scored as a classifier: confusion matrix, FP/FN rates, per segment
  model       CSV  -> logistic regression with a held-out test set, only when the data is large enough; columns
              filled far more often in won than in lost deals (or the reverse) are left out as likely leaks,
              and each feature's own test AUC is reported so the model can be compared with the best single one

Shared options on winloss, rule, model and velocity: --dedupe [COL] drops repeated rows (same COL value, or
identical rows), --exclude COL=VALUE (repeatable) leaves rows out, e.g. a bulk-close day.
  velocity    CSV  -> pipeline velocity per segment and currency (never mixes currencies)
  attribution touches.csv deals.csv [--costs costs.csv] -> first, last, linear, position-based credit; ROI per campaign
  efficiency  numbers on the command line -> CAC, CAC payback, magic number, with the formula
"""
import argparse
import csv
import io
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime


# ---------- reading ----------

def read_csv(path):
    raw = open(path, encoding="utf-8-sig").read()
    try:
        dialect = csv.Sniffer().sniff(raw[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    rows = list(csv.DictReader(io.StringIO(raw), dialect=dialect))
    return [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in rows]


def num(v):
    """Parse 1234.5, 1,234.5, 1.234,5, 1234,5, ₺12.500 and $1,234; None when empty or not a number.
    A single separator followed by exactly three digits is read as a thousands separator (12.500 and 12,500 are 12500)."""
    if v is None:
        return None
    s = re.sub(r"[^\d,.\-]", "", str(v))
    if s in ("", "-", ".", ","):
        return None
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        head, _, tail = s.rpartition(",")
        s = s.replace(",", "") if len(tail) == 3 and head else s.replace(",", ".")
    elif s.count(".") > 1:
        s = s.replace(".", "")
    elif "." in s:
        head, _, tail = s.partition(".")
        if len(tail) == 3 and head.lstrip("-") not in ("", "0"):
            s = s.replace(".", "")  # 12.500 is twelve thousand five hundred (Turkish thousands separator)
    try:
        return float(s)
    except ValueError:
        return None


NUMBER_RE = re.compile(r"^\s*[-+]?\s*(?:[₺$€£]\s*)?[\d.,]+\s*(?:%|TL|TRY|USD|EUR|GBP|₺|\$|€|£)?\s*$", re.I)


def looks_number(v):
    """True only for values written as numbers: an ID such as D0001 or an e-mail is text."""
    return bool(NUMBER_RE.match(str(v or ""))) and num(v) is not None


def day(v):
    v = (v or "").strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d", "%m/%d/%Y", "%Y-%m-%d %H:%M:%S", "%d.%m.%Y %H:%M"):
        try:
            return datetime.strptime(v, fmt).date()
        except ValueError:
            pass
    return None


def split(v):
    return [x.strip() for x in v.split(",") if x.strip()] if v else []


def outcome_of(row, col, won, lost):
    v = row.get(col, "")
    if v in won:
        return 1
    if v in lost:
        return 0
    return None  # open, or a value that is neither


# ---------- statistics ----------

Z = {0.90: 1.6449, 0.95: 1.96, 0.99: 2.5758}


def wilson(k, n, conf=0.95):
    if n == 0:
        return (None, None)
    z = Z.get(conf, 1.96)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def r4(x):
    return None if x is None else round(x, 4)


def auc(scores, labels):
    pos = [s for s, y in zip(scores, labels) if y == 1]
    neg = [s for s, y in zip(scores, labels) if y == 0]
    if not pos or not neg:
        return None
    wins = 0.0
    for p in pos:
        for q in neg:
            wins += 1.0 if p > q else 0.5 if p == q else 0.0
    return wins / (len(pos) * len(neg))


def solve(a, b):
    """Gaussian elimination with partial pivoting; a is n x n, b is n."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        if abs(m[p][c]) < 1e-12:
            raise ValueError("singular")
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                for k in range(c, n + 1):
                    m[r][k] -= f * m[c][k]
    return [m[i][n] / m[i][i] for i in range(n)]


def logit_fit(x, y, ridge=1.0, iters=50):
    """Logistic regression by Newton-Raphson (IRLS) with a small L2 penalty (not on the intercept)."""
    p = len(x[0])
    w = [0.0] * p
    for _ in range(iters):
        g = [0.0] * p
        h = [[0.0] * p for _ in range(p)]
        for xi, yi in zip(x, y):
            z = sum(a * b for a, b in zip(w, xi))
            mu = 1 / (1 + math.exp(-max(-30, min(30, z))))
            for j in range(p):
                g[j] += (yi - mu) * xi[j]
                for k in range(p):
                    h[j][k] += mu * (1 - mu) * xi[j] * xi[k]
        for j in range(1, p):
            g[j] -= ridge * w[j]
            h[j][j] += ridge
        step = solve(h, g)
        w = [a + b for a, b in zip(w, step)]
        if max(abs(s) for s in step) < 1e-8:
            break
    return w


def predict(w, xi):
    z = sum(a * b for a, b in zip(w, xi))
    return 1 / (1 + math.exp(-max(-30, min(30, z))))


# ---------- commands ----------

SUBTOTAL_RE = re.compile(r"^\s*(sub ?totals?|totals?|grand totals?|ara ?toplam|genel toplam|toplam|count|sayı|sayım|sum|average|ortalama|record count)\b", re.I)
FOOTER_RE = re.compile(r"(confidential information|copyright|generated by|filtered by|salesforce\.com, inc|gizli bilgi)", re.I)


def read_grid(path, sheet=None):
    if path.lower().endswith((".xlsx", ".xlsm")):
        try:
            import openpyxl  # optional; only for .xlsx
        except ImportError:
            sys.exit("reading .xlsx needs openpyxl (pip install openpyxl), or save the sheet as CSV first")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        grid = []
        for row in ws.iter_rows(values_only=True):
            cells = []
            for v in row:
                if v is None:
                    cells.append("")
                elif isinstance(v, datetime):
                    cells.append(v.date().isoformat() if v.time() == datetime.min.time() else v.isoformat(sep=" "))
                elif isinstance(v, date):
                    cells.append(v.isoformat())
                else:
                    cells.append(str(v).strip())
            grid.append(cells)
        return grid
    raw = open(path, encoding="utf-8-sig").read()
    try:
        dialect = csv.Sniffer().sniff(raw[:5000], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    return [[c.strip() for c in row] for row in csv.reader(io.StringIO(raw), dialect)]


def cmd_flatten(a):
    grid = read_grid(a.file, a.sheet)
    if a.header_row:
        h = a.header_row - 1
    else:
        best, h = -1, 0
        for i, row in enumerate(grid[:40]):
            texts = sum(1 for c in row if c and not looks_number(c) and day(c) is None)
            if texts > best and texts >= 3:
                best, h = texts, i
    header = grid[h]
    width = max(len(r) for r in grid[h:]) if grid[h:] else len(header)
    header = header + [""] * (width - len(header))
    body, subtotals, footer = [], 0, 0
    for row in grid[h + 1:]:
        row = row + [""] * (width - len(row))
        filled = [c for c in row if c]
        if not filled:
            continue
        if any(SUBTOTAL_RE.match(c) for c in filled):
            subtotals += 1
            continue
        if len(filled) <= 2 and any(FOOTER_RE.search(c) for c in filled):
            footer += 1
            continue
        body.append(row)
    keep_cols = [j for j in range(width) if header[j] or any(r[j] for r in body)]
    dropped_cols = [j for j in range(width) if j not in keep_cols]
    names = []
    for j in keep_cols:
        n = header[j] or f"column_{j + 1}"
        while n in names:
            n += "_2"
        names.append(n)
    rows = [[r[j] for j in keep_cols] for r in body]
    fill_rate = {n: (sum(1 for r in rows if r[i]) / len(rows) if rows else 0) for i, n in enumerate(names)}
    if a.fill:
        fill = [c for c in split(a.fill) if c in names]
        missing = [c for c in split(a.fill) if c not in names]
        if missing:
            sys.exit(f"--fill: no column(s) {missing}; columns: {names}")
    else:
        fill = []
        for n in names:  # grouped columns sit on the left, before the first fully filled column
            if fill_rate[n] >= 0.99:
                break
            if 0 < fill_rate[n] < 0.9:
                fill.append(n)
    idx = [names.index(c) for c in fill]
    last = {i: "" for i in idx}
    for r in rows:
        for i in idx:
            if r[i]:
                last[i] = r[i]
            else:
                r[i] = last[i]
    out = a.out or re.sub(r"\.(csv|xlsx|xlsm|txt)$", "", a.file, flags=re.I) + "-flat.csv"
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(names)
        w.writerows(rows)
    return {"out": out, "header_row": h + 1, "columns": names, "rows_out": len(rows),
            "dropped_subtotal_rows": subtotals, "dropped_footer_rows": footer,
            "dropped_empty_columns": len(dropped_cols), "filled_down": fill,
            "check": "open the flat file and compare a few groups with the report before using it; pass --header-row or --fill when the guess is wrong"}


def cmd_map(a):
    rows = read_csv(a.csv)
    if rows and a.source not in rows[0]:
        sys.exit(f"--from: no column {a.source!r}")
    rules = []
    for part in a.rules.split(","):
        k, eq, v = part.partition("=")
        if not eq or not k.strip():
            sys.exit(f"--rules takes keyword=value pairs separated by commas, got {part!r}")
        rules.append((k.strip().lower(), v.strip()))
    counts, unmatched = Counter(), []
    for r in rows:
        text = (r.get(a.source, "") or "").lower()
        hit = next((v for k, v in rules if k in text), a.default)
        r[a.target] = hit
        counts[hit] += 1
        if hit == a.default:
            unmatched.append(r.get(a.source, ""))
    out = a.out or re.sub(r"\.csv$", "", a.csv, flags=re.I) + "-mapped.csv"
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return {"out": out, "column": a.target, "from": a.source, "rules": [f"{k} -> {v}" for k, v in rules],
            "counts": dict(counts.most_common()), "unmatched": len(unmatched),
            "unmatched_examples": [x for x, _ in Counter(unmatched).most_common(10)],
            "note": "write the keyword table before looking at outcomes; unmatched rows stay their own group; put this output in the report's appendix"}


def cmd_profile(a):
    rows = read_csv(a.csv)
    cols = list(rows[0].keys()) if rows else []
    out = {"rows": len(rows), "columns": []}
    for c in cols:
        vals = [r[c] for r in rows if r.get(c, "") != ""]
        dates = [day(v) for v in vals]
        info = {"column": c, "filled": len(vals), "fill_rate": r4(len(vals) / len(rows)) if rows else None,
                "distinct": len(set(vals))}
        if vals and all(d is not None for d in dates):
            info.update(kind="date", min=str(min(dates)), max=str(max(dates)))
            per_day = Counter(dates)
            counts = sorted(per_day.values())
            med = counts[len(counts) // 2]
            limit = max(10, 5 * med)
            info["busiest_days"] = [[str(d), n] for d, n in per_day.most_common(5)]
            spikes = sorted((d, n) for d, n in per_day.items() if n >= limit)
            if spikes:
                spike_rows = []
                for d, n in spikes:
                    item = {"day": str(d), "rows": n}
                    if a.outcome:
                        lost = set(split(a.lost)) if a.lost else set()
                        st = Counter(r.get(a.outcome, "") for r in rows if day(r.get(c, "")) == d)
                        item["outcomes"] = dict(st.most_common())
                        if lost:
                            item["lost"] = sum(v for k, v in st.items() if k in lost)
                    spike_rows.append(item)
                info["spike_days"] = spike_rows
                info["spike_rule"] = f"a day with at least max(10, 5 x the median rows per day = {med}) rows; on a close-date column often a pipeline clean-up"
        elif vals and all(looks_number(v) for v in vals):
            nums = [num(v) for v in vals]
            info.update(kind="number", min=min(nums), max=max(nums))
        else:
            info.update(kind="text", top=Counter(vals).most_common(8))
            if len(vals) > 1 and len(set(vals)) == len(vals):
                info["looks_like_id"] = True
        out["columns"].append(info)
    dup_key = a.key
    if dup_key:
        cnt = Counter(r.get(dup_key, "") for r in rows)
        out["duplicates_on_" + dup_key] = {k: v for k, v in cnt.items() if v > 1 and k}
    return out


def prepare(rows, a):
    """--exclude and --dedupe, shared by every command that reads deals. Returns rows and a note."""
    note = {}
    for spec in getattr(a, "exclude", None) or []:
        col, eq, val = spec.partition("=")
        if not eq:
            sys.exit(f"--exclude takes COL=VALUE, got {spec!r}")
        if rows and col not in rows[0]:
            sys.exit(f"--exclude: no column {col!r}")
        dv = day(val)
        keep = [r for r in rows if not ((dv is not None and day(r.get(col, "")) == dv) or (r.get(col, "") or "").strip() == val)]
        note.setdefault("excluded", []).append({"rule": spec, "rows": len(rows) - len(keep)})
        rows = keep
    dd = getattr(a, "dedupe", None)
    if dd:
        if dd != "__row__" and rows and dd not in rows[0]:
            sys.exit(f"--dedupe: no column {dd!r}")
        seen, keep = set(), []
        for r in rows:
            k = tuple(sorted((c, v) for c, v in r.items() if not c.startswith("_"))) if dd == "__row__" else r.get(dd, "")
            if dd != "__row__" and not k:
                keep.append(r)
                continue
            if k in seen:
                continue
            seen.add(k)
            keep.append(r)
        note["duplicates_dropped"] = {"key": "identical rows" if dd == "__row__" else dd, "rows": len(rows) - len(keep)}
        rows = keep
    return rows, note


def closed_rows(a):
    rows, a._prep = prepare(read_csv(a.csv), a)
    won, lost = set(split(a.won)), set(split(a.lost))
    out, skipped = [], Counter()
    for r in rows:
        y = outcome_of(r, a.outcome, won, lost)
        if y is None:
            skipped[r.get(a.outcome, "")] += 1
            continue
        r["_y"] = y
        out.append(r)
    return out, dict(skipped)


def band(v, edges):
    x = num(v)
    if x is None:
        return "(boş)"
    lo = None
    for e in edges:
        if x < e:
            return f"{'' if lo is None else int(lo)}-{int(e) - 1}" if lo is not None else f"<{int(e)}"
        lo = e
    return f"{int(edges[-1])}+"


def fill_gaps(rows, cols, gap=0.4):
    """Columns filled much more often in won than in lost deals (or the reverse): likely filled during or after
    the deal (a discount, an amount required only after a stage). Returns [{column, fill_won, fill_lost, gap}]."""
    won = [r for r in rows if r["_y"] == 1]
    lost = [r for r in rows if r["_y"] == 0]
    out = []
    if not won or not lost:
        return out
    for c in cols:
        fw = sum(1 for r in won if (r.get(c, "") or "").strip()) / len(won)
        fl = sum(1 for r in lost if (r.get(c, "") or "").strip()) / len(lost)
        if abs(fw - fl) >= gap:
            out.append({"column": c, "fill_won": r4(fw), "fill_lost": r4(fl), "gap": r4(abs(fw - fl))})
    return out


def winloss_tables(rows, cols, edges, base, a):
    tables = {}
    amt_col = getattr(a, "amount", None)
    won_total = sum((num(r.get(amt_col, "")) or 0.0) for r in rows if r["_y"] == 1) if amt_col else None
    for col in cols:
        groups = defaultdict(lambda: [0, 0])
        for r in rows:
            key = band(r.get(col, ""), edges[col]) if col in edges else (r.get(col, "") or "(boş)")
            groups[key][0] += 1
            groups[key][1] += r["_y"]
        table = []
        for key, (gn, gk) in sorted(groups.items(), key=lambda t: -t[1][0]):
            glo, ghi = wilson(gk, gn, a.conf)
            rate = gk / gn
            item = {"value": key, "n": gn, "won": gk, "rate": r4(rate), "ci": [r4(glo), r4(ghi)],
                    "lift": r4(rate / base) if base else None,
                    "small_sample": gn < a.min_n,
                    "ci_excludes_base": (glo > base or ghi < base) if base is not None else None}
            if amt_col:
                vals = [num(r.get(amt_col, "")) for r in rows if r["_y"] == 1 and
                        (band(r.get(col, ""), edges[col]) if col in edges else (r.get(col, "") or "(boş)")) == key]
                vals = [v for v in vals if v is not None]
                tot = sum(vals)
                item.update(won_amount=round(tot, 2), avg_won_amount=round(tot / len(vals), 2) if vals else None,
                            won_without_amount=gk - len(vals),
                            share_of_won_amount=r4(tot / won_total) if won_total else None)
            table.append(item)
        tables[col] = table
    return tables


def cmd_winloss(a):
    rows, skipped = closed_rows(a)
    n = len(rows)
    k = sum(r["_y"] for r in rows)
    base = k / n if n else None
    lo, hi = wilson(k, n, a.conf)
    out = {"closed": n, "won": k, "base_rate": r4(base), "base_ci": [r4(lo), r4(hi)], "conf": a.conf,
           "min_n": a.min_n, "not_closed_skipped": skipped,
           "formula": "rate = won / closed; CI = Wilson score interval; lift = rate / base_rate", "tables": {}}
    edges = {}
    for spec in split(a.bands):
        col, _, e = spec.partition(":")
        edges[col] = [float(x) for x in e.split("|") if x]
    out["tables"] = winloss_tables(rows, split(a.by), edges, base, a)
    out.update(a._prep)
    gaps = fill_gaps(rows, split(a.by))
    if gaps:
        out["fill_gap_warning"] = {"columns": gaps, "reading": "filled far more often in one outcome than the other: probably filled during or after the deal, so it describes the outcome rather than explaining it"}
    if a.within:
        inner = {}
        groups = defaultdict(list)
        for r in rows:
            groups[r.get(a.within, "") or "(boş)"].append(r)
        for g, gr in sorted(groups.items(), key=lambda t: -len(t[1])):
            gk, gn = sum(r["_y"] for r in gr), len(gr)
            gb = gk / gn
            glo, ghi = wilson(gk, gn, a.conf)
            inner[g] = {"closed": gn, "won": gk, "base_rate": r4(gb), "base_ci": [r4(glo), r4(ghi)], "small_sample": gn < a.min_n,
                        "tables": winloss_tables(gr, [c for c in split(a.by) if c != a.within], edges, gb, a)}
        out["within"] = {"column": a.within, "reading": "each group's breakdown is read against that group's own rate; an effect that holds overall but not inside the groups came from the mix", "groups": inner}
    return out


def parse_rule(text):
    """'sector in [Üretim, Lojistik] and employees >= 200' -> list of (col, op, value)."""
    conds = []
    for part in re.split(r"\s+(?:and|ve)\s+", text.strip(), flags=re.I):
        m = re.match(r"^\s*(.+?)\s+(in|not in)\s+\[(.*)\]\s*$", part, re.I)
        if m:
            conds.append((m.group(1).strip(), m.group(2).lower(), [x.strip() for x in m.group(3).split(",") if x.strip()]))
            continue
        m = re.match(r"^\s*(.+?)\s*(>=|<=|==|!=|>|<)\s*(.+?)\s*$", part)
        if not m:
            raise SystemExit(json.dumps({"errors": [f"cannot read rule part: {part}"]}))
        conds.append((m.group(1).strip(), m.group(2), m.group(3).strip().strip("'\"")))
    return conds


def rule_match(row, conds):
    for col, op, val in conds:
        v = row.get(col, "")
        if op == "in":
            if v not in val:
                return False
        elif op == "not in":
            if v in val:
                return False
        else:
            x, y = num(v), num(val)
            if x is not None and y is not None:
                ok = {">=": x >= y, "<=": x <= y, ">": x > y, "<": x < y, "==": x == y, "!=": x != y}[op]
            else:
                ok = (v == val) if op == "==" else (v != val) if op == "!=" else False
            if not ok:
                return False
    return True


def confusion(pairs):
    tp = sum(1 for p, y in pairs if p and y)
    fp = sum(1 for p, y in pairs if p and not y)
    fn = sum(1 for p, y in pairs if not p and y)
    tn = sum(1 for p, y in pairs if not p and not y)
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "false_positive_rate": r4(fp / (fp + tn)) if fp + tn else None,
            "false_negative_rate": r4(fn / (fn + tp)) if fn + tp else None,
            "precision": r4(tp / (tp + fp)) if tp + fp else None,
            "recall": r4(tp / (tp + fn)) if tp + fn else None,
            "n": len(pairs)}


def cmd_rule(a):
    rows, skipped = closed_rows(a)
    conds = parse_rule(a.rule)
    pairs = [(rule_match(r, conds), r["_y"]) for r in rows]
    out = {"rule": a.rule, "overall": confusion(pairs), "not_closed_skipped": skipped, **a._prep,
           "reading": "positive = matches the rule (predicted fit); actual = won. FP rate = lost deals the rule calls fit / all lost; FN rate = won deals the rule misses / all won.",
           "by_segment": {}}
    if a.segment:
        seg = defaultdict(list)
        for r, pr in zip(rows, pairs):
            seg[r.get(a.segment, "") or "(boş)"].append(pr)
        out["by_segment"] = {k: dict(confusion(v), small_sample=len(v) < a.min_n) for k, v in sorted(seg.items(), key=lambda t: -len(t[1]))}
    return out


def design(rows, feats, levels=None, stats=None):
    """One-hot for text columns (first level dropped), standardised numbers. Returns matrix and column names."""
    if levels is None:
        levels, stats = {}, {}
        for f in feats:
            vals = [r.get(f, "") for r in rows]
            if all(looks_number(v) for v in vals if v != "") and any(v != "" for v in vals):
                xs = [num(v) for v in vals if num(v) is not None]
                mu = sum(xs) / len(xs)
                sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / max(1, len(xs) - 1)) or 1.0
                stats[f] = (mu, sd)
            else:
                cnt = Counter(v or "(boş)" for v in vals)
                levels[f] = [k for k, _ in cnt.most_common()][1:]  # most common level is the reference
    names, x = ["(intercept)"], []
    for f in feats:
        if f in stats:
            names.append(f + " (z)")
        else:
            names += [f"{f}={lv}" for lv in levels[f]]
    for r in rows:
        xi = [1.0]
        for f in feats:
            if f in stats:
                v = num(r.get(f, ""))
                xi.append(0.0 if v is None else (v - stats[f][0]) / stats[f][1])
            else:
                v = r.get(f, "") or "(boş)"
                xi += [1.0 if v == lv else 0.0 for lv in levels[f]]
        x.append(xi)
    return x, names, levels, stats


def cmd_model(a):
    rows, skipped = closed_rows(a)
    feats = split(a.features)
    leak = [f for f in feats if f in set(split(a.leaky))]
    if leak:
        return {"refused": True, "reason": f"columns known only after the outcome cannot predict it: {leak}"}
    suspects = [g for g in fill_gaps(rows, feats) if g["column"] not in set(split(a.keep))]
    if suspects:
        feats = [f for f in feats if f not in {g["column"] for g in suspects}]
        if not feats:
            return {"refused": True, "reason": "every feature looks filled during or after the deal", "excluded_suspected_leaks": suspects}
    x_all, names, levels, stats = design(rows, feats)
    params = len(names) - 1
    events = min(sum(r["_y"] for r in rows), len(rows) - sum(r["_y"] for r in rows))
    if len(rows) < a.min_rows or events < a.epv * params:
        return {"refused": True, "closed": len(rows), "parameters": params, "events_smaller_class": events,
                "reason": f"too little data for a model: need at least {a.min_rows} closed deals and {a.epv} events of the smaller class per parameter ({a.epv * params}); use the win-rate tables instead"}
    rnd = random.Random(a.seed)
    idx = {0: [], 1: []}
    for i, r in enumerate(rows):
        idx[r["_y"]].append(i)
    test = set()
    for cls in (0, 1):
        rnd.shuffle(idx[cls])
        test.update(idx[cls][: int(round(len(idx[cls]) * a.test_share))])
    train = [i for i in range(len(rows)) if i not in test]
    tr_rows = [rows[i] for i in train]
    x_tr, names, levels, stats = design(tr_rows, feats)
    y_tr = [r["_y"] for r in tr_rows]
    w = logit_fit(x_tr, y_tr, ridge=a.ridge)
    te_rows = [rows[i] for i in sorted(test)]
    x_te, _, _, _ = design(te_rows, feats, levels, stats)
    y_te = [r["_y"] for r in te_rows]
    p_te = [predict(w, xi) for xi in x_te]
    thr = sum(y_tr) / len(y_tr) if a.threshold == "base" else float(a.threshold)
    pairs = [(p >= thr, y) for p, y in zip(p_te, y_te)]
    singles = []
    for f in feats:
        xs_tr, _, lv, st = design(tr_rows, [f])
        ws = logit_fit(xs_tr, y_tr, ridge=a.ridge)
        xs_te, _, _, _ = design(te_rows, [f], lv, st)
        singles.append({"feature": f, "test_auc": r4(auc([predict(ws, xi) for xi in xs_te], y_te))})
    singles.sort(key=lambda s: -(s["test_auc"] or 0))
    out = {"refused": False, "closed": len(rows), "train": len(train), "test": len(test), "seed": a.seed,
           "single_feature_test_auc": singles,
           "threshold": r4(thr), "test_auc": r4(auc(p_te, y_te)), "test_confusion": confusion(pairs),
           "coefficients": [{"term": n, "coef": r4(c), "odds_ratio": r4(math.exp(c))} for n, c in zip(names, w)],
           "note": "Coefficients are associations in past closed deals, not causes. Reference level of each text column = its most common value."}
    best = singles[0]["test_auc"] if singles else None
    out["beats_best_single"] = bool(best is not None and out["test_auc"] is not None and out["test_auc"] > best + 0.01)
    out["beats_best_single_rule"] = "the model is used only if its test AUC is above the best single feature's by more than 0.01"
    if suspects:
        out["excluded_suspected_leaks"] = suspects
    out.update(a._prep)
    if a.segment:
        seg = defaultdict(list)
        for r, pr in zip(te_rows, pairs):
            seg[r.get(a.segment, "") or "(boş)"].append(pr)
        out["test_by_segment"] = {k: dict(confusion(v), small_sample=len(v) < a.min_n) for k, v in seg.items()}
    return out


def cmd_velocity(a):
    rows, prep = prepare(read_csv(a.csv), a)
    won, lost, open_ = set(split(a.won)), set(split(a.lost)), set(split(a.open))
    groups = defaultdict(lambda: {"open": 0, "open_amount": 0.0, "won": 0, "lost": 0, "won_amount": 0.0, "cycle_days": [], "missing_close": 0, "open_rows": []})
    as_of = day(a.as_of) if a.as_of else date.today()
    unknown = Counter()
    for r in rows:
        seg = r.get(a.by, "") or "(boş)" if a.by else "(tümü)"
        cur = r.get(a.currency, "") or "(para birimi yok)" if a.currency else "(tek)"
        g = groups[(seg, cur)]
        st = r.get(a.outcome, "")
        amt = num(r.get(a.amount, ""))
        if st in open_:
            g["open"] += 1
            g["open_amount"] += amt or 0.0
            g["open_rows"].append((r.get(a.id, "") if a.id else "", day(r.get(a.created, ""))))
        elif st in won or st in lost:
            g["won" if st in won else "lost"] += 1
            if st in won:
                g["won_amount"] += amt or 0.0
                c, d = day(r.get(a.created, "")), day(r.get(a.closed, ""))
                if c and d and d >= c:
                    g["cycle_days"].append((d - c).days)
                else:
                    g["missing_close"] += 1
        else:
            unknown[st] += 1
    table = []
    for (seg, cur), g in sorted(groups.items()):
        closed = g["won"] + g["lost"]
        wr = g["won"] / closed if closed else None
        size = g["won_amount"] / g["won"] if g["won"] else None
        cyc = sum(g["cycle_days"]) / len(g["cycle_days"]) if g["cycle_days"] else None
        vel = g["open"] * wr * size / cyc if (wr is not None and size and cyc) else None
        stale = [i for i, c in g["open_rows"] if cyc and c and (as_of - c).days > 2 * cyc]
        table.append({"segment": seg, "currency": cur, "open": g["open"], "open_amount": round(g["open_amount"], 2),
                      "closed": closed, "win_rate": r4(wr), "avg_won_size": None if size is None else round(size, 2),
                      "avg_cycle_days_won": None if cyc is None else round(cyc, 1), "cycle_sample": len(g["cycle_days"]),
                      "won_without_dates": g["missing_close"],
                      "velocity_per_day": None if vel is None else round(vel, 2),
                      "velocity_per_30_days": None if vel is None else round(vel * 30, 2),
                      "stale_open": len(stale), "stale_ids": stale[:20],
                      "small_sample": closed < a.min_n})
    return {"formula": "velocity = open deals x win rate (closed) x average won size / average won cycle (days); per currency, never summed across currencies; stale = open deals older than twice the group's average won cycle on the as-of date",
            "as_of": str(as_of), **prep,
            "table": table, "unknown_status_values": dict(unknown)}


def cmd_attribution(a):
    touches = read_csv(a.touches)
    deals = read_csv(a.deals)
    by_acc = defaultdict(list)
    for t in touches:
        d = day(t.get(a.touch_date, ""))
        if d:
            by_acc[t.get(a.account, "")].append((d, t.get(a.campaign, "")))
    models = ("first", "last", "linear", "position")
    credit = {m: defaultdict(float) for m in models}
    deals_touched = {m: defaultdict(float) for m in models}
    no_touch, used = [], 0
    currencies = set()
    for dl in deals:
        amt = num(dl.get(a.deal_amount, "")) or 0.0
        if a.deal_currency:
            currencies.add(dl.get(a.deal_currency, ""))
        close = day(dl.get(a.deal_date, ""))
        path = sorted(x for x in by_acc.get(dl.get(a.account, ""), []) if close is None or x[0] <= close)
        if not path:
            no_touch.append(dl.get(a.account, ""))
            continue
        used += 1
        camps = [c for _, c in path]
        n = len(camps)
        shares = {"first": {camps[0]: 1.0}, "last": {camps[-1]: 1.0}}
        lin = defaultdict(float)
        for c in camps:
            lin[c] += 1.0 / n
        shares["linear"] = lin
        pos = defaultdict(float)
        if n == 1:
            pos[camps[0]] = 1.0
        elif n == 2:
            pos[camps[0]] += 0.5
            pos[camps[1]] += 0.5
        else:
            pos[camps[0]] += 0.4
            pos[camps[-1]] += 0.4
            for c in camps[1:-1]:
                pos[c] += 0.2 / (n - 2)
        shares["position"] = pos
        for m in models:
            for c, s in shares[m].items():
                credit[m][c] += s * amt
                deals_touched[m][c] += s
    if len(currencies) > 1:
        return {"errors": [f"deals are in more than one currency {sorted(currencies)}; run once per currency"]}
    costs = {}
    if a.costs:
        for r in read_csv(a.costs):
            costs[r.get(a.campaign, "")] = num(r.get(a.cost, ""))
    camps = sorted(set(c for m in models for c in credit[m]) | set(costs))
    table = []
    for c in camps:
        row = {"campaign": c, "cost": costs.get(c)}
        for m in models:
            rev = credit[m].get(c, 0.0)
            row[m] = round(rev, 2)
            row[m + "_deals"] = round(deals_touched[m].get(c, 0.0), 2)
            cost = costs.get(c)
            row[m + "_roi"] = r4((rev - cost) / cost) if cost else None
        table.append(row)
    return {"deals": len(deals), "deals_with_touches": used, "deals_without_touches": no_touch,
            "formula": "first/last = all credit to that touch; linear = equal split; position = 40% first, 40% last, 20% shared by the middle (50/50 when two touches); only touches on or before the close date; ROI = (attributed revenue - cost) / cost",
            "table": table}


def cmd_efficiency(a):
    out, notes = {}, []
    if a.sm_spend is not None and a.new_customers:
        out["cac"] = round(a.sm_spend / a.new_customers, 2)
        notes.append("CAC = sales and marketing spend in the period / new customers in the period")
    if a.sm_spend is not None and a.new_arr:
        if a.gross_margin is not None:
            out["cac_payback_months"] = round(a.sm_spend / (a.new_arr / 12 * a.gross_margin), 1)
            notes.append("CAC payback (months) = S&M spend / (new ARR / 12 x gross margin)")
        else:
            out["cac_payback_months_without_margin"] = round(a.sm_spend / (a.new_arr / 12), 1)
            notes.append("No gross margin given: payback shown on revenue, not on gross profit; it is shorter than the real payback")
    if a.net_new_arr is not None and a.prior_sm_spend:
        out["magic_number"] = round(a.net_new_arr / a.prior_sm_spend, 2)
        notes.append("Magic number = net new ARR in the quarter / S&M spend in the previous quarter (ARR variant; the revenue variant is quarterly revenue change x 4 / previous quarter S&M)")
    if not out:
        return {"errors": ["give --sm-spend with --new-customers or --new-arr, or --net-new-arr with --prior-sm-spend"]}
    out["formulas"] = notes
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def closed_args(p):
        p.add_argument("csv")
        p.add_argument("--outcome", required=True, help="column holding the stage or result")
        p.add_argument("--won", required=True, help="comma-separated values that mean won")
        p.add_argument("--lost", required=True, help="comma-separated values that mean lost")
        p.add_argument("--min-n", type=int, default=10)
        prep_args(p)

    def prep_args(p):
        p.add_argument("--dedupe", nargs="?", const="__row__", help="drop repeated rows: same value in this column (e.g. the deal ID), or identical rows when no column is given")
        p.add_argument("--exclude", action="append", help="leave out rows where COL=VALUE (repeatable); dates match in any format, e.g. --exclude 'Close Date=2026-06-30'")

    p = sub.add_parser("flatten"); p.add_argument("file"); p.add_argument("--out"); p.add_argument("--sheet")
    p.add_argument("--header-row", type=int, help="1-based row holding the column names (default: guessed)")
    p.add_argument("--fill", help="columns to fill down (default: grouped columns on the left)")
    p = sub.add_parser("map"); p.add_argument("csv"); p.add_argument("--from", dest="source", required=True, help="column to read, e.g. 'Opportunity Name'")
    p.add_argument("--to", dest="target", required=True, help="new column name"); p.add_argument("--rules", required=True, help="keyword=value,... first match wins, case-insensitive")
    p.add_argument("--default", default="(eşleşmedi)"); p.add_argument("--out")
    p = sub.add_parser("profile"); p.add_argument("csv"); p.add_argument("--key", help="column to check for duplicates")
    p.add_argument("--outcome", help="with --lost: show outcomes on spike days"); p.add_argument("--lost")
    p = sub.add_parser("winloss"); closed_args(p)
    p.add_argument("--by", required=True); p.add_argument("--bands", help="col:edge|edge,... e.g. calisan:50|200|1000")
    p.add_argument("--conf", type=float, default=0.95)
    p.add_argument("--within", help="repeat every table inside each value of this column (segment-mix check)")
    p.add_argument("--amount", help="amount column: adds won amount, average won amount and share per value (one currency only)")
    p = sub.add_parser("rule"); closed_args(p); p.add_argument("--rule", required=True); p.add_argument("--segment")
    p = sub.add_parser("model"); closed_args(p)
    p.add_argument("--features", required=True); p.add_argument("--leaky", default="")
    p.add_argument("--keep", default="", help="features to keep even if their fill rate differs between won and lost")
    p.add_argument("--segment"); p.add_argument("--test-share", type=float, default=0.3); p.add_argument("--seed", type=int, default=7)
    p.add_argument("--min-rows", type=int, default=100); p.add_argument("--epv", type=int, default=10)
    p.add_argument("--ridge", type=float, default=1.0); p.add_argument("--threshold", default="base")
    p = sub.add_parser("velocity"); p.add_argument("csv")
    p.add_argument("--outcome", required=True); p.add_argument("--won", required=True); p.add_argument("--lost", required=True)
    p.add_argument("--open", required=True); p.add_argument("--amount", required=True); p.add_argument("--created", required=True)
    p.add_argument("--closed", required=True); p.add_argument("--by"); p.add_argument("--currency"); p.add_argument("--min-n", type=int, default=10)
    p.add_argument("--id", help="deal ID column, to list stale open deals"); p.add_argument("--as-of", help="date for deal age (default today)")
    prep_args(p)
    p = sub.add_parser("attribution"); p.add_argument("touches"); p.add_argument("deals"); p.add_argument("--costs")
    p.add_argument("--account", default="account"); p.add_argument("--campaign", default="campaign")
    p.add_argument("--touch-date", default="date"); p.add_argument("--deal-amount", default="amount")
    p.add_argument("--deal-date", default="close_date"); p.add_argument("--deal-currency"); p.add_argument("--cost", default="cost")
    p = sub.add_parser("efficiency")
    for f in ("--sm-spend", "--new-arr", "--net-new-arr", "--prior-sm-spend", "--gross-margin"):
        p.add_argument(f, type=float)
    p.add_argument("--new-customers", type=int)
    a = ap.parse_args(argv)
    fn = {"flatten": cmd_flatten, "map": cmd_map, "profile": cmd_profile, "winloss": cmd_winloss, "rule": cmd_rule, "model": cmd_model,
          "velocity": cmd_velocity, "attribution": cmd_attribution, "efficiency": cmd_efficiency}[a.cmd]
    res = fn(a)
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str))
    return 1 if isinstance(res, dict) and res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main())
