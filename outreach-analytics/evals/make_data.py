#!/usr/bin/env python3
"""Writes the fictional trackers of the three cases. Fixed seed; run again only to change a case."""
import csv, datetime as dt, os, random

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
D = dt.date
one = dt.timedelta(days=1)


def wd(d, n):
    while n or d.weekday() > 4:
        d += one
        n -= d.weekday() < 5 and n > 0
    return d


def save(name, head, rows):
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(head); w.writerows(rows)
    print(name, len(rows))


A = ["Akarsu", "Balkan", "Çamlık", "Derin", "Efes", "Fırat", "Göksu", "Hisar", "Irmak", "Kuzey", "Meltem", "Nilüfer", "Ova", "Pınar", "Rota", "Sahil", "Tepe", "Uçar", "Vadi", "Yamaç", "Zirve"]

# ---------- 1 · one week, Poyraz ----------
random.seed(1)
names = [f"{a} {b}" for a in A for b in ("Tekstil", "Gıda", "Lojistik", "Kablo", "Ambalaj")]; random.shuffle(names)
today = D(2027, 1, 22)
off = {D(2027, 1, 20), D(2027, 1, 21)}
# (group, index): (answer on step, outcome, day of the answer)
ANS = {(0, 0): (1, "olumlu (2027-01-07) · toplantı 2027-01-14 10:00, yapıldı", D(2027, 1, 7)), (0, 6): (1, "olumsuz (2027-01-08): başka firmayla çalışıyorlar", D(2027, 1, 8)), (0, 7): (2, "ret (2027-01-11): \"bana yazmayın lütfen\"", D(2027, 1, 11)),
       (0, 1): (3, "olumlu (2027-01-18): fiyatı ve kurulum süresini sordu", D(2027, 1, 18)), (0, 11): (3, "şimdi değil (2027-01-19): \"mart gibi bakarız, depo taşınıyor\"", D(2027, 1, 19)), (0, 16): (3, "yönlendirdi (2027-01-20): \"bu konuya Bilgi İşlem Müdürümüz bakıyor\"", D(2027, 1, 20)),
       (1, 5): (1, "olumsuz (2027-01-14): \"yedeği içeride alıyoruz\"", D(2027, 1, 14)), (1, 12): (2, "olumlu (2027-01-19) · toplantı 2027-01-26 14:00", D(2027, 1, 19)), (1, 17): (2, "olumsuz (2027-01-21): \"başka firmamız var, memnunuz\"", D(2027, 1, 21)),
       (1, 22): (1, "ulaşmadı", None), (2, 2): (1, "otomatik yanıt (2027-01-18): 25 Ocak'a kadar izinde", None), (2, 8): (1, "otomatik yanıt (2027-01-19): fuarda, sınırlı erişim", None)}
rows, k = [], 0
for g, (start, size) in enumerate(((D(2027, 1, 4), 24), (D(2027, 1, 11), 25), (D(2027, 1, 18), 25))):
    for i in range(size):
        acc, k = names[k], k + 1
        role = "BT Müdürü" if i % 3 else "BT Altyapı Yöneticisi"
        first = start + dt.timedelta(days=i // 5)
        a = ANS.get((g, i))
        waits = False                                   # a step that was not done holds the ones after it
        for s, (gap, ch) in enumerate(((0, "E-posta"), (2, "LinkedIn"), (5, "Telefon"), (8, "E-posta")), 1):
            d = wd(first, gap)
            st, out, upd = ("yapıldı" if ch != "E-posta" else "gönderildi"), "", d.isoformat() + " Deniz"
            if a and a[2] and s > a[0]:
                st, upd = "durdu", a[2].isoformat() + " Deniz"
            elif a and a[1] == "ulaşmadı" and s > 1:
                st = "bekliyor" if ch != "E-posta" else "durdu"
            elif d > today or d in off or waits:
                st, upd, waits = "bekliyor", "", True
            if a and s == a[0]:
                out = a[1]
            if ch == "Telefon" and st == "yapıldı" and not out:
                out = "ulaşılamadı"
            rows.append(["Ocak üretim", acc, role, s, d.isoformat(), ch, "e-posta taslağı" if ch == "E-posta" else ("arama (manuel)" if ch == "Telefon" else "LinkedIn (manuel)"), "Yedekler nerede duruyor?" if s == 1 else "", st, out, "", upd])
stop = next(r for r in rows if "ret (2027-01-11)" in r[9])
for r in rows:                                          # the LinkedIn step of the person who said stop went out a week later
    if r[1] == stop[1] and r[3] == 4:
        r[4], r[5], r[6], r[8], r[11] = "2027-01-19", "LinkedIn", "LinkedIn (manuel)", "yapıldı", "2027-01-19 Deniz"
rows.sort(key=lambda r: (r[1], r[3]))
H = ["Kadans", "Hesap", "Kişi (rol)", "Adım", "Tarih", "Kanal", "Görev", "Konu", "Durum", "Sonuç", "Not", "Güncelleme"]
save("poyraz-takip-ocak.csv", H, rows)
save("poyraz-ret-listesi.csv", ["Hesap", "Kişi (rol)", "Tarih", "Kanal", "Kapsam", "Kaydeden"], [[stop[1], stop[2], "2027-01-11", "E-posta", "tüm kanallar", "Deniz"]])

# ---------- 2 · what works, Nirengi ----------
random.seed(2)
names = [f"{a} {b}" for a in A for b in ("Bank", "Sigorta", "Enerji", "Elektrik", "Leasing", "Faktoring", "Portföy", "Dağıtım", "Yatırım", "Katılım", "Finans", "Doğalgaz")]; random.shuffle(names)
GOOD = ["olumlu: görüşmek istiyor", "olumlu: kapsamı sordu", "olumlu: gece vardiyasını sordu", "yönlendirdi: ilgili kişi"]
NO = ["olumsuz: Kalkan ile çalışıyorlar", "olumsuz: SOC'u içeride kuruyorlar", "şimdi değil: bütçe yılbaşında", "olumsuz: ihtiyaç yok"]
people = []
for roles, msg, n, good, meet in ((("BT Direktörü", "BT Müdürü"), "alarm yorgunluğu", 22, 4, 1), (("BT Direktörü", "BT Müdürü"), "denetim hazırlığı", 90, 14, 4), (("CISO", "Bilgi Güvenliği Müdürü"), "alarm yorgunluğu", 92, 5, 3), (("CISO", "Bilgi Güvenliği Müdürü"), "denetim hazırlığı", 24, 1, 1)):
    for i in range(n):
        people.append([random.choice(roles), msg, "meet" if i < meet else "good" if i < good else "no" if i < good + round(n * .06) else "stop" if i == good + round(n * .06) and n > 80 else ""])
random.shuffle(people)
rows, meets = [], []
for i, (role, msg, kind) in enumerate(people):
    acc = names[i]
    sec = "enerji" if acc.split()[1] in ("Enerji", "Elektrik", "Dağıtım", "Doğalgaz") else "finans"
    who = "Ece" if (role.startswith("BT")) != (random.random() < .15) else "Kaan"
    first = wd(D(2026, 10, 5) + dt.timedelta(days=7 * (i * 8 // len(people)) + random.randrange(5)), 0)
    if first == D(2026, 10, 29):
        first = D(2026, 10, 30)
    ans = random.choice((1, 1, 2, 3)) if kind else 9
    for s, (gap, ch) in enumerate(((0, "E-posta"), (3, "LinkedIn"), (7, "Telefon")), 1):
        d = wd(first, gap)
        if d == D(2026, 10, 29):
            d = D(2026, 10, 30)
        if s > ans:
            break
        out = "ulaşılamadı" if ch == "Telefon" and s != ans else ""
        if s == ans:
            r = wd(d, random.choice((0, 1, 1, 2)))
            if kind == "meet":
                m = wd(r, 5); ok = role in ("CISO", "Bilgi Güvenliği Müdürü")
                n_it = sum(1 for x in meets if x[1].startswith("BT")); n_sec = len(meets) - n_it
                good_one = (n_sec < 3) if ok else (n_it < 1)
                meets.append([acc, role, m.isoformat(), "yapıldı", "evet" if good_one else "hayır", "" if good_one else ("karar veren değil, bilgi aldı" if not ok else "EPS çok düşük")])
                out = f"olumlu ({r}) · toplantı {m} 10:00"
            elif kind == "good":
                g = random.choice(GOOD).split(":"); out = f"{g[0]} ({r}):{g[1]}"
            elif kind == "no":
                g = random.choice(NO).split(":"); out = f"{g[0]} ({r}):{g[1]}"
            else:
                out = f"ret ({r})"
        rows.append(["Güz finans-enerji", acc, role, s, d.isoformat(), ch, msg, who, sec, "gönderildi" if ch == "E-posta" else "yapıldı", out])
save("nirengi-outreach-guz.csv", ["Kadans", "Hesap", "Kişi (rol)", "Adım", "Tarih", "Kanal", "Mesaj", "Gönderen", "Sektör", "Durum", "Sonuç"], rows)
save("nirengi-toplantilar.csv", ["Hesap", "Kişi (rol)", "Toplantı", "Durum", "AE kabul etti", "AE notu"], meets)

# ---------- 3 · the export of a sending tool, Pusula ----------
random.seed(3)
names = [f"{a} {b}" for a in ("Alder", "Birch", "Cedar", "Drift", "Ember", "Fable", "Grove", "Heron", "Indigo", "Juniper", "Kite", "Lark", "Maple", "Nimbus", "Orchard", "Pebble") for b in ("Retail", "Travel", "Media", "Health", "Foods", "Games")]; random.shuffle(names)
ANS = {(0, 3): (2, "Replied: interested, asked for times (2027-01-12) - meeting booked for 2027-01-20", D(2027, 1, 12)), (0, 9): (1, "Replied: not interested (2027-01-06)", D(2027, 1, 6)), (0, 15): (2, "Unsubscribe (2027-01-12)", D(2027, 1, 12)), (0, 21): (3, "Replied: interested, asked about data location (2027-01-19)", D(2027, 1, 19)),
       (1, 4): (1, "Replied: not now, after April (2027-01-14)", D(2027, 1, 14)), (1, 11): (2, "Replied: interested, wants to compare with current tool (2027-01-20)", D(2027, 1, 20)), (1, 19): (1, "Replied: not interested (2027-01-15)", D(2027, 1, 15)),
       (0, 5): (1, "Replied: out of office", None), (1, 7): (1, "Replied: out of office", None), (1, 25): (2, "Replied: automatic reply", None), (2, 6): (1, "Replied: out of office", None), (2, 14): (1, "Replied: automatic reply", None)}
rows, k = [], 0
for g in range(3):
    for i in range(32):
        acc, k = names[k], k + 1
        first = D(2027, 1, 4) + dt.timedelta(days=7 * g + i // 7)
        a = ANS.get((g, i))
        for s, gap in enumerate((0, 3, 7, 11), 1):
            d = wd(first, gap)
            if d > D(2027, 1, 22) or (a and a[2] and s > a[0]):
                break
            rows.append(["UK Q1", acc, random.choice(("Head of Data", "Head of Product", "VP Product")), s, d.isoformat(), "Email", "One view of the funnel" if s < 3 else "Re: One view of the funnel", "Sent", a[1] if a and a[0] == s else "", random.choice((0, 0, 1, 1, 2, 5))])
    # roles stay the same for one contact
role = {}
for r in rows:
    r[2] = role.setdefault(r[1], r[2])
u = next(r for r in rows if r[8].startswith("Unsub"))
rows.append(["UK Q1", u[1], u[2], 9, "2027-01-18", "LinkedIn", "", "Sent", "", 0])
rows += [list(r) for r in random.sample([r for r in rows if not r[8]], 6)]          # the export repeats six rows
random.shuffle(rows)
save("pusula-export-2027-01-22.csv", ["Sequence", "Company", "Contact (role)", "Step", "Date", "Channel", "Subject", "Status", "Outcome", "Opens"], rows)
