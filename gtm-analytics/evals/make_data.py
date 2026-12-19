#!/usr/bin/env python3
"""Builds the fictional test data for gtm-analytics evals (seeded, so the files are reproducible)."""
import csv, random, os
from datetime import date, timedelta
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "files")
rnd = random.Random(2026)

def d(s): return date.fromisoformat(s)
def rdate(a, b): return d(a) + timedelta(days=rnd.randint(0, (d(b) - d(a)).days))

# ---------- 1. Nirengi CRM export (TR) ----------
sources = [("Splunk co-sell", 42, 0.70), ("Microsoft co-sell", 30, 0.60), ("Bayi", 62, 0.38), ("Doğrudan", 74, 0.24), ("Etkinlik", 16, 0.19)]
sector_mod = {"Enerji": 0.22, "Finans": 0.0, "Kamu": -0.28, "Üretim": 0.0, "Lojistik": 0.10, "Sağlık": -0.05, "Perakende": -0.08}
products = ["SOC Gelişmiş", "SOC Standart", "Sızma testi", "Olay müdahale", "Farkındalık eğitimi"]
first = ["Ahmet", "Ayşe", "Mehmet", "Zeynep", "Can", "Elif", "Burak", "Selin", "Emre", "Deniz"]
last = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Arslan", "Koç", "Aydın"]
rows, n = [], 0
for src, count, rate in sources:
    for i in range(count):
        # sector mix depends on source: Üretim mostly via Splunk co-sell (mix effect), Finans mostly direct
        if src == "Splunk co-sell":
            sec = rnd.choices(list(sector_mod), [8, 8, 1, 20, 1, 1, 3])[0]
        elif src == "Doğrudan":
            sec = rnd.choices(list(sector_mod), [6, 34, 10, 4, 2, 4, 6])[0]
        else:
            sec = rnd.choices(list(sector_mod), [10, 18, 6, 5, 1, 2, 4])[0]
        emp = rnd.choice([rnd.randint(60, 199), rnd.randint(200, 999), rnd.randint(200, 999), rnd.randint(1000, 4000)])
        p = rate + sector_mod[sec] + (-0.18 if emp < 200 else 0.04 if emp >= 1000 else 0)
        p = min(0.93, max(0.04, p))
        won = rnd.random() < p
        n += 1
        opened = rdate("2024-01-08", "2026-07-31")
        cyc = rnd.randint(35, 160) if won else rnd.randint(20, 140)
        closed = opened + timedelta(days=cyc)
        stage = "Kazanıldı" if won else rnd.choices(["Kaybedildi", "Karar verilmedi"], [5, 1])[0]
        prod = rnd.choices(products, [3, 3, 2, 1, 1])[0]
        amt = {"SOC Gelişmiş": 62000, "SOC Standart": 28000, "Sızma testi": 14000, "Olay müdahale": 9000, "Farkındalık eğitimi": 6000}[prod]
        amt = round(amt * rnd.uniform(0.7, 1.5), -2)
        meetings = rnd.randint(4, 9) if won else rnd.randint(1, 5)
        proposal = "Evet" if won or rnd.random() < 0.5 else "Hayır"
        loss = "" if won else rnd.choice(["Fiyat", "Rakip seçildi", "Bütçe yok", "Karar ertelendi", "Kapsam uymadı"])
        rival = "" if won else rnd.choice(["Kalkan Güvenlik", "SecuMax", "", "Kalkan Güvenlik"])
        fn, ln = rnd.choice(first), rnd.choice(last)
        rows.append([f"OPP-{1000+n}", f"{sec} Hesap {n}", sec, emp, rnd.choice(["İstanbul", "Ankara", "İzmir", "Bursa"]), src, prod,
                     f"{amt:.0f}", opened.isoformat(), closed.isoformat(), stage, loss, rival, meetings, proposal,
                     f"{fn} {ln}", f"{fn.lower()}.{ln.lower()}@ornek-{n}.example".replace("ş","s").replace("ç","c").replace("ı","i").replace("ğ","g").replace("ö","o").replace("ü","u")])
for i in range(28):  # open deals
    n += 1
    sec = rnd.choice(list(sector_mod)); src = rnd.choice([s[0] for s in sources]); prod = rnd.choice(products)
    opened = rdate("2026-03-01", "2026-09-20")
    rows.append([f"OPP-{1000+n}", f"{sec} Hesap {n}", sec, rnd.randint(150, 3000), "İstanbul", src, prod, "30000", opened.isoformat(), "", "Açık", "", "", rnd.randint(1, 4), "Hayır", "Ali Veli", f"ali.veli@acik-{n}.example"])
for k in (5, 77, 140):  # three duplicate rows
    rows.append(list(rows[k]))
rnd.shuffle(rows)
with open(os.path.join(F, "nirengi-crm-firsatlar-2024-2026.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["firsat_id", "hesap", "sektor", "calisan", "bolge", "kaynak", "urun", "tutar_usd", "acilis", "kapanis", "asama", "kayip_nedeni", "rakip", "toplanti_sayisi", "teklif_gonderildi", "iletisim_kisi", "iletisim_eposta"])
    w.writerows(rows)

# ---------- 2. Pusula touches, deals, costs (EN) ----------
camps = ["Webinar: Retention 101", "LinkedIn Ads", "Google Search", "Retargeting Ads", "Partner podcast", "G2 listing"]
touches, deals = [], []
for i in range(1, 121):
    acc = f"acct-{i:03d}"
    start = rdate("2026-05-01", "2026-08-15")
    path = []
    if rnd.random() < 0.45: path.append("Webinar: Retention 101")
    if rnd.random() < 0.5: path.append("LinkedIn Ads")
    if rnd.random() < 0.4: path.append("Google Search")
    if rnd.random() < 0.15: path.append("Partner podcast")
    if rnd.random() < 0.2: path.append("G2 listing")
    if path and rnd.random() < 0.7: path.append("Retargeting Ads")
    t = start
    for c in path:
        touches.append([acc, c, t.isoformat()])
        t += timedelta(days=rnd.randint(3, 15))
    if rnd.random() < 0.42:
        close = t + timedelta(days=rnd.randint(1, 20))
        if close > d("2026-09-30"): close = d("2026-09-29")
        cur = "EUR" if i % 17 == 0 else "USD"
        arr = round(rnd.choice([4800, 6000, 9600, 14400, 24000, 36000]) * rnd.uniform(0.9, 1.2), -2)
        deals.append([acc, f"{arr:.0f}", cur, close.isoformat()])
        if rnd.random() < 0.2:
            touches.append([acc, "Retargeting Ads", (close + timedelta(days=5)).isoformat()])  # after close: must be ignored
for i in range(121, 129):  # self-serve deals with no touches
    deals.append([f"acct-{i:03d}", "4800", "USD", rdate("2026-07-01", "2026-09-28").isoformat()])
with open(os.path.join(F, "pusula-touches-q3.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["account", "campaign", "date"]); w.writerows(touches)
with open(os.path.join(F, "pusula-won-deals-q3.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["account", "arr", "currency", "close_date"]); w.writerows(deals)
with open(os.path.join(F, "pusula-campaign-costs-q3.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["campaign", "cost_usd", "what_is_included"])
    w.writerows([["Webinar: Retention 101", "18000", "platform + promotion"], ["LinkedIn Ads", "96000", "media"],
                 ["Google Search", "52000", "media"], ["Retargeting Ads", "21000", "media"], ["G2 listing", "15000", "listing fee"]])

# ---------- 3. Kıyı Bulut pipeline (TR) ----------
segs = [("KOBİ", 70, 0.42, (15, 45)), ("Orta ölçek", 34, 0.33, (30, 90)), ("Eğitim", 9, 0.5, (40, 120))]
rows, n = [], 0
for seg, count, rate, cyc in segs:
    for i in range(count):
        n += 1
        pk = rnd.choice(["Bulutofis Başlangıç", "Bulutofis Standart", "Bulutofis Plus"])
        users = rnd.randint(10, 60) if seg == "KOBİ" else rnd.randint(60, 400)
        cur = "USD" if rnd.random() < 0.18 else "TRY"
        price = {"Bulutofis Başlangıç": 180, "Bulutofis Standart": 290, "Bulutofis Plus": 470}[pk] * 12
        amt = users * price if cur == "TRY" else round(users * price / 34.5)
        opened = rdate("2025-10-01", "2026-09-15")
        st = rnd.choices(["Kazanıldı", "Kaybedildi", "Açık", "Teklif verildi"], [rate * 0.6, (1 - rate) * 0.6, 0.25, 0.15])[0]
        closed = ""
        if st in ("Kazanıldı", "Kaybedildi"):
            cd = opened + timedelta(days=rnd.randint(*cyc))
            closed = cd.isoformat() if cd <= d("2026-09-30") else ""
            if not closed: st = "Açık"
        rows.append([f"KB-{n:04d}", f"Müşteri {n}", seg, pk, users, f"{amt:,.0f}".replace(",", "."), cur, st, opened.strftime("%d.%m.%Y"),
                     "" if not closed else date.fromisoformat(closed).strftime("%d.%m.%Y")])
won_idx = [i for i, r in enumerate(rows) if r[7] == "Kazanıldı"]
for k in won_idx[:2]:
    rows[k][9] = ""  # two won deals with no close date
for k in (3, 40):
    rows.append(list(rows[k]))  # duplicates
for i in range(5):  # very old open deals
    n += 1
    rows.append([f"KB-{n:04d}", f"Müşteri {n}", "Orta ölçek", "Bulutofis Plus", 150, "846.000", "TRY", "Teklif verildi", rdate("2025-01-10", "2025-04-30").strftime("%d.%m.%Y"), ""])
with open(os.path.join(F, "kiyibulut-pipeline-2026-09.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["firsat_no", "musteri", "segment", "paket", "kullanici", "yillik_tutar", "para_birimi", "asama", "olusturma", "kapanis"])
    w.writerows(rows)
print("ok")
