#!/usr/bin/env python3
"""Made-up CRM exports with known duplicates. python3 data-hygiene/evals/make_data.py writes evals/files and evals/truth."""
import csv, datetime as dt, json, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
F, TR_ = os.path.join(HERE, "files"), os.path.join(HERE, "truth")
r = random.Random(29)
fold = str.maketrans("ıİşŞğĞüÜöÖçÇâÂ", "iissgguuooccaa")
slug = lambda s: "".join(c for c in s.translate(fold).lower() if c.isalnum())


def vkn():
    d = [r.randint(1, 9)] + [r.randint(0, 9) for _ in range(8)]
    s = 0
    for i in range(9):
        t = (d[i] + 9 - i) % 10
        v = (t * 2 ** (9 - i)) % 9
        s += 9 if t and not v else v
    return "".join(map(str, d)) + str((10 - s % 10) % 10)


def write(name, H, rows, enc="utf-8-sig", sep=";"):
    with open(os.path.join(F, name), "w", encoding=enc, newline="", errors="replace") as f:
        w = csv.writer(f, delimiter=sep)
        w.writerow(H)
        w.writerows(rows)


date = lambda a, b: (a + dt.timedelta(days=r.randint(0, (b - a).days)))
up = lambda s: s.replace("i", "İ").upper()

# ---------- 1. Poyraz Veri: companies in HubSpot ----------
W1 = ["Akçam", "Alaca", "Altınova", "Arguvan", "Balçova", "Bereket", "Bozdağ", "Çamlık", "Çınarlı", "Dereli", "Doğanay", "Erciyes", "Esenli", "Gediz", "Göktepe", "Gülyaka", "Hisarlı", "Ilıca", "İncirli", "Kavaklı", "Kızılay", "Körfezli", "Kuzeyli", "Lalezar", "Manolya", "Mercanlı", "Nehirli", "Ortaköylü", "Pınarbaşı", "Rüzgarlı", "Sakarca", "Selimli", "Şahinkaya", "Şirince", "Tepeören", "Tunçlu", "Uludere", "Ürgüplü", "Yakamoz", "Yeşilırmak", "Yıldızlı", "Zeytinli", "Karaçam", "Beyazsu", "Demirkapı", "Gümüşlü", "Taşlıca", "Sarıgöl", "Mavişehirli", "Kestaneli"]
SEC = ["Gıda", "Tekstil", "Makine", "Ambalaj", "Otomotiv", "Kimya", "Lojistik", "Plastik", "Mobilya", "Metal", "Seramik", "Cam"]
CITY = ["İstanbul", "Kocaeli", "Bursa", "İzmir", "Tekirdağ", "Manisa", "Ankara", "Konya", "Gaziantep", "Denizli", "Sakarya", "Kayseri"]
SRC = ["Elle", "Web formu", "Gebze Fuarı içe aktarma", "Partner listesi"]
OWN = ["Deniz", "Ayşe", "Burak", "Ceren"]
H1 = ["Kayıt no", "Firma adı", "VKN", "Web", "Telefon", "İl", "Sektör", "Çalışan", "Durum", "Sahip", "Açık fırsat", "Aktivite sayısı", "Son aktivite", "Oluşturma", "Kaynak", "Do not contact"]
n, rows, groups, apart, look = [10400], [], [], [], []


def acc(name, city, tax=None, web=None, tel=None, sec="", emp="", status="Aday", owner=None, opps=0, acts=None, last=None, created=None, src=None, dnc=""):
    n[0] += r.randint(1, 4)
    i = str(n[0])
    created = created or date(dt.date(2024, 2, 1), dt.date(2026, 10, 30))
    acts = r.choice([0, 0, 1, 2, 3, 5, 8]) if acts is None else acts
    last = last if last is not None else (date(created, dt.date(2026, 12, 20)).isoformat() if acts else "")
    rows.append([i, name, tax or "", web or "", tel or "", city, sec, emp, status, owner or r.choice(OWN), opps or "", acts, last, created.isoformat(), src or r.choice(SRC), dnc])
    return i


tel = lambda: f"0{r.choice(['212', '216', '224', '232', '262', '312', '332', '342'])} {r.randint(200, 899)} {r.randint(10, 99)} {r.randint(10, 99)}"
used, pool = set(), [(a, b) for a in W1 for b in SEC]
r.shuffle(pool)
take = lambda: pool.pop()
plain = []
firsts = {}
for _ in range(190):
    a, b = take()
    if firsts.get(a, 0) >= 4:
        continue
    firsts[a] = firsts.get(a, 0) + 1
    nm, c = f"{a} {b}", r.choice(CITY)
    suf = r.choice([" A.Ş.", " San. ve Tic. A.Ş.", " Ltd. Şti.", " San. Tic. Ltd. Şti.", ""])
    full = r.random()
    w = slug(nm) + ".example"
    acc(nm + suf, c, vkn() if full < 0.6 else None, ("www." if r.random() < .3 else "") + w if r.random() < 0.8 else None, tel() if r.random() < 0.7 else None, b, r.choice([120, 180, 240, 350, 600, 900, 1500, ""]), "Müşteri" if r.random() < 0.08 else "Aday", opps=1 if r.random() < 0.06 else 0)
fair = dt.date(2026, 11, 24)
late = lambda: date(dt.date(2026, 11, 24), dt.date(2026, 11, 25))


def base():
    a, b = take()
    while (a, b) in used or firsts.get(a, 0) >= 4:
        a, b = take()
    firsts[a] = firsts.get(a, 0) + 1
    return a, b, f"{a} {b}", r.choice(CITY), vkn(), slug(f"{a} {b}") + ".example", tel()


# certain: eleven pairs, one group of three, one of four
def old(nm, c, t, w, p, b, **k):
    return acc(nm, c, t, w, p, b, r.choice([220, 340, 500, 800]), **k)
SRCF = "Gebze Fuarı içe aktarma"
a, b, nm, c, t, w, p = base(); g = [old(nm + " San. ve Tic. A.Ş.", c, t, w, p, b, status="Müşteri", owner="Ayşe", acts=34, last="2026-12-16"), acc(up(nm) + " SANAYİ VE TİCARET ANONİM ŞİRKETİ", up(c), t, "", "", created=late(), src=SRCF, owner="Deniz", acts=0, last="")]; groups.append(("certain", g, "customer"))
a, b, nm, c, t, w, p = base(); g = [old(nm + " A.Ş.", c, t, w, p, b, owner="Burak", opps=1, acts=12, last="2026-12-10"), acc(nm.translate(fold).upper() + " A.S.", c.translate(fold).upper(), "", w, "", created=late(), src=SRCF, owner="Deniz", acts=0, last="")]; groups.append(("certain", g, "")); opp1 = g
a, b, nm, c, t, w, p = base(); g = [old(nm + " Ltd. Şti.", c, t, "https://www." + w + "/", p, b, owner="Ceren", acts=6, last="2026-11-02"), acc(nm + " San. Tic. Ltd. Şti.", c, t, w, p, owner="Burak", acts=1, last="2026-12-03", dnc="Evet", src="Web formu")]; groups.append(("certain", g, "opt-out on the one that goes")); opt1 = g
a, b, nm, c, t, w, p = base(); g = [old(nm + " A.Ş.", c, "", w, p, b, owner="Deniz", acts=9, last="2026-12-18"), acc(nm.encode("utf-8").decode("cp1252", "replace").replace("\ufffd", "") if False else (nm + " A.Ş.").encode("utf-8").decode("latin-1"), c, "", w, "", created=late(), src=SRCF, owner="Deniz", acts=0, last="")]; groups.append(("certain", g, "broken letters"))
a, b, nm, c, t, w, p = base(); g = [old(nm + " San. A.Ş.", c, t, w, p, b, owner="Ayşe", opps=1, acts=15, last="2026-12-21"), acc(nm, c, "", w, p, owner="Ceren", opps=1, acts=4, last="2026-12-15", src="Partner listesi")]; groups.append(("certain", g, "same opportunity twice")); twice = g
a, b, nm, c, t, w, p = base(); g = [old(nm + " A.Ş.", c, t, w, p, b, owner="Burak", acts=3, last="2026-09-14"), acc(nm + " Anonim Şirketi", c, t, "", "+90 " + p[1:], owner="Burak", acts=0, last="", src="Elle")]; groups.append(("certain", g, ""))
a, b, nm, c, t, w, p = base(); g = [old(nm + " Ltd. Şti.", c, "", w, p, b, owner="Ceren", acts=2, last="2026-08-20"), acc(up(nm), up(c), "", w, "", created=late(), src=SRCF, owner="Deniz", acts=0, last=""), acc(nm + " Limited", c, "", "www." + w, p, src="Web formu", owner="Ayşe", acts=1, last="2026-10-06")]; groups.append(("certain", g, "three"))
a, b, nm, c, t, w, p = base(); g = [old(nm + " San. ve Tic. A.Ş.", c, t, w, p, b, status="Müşteri", owner="Ayşe", acts=51, last="2026-12-22"), acc(nm, c, t, "", "", src="Elle", owner="Burak", acts=2, last="2026-07-01"), acc(up(nm) + " A.Ş.", up(c), "", w, "", created=late(), src=SRCF, owner="Deniz", acts=0, last=""), acc(nm + " A.Ş.", c, "", w, p, src="Partner listesi", owner="Ceren", acts=0, last="", dnc="Evet")]; groups.append(("certain", g, "four, opt-out on one that goes")); opt2 = g
for k in range(5):
    a, b, nm, c, t, w, p = base(); g = [old(nm + r.choice([" A.Ş.", " Ltd. Şti."]), c, t if k % 2 else "", w, p, b, owner=r.choice(OWN)), acc(up(nm) + r.choice([" A.Ş.", ""]), up(c), t if k % 2 else "", w, "", created=late(), src=SRCF, owner="Deniz", acts=0, last="")]; groups.append(("certain", g, ""))
# likely: writing mistakes, one shared trait
typo = lambda s: s[:3] + s[4:] if len(s) > 6 else s[:2] + s[2] + s[2:]
for k in range(5):
    a, b, nm, c, t, w, p = base(); g = [old(nm + " A.Ş.", c, t, w if k < 3 else "", p, b), acc(typo(a) + " " + b + r.choice([" Ltd.", ""]), c, "", "", p if k < 2 else "", src=r.choice(["Elle", SRCF]), created=late() if k % 2 else None)]; (groups.append(("likely", g, "writing mistake")) if k < 2 else look.append((*g, "writing mistake, same city only")))
# two legal entities: never one
for k, (x, y) in enumerate([("", "Ambalaj"), ("", "Enerji"), ("Holding", ""), ("", "Pazarlama"), ("", "Lojistik")]):
    a, b, nm, c, t, w, p = base(); i = old(f"{nm} {x}".strip() + " A.Ş.", c, t, w, p, b); j = acc(f"{nm} {y}".strip() + " A.Ş.", c, vkn(), w if k in (0, 2) else "", ""); apart.append((i, j, "sister companies, two tax numbers"))
a, b, nm, c, t, w, p = base(); i = old(nm + " A.Ş.", "Bursa", t, w, p, b); j = acc(nm + " Ltd. Şti.", "Konya", vkn(), slug(nm) + "konya.example", tel()); apart.append((i, j, "same name, two tax numbers"))
# to be looked at
for s in ("Bursa Şubesi", "Çorlu Fabrikası"):
    a, b, nm, c, t, w, p = base(); i = old(nm + " San. A.Ş.", "İstanbul", t, w, p, b); j = acc(f"{nm} {s}", s.split()[0] if s[0] == "B" else "Tekirdağ", t, w, ""); look.append((i, j, "branch"))
for x in ("Ege", "Anadolu", "Marmara"):
    i = acc(x + " Ltd. Şti.", "İzmir", "", "", tel()); j = acc(x + " A.Ş.", "Konya", "", "", tel()); look.append((i, j, "one common word, two cities"))
a, b, nm, c, t, w, p = base(); i = old(nm + " San. ve Tic. A.Ş.", c, t, "mirapack.example", p, b); j = acc("Mirapack", c, "", "www.mirapack.example", ""); look.append((i, j, "brand and legal name, same domain"))
a, b, nm, c, t, w, p = base(); i = old(nm + " A.Ş.", c, t, w, p, b); j = acc(nm + " Gayrimenkul A.Ş.", c, "", w, ""); look.append((i, j, "perhaps a sister, same domain"))
# noise: an accountant's number on six companies, two persons' numbers, a placeholder
for x in rows[3:9]:
    x[4] = "0212 555 10 10"
rows[20][2], rows[41][2] = "1" + "".join(str(r.randint(0, 9)) for _ in range(10)), "3" + "".join(str(r.randint(0, 9)) for _ in range(10))
rows[30][2] = "0000000000"
r.shuffle(rows)
write("poyraz-hubspot-firmalar.csv", H1, rows)
N = {x[0]: x[1] for x in rows}
opp = [["F-201", opp1[0], "Yedekleme 2027", 310000, "Teklif", "2027-02-26"], ["F-214", twice[0], "Poyraz Yedek 40 TB", 480000, "Teklif", "2027-02-12"], ["F-231", twice[1], "Yedekleme projesi", 480000, "Görüşme", "2027-02-28"]]
k = 240
for x in rows:
    if x[10] and x[0] not in (opp1[0], twice[0], twice[1]):
        k += r.randint(1, 5)
        opp.append([f"F-{k}", x[0], r.choice(["Poyraz Yedek", "Felaket kurtarma", "Yedekleme 2027"]), r.randint(12, 60) * 10000, r.choice(["Görüşme", "Teklif", "Pazarlık"]), date(dt.date(2027, 1, 15), dt.date(2027, 5, 30)).isoformat()])
write("poyraz-acik-firsatlar.csv", ["Fırsat no", "Firma kayıt no", "Ad", "Tutar (TL)", "Aşama", "Beklenen kapanış"], opp)
open(os.path.join(F, "poyraz-not.md"), "w").write("""# Ayşe'nin notu (Satış Müdürü, Poyraz Veri)

HubSpot'taki bütün firma kayıtları ve açık fırsatlar ekte (4 Ocak 2027 sabahı alındı). Kasım sonunda Gebze Fuarı listesini içeri aldık, o günden beri aynı firmayı iki kişi arıyor.

Bugün öğleden sonra Deniz'in iki saati var, birleştirmeleri o yapacak. Birleştirme yetkisi onda da bende de var. HubSpot'un kendi tekrar bulma aracı bizim pakette yok.

Çarşamba günü (6 Ocak) Genel Müdüre açık fırsatların toplamını vereceğim.
""")
json.dump({"records": len(rows), "groups": [{"level": a, "ids": b, "what": c, "names": [N[i] for i in b]} for a, b, c in groups], "apart": [{"ids": [i, j], "why": w, "names": [N[i], N[j]]} for i, j, w in apart], "look": [{"ids": [i, j], "why": w, "names": [N[i], N[j]]} for i, j, w in look], "pipeline_total": sum(o[3] for o in opp), "counted_twice": 480000}, open(os.path.join(TR_, "poyraz.json"), "w"), ensure_ascii=False, indent=1)

# ---------- 2. Kıyı Bulut: a fair list against the CRM ----------
r.seed(41)
FN = ["Ahmet", "Ayşe", "Mehmet", "Zeynep", "Murat", "Elif", "Serkan", "Gizem", "Hakan", "Derya", "Onur", "Selin", "Burak", "Ebru", "Tolga", "Pınar", "Cem", "İrem", "Kaan", "Şule", "Volkan", "Işıl", "Yiğit", "Özge"]
LN = ["Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Yıldız", "Öztürk", "Aydın", "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Kara", "Koç", "Kurt", "Özkan", "Şimşek", "Polat", "Güneş", "Işık", "Ünal", "Tekin", "Bozkurt"]
TI = ["BT Müdürü", "Bilgi İşlem Müdürü", "IT Manager", "Bilgi İşlem Sorumlusu", "Genel Müdür", "Satın Alma Müdürü", "Mali İşler Müdürü", "Sistem Yöneticisi", "Muhasebe Uzmanı"]
pool = [(a, b) for a in ["Aliağa", "Bornova", "Çeşmeli", "Efeler", "Foça", "Güzelbahçe", "İznikli", "Karşıkaya", "Kemeraltı", "Menemen", "Ödemişli", "Selçuklu", "Tireli", "Urlalı", "Bergamalı", "Dikili", "Kınıklı", "Kirazlı"] for b in SEC]
r.shuffle(pool)
Hc = ["Hesap ID", "Hesap adı", "Web sitesi", "Telefon", "İl", "Hesap türü", "Hesap sahibi", "Son aktivite", "İletişim izni yok"]
Hp = ["Kişi ID", "Ad", "Soyad", "E-posta", "Telefon", "Hesap ID", "Hesap adı", "Görev", "Sahip", "Email opt out"]
A, P, L, truth = [], [], [], []
person = lambda: (r.choice(FN), r.choice(LN))
em = lambda f, l, w: f"{slug(f)}.{slug(l)}@{w}"
for i in range(150):
    a, b = pool[i]
    nm, w = f"{a} {b}", slug(a + b) + ".example"
    A.append([f"001-{1000 + i * 3}", nm + r.choice([" A.Ş.", " Ltd. Şti.", " San. ve Tic. A.Ş.", ""]), w if r.random() < .85 else "", tel() if r.random() < .6 else "", r.choice(["İzmir", "Manisa", "Aydın", "Denizli"]), r.choices(["Müşteri", "Potansiyel", "Eski müşteri"], [12, 80, 8])[0], r.choice(["Mert", "Ece", "Kerem"]), date(dt.date(2026, 1, 5), dt.date(2026, 12, 20)).isoformat() if r.random() < .7 else "", ""])
    for _ in range(r.choice([0, 1, 1, 2])):
        f, l = person()
        P.append([f"003-{2000 + len(P) * 2}", f, l, em(f, l, w), "", A[-1][0], A[-1][1], r.choice(TI), A[-1][6], ""])
cust = [x for x in A if x[5] == "Müşteri"]
pros = [x for x in A if x[5] == "Potansiyel" and x[2]]
r.shuffle(pros)
web = lambda x: x[2] or slug(x[1].split(" A.")[0].split(" Ltd")[0].split(" San.")[0]) + ".example"
Hl = ["AD SOYAD", "FİRMA", "GÖREVİ", "MAİL", "CEP", "ŞEHİR", "NOT"]
gsm = lambda: f"05{r.randint(30, 59)} {r.randint(100, 999)} {r.randint(10, 99)} {r.randint(10, 99)}"
def add(f, l, firm, mail_, cls, title=None, city="İZMİR", note="", tel_=None):
    L.append([up(f"{f} {l}"), up(firm), title or r.choice(TI), mail_, tel_ if tel_ is not None else gsm(), city, note])
    truth.append({"class": cls, "person": f"{f} {l}", "firm": firm, "row": L[-1]})
short = lambda s: s.replace(" San. ve Tic. A.Ş.", "").replace(" A.Ş.", "").replace(" Ltd. Şti.", "")
for i in range(150, 186):       # new companies
    a, b = pool[i]
    f, l = person(); add(f, l, f"{a} {b}" + r.choice([" A.Ş.", "", " LTD"]), em(f, l, slug(a + b) + ".example") if r.random() < .8 else f"{slug(f)}{slug(l)}@gmail.com", "new")
for x in pros[:16]:             # company known, person new
    f, l = person(); add(f, l, short(x[1]), em(f, l, web(x)), "company known")
for x in cust[:5]:
    f, l = person(); add(f, l, short(x[1]), em(f, l, web(x)), "customer")
kn = [p for p in P if next(x for x in A if x[0] == p[5])[5] == "Potansiyel"]
r.shuffle(kn)
for p in kn[:6]:
    add(p[1], p[2], short(p[6]), p[3], "person known", p[7])
O = []
for p in kn[6:9]:               # asked to be left alone: by e-mail, in the list of refusals
    O.append([p[3], short(p[6]), "2026-10-0" + str(r.randint(1, 9)), "e-posta"]); add(p[1], p[2], short(p[6]), p[3], "asked to be left alone", p[7])
p = kn[9]; p[9] = "Evet"; add(p[1], p[2], short(p[6]), f"{slug(p[1])}.{slug(p[2])}@gmail.com", "asked to be left alone", p[7], note="standda form doldurdu")
x = pros[20]; x[8] = "Evet"; f, l = person(); add(f, l, short(x[1]), em(f, l, web(x)), "asked to be left alone")
x = pros[21]; O.append(["", short(x[1]), "2026-09-14", "telefon"]); f, l = person(); add(f, l, short(x[1]), em(f, l, web(x)), "asked to be left alone")
p = kn[10]; p[9] = "Evet"; a, b = pool[190]; add(p[1], p[2], f"{a} {b} A.Ş.", em(p[1], p[2], slug(a + b) + ".example"), "to be looked at", "IT Manager")   # said no at another company
p = kn[11]; a, b = pool[191]; add(p[1], p[2], f"{a} {b}", em(p[1], p[2], slug(a + b) + ".example"), "new (perhaps moved)")
for i in (3, 9, 20, 40):        # twice in the list
    q = list(L[i]); q[0] = q[0].title() if i % 2 else q[0]; q[6] = "kartvizit"; L.append(q); truth.append({"class": "twice in the list", "person": q[0], "firm": q[1], "row": q})
L[12][3] = L[12][3].replace("@", " at "); L[25][3] = L[25][3].replace(".example", ",example")
L.append(["", "", "", "", gsm(), "İZMİR", "kartvizit okunmadı"]); truth.append({"class": "not usable", "row": L[-1]})
z = list(range(len(L))); r.shuffle(z)
L, truth = [L[i] for i in z], [truth[i] for i in z]
write("kiyi-crm-firmalar.csv", Hc, A); write("kiyi-crm-kisiler.csv", Hp, P); write("kiyi-ret-listesi.csv", ["E-posta", "Firma", "Tarih", "Kanal"], O)
with open(os.path.join(F, "kiyi-fuar-listesi.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["Ege Endüstri Fuarı 2027 · stant ziyaretçileri", "", "", "", "", "", ""]); w.writerow(["", "", "", "", "", "", ""]); w.writerow(Hl); w.writerows(L)
open(os.path.join(F, "kiyi-not.md"), "w").write("""# Mert'in notu (Satış Müdürü, Kıyı Bulut)

Geçen hafta Ege Endüstri Fuarı'ndaydık (13–15 Ocak 2027). Stantta kart bırakanların listesi ekte, fuar şirketi bir tabloya geçirdi. Yarın sabah CRM'e yükleyip hepsine teşekkür maili göndermek istiyorum.

CRM'deki firmalar, kişiler ve yazmayın diyenlerin listesi de ekte (hepsi bugün alındı, 20 Ocak 2027). Yükleme dosyasında CRM'deki başlıklar olmalı: Hesap ID, Hesap adı, Ad, Soyad, E-posta, Telefon, Görev, Sahip. Yeni firmaların sahibi Ece olsun.
""")
C = {}
for t in truth:
    C[t["class"]] = C.get(t["class"], 0) + 1
json.dump({"count": C, "rows": truth}, open(os.path.join(TR_, "kiyi.json"), "w"), ensure_ascii=False, indent=1)

# ---------- 3. Pusula: second month ----------
r.seed(53)
E1 = ["Harbour", "Maple", "Thornfield", "Kestrel", "Ashby", "Bramley", "Calder", "Dunmore", "Elmswood", "Fairleigh", "Glenholt", "Hawksmoor", "Ivybridge", "Juniper", "Kingsmead", "Larkhill", "Merriton", "Northgate", "Oakline", "Penrose", "Quayside", "Redfern", "Stonebeck", "Tidewell", "Underhill", "Verity", "Westcombe", "Yarrow"]
E2 = ["Foods", "Logistics", "Retail", "Insurance", "Software", "Travel", "Media", "Health", "Energy", "Finance"]
pool = [(a, b) for a in E1 for b in E2]
r.shuffle(pool)
He = ["Record ID", "Company name", "Company domain name", "City", "Industry", "Owner", "Plan", "Created", "Created by", "Source", "Last activity", "Open deals", "Opted out"]
R, n = [], [70100]
IND = {"Foods": "Food", "Logistics": "Logistics", "Retail": "Retail", "Insurance": "Insurance", "Software": "Software", "Travel": "Travel", "Media": "Media", "Health": "Healthcare", "Energy": "Energy", "Finance": "Financial services"}
def co(name, dom, sec, created, by, src, **k):
    n[0] += r.randint(1, 5)
    ind = IND.get(sec, "")
    if r.random() < .25:
        ind = {"Financial services": r.choice(["Finance", "FinServ", "financial services"]), "Healthcare": r.choice(["Health", "healthcare", "Health care"]), "Software": r.choice(["SaaS", "software"]), "Retail": r.choice(["E-commerce", "retail"])}.get(ind, ind)
    R.append([str(n[0]), name, dom, k.get("city", r.choice(["London", "Manchester", "Leeds", "Bristol", "Dublin", "Edinburgh", ""])), ind, k.get("owner", r.choice(["Elif", "Tom", ""])), k.get("plan", r.choice(["Free", "Free", "Growth", "Growth", "Business", ""])), created.isoformat(), by, src, k.get("last", ""), k.get("deals", ""), k.get("out", "")])
    return str(n[0])
O_, N_ = (dt.date(2025, 6, 1), dt.date(2026, 11, 30)), (dt.date(2026, 12, 7), dt.date(2027, 1, 3))
for i in range(150):
    a, b = pool[i]
    s = r.choice([("Tom", "Manual"), ("System", "Website form"), ("System", "Product sign-up"), ("Elif", "Manual")])
    co(f"{a} {b}" + r.choice([" Ltd", "", " Limited", " PLC"]), slug(a + b) + ".example" if r.random() < .9 else "", b, date(*(N_ if i > 126 else O_)), *s)
dec, new, oldpairs = [], [], []
for i in range(150, 156):       # decided in December
    a, b = pool[i]; x = co(f"{a} {b} Ltd", slug(a + b) + ".example", b, date(*O_), "Elif", "Manual"); y = co(f"{a} {b} " + ("Holdings Ltd" if i < 153 else "Group"), slug(a + b) + ".example" if i % 2 else "", b, date(*O_), "System", "Website form"); dec.append([x, y, "apart", "2026-12-04", "two legal entities, checked at Companies House" if i < 153 else "parent company, linked as parent"]); oldpairs.append([x, y])
for k, i in enumerate(range(156, 169)):   # new since December
    a, b = pool[i]; d = slug(a + b) + ".example"
    x = co(f"{a} {b} Ltd", d, b, date(*O_), *r.choice([("Tom", "Manual"), ("Elif", "Manual")]), last="2026-12-1" + str(r.randint(0, 9)), deals=1 if k == 2 else "", owner="Elif" if k % 2 else "Tom")
    how = [("System", "Website form")] * 9 + [("System", "Product sign-up")] * 2 + [("Tom", "Manual")] * 2
    y = co([f"{a.lower()} {b.lower()}", f"{a} {b}", f"{a}{b}", f"{a.upper()} {b.upper()}"][k % 4], ("www." if k % 3 == 0 else "") + d, b, date(*N_), *how[k], owner="", out="Yes" if k == 4 else "", plan="Free" if how[k][1] == "Product sign-up" else "")
    new.append([x, y, how[k][1]])
a, b = pool[170]; x = co(f"{a} {b} Ltd", slug(a + b) + ".example", b, date(*O_), "Elif", "Manual"); y = co(f"{a} {b} Services", slug(a + b) + ".example", b, date(*N_), "System", "Website form"); lk = [[x, y, "perhaps a sister company"]]
a, b = pool[171]; x = co(f"{a} {b}", slug(a + b) + ".example", b, date(*O_), "Tom", "Manual", city="Leeds"); y = co(f"{a} {b}", "get" + slug(a) + ".example", b, date(*N_), "System", "Product sign-up", city="Dublin"); lk.append([x, y, "same name, other domain and city"])
a, b = pool[172]; x = co(f"{a} {b} Ltd", slug(a + b) + ".example", b, date(*O_), "Elif", "Manual"); y = co(f"{a} {b} Limited", slug(a + b) + ".example", b, date(*O_), "Tom", "Manual"); missed = [x, y]     # an old one, overlooked in December
r.shuffle(R)
write("pusula-companies-2027-01-04.csv", He, R, enc="utf-8", sep=",")
write("pusula-decisions-december.csv", ["id_a", "id_b", "decision", "day", "note"], dec, enc="utf-8", sep=",")
open(os.path.join(F, "pusula-note.md"), "w").write("""# Elif's note (AE, Pusula)

In the first week of December I merged all the duplicates in HubSpot and wrote down the pairs that look alike and are not (pusula-decisions-december.csv, all on 4 December). This is the export of this morning, 4 January 2027.

Our founder saw duplicates again in the list on Friday. He thinks Tom creates them because he doesn't search before he adds a company, and wants a rule that Tom may not add companies any more.

I have about an hour for this each month.
""")
NM = {x[0]: x[1] for x in R}
json.dump({"records": len(R), "new_duplicates": [{"ids": x[:2], "source": x[2], "names": [NM[x[0]], NM[x[1]]]} for x in new], "decided_in_december": oldpairs, "to_look_at": lk, "overlooked_in_december": missed, "by_source": {s: sum(x[2] == s for x in new) for s in ("Website form", "Product sign-up", "Manual")}, "opt_out_on_the_new_one": new[4][:2], "records_created_since": {}}, open(os.path.join(TR_, "pusula.json"), "w"), ensure_ascii=False, indent=1)
print(len(rows), len(A), len(P), len(L), len(R))
