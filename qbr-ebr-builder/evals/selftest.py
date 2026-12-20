"""Self-test for qbr_metrics.py (run by core/build.py)."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(HERE, "..", "scripts", "qbr_metrics.py")
def run(*a):
    r = subprocess.run([sys.executable, S, *a], capture_output=True, text=True)
    return r
d = tempfile.mkdtemp()
p = os.path.join(d, "b.csv")
rows = ["ay;servis;tutar;para;kredi"]
for i, m in enumerate(["2026-04","2026-05","2026-06","2026-07","2026-08","2026-09"]):
    rows.append(f"{m};BigQuery;{10000+i*1000};USD;0")
    rows.append(f"{m};Compute;20.000,00;USD;{1000 if m=='2026-04' else 0}")
open(p, "w").write("\n".join(rows))
u = json.loads(run("usage", p, "--month", "ay", "--amount", "tutar", "--group", "servis").stdout)
assert u["monthly"][0]["total"] == 30000 and u["monthly"][-1]["total"] == 35000, u["monthly"]
assert u["last_quarter"]["total"] == 3 * 20000 + 13000 + 14000 + 15000
assert u["top_movers"][0]["group"] == "BigQuery"
c = json.loads(run("commit", p, "--month", "ay", "--amount", "tutar", "--commit", "480000", "--start", "2026-04",
                   "--end", "2027-03", "--as-of", "2026-09", "--credits", "kredi").stdout)
assert c["spend_to_date"] == 195000 and c["months_left"] == 6 and c["time_elapsed_pct"] == 50.0
assert c["consumed_pct"] == 40.6 and c["pace"] == "behind", c
assert c["run_rate"]["monthly_average"] == 34000 and c["run_rate"]["projected_at_end"] == 399000
assert "not a forecast" in c["run_rate"]["label"]
c2 = json.loads(run("commit", p, "--month", "ay", "--amount", "tutar", "--commit", "480000", "--start", "2026-04",
                    "--end", "2027-03", "--as-of", "2026-09", "--credits", "kredi", "--shortfall-pct", "50",
                    "--size-months", "12").stdout)
assert c2["shortfall_at_end"]["shortfall"] == 81000 and c2["shortfall_at_end"]["billed"] == 40500, c2
assert c2["sizing"]["run_rate_total"] == 408000 and "not a forecast" in c2["sizing"]["label"]
assert "credits_note" in c2
f = json.loads(run("usage", p, "--month", "ay", "--amount", "tutar", "--filter", "servis=BigQuery").stdout)
assert f["monthly"][0]["total"] == 10000 and f["monthly"][-1]["total"] == 15000, f
open(p, "a").write("\n2026-10;BigQuery;1000;USD;0")
u2 = json.loads(run("usage", p, "--month", "ay", "--amount", "tutar", "--today", "2026-10-15").stdout)
assert u2["partial_month_left_out"] == ["2026-10"] and u2["monthly"][-1]["month"] == "2026-09", u2
r = run("commit", p, "--month", "ay", "--amount", "tutar", "--commit", "1", "--start", "2026-04", "--end", "2027-03",
        "--as-of", "2026-10", "--today", "2026-10-15")
assert r.returncode != 0 and "partial" in r.stderr
open(p, "a").write("\n2026-09;BigQuery;5;EUR;0")
r = run("usage", p, "--month", "ay", "--amount", "tutar", "--currency-col", "para")
assert r.returncode != 0 and "mixed currencies" in r.stderr

# refunds: negative rows are counted, and a change against a negative base has no percentage
neg = os.path.join(tempfile.mkdtemp(), "neg.csv")
open(neg, "w").write("ay;tutar\n2026-01;1000\n2026-02;-500\n2026-03;650\n")
n = json.loads(run("usage", neg, "--month", "ay", "--amount", "tutar", "--today", "2026-12-20").stdout)
assert n["negative_rows"]["rows"] == 1 and n["negative_rows"]["total"] == -500, n
assert n["monthly"][2]["mom_pct"] is None and n["today_used"].startswith("2026-12-20"), n["monthly"]
# the current month is left out by default (system date); --include-partial keeps it
import datetime as _dt
cur = _dt.date.today().strftime("%Y-%m")
open(neg, "a").write(f"{cur};99\n")
dd = json.loads(run("usage", neg, "--month", "ay", "--amount", "tutar").stdout)
assert dd["partial_month_left_out"] == [cur] and "system date" in dd["today_used"], dd
dd = json.loads(run("usage", neg, "--month", "ay", "--amount", "tutar", "--include-partial").stdout)
assert dd["months"][-1] == cur and "partial_month_left_out" not in dd
print("qbr_metrics self-test OK")
