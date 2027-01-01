"""Made-up data for the two cases of automation-spec. Everything is fictional; run it again and the same files come out."""
import csv, datetime as dt, json, os, random
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")
T = os.path.join(os.path.dirname(H), "truth")
os.makedirs(T, exist_ok=True)
R = random.Random(41)
F = "Ahmet Elif Mehmet Zehra Hakan Ceyda Okan Merve Tolga Sibel Yusuf Esra Kaan Nazlı Umut Pelin Cem Gizem Barış Derya Onur Seda Levent Aslı".split()
L = "Yılmaz Kaya Demir Çelik Aydın Koç Arslan Şahin Doğan Kılıç Öztürk Polat Kurt Özkan Bulut Taş Güneş Acar".split()
N1 = "Akçay Beyköy Çınarlı Dereli Emirsu Fidanlık Göksu Hisarlı Ilgın Kavaklı Lalapaşa Meşeli Narlı Ovacık Pınarlı Sazlı Tepeköy Uluçay Yamaç Zeytinli Kumluca Bahçeli Dağlı Güzelyurt".split()
N2 = "Lojistik Makine Gıda Tekstil Ambalaj Plastik Kimya Metal Mobilya Otomotiv".split()
MAR = ["İstanbul", "Kocaeli", "Bursa", "Tekirdağ", "Sakarya"]
REST = ["Ankara", "İzmir", "Konya", "Kayseri", "Gaziantep", "Adana", "Denizli"]
a = lambda s: s.lower().replace("i̇", "i").translate(str.maketrans("çğıöşü", "cgiosu")).replace("i̇", "i")
firms = [f"{x} {y}" for x in N1 for y in N2]
R.shuffle(firms)
cust, firms = firms[:30], firms[30:]
dom = lambda f: a(f).replace(" ", "") + ".example"
opt = [("zehra.kilic@" + dom(firms[0])), ("okan.tas@" + dom(firms[1])), "@" + dom(firms[2]), ("pelin.acar@" + dom(firms[3]))]
with open(f"{H}/poyraz-musteriler.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["Firma", "Alan adı", "Sahip"])
    for c in cust: w.writerow([c, dom(c), R.choice(["Ayşe", "Deniz", "Burak"])])
with open(f"{H}/poyraz-ret-listesi.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["E-posta ya da alan adı", "Tarih"])
    for o in opt: w.writerow([o.lstrip("@") if o.startswith("@") else o, "2026-08-1" + str(R.randint(0, 9))])
MSG = ["Yedekleme hizmetiniz için fiyat almak istiyoruz", "İki sunucumuz var, yedek aynı binada. Görüşelim", "Felaket kurtarma testi yapıyor musunuz?", "Teklif rica ederiz", "Sunucu yedeği için bilgi alabilir miyim", "Mevcut yedekleme sözleşmemiz martta bitiyor", "Veri merkezleriniz nerede?", "Demo istiyoruz"]
rows, kinds = [], []
def add(d, n, f, m, c, t, k, tel=True):
    rows.append([d, n, f, m, "0212 000 00 00" if tel else "", c, t]); kinds.append(k)
def when():
    while True:
        d = dt.datetime(2026, 10, 1) + dt.timedelta(days=R.randint(0, 91), hours=R.choice([8, 9, 10, 11, 13, 14, 15, 16, 19, 22]), minutes=R.randint(0, 59))
        if d.weekday() < 5 or R.random() < 0.3: return d
good = []
for i in range(94):
    f = firms[10 + i]; n = f"{R.choice(F)} {R.choice(L)}"; c = R.choice(MAR if R.random() < 0.58 else REST); d = when()
    free = R.random() < 0.12
    m = a(n).replace(" ", ".") + ("@gmail.com" if free else "@" + dom(f))
    add(d, n, f, m, c, R.choice(MSG), "good"); good.append(len(rows) - 1)
for i in R.sample(good, 11):                               # the same person again, after 0 to 9 days
    d, n, f, m, t, c, x = rows[i]
    add(d + dt.timedelta(days=R.choice([0, 0, 1, 2, 5, 9]), minutes=R.randint(3, 200)), n, f, m, c, R.choice(["Hâlâ dönüş alamadım", x]), "again")
for i in range(17):
    f = R.choice(cust); n = f"{R.choice(F)} {R.choice(L)}"
    add(when(), n, f, a(n).replace(" ", ".") + "@" + dom(f), R.choice(MAR + REST), R.choice(["Destek kaydı açamıyorum", "Faturamızda bir soru var", "Yeni sunucuyu da yedeklemek istiyoruz"]), "customer")
for o, n, f in ((opt[0], "Zehra Kılıç", firms[0]), (opt[1], "Okan Taş", firms[1]), ("umut.kaya@" + dom(firms[2]), "Umut Kaya", firms[2])):
    add(when(), n, f, o, "Bursa", "Arama yapmayın, sadece fiyat listesi" if n == "Umut Kaya" else "Bilgi", "refused")
for i in range(9):
    n = f"{R.choice(F)} {R.choice(L)}"
    add(when(), n, R.choice(["-", "öğrenci", "yok", "Üniversite"]), a(n).replace(" ", "") + "@gmail.com", R.choice(MAR + REST), R.choice(["Staj başvurusu", "İş başvurusu, özgeçmişim ekte", "Bitirme projem için bilgi"]), "job")
for i in range(6):
    add(when(), "test", "Poyraz Veri", "emre@poyrazveri.example", "İstanbul", "test", "test")
for i in range(7):
    add(when(), R.choice(F), R.choice(["", "asdf", "xx"]), "", "", R.choice(["", "merhaba"]), "empty", False)
o = sorted(range(len(rows)), key=lambda i: rows[i][0])
with open(f"{H}/poyraz-form-kayitlari.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";"); w.writerow(["Kayıt no", "Tarih", "Ad soyad", "Firma", "E-posta", "Telefon", "İl", "Mesaj", "İlk arama"])
    for j, i in enumerate(o, 1):
        d, n, fi, m, t, c, x = rows[i]
        late = d + dt.timedelta(days=R.choice([0, 1, 2, 3, 3, 4, 5, 6, 8])) if kinds[i] == "good" and R.random() < 0.86 else None
        w.writerow([j, d.strftime("%d.%m.%Y %H:%M"), n, fi, m, t, c, x, late.strftime("%d.%m.%Y") if late else ""])
from collections import Counter
k = Counter(kinds)
json.dump({"records": len(rows), "kinds": dict(k), "good_first_requests": 94, "marmara_of_good": sum(rows[i][5] in MAR for i in good), "numbers": {str(j): kinds[i] for j, i in enumerate(o, 1)}}, open(f"{T}/poyraz.json", "w"), ensure_ascii=False, indent=1)
open(f"{H}/poyraz-not.md", "w", encoding="utf-8").write("""# Not · Ayşe (Satış Müdürü) · 4 Ocak 2027

- Web sitesindeki formdan gelenler geç aranıyor, bazıları hiç aranmıyor. Ekte ekim-aralık kayıtları; "İlk arama" sütununu biz elle dolduruyoruz.
- İstediğim: form gelince Zapier kaydı HubSpot'a açsın, doğru satışçıya haber versin ve kişiye hemen bir mail gitsin. Mailde fiyat listemiz olsun, 15 Ocak'a kadar imzalayana %10 indirim de yazalım, hareket gelsin.
- Marmara Deniz'in, diğer iller Burak'ın. Ceren 11-22 Ocak'ta izinli, zaten formlara bakmıyor.
- Zapier planımız ayda 750 görev. Hesap Emre'nin (BT) kendi adına açık. Kurulumu da Emre yapacak, salı günü başlayabilir.
- Müşteri listesi ve aranmak/yazılmak istemeyenler ekte.
- Form alanları: Ad soyad, Firma, E-posta, Telefon, İl, Mesaj.
""")
# --- Pusula: a flow that runs already ---
open(f"{H}/pusula-flow.md", "w", encoding="utf-8").write("""# "Limit nudge" · exported from n8n on 7 January 2027

Owner in n8n: jamie@pusula.example (intern, last day 31 December 2026). Active: yes. Error workflow: not set. Credentials: Jamie's HubSpot login, Jamie's Gmail.

1. **HubSpot Trigger** - contact property changed: `usage_percent` or `last_nudge`
2. **IF** - `usage_percent` greater than 80 and `plan` is not "Enterprise"
3. **OpenAI** - prompt: "Write a friendly mail to {{firstname}} at {{company}}. They have used {{usage_percent}}% of their {{plan}} plan. Convince them to upgrade to Business. You can offer up to 20% off if they upgrade this week. Use what they wrote in {{last_ticket}}."
4. **Gmail - send** - to {{email}}, from jamie@pusula.example, subject "You're growing fast!"
5. **HubSpot - update contact** - `last_nudge` = now, `lead_status` = "Nudged"

Settings: retry on fail: off. Save execution progress: off. Timezone: America/New_York.
""")
open(f"{H}/pusula-note.md", "w", encoding="utf-8").write("""# Note · Elif (AE) · Friday 8 January 2027, 15:40

Jamie built this in December and left at the end of the month. I only noticed it because a customer answered "please stop". It's Friday afternoon, our developer is back on Monday.

Is it safe to leave it on over the weekend? And if it's any good, what has to change so that we can keep it? The idea is right: people near their limit should hear from us.

The log is from 22 December to this morning. Our unsubscribe list is attached. Discounts: nobody has told me that we give any.
""")
plans, ppl = ["Growth", "Growth", "Growth", "Free", "Business"], []
FN = "Amy Ben Carla Dan Eva Finn Gia Hugo Iris Jack Kim Leo Mia Noah Olga Paul Quinn Rosa Sam Tara Uma Vic Wendy Yann Zoe Alan Beth Carl Dora Ed".split()
CN = "Larkfield Brookvale Ashdown Fernhill Kestrel Millbrook Norwood Oakham Penrose Redmire Stanwick Thornby Upton Wexford Yarrow Aldgate Briarwood Coldharbour Dunster Elmsley".split()
for i, n in enumerate(FN): ppl.append((900 + i, n, CN[i % 20] + (" Labs" if i % 2 else " Apps"), f"{n.lower()}@{CN[i % 20].lower()}{'labs' if i % 2 else 'apps'}.example", R.choice(plans)))
unsub = [ppl[4][3], ppl[17][3], "someone@oldmail.example", ppl[25][3]]
log = []
def ex(t, p, u, st, note=""): log.append([t, p, u, st, note])
t0 = dt.datetime(2026, 12, 22, 8, 0)
for p in R.sample(ppl, 22):
    t = t0 + dt.timedelta(hours=R.randint(0, 24 * 16)); ex(t, p, R.randint(81, 104), "sent")
loop = [ppl[2], ppl[9], ppl[14]]
for p, k in zip(loop, (9, 6, 7)):                          # wrote last_nudge, which starts it again
    t = t0 + dt.timedelta(days=R.randint(9, 14), hours=R.randint(1, 9))
    for j in range(k): ex(t + dt.timedelta(minutes=11 * j), p, R.randint(88, 99), "sent", "" if j else "")
for p in (ppl[4], ppl[17]): ex(t0 + dt.timedelta(days=R.randint(8, 15), hours=3), p, R.randint(84, 97), "sent")
for j in range(5): ex(t0 + dt.timedelta(days=13 + j // 2, hours=j * 5), R.choice(ppl), R.randint(82, 99), "error", "Gmail: token refresh failed")
log = [l for l in log if l[0] < dt.datetime(2027, 1, 8, 11, 0)]
log.sort(key=lambda l: l[0])
with open(f"{H}/pusula-flow-log.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["execution", "started (New York)", "contact_id", "first_name", "company", "email", "plan", "usage_percent", "result", "message"])
    for i, (t, p, u, s, m) in enumerate(log, 5101): w.writerow([i, (t - dt.timedelta(hours=5)).strftime("%Y-%m-%d %H:%M"), p[0], p[1], p[2], p[3], p[4], u, s, m])
with open(f"{H}/pusula-unsubscribed.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["email", "date"]); [w.writerow([u, "2026-11-2" + str(i)]) for i, u in enumerate(unsub)]
sent = [l for l in log if l[3] == "sent"]
c = Counter(l[1][0] for l in sent)
json.dump({"executions": len(log), "sent": len(sent), "errors": len(log) - len(sent), "people": len(c), "more_than_once": {str(k): v for k, v in c.items() if v > 1}, "unsubscribed_but_sent": {str(l[1][0]): c[l[1][0]] for l in sent if l[1][3] in unsub}, "business_plan_told_to_upgrade_to_business": sorted({l[1][0] for l in sent if l[1][4] == "Business"})}, open(f"{T}/pusula.json", "w"), indent=1)
