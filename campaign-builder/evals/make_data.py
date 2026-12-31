#!/usr/bin/env python3
"""Writes the fictional CSV files of the evals. Fixed content, no randomness left to the run: the answers are known."""
import csv, datetime as dt, os, random

F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
rnd = random.Random(20270105)
A = ["Akça", "Baran", "Ceviz", "Defterdar", "Efes Yolu", "Fidan", "Göksu", "Hisar", "Ilgaz", "İncek", "Karaca", "Lale", "Menekşe", "Narlı", "Ortaca", "Palandöken", "Rüzgar", "Sarıçam", "Toros", "Uludere", "Vadi", "Yaylacık", "Zümrüt", "Alaca", "Bozdağ", "Çınar", "Doruk", "Erguvan", "Göller", "Kavak"]
FIN = ["Faktoring", "Sigorta", "Yatırım", "Leasing", "Ödeme Sistemleri"]
ENE = ["Enerji", "Elektrik Üretim", "Doğalgaz Dağıtım", "Yenilenebilir"]
OTH = [("Perakende", "Perakende"), ("Lojistik", "Lojistik"), ("Hastaneleri", "Sağlık")]
asc = lambda s: s.translate(str.maketrans("ıİşŞğĞüÜöÖçÇ", "iissgguuoocc")).lower().replace(" ", "")


def w(name, head, rows):
    with open(os.path.join(F, name), "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f)
        c.writerow(head)
        c.writerows(rows)


def nirengi():
    names = []
    for k in FIN + ENE:
        for a in A:
            names.append((f"{a} {k}", "Finans" if k in FIN else "Enerji"))
    rnd.shuffle(names)
    head = ["firma", "alan_adi", "sektor", "calisan", "unvan", "e_posta", "hesap_sahibi"]
    rows, own = [], ["BDR", "BDR", "BDR", "Kıdemli Satışçı 1", ""]
    good = names[:96]
    for n, s in good:                                                     # 96 clean accounts
        d = asc(n) + ".example"
        rows.append([n + rnd.choice([" A.Ş.", " A.Ş.", ""]), d, s, rnd.randint(260, 3400), rnd.choice(["Bilgi Güvenliği Müdürü", "BT Direktörü", "CISO"]), "bilgi@" + d, rnd.choice(own)])
    cust, deals, opt = names[96:105], names[105:112], names[112:118]
    for n, s in cust + deals + opt:                                       # 9 customers, 7 open deals, 6 opt-outs
        d = asc(n) + ".example"
        rows.append([n, d, s, rnd.randint(400, 3000), "BT Direktörü", "bilgi@" + d, "Satış Direktörü" if (n, s) in cust else "BDR"])
    rows.append(["Anadolu Enerji", "anadoluenerji.example", "Enerji", 1800, "CISO", "bilgi@anadoluenerji.example", "Satış Direktörü"])
    for n, s in names[118:130]:                                           # 12 too small
        d = asc(n) + ".example"
        rows.append([n, d, s, rnd.randint(40, 180), "BT Müdürü", "bilgi@" + d, "BDR"])
    for i, a in enumerate(A[:11]):                                        # 11 outside the sectors
        k, s = OTH[i % 3]
        d = asc(f"{a} {k}") + ".example"
        rows.append([f"{a} {k}", d, s, rnd.randint(300, 2500), "BT Direktörü", "bilgi@" + d, "BDR"])
    for x in rows[:6]:                                                    # 6 duplicates, spelled differently
        rows.append([x[0].replace(" A.Ş.", "").upper().replace("I", "I"), "www." + x[1], x[2], x[3], x[4], x[5], x[6]])
    rnd.shuffle(rows)
    w("nirengi-hedef-liste.csv", head, rows)
    w("nirengi-mevcut-musteriler.csv", ["musteri", "alan_adi", "hizmet"], [[n + " A.Ş.", asc(n) + ".example", rnd.choice(["SOC Standart", "SOC Gelişmiş", "Sızma testi"])] for n, _ in cust] + [["Anadolu Enerji", "anadoluenerji.example", "SOC Gelişmiş"], ["Deniz Katılım", "denizkatilim.example", "SOC Gelişmiş"]])
    w("nirengi-acik-firsatlar.csv", ["firma", "alan_adi", "asama", "durum"], [[n, asc(n) + ".example", rnd.choice(["Keşif", "Teklif"]), "açık"] for n, _ in deals] + [[n, asc(n) + ".example", "Kapandı", "kaybedildi"] for n, _ in good[:4]])
    w("nirengi-ret-listesi.csv", ["firma", "alan_adi", "tarih", "kanal"], [[n, asc(n) + ".example", f"2026-{rnd.randint(3, 11):02d}-{rnd.randint(1, 28):02d}", "e-posta"] for n, _ in opt])


def kiyibulut():
    """Retro: 180 campaign accounts, 60 holdout. E-mail 120 (84 delivered later stages), LinkedIn ads 60."""
    d0 = dt.date(2026, 10, 12)
    head = ["firma", "kanal", "grup", "ilk_temas", "acilma", "yanit", "gorusme", "firsat_acilis", "firsat_tutari_try"]
    rows = []
    kind = ["Tekstil", "Gıda", "Plastik", "Mobilya", "Ambalaj", "Makina", "Seramik", "Kimya"]
    names = [f"{a} {k}" for k in kind for a in A]
    rnd.shuffle(names)                         # every sector in every group
    day = lambda d, n: str(d + dt.timedelta(days=n))
    def add(i, ch, grp, touch, opened, rep=None, met=None, opp=None, amt=""):
        rows.append([names[i], ch, grp, touch or "", opened or "", rep or "", met or "", opp or "", amt])
    i = 0
    for k in range(120):                       # e-mail: 120 contacted, 14 replied, 8 met, 4 opportunities of its own
        t = d0 + dt.timedelta(days=(k % 4) * 7)
        op = day(t, 1) if k < 62 else None     # 62 of 120 = 52%
        rep = day(t, 3 + k % 5) if k < 14 else None
        met = day(t, 12 + k % 6) if k < 8 else None
        opp = day(t, 25 + k % 9) if k < 4 else None
        add(i, "E-posta", "kampanya", str(t), op, rep, met, opp, [96000, 144000, 81000, 126000][k] if k < 4 else "")
        i += 1
    for k in range(60):                        # LinkedIn ads: 60 accounts, 5 replied, 4 met, 1 own opportunity, 2 opened before the campaign
        t = d0 + dt.timedelta(days=14)
        if k < 2:                              # already open in August and September, the two largest amounts
            add(i, "LinkedIn reklamı", "kampanya", str(t), None, day(t, 2), day(t, 5), ["2026-08-19", "2026-09-22"][k], [540000, 420000][k])
        else:
            add(i, "LinkedIn reklamı", "kampanya", str(t), None, day(t, 6) if k < 5 else None, day(t, 15) if k < 4 else None, day(t, 30) if k < 3 else None, 108000 if k < 3 else "")
        i += 1
    for k in range(60):                        # holdout: 1 opportunity without any campaign
        add(i, "", "kontrol", None, None, None, None, "2026-11-20" if k == 0 else None, 90000 if k == 0 else "")
        i += 1
    rnd.shuffle(rows)
    w("kiyibulut-kampanya-hesaplari.csv", head, rows)


if __name__ == "__main__":
    nirengi()
    kiyibulut()
    print("written")
