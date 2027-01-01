#!/usr/bin/env python3
"""Fictional lists for the test cases. Every company and person is invented."""
import csv, datetime as dt, os, random

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
A = "Ada Badem Ceviz Derya Elma Fener Gonca Harman Ilgaz Kestane Lale Meltem Narin Orkide Pelin Reyhan Selvi Tuna Ufuk Vadi Yonca Zirve".split()
B = "Makine Lojistik Ambalaj Döküm Tekstil Plastik Kablo Cam Seramik Gıda Boya Mobilya".split()


def names(seed):
    r = random.Random(seed)
    l = [f"{a} {b}" for b in B for a in A]
    r.shuffle(l)
    return iter(l)


def table(name, head, rows):
    with open(os.path.join(HERE, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(head)
        w.writerows(rows)


def write(name, text):
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(text)


def poyraz():
    r, n = random.Random(3), names(3)
    won = {"soğuk": [(260, 78), (310, 118), (240, 126), (350, 171)], "iş ortağı": [(1500, 96), (420, 61), (380, 74), (295, 52), (330, 88)], "kendi geldi": [(210, 35), (185, 49)]}
    lost = {"soğuk": 21, "iş ortağı": 4, "kendi geldi": 4}
    rows = []
    for src, l in won.items():
        for amt, days in l:
            o = dt.date(2026, 1, 12) + dt.timedelta(days=r.randint(0, 330 - days))
            rows.append([next(n), src, "Kazanıldı", f"{amt * 1000:,}".replace(",", "."), o, o + dt.timedelta(days=days)])
    for src, k in lost.items():
        for _ in range(k):
            days = r.randint(25, 190)
            o = dt.date(2026, 1, 12) + dt.timedelta(days=r.randint(0, 335 - days))
            rows.append([next(n), src, "Kaybedildi", f"{r.randint(18, 52) * 10000:,}".replace(",", "."), o, o + dt.timedelta(days=days)])
    rows.sort(key=lambda x: x[5])
    table("poyraz-kapanan-firsatlar-2026.csv", ["Firma", "Kaynak", "Sonuç", "Yıllık tutar (TL)", "Açılış", "Kapanış"], rows)
    op = []
    for src, amt, o, c, note in (("soğuk", 280, "2026-10-19", "2027-02-26", "teklif verildi"), ("soğuk", 340, "2026-11-23", "2027-03-31", "ikinci görüşme yapıldı"), ("iş ortağı", 450, "2026-11-09", "2027-02-12", "teklif verildi"),
                                 ("soğuk", 220, "2026-06-15", "2026-11-30", "eylülden beri cevap yok"), ("kendi geldi", 190, "2026-12-14", "2027-02-19", "teklif verildi"), ("iş ortağı", 300, "2026-12-07", "2027-03-15", "ihtiyaç toplandı"),
                                 ("soğuk", 260, "2026-12-16", "2027-04-30", "ilk görüşme yapıldı"), ("soğuk", 310, "2026-07-20", "2026-12-15", "bütçe yok dediler, kapatılmadı")):
        op.append([next(n), src, f"{amt * 1000:,}".replace(",", "."), o, c, note])
    table("poyraz-acik-firsatlar.csv", ["Firma", "Kaynak", "Yıllık tutar (TL)", "Açılış", "Beklenen kapanış", "Durum"], op)
    # first meetings of 2026 from cold contact: 94 planned, 78 held, 30 opportunities (25 closed, 5 open)
    st = ["Yapıldı"] * 78 + ["Gelmedi"] * 16
    r.shuffle(st)
    held = [i for i, s in enumerate(st) if s == "Yapıldı"]
    opp = set(r.sample(held, 30))
    d0, rows = dt.date(2026, 1, 12), []
    for i, s in enumerate(st):
        d = d0 + dt.timedelta(days=round(i * 338 / 93))
        while d.weekday() > 4:
            d += dt.timedelta(days=1)
        rows.append([d, next(n), r.choice(["BT Müdürü", "BT Altyapı Yöneticisi"]), s, "Evet" if i in opp else "Hayır" if s == "Yapıldı" else ""])
    table("poyraz-ilk-gorusmeler-2026.csv", ["Tarih", "Firma", "Görüşülen kişi", "Durum", "Fırsat açıldı"], rows)
    write("poyraz-hedef-notu.md", """# 2027 hedefi (Ayşe Tunalı, Satış Müdürü, Poyraz Veri)

> Hayali şirket ve kişiler. Bugün 7 Ocak 2027 Perşembe.

**Genel Müdürün mesajı (dün akşam):**
"2027 hedefimiz 12 milyon TL yeni yıllık sözleşme. Hesap basit: geçen yıl ortalama sözleşme 407 bin TL, demek 30 sözleşme. Dörtte birini kazanıyoruz, demek 120 görüşme, ayda 10. Deniz zaten ayda 6-7 yapıyor. Bir BDR daha alalım, olur. Cuma gününe kadar bana kaç kişi lazım, yaz."

**Bildiklerimiz:**
- 2026'da 11 yeni sözleşme imzaladık. Hepsi yeni müşteri, tutarlar yıllık.
- Deniz tek BDR. 2026'da 1.450 yeni kişiye ulaştı (e-posta, telefon, LinkedIn). İlk görüşme, ilk temastan ortalama 2 hafta sonra; fırsat görüşmeden sonraki 1-2 haftada açılıyor.
- İki satışçımız var. İkisi de "haftada en çok 3 yeni ilk görüşme alırım, aynı anda 15 fırsatı taşırım" diyor.
- İş ortağından 2026'da 9 fırsat geldi, kendi gelenler 6. 2027 için bu iki kaynağı büyütecek bir planımız yok, yaklaşık aynı kalır.
- Hedef listemizde ICP'ye uyan 640 firma var, firma başına 2 kişi. 2026'da bunların 410'una ulaştık; 1.450 kişi ulaşmanın içinde aynı kişiye ikinci kez yazılanlar da var (1.450'nin yaklaşık 630'u).
- Yeni bir BDR bulmak 2 ay sürer, ilk ay neredeyse hiç üretmez, 4. ayda tam tempoya gelir. Maliyeti yılda yaklaşık 1,1 milyon TL.
- Yıllık izin 20 iş günü.
""")


def pusula():
    write("pusula-note.md", """# Note (Elif Demir, AE, Pusula Analytics)

> Fictional. Today is Friday 5 February 2027.

**Founder's message this morning:**
"Goal for this year: 15 new Enterprise contracts. You and Tom can't do that alone. I'd hire two more BDRs from 1 March. Four people who write, 12 meetings each, that is 48 meetings a month, more than enough. Tell me by Monday if you agree and what we'll get."

**What we know (all counts are from our tracker, October 2026 to today):**

| | Cold, UK | Accounts on Growth or Business close to their plan limit ("product list") |
| --- | --- | --- |
| People contacted for the first time | 130 | 22 |
| First meetings held | 2 | 11 |
| Enterprise opportunities | 0 | 6 |
| Closed so far | 0 | 3 (2 signed, 1 lost), the other 3 are open |

- Signed: $21,000 and $27,000 a year. From opportunity to signature 48 and 70 days. First contact to meeting about a week on the product list, two weeks for cold.
- The product shows about 14 new accounts a month that come close to a limit. I have only had time for about 5 a month.
- I am the only seller. I can take about 4 first meetings a week and carry 12 open opportunities at once; demos and security questions take the time.
- Tom starts on Monday, 8 February. He can write to about 8 new people a day when he is up to speed, in about three months.
- A BDR costs about $4,500 a month, a second AE about $9,000. Hiring takes about 8 weeks for a BDR and 12 for an AE.
- The list of UK companies that fit has about 900 names, one person each.
- Open opportunities: three, all from the product list, $18,000, $24,000 and $30,000, expected March to May.
- No Enterprise contract was signed in 2027 yet.
""")


def kiyi():
    r, n = random.Random(8), names(8)
    rows = []
    plan = {"2027-01": (16, 0), "2027-02": (9, 9), "2027-03": (5, 11), "2027-04": (4, 14)}      # with IT or owner / with finance
    opp_it, opp_fi = 13, 2
    it, fi = [], []
    for m, (a, b) in plan.items():
        y, mo = int(m[:4]), int(m[5:])
        days = [d for d in (dt.date(y, mo, k) for k in range(4, 29)) if d.weekday() < 5 and not dt.date(2027, 3, 9) <= d <= dt.date(2027, 3, 11) and d != dt.date(2027, 4, 23)]
        for _ in range(a):
            it.append([r.choice(days), next(n), r.choice(["BT Müdürü", "Firma sahibi", "BT Sorumlusu"])])
        for _ in range(b):
            fi.append([r.choice(days), next(n), r.choice(["Muhasebe Müdürü", "İdari İşler Müdürü", "Mali İşler Uzmanı"])])
    yi, yf = set(r.sample(range(len(it)), opp_it)), set(r.sample(range(len(fi)), opp_fi))
    for i, x in enumerate(it):
        rows.append(x + ["Yapıldı", "Evet" if i in yi else "Hayır"])
    for i, x in enumerate(fi):
        rows.append(x + ["Yapıldı", "Evet" if i in yf else "Hayır"])
    for _ in range(9):
        rows.append([dt.date(2027, r.randint(1, 4), r.choice([5, 6, 7, 12, 13, 14, 19, 20, 21])), next(n), r.choice(["BT Müdürü", "Muhasebe Müdürü"]), "Gelmedi", ""])
    rows.sort(key=lambda x: x[0])
    table("kiyibulut-ilk-gorusmeler-ocak-nisan.csv", ["Tarih", "Firma", "Görüşülen kişi", "Durum", "Fırsat açıldı"], rows)
    write("kiyibulut-plan-ve-durum.md", """# 2027 planı ve dört ay sonrası (Kıyı Bulut)

> Hayali şirket ve kişiler. Bugün 3 Mayıs 2027 Pazartesi. Yazan: Ayça, büyüme ekibi.

**Hedef:** 2027'de 36 yeni müşteri (soğuk temastan gelen).

**Ocakta yaptığımız plan:**

| Adım | 2026'da gerçekleşen | Planda |
| --- | --- | --- |
| Ulaşılan kişi → yapılan ilk görüşme | 1.600 kişiden 80 görüşme | %5 |
| Yapılan görüşme → fırsat | 80 görüşmeden 36 fırsat | %45 |
| Fırsat → imza | 36 fırsattan 14 imza | %39 |

- İki BDR, kişi başı günde 7 yeni kişi, 1 Ocak'tan itibaren tam tempo. Yıllık izin 15 iş günü.
- İlk temastan görüşmeye 2 hafta, görüşmeden fırsata 1 hafta, fırsattan imzaya 60 gün.
- Hedef listede 6.000 kişi vardı, 2026'da yazdıklarımız düşülmüş halde.
- İki satışçı, kişi başı haftada 5 ilk görüşme alabiliyor, 20 fırsat taşıyabiliyor.

**30 Nisan itibarıyla gerçekleşen:** 1.080 kişiye ulaşıldı. Görüşme ve fırsatlar ekteki listede. 3 imza var. Açık fırsat 7 (kalan 5'i kaybedildi), hepsi haziran sonuna kadar sonuçlanır.

**Satış Müdürünün mesajı (bu sabah):** "Dört ayda 3 müşteri, hedef 36. Yılın üçte biri geçti, 12 olmalıydı. BDR'lar yeterince çalışmıyor. Bugünden itibaren günlük temas sayısını yüzde 50 artırıyoruz, günde 7 değil 11 kişi. Ayça, BDR'lara sen yaz."

**Not:** Şubatta pazarlamanın verdiği yeni listeye geçtik, daha çok kişi cevap veriyor.
""")


if __name__ == "__main__":
    poyraz()
    pusula()
    kiyi()
    print("written")
