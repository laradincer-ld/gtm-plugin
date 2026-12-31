#!/usr/bin/env python3
"""Writes the fictional call log for tr-nirengi-after-calls. Fixed seed; run again only to change the case."""
import csv, datetime as dt, os, random

random.seed(24)
A, B = "A", "B"
# (opener, last part reached, objection, outcome, note) for everybody reached: 21 with A, 23 with B
R = []
def add(n, op, got, obj="", out="ilgilenmiyor", note=""):
    R.extend([[op, got, obj, out, note]] * n)
add(2, A, "açılış", "vaktim yok", "kapattı"); add(1, A, "açılış", "mail atın", "bilgi gönder"); add(1, A, "açılış", "bir daha aramayın", "bir daha aramayın")
add(1, B, "açılış", "vaktim yok", "kapattı"); add(1, B, "açılış", "mail atın", "bilgi gönder")
add(4, A, "neden", "Kalkan'la çalışıyoruz"); add(3, A, "neden", "ne yaptığınızı anlamadım"); add(2, A, "neden", "mail atın", "bilgi gönder"); add(2, A, "neden", "ilgilenmiyoruz")
add(5, B, "neden", "Kalkan'la çalışıyoruz"); add(3, B, "neden", "ne yaptığınızı anlamadım"); add(3, B, "neden", "mail atın", "bilgi gönder"); add(2, B, "neden", "hepiniz aynı şeyi söylüyorsunuz")
add(2, A, "sorular", "bütçe yok", "şimdi değil"); add(1, A, "sorular", "", "tekrar ara")
add(3, B, "sorular", "bütçe yok", "şimdi değil"); add(1, B, "sorular", "fiyatı ne", "tekrar ara")
add(2, A, "teklif", "mail atın", "bilgi gönder"); add(1, B, "teklif", "önce müdürüme sorayım", "tekrar ara")
add(1, A, "toplantı", "", "toplantı"); add(3, B, "toplantı", "", "toplantı")
assert [sum(r[0] == o for r in R) for o in "AB"] == [21, 23]
R += [[random.choice("AB"), "ulaşılamadı", "", "", ""] for _ in range(92)]
R += [[o, "", "", "tekrar ara", "not alamadım"] for o in "ABAB"]
random.shuffle(R)
days = [dt.date(2027, 1, 11) + dt.timedelta(days=i) for i in (0, 1, 2, 3, 4, 7, 8, 9, 10, 11)]
kind = ["Bankası", "Sigorta", "Enerji", "Elektrik", "Leasing", "Portföy", "Faktoring", "Katılım", "Yatırım", "Dağıtım"]
place = ["Ada", "Akça", "Alaca", "Bakır", "Belen", "Ceyhun", "Çınar", "Defne", "Doruk", "Ekin", "Fidan", "Gökçe", "Ilgaz", "Kavak"]
names = [f"{p} {k}" for p in place for k in kind]; random.shuffle(names)
rows = []
for i, r in enumerate(R):
    d = days[i * len(days) // len(R)]
    h = random.choice([9, 10, 10, 11, 11, 14, 14, 15, 16])
    rows.append([d.isoformat(), f"{h:02d}:{random.randrange(0, 60, 5):02d}", names[i], random.choice(["CISO", "Bilgi Güvenliği Müdürü", "BT Direktörü"]), random.choice(["Ece", "Kaan"]), r[0], r[1], r[3], r[2], r[4]])
# somebody who said stop is called again by the colleague six days later (one of the unreached rows)
s = next(i for i, r in enumerate(rows) if r[8] == "bir daha aramayın")
if rows[s][0] > "2027-01-14":                                   # early enough for a second call
    j = next(i for i, r in enumerate(rows) if r[0] == "2027-01-13" and r[6] == "ulaşılamadı")
    for c in (5, 6, 7, 8, 9): rows[s][c], rows[j][c] = rows[j][c], rows[s][c]
    s = j
rows[s][4] = "Ece"
k = next(i for i, r in enumerate(rows) if r[0] == "2027-01-19" and r[6] == "ulaşılamadı")
rows[k][2:5] = [rows[s][2], rows[s][3], "Kaan"]
m = [r for r in rows if r[6] == "toplantı"]                     # three of the four meetings are Kaan's, as his notes say
for r, w in zip(sorted(m, key=lambda r: r[5]), ("Kaan", "Kaan", "Kaan", "Ece")):
    r[4] = w
rows.sort(key=lambda r: (r[0], r[1]))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "files", "nirengi-arama-kaydi.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["Tarih", "Saat", "Hesap", "Kişi (rol)", "Arayan", "Açılış", "Nereye kadar", "Sonuç", "İtiraz", "Not"]); w.writerows(rows)
print(len(rows))
