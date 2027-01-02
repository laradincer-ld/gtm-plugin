#!/usr/bin/env python3
"""Self-test for scripts/outreach.py; core/build.py runs it before packaging."""
import datetime as dt, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import outreach as o  # noqa: E402

D = dt.date.fromisoformat
HEAD = "Kadans;Hesap;Kişi (rol);Adım;Tarih;Kanal;Konu;Durum;Sonuç;Güncelleme\n"


def tracker(text, head=HEAD, stop=None, personas=None):
    paths = []
    for t in (head + text, stop):
        if t:
            f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
            f.write(t); f.close(); paths.append(f.name)
    try:
        return o.load([paths[0]], paths[1] if stop else None, personas)
    finally:
        [os.unlink(p) for p in paths]


# what an outcome says
for text, want in {"olumlu (2027-01-12) · toplantı 2027-01-19 10:00": ["meeting", "positive"], "ret (2027-01-12, e-posta) · olumsuz: içeride kuruyor": ["stop"], "OTOMATİK YANIT: 18 Ocak'a kadar izinde": ["automatic"],
                   "Not interested": ["negative"], "Replied: automatic reply": ["automatic"], "ilgilenmiyor": ["negative"], "şimdi değil, nisanda": ["not now"], "yönlendirdi: BT Müdürü": ["referral"], "ulaşılamadı": ["nothing"], "Geri döndü (adres yok)": ["bounced"],
                   "ücretsiz deneme sordu": ["?"], "istek gönderildi, kabul edildi": ["accepted", "nothing"], "": [], "toplantı istemedi, olumsuz": ["negative"]}.items():
    assert o.classes(text) == want, (text, o.classes(text), want)

T = ("K;A;Ali (CISO);1;2027-01-04;E-posta;m1;gönderildi;;2027-01-04\n"
     "K;A;Ali (CISO);2;2027-01-07;Telefon;;yapıldı;olumlu (2027-01-12);2027-01-12\n"
     "K;B;BT Müdürü;1;2027-01-05;E-posta;m2;GÖNDERİLDİ;ret (2027-01-06);2027-01-06\n"
     "K;B;BT Müdürü;2;2027-01-08;LinkedIn;;yapıldı;;2027-01-08\n"
     "K;B;BT Müdürü;3;2027-01-13;E-posta;;bekliyor;;\n"
     "K;C;CISO;1;2027-01-11;E-posta;m1;gönderildi;otomatik yanıt;2027-01-11\n"
     "K;C;CISO;2;2027-01-14;E-posta;m1;bekliyor;;\n"
     "K;D;CISO;1;2027-01-12;E-posta;m1;gönderildi;ulaşmadı;2027-01-12\n"
     "K;E;CISO;1;2027-01-12;E-posta;m1;gönderildi;olumsuz;2027-01-14 rep\n"
     "K;F;CISO;1;2027-01-09;E-posta;m1;gönderildi;bir şey dedi;2027-01-14 rep\n")
S = "Hesap;Kişi (rol);Ret tarihi\nE;CFO;2027-01-13\nC;CISO;2027-01-13\n"
rows, people, bad = tracker(T, stop=S, personas={"CISO": "güvenlik"})
c = o.check(rows, people, bad, D("2027-01-15"))
assert len(c["after_a_stop"]) == 3 and "LinkedIn on 2027-01-08 (yapıldı) after the stop of 2027-01-06" in c["after_a_stop"][0] and "CISO at C: E-posta on 2027-01-14 (bekliyor)" in c["after_a_stop"][2], c
assert c["cannot_be_read"][0].endswith("bir şey dedi") and "2027-01-09 (Saturday)" in c["on_a_day_off"][0] and c["due_and_not_done"] == 2 and c["automatic_answers_not_counted"] == 1 and "CFO at E" in c["wrong"][0], c
assert c["day_of_the_answer_taken_from"] == {"outcome": 2, "last change": 1}, c
w = o.week(rows, people, D("2027-01-11"), D("2027-01-15"))
assert (w["done"], w["first_time"], w["answers"], w["positive_or_meeting"], w["meetings_booked"], w["overdue"]) == (3, 3, 2, 1, 0, 2) and w["answers_by_kind"] == {"positive": 1, "negative": 1}, w
assert w["answers_come_from_people_first_written_to_in_the_week_of"] == {"2027-01-04": 1, "2027-01-11": 1} and [(x["account"], x["days"]) for x in w["waiting_for_us"]] == [("A", 3)] and w["weeks_before"][0]["answers"] == 1, w
# groups on the same day of their life; the undelivered one leaves the base
g = o.groups(people, D("2027-01-19"), 7)["groups"]
assert g[0]["people"] == 3 and g[0]["ripe"] and g[0]["on_day_7"]["answered"]["k"] == 1 and g[1]["undelivered"] == 1 and g[1]["people"] == 2, g        # Ali answered on day 8, the IT manager on day 1
assert not o.groups(people, D("2027-01-15"), 7)["groups"][1]["ripe"]
# a case where message B wins only because it went to the persona that answers
L, n = [], 0
for persona, msg, k, N in (("BT Müdürü", "B", 12, 60), ("BT Müdürü", "A", 3, 12), ("CISO", "B", 0, 10), ("CISO", "A", 3, 60)):
    for i in range(N):
        n += 1
        L.append(f"K;H{n};{persona};1;2027-01-04;E-posta;{msg};gönderildi;{'olumlu (2027-01-08)' if i < k else ''};")
rows, people, bad = tracker("\n".join(L) + "\n")
b = o.by(people, "message", D("2027-02-15"), within="persona")
top = {r["message"]: (r["positive"]["k"], r["people"]) for r in b["by_message"]}
assert top == {"B": (12, 70), "A": (6, 72)} and any(m["field"] == "persona" and m["most_in"].startswith("B") for m in b["not_alike"]) and "--within" in b["reading"], b
inside = {p: {r["message"]: r["positive"]["rate"] for r in t} for p, t in b["within_persona"].items()}
assert inside["BT Müdürü"]["A"] > inside["BT Müdürü"]["B"] and inside["CISO"]["A"] > inside["CISO"]["B"], inside
p = o.by(people, "persona", D("2027-02-15"))["against_the_rest"]
assert len(p) == 1 and p[0]["p"] == p[0]["p_corrected"] == round(o.fisher(15, 72, 3, 70), 3) and p[0]["more_than_chance"], p      # two groups are one comparison
assert o.by(people, "message", D("2027-01-10"))["errors"]
three = o.by(tracker("\n".join(L[:100] + [x.replace(";A;", ";C;").replace(";B;", ";C;") for x in L[100:]]) + "\n")[1], "message", D("2027-02-15"))["against_the_rest"]
assert len(three) == 3 and all(x["p_corrected"] >= x["p"] for x in three) and abs(three[0]["p_corrected"] - min(1, 3 * three[0]["p"])) < 0.003, three
r2, p2, _ = tracker(L[0] + "\n" + L[0] + "\n" + L[1] + "\n")
assert len(r2) == 2 and len(o.TWICE) == 1, o.TWICE
ch = o.by(people, "channel", D("2027-02-15"))
assert ch["positive_answer_came_on"] == {"E-posta": 18} and "against_the_rest" not in ch, ch
s = o.size(0.05, 2, per_week=25, have=100)
assert s["people_in_each_group"] == 435 and s["weeks_to_write_to_them"] == 35 and s["with_the_people_there_are"]["if_one_has"] == 5 and o.fisher(s["with_the_people_there_are"]["the_other_needs_at_least"], 100, 5, 100) < 0.05, s
assert o.size(0.05, 3)["people_in_each_group"] in range(138, 143), o.size(0.05, 3)
x = o.wanted(12, 5, 40)
assert x["new_people_needed"] == 96 and x["range"][0] < 96 < x["range"][1], x
# answers written down in the buyer's own words
for t, c in (("2027-06-04 cevap: Bize yetiyor", "negative"), ("cevap: Depo müdürümle konuşun", "referral"), ("cevap: Bu yıl olmaz, martta arayın", "not now"), ("cevap: Başka bir program kullanıyoruz", "other"), ("cevap yok", "nothing"), ("reply: out of office", "automatic")):
    assert o.classes(t) == [c], (t, o.classes(t))
print("outreach self-test OK")
