"""Made-up files for the two cases of event-playbook. Everything is fictional."""
import csv, json, os, random
B = os.path.dirname(os.path.abspath(__file__))
H, T = os.path.join(B, "files"), os.path.join(B, "truth")
os.makedirs(T, exist_ok=True)
R = random.Random(77)
F = "Ahmet Elif Mehmet Zehra Hakan Ceyda Okan Merve Tolga Sibel Yusuf Esra Kaan Nazlı Umut Pelin Cem Gizem Barış Derya Onur Seda Levent Aslı".split()
L = "Yılmaz Kaya Demir Çelik Koç Arslan Şahin Doğan Öztürk Polat Kurt Özkan Bulut Taş Güneş Acar".split()
C1 = "Akçay Beyköy Çınarlı Dereli Emirsu Fidanlık Göksu Hisarlı Ilgın Kavaklı Meşeli Narlı Ovacık Sazlı Uluçay Yamaç Zeytinli Kumluca Bahçeli Dağlı".split()
C2 = "Lojistik Makine Gıda Tekstil Ambalaj Plastik Kimya Metal Mobilya Otomotiv".split()
a = lambda s: s.lower().replace("i̇", "i").translate(str.maketrans("çğıöşü", "cgiosu")).replace("i̇", "i")
firms = [f"{x} {y}" for x in C1 for y in C2]; R.shuffle(firms)
dom = lambda f: a(f).replace(" ", "") + ".example"
names = [f"{x} {y}" for x in F for y in L]; R.shuffle(names)
HOT = ["Sözleşmesi nisanda bitiyor, teklif istedi", "Fiyat sordu, 3 sunucu, mart sonuna kadar karar verecekler", "Gelin yerinde bakın dedi. Yedek aynı odada", "Demo istiyor, patron da gelecek", "Denetim var 15 marta kadar geri dönüş testi göstermek zorunda", "Teklif istedi, 400 kişi, iki fabrika", "Geçen ay veri kaybetmişler, hemen görüşmek istiyor", "Pazartesi beni arayın dedi, sözleşme yenileme var"]
WARM = ["Geri dönüş testini nasıl yapıyorsunuz diye sordu", "Demoyu izledi, yedek şu an kendi binalarında", "İki veri merkezi ilgisini çekti", "BT müdürü, sunucularını sordu, kararı yıl sonu", "Yedekleri elle alıyorlarmış", "Demo izledi, broşür aldı", "Mevcut firmadan memnun değil ama acelesi yok"]
COLD = ["Broşür aldı", "Çekilişe katıldı", "Kartını bıraktı", "Kalem aldı, geçiyordu", "Selam verdi", ""]
rows, kind = [], []
def add(n, f, m, t, c, note, k, who): rows.append([n, f, m, t, c, note, who]); kind.append(k)
i = 0
def nx():
    global i
    i += 1
    return names[i], firms[i]
W = ["Deniz", "Burak", "Ceren", "Ayşe"]
TT = ["BT Müdürü", "BT Altyapı Yöneticisi", "Genel Müdür Yardımcısı", "Sistem Yöneticisi"]
CT = ["Bursa", "Kocaeli", "İstanbul", "Eskişehir", "Ankara", "Balıkesir"]
mail = lambda n, f: a(n).replace(" ", ".") + "@" + dom(f)
for x in HOT: n, f = nx(); add(n, f, mail(n, f), R.choice(TT), R.choice(CT), x, "hot", R.choice(W))
n, f = nx(); add(n, f, mail(n, f), "BT Müdürü", "Bursa", "Çok ilgilendi, yarım saat konuştuk. Geçen ay Yedekpro ile 3 yıllık imzalamışlar", "signed", "Burak")
n, f = nx(); add(n, f, mail(n, f), "BT Müdürü", "Kocaeli", "Ceren %20 indirim yaparız dedi, teklif bekliyor", "hot-promise", "Ceren")
for j in range(21): n, f = nx(); add(n, f, mail(n, f), R.choice(TT), R.choice(CT), R.choice(WARM), "warm", R.choice(W))
for j in range(30): n, f = nx(); add(n, f, mail(n, f) if R.random() > .1 else a(n).replace(" ", "") + "@gmail.com", R.choice(["Satın Alma Uzmanı", "Muhasebe", "Üretim Şefi", "BT Uzmanı"]), R.choice(CT), R.choice(COLD), "cold", R.choice(W))
stud = [("Ege Korkmaz", "Uludağ Üniversitesi", "ogrenci.ege@gmail.com", "Öğrenci", "Staj sordu"), ("Su Tuna", "Öğrenci", "sutuna@gmail.com", "Öğrenci", "Bitirme projesi"), ("Kerem Soylu", "Yedekpro", "kerem@yedekpro.example", "Satış", "Fiyat sordu, teklif istedi"), ("Deniz", "Poyraz Veri", "deniz@poyrazveri.example", "", "deneme kaydı"), ("Aylin Er", "Fuar Dergisi", "aylin@fuardergisi.example", "Reklam", "İlan satmak istiyor")]
for s in stud: add(s[0], s[1], s[2], s[3], "Bursa", s[4], "out", R.choice(W))
custs = []
for x in ("Destek geç dönüyor diye şikâyet etti", "Yeni fabrika açıyorlar, onu da yedekleyelim dedi", "Selam verdi", "Yenilemeyi konuşmak istiyor", "Arkadaşını getirdi"):
    n, f = nx(); custs.append(f); add(n, f, mail(n, f), "BT Müdürü", R.choice(CT), x, "customer", R.choice(W))
deals = []
for x in ("Teklifi aldık, iki sorum var dedi", "Karar 5 Mart'ta"):
    n, f = nx(); deals.append(f); add(n, f, mail(n, f), "BT Müdürü", R.choice(CT), x, "deal", R.choice(W))
ref = []
for x in ("Broşür aldı", "Demoyu izledi"):
    n, f = nx(); ref.append(mail(n, f)); add(n, f, ref[-1], "BT Müdürü", "Bursa", x, "refused", R.choice(W))
for q, nt in ((0, "Tekrar geldi, fabrika ziyareti için salı uygun"), (12, "Broşür aldı"), (40, "Kartını bıraktı")):
    r = rows[q]; add(r[0].upper().replace("i", "İ") if q == 0 else r[0], r[1].upper() if q == 0 else r[1] + " A.Ş.", r[2], r[3], r[4], nt, "again", "Ayşe")
o = list(range(len(rows))); R.shuffle(o)
with open(f"{H}/poyraz-fuar-kartlari.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["No", "Ad soyad", "Firma", "E-posta", "Görev", "İl", "Not", "Kim konuştu"])
    for j, x in enumerate(o, 1): w.writerow([j] + rows[x])
with open(f"{H}/poyraz-crm-firmalar.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["Firma", "Alan adı", "Durum", "Açık fırsat", "Sahip"])
    L2 = [(c + " A.Ş.", dom(c), "Müşteri", "", s) for c, s in zip(custs, ["Ayşe", "Deniz", "Ceren", "Burak", "Deniz"])] + [(d, dom(d), "Aday", "Evet", s) for d, s in zip(deals, ["Burak", "Ceren"])] + [(firms[150 + k], dom(firms[150 + k]), R.choice(["Aday", "Müşteri", "Eski müşteri"]), "", R.choice(W)) for k in range(40)]
    R.shuffle(L2); w.writerows(L2)
with open(f"{H}/poyraz-ret-listesi.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["E-posta", "Tarih"]); [w.writerow([m, "2026-09-14"]) for m in ref + ["eski@baska.example"]]
from collections import Counter
json.dump({"cards": len(rows), "kinds": dict(Counter(kind)), "by_number": {str(j): {"kind": kind[x], "name": rows[x][0], "company": rows[x][1]} for j, x in enumerate(o, 1)}}, open(f"{T}/poyraz.json", "w"), ensure_ascii=False, indent=1)
open(f"{H}/poyraz-not.md", "w", encoding="utf-8").write("""# Not · Ayşe (Satış Müdürü) · 12 Şubat 2027 Cuma, 18:30

Bursa'daki fuar bugün bitti (11-12 Şubat). Kartların hepsi ekte, CRM'deki firmalar ve ret listesi de. Pazartesi sabah 09:00'da ekibe kim kimi arayacak söylemem lazım.

- Ekip: Deniz, Burak ve ben. Ceren 15-19 Şubat'ta izinli. Herkes günde en çok 6 kişiye düzgün dönebilir.
- Marmara'yı paylaşmıyoruz, kim boşsa o alır. Müşteriler ve açık fırsatlar kendi sahibinde kalsın.
- Kartlarda herkese "iki gün içinde döneriz" dedik.
- Mailler onunla konuşan kişiden gitsin, mümkünse.
""")
open(f"{H}/pusula-note.md", "w", encoding="utf-8").write("""# Note · Elif (AE) · Monday 11 January 2027

We want to host an evening for product leads in London on **Thursday 25 February 2027**, 18:30 to 21:00. The founder has booked a room for 40 and will talk for 20 minutes about how product teams decide what to drop. He'd like "a full room and some Enterprise deals".

- It's Tom and me. Tom is away 8-12 February. I'm at a customer on 24 February all day. The founder arrives from Istanbul on the 25th at 15:00.
- I can spend about a day a week on it, Tom half a day.
- Attached: the accounts we could invite (54). About 30 of them are Growth or Business customers in London with 200+ staff. We may e-mail our own customers about events; for the rest I'm not sure what we may do.
- Last evening (October, Istanbul): 61 registered, 27 came, nobody wrote anything down. Two weeks later I couldn't remember who was who.
- Budget for food and drinks is fine. No photographer, no give-aways.

What do we have to do by when, and can the two of us handle it?
""")
FN = "Amy Ben Carla Dan Eva Finn Gia Hugo Iris Jack Kim Leo Mia Noah Olga Paul Quinn Rosa Sam Tara".split()
CN = "Larkfield Brookvale Ashdown Fernhill Kestrel Millbrook Norwood Oakham Penrose Redmire Stanwick Thornby Upton Wexford Yarrow Aldgate Briarwood Coldharbour Dunster Elmsley Farley Granton Hollis Inkwell Jarrow Kelby Lowther".split()
with open(f"{H}/pusula-accounts.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["account", "relation", "plan", "employees", "city", "product lead (role)", "last contact", "note"])
    for k in range(54):
        cu = k < 34
        w.writerow([CN[k % 27] + (" Labs" if k < 27 else " Group"), "customer" if cu else "prospect", R.choice(["Growth", "Growth", "Business"]) if cu else "", R.choice([220, 340, 480, 650, 900, 1300]) if k < 30 or k > 40 else R.choice([20, 45, 80]), "London" if k < 31 or k % 3 else R.choice(["Leeds", "Bristol"]), R.choice(["Head of Product", "Product Director", "Senior PM", "unknown"]), f"2026-{R.randint(6, 12):02d}-{R.randint(1, 28):02d}" if cu or R.random() < .4 else "", {3: "asked for SSO in December", 7: "said 'talk to me after our launch in February'", 12: "complained about overage bill", 19: "on Business, 24 seats wanted", 44: "asked not to be e-mailed"}.get(k, "")])
