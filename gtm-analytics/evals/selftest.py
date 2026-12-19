#!/usr/bin/env python3
"""Self-test for scripts/gtm_metrics.py; core/build.py runs it before packaging."""
import csv, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "gtm_metrics.py")
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import gtm_metrics as gm  # noqa: E402


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, json.loads(p.stdout)


def write(path, header, rows, delim=","):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter=delim)
        w.writerow(header)
        w.writerows(rows)


tmp = tempfile.mkdtemp()

# 1. number and date parsing, Turkish and English formats
assert gm.num("1.234,56") == 1234.56 and gm.num("1,234.56") == 1234.56 and gm.num("₺12.500") == 12500
assert gm.num("1234,5") == 1234.5 and gm.num("$1,200") == 1200 and gm.num("") is None and gm.num("-") is None
assert str(gm.day("05.03.2026")) == "2026-03-05" and str(gm.day("2026-03-05")) == "2026-03-05"

# 2. Wilson interval: 5/10 at 95% is about 0.2366-0.7634
lo, hi = gm.wilson(5, 10)
assert abs(lo - 0.2366) < 1e-3 and abs(hi - 0.7634) < 1e-3, (lo, hi)

# 3. win/loss table: sector A 8/10, B 2/10, C 1/2 (small); 2 open rows skipped; semicolon CSV
rows = [["A", "Kazanıldı", 300]] * 8 + [["A", "Kaybedildi", 300]] * 2 + [["B", "Kazanıldı", 80]] * 2 + \
       [["B", "Kaybedildi", 80]] * 8 + [["C", "Kazanıldı", 1500], ["C", "Kaybedildi", 1500]] + [["A", "Açık", 300]] * 2
f = os.path.join(tmp, "wl.csv")
write(f, ["sektor", "durum", "calisan"], rows, ";")
code, r = run("winloss", f, "--outcome", "durum", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--by", "sektor,calisan", "--bands", "calisan:50|200|1000")
assert code == 0 and r["closed"] == 22 and r["won"] == 11 and r["base_rate"] == 0.5 and r["not_closed_skipped"] == {"Açık": 2}
t = {x["value"]: x for x in r["tables"]["sektor"]}
assert t["A"]["rate"] == 0.8 and t["A"]["lift"] == 1.6 and t["C"]["small_sample"] and not t["A"]["small_sample"]
b = {x["value"]: x for x in r["tables"]["calisan"]}
assert set(b) == {"200-999", "50-199", "1000+"}, b.keys()

# 4. rule as a classifier: "sektor in [A]" -> TP 8, FP 2, FN 3, TN 9
code, r = run("rule", f, "--outcome", "durum", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--rule", "sektor in [A]", "--segment", "sektor")
o = r["overall"]
assert (o["tp"], o["fp"], o["fn"], o["tn"]) == (8, 2, 3, 9), o
assert o["false_positive_rate"] == round(2 / 11, 4) and o["false_negative_rate"] == round(3 / 11, 4)
code, r = run("rule", f, "--outcome", "durum", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--rule", "calisan >= 200 ve sektor not in [B]")
assert (r["overall"]["tp"], r["overall"]["fp"]) == (9, 3), r["overall"]

# 5. model refuses small data and leaky columns
code, r = run("model", f, "--outcome", "durum", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--features", "sektor")
assert r["refused"] and "too little data" in r["reason"]
code, r = run("model", f, "--outcome", "durum", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--features", "sektor,teklif_sayisi", "--leaky", "teklif_sayisi")
assert r["refused"] and "after the outcome" in r["reason"]

# 6. model on a separable-enough dataset: 400 rows, A wins 75%, B wins 25% -> test AUC well above 0.5, odds ratio for B < 1
import random
rnd = random.Random(3)
big = []
for i in range(400):
    s = "A" if i % 2 == 0 else "B"
    won = rnd.random() < (0.75 if s == "A" else 0.25)
    big.append([s, "Won" if won else "Lost", rnd.randint(20, 900)])
fb = os.path.join(tmp, "big.csv")
write(fb, ["seg", "stage", "emp"], big)
code, r = run("model", fb, "--outcome", "stage", "--won", "Won", "--lost", "Lost", "--features", "seg,emp", "--segment", "seg")
assert not r["refused"] and r["test"] == 120 and r["test_auc"] > 0.65, r.get("test_auc")
seg = [c for c in r["coefficients"] if c["term"].startswith("seg=")][0]
assert (seg["term"] == "seg=A" and seg["odds_ratio"] > 2) or (seg["term"] == "seg=B" and seg["odds_ratio"] < 0.5), seg

# 7. velocity: never mixes currencies; numbers recomputed by hand
vel = [["KOBİ", "Açık", "1000", "TRY", "2026-01-01", ""]] * 4 + \
      [["KOBİ", "Kazanıldı", "2000", "TRY", "2026-01-01", "2026-01-31"]] * 2 + \
      [["KOBİ", "Kaybedildi", "500", "TRY", "2026-01-01", "2026-02-01"]] * 2 + \
      [["KOBİ", "Kazanıldı", "100", "USD", "2026-01-01", "2026-01-11"]]
fv = os.path.join(tmp, "vel.csv")
write(fv, ["segment", "asama", "tutar", "para", "acilis", "kapanis"], vel)
code, r = run("velocity", fv, "--outcome", "asama", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--open", "Açık",
              "--amount", "tutar", "--created", "acilis", "--closed", "kapanis", "--by", "segment", "--currency", "para")
try_ = {x["currency"]: x for x in r["table"]}
assert set(try_) == {"TRY", "USD"}
k = try_["TRY"]
assert k["open"] == 4 and k["win_rate"] == 0.5 and k["avg_won_size"] == 2000 and k["avg_cycle_days_won"] == 30
assert k["velocity_per_day"] == round(4 * 0.5 * 2000 / 30, 2) and k["velocity_per_30_days"] == round(4 * 0.5 * 2000 / 30 * 30, 2)
code, r = run("velocity", fv, "--outcome", "asama", "--won", "Kazanıldı", "--lost", "Kaybedildi", "--open", "Açık",
              "--amount", "tutar", "--created", "acilis", "--closed", "kapanis", "--by", "segment", "--currency", "para", "--as-of", "2026-03-15")
assert {x["currency"]: x for x in r["table"]}["TRY"]["stale_open"] == 4  # 73 days > 2 x 30
code, r = run("profile", fv)
assert {c["column"]: c for c in r["columns"]}["acilis"]["kind"] == "date"

# 8. attribution: account X touches W(1 Jan) -> E(5 Jan) -> R(9 Jan), won 900 on 10 Jan; a touch after close is ignored
ft, fd, fc = (os.path.join(tmp, n) for n in ("t.csv", "d.csv", "c.csv"))
write(ft, ["account", "campaign", "date"], [["X", "W", "2026-01-01"], ["X", "E", "2026-01-05"], ["X", "R", "2026-01-09"], ["X", "LATE", "2026-02-01"], ["Y", "W", "2026-01-02"]])
write(fd, ["account", "amount", "close_date"], [["X", "900", "2026-01-10"], ["Y", "100", "2026-01-20"], ["Z", "50", "2026-01-20"]])
write(fc, ["campaign", "cost"], [["W", "200"], ["E", "100"], ["R", "300"], ["LATE", "10"]])
code, r = run("attribution", ft, fd, "--costs", fc)
t = {x["campaign"]: x for x in r["table"]}
assert t["W"]["first"] == 1000 and t["R"]["last"] == 900 and t["W"]["last"] == 100
assert t["W"]["linear"] == 400 and t["E"]["linear"] == 300 and t["R"]["linear"] == 300
assert t["W"]["position"] == 460 and t["E"]["position"] == 180 and t["R"]["position"] == 360
assert t["LATE"]["first"] == 0 and t["W"]["first_roi"] == 4.0 and r["deals_without_touches"] == ["Z"]

# 9. efficiency formulas
code, r = run("efficiency", "--sm-spend", "300000", "--new-arr", "600000", "--gross-margin", "0.75", "--net-new-arr", "450000", "--prior-sm-spend", "300000", "--new-customers", "30")
assert r["cac"] == 10000 and r["cac_payback_months"] == 8.0 and r["magic_number"] == 1.5
code, r = run("efficiency", "--sm-spend", "300000", "--new-arr", "600000")
assert "cac_payback_months_without_margin" in r and "cac_payback_months" not in r
code, r = run("efficiency")
assert code == 1 and r["errors"]

print("gtm_metrics self-test OK")
