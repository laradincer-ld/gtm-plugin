#!/usr/bin/env python3
"""python3 data-hygiene/evals/selftest.py: names and rules on small examples, then the made-up exports against their known answers."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import hygiene as h

cmp_ = lambda a, b: h.compare(h.name(a), h.name(b))
for a, b, want in (("Işık Tekstil A.Ş.", "IŞIK TEKS. SAN. TİC. LTD.ŞTİ.", "same"), ("İnci Kimya", "Inci Kimya Sanayi", "same"), ("Mavi Makina", "MAVİ MAKİNE SANAYİ VE TİCARET ANONİM ŞİRKETİ", "same"), ("Gümüşlü Kimya", "Gümşlü Kimya", "typo"), ("Göller Gıda", "Göller Gıda Ambalaj", "shorter"),
                   ("Ege Cam", "Anadolu Seramik", "different"), ("Harbour Foods Ltd", "HARBOUR FOODS LIMITED", "same"), ("AshbyMedia", "Ashby Media Ltd", "same"), ("Akçam GÄ±da", "Akçam Gıda", "same")):
    assert cmp_(a, b)[0] == want, (a, b, cmp_(a, b))
assert h.mojibake("ÃœrgÃ¼plÃ¼") == "Ürgüplü" and h.proper("İREM IŞIK") == "İrem Işık" and h.proper("KARAÇAM GIDA A.Ş.") == "Karaçam Gıda A.Ş." and h.proper("JOHN SMITH") == "John Smith"
# a name without any other Turkish letter, in a list that writes İ elsewhere
assert h.proper("SALIH YALIN") == "Salih Yalin" and h.proper("SALİH YALIN", True) == "Salih Yalın" and h.proper("ADIL CANDAN", True) == "Adıl Candan"
assert h.proper("KARTAL HOLDING", True) == "Kartal Holding" and h.proper("MİTHAT SMITH", True) == "Mithat Smith" and h.proper("Ali Kırık", True) == "Ali Kırık"
assert h.domain("https://www.Abc.com.tr/iletisim") == "abc.com.tr" and h.base("abc.com.tr") == h.base("abc.com") == "abc" and h.domain("x@gmail.com") == "" and h.mail("a at b.com") == "" and h.mail(" A@B.com ") == "a@b.com"
assert h.phone("+90 212 555 44 33") == h.phone("0212 555 44 33") == "2125554433" and h.phone("0000000") == ""
assert h.tax("12345678901") == ("", "person") and h.tax("0000000000")[1] == "empty" and h.day("04.01.2027") == h.day("2027-01-04") == dt.date(2027, 1, 4)
H = ["Kayıt no", "Firma adı", "VKN", "Web", "Telefon", "İl", "Durum", "Sahip", "Aktivite sayısı", "Do not contact"]
R = lambda *L: [dict(zip(H, x), _line=i) for i, x in enumerate(L, 2)]
def go(*L, **k):
    return h.brief(h.dupes(R(*L), H, **k))
# two tax numbers are never one company, even through a third record
d = go(("1", "Mavi Gıda A.Ş.", "3248822939", "mavi.example", "", "Bursa", "", "A", "1", ""), ("2", "Mavi Gıda", "", "mavi.example", "", "Bursa", "", "A", "", ""), ("3", "Mavi Gıda Ltd.", "8150491582", "mavi.example", "", "Bursa", "", "B", "", ""))
assert d["groups"]["certain"]["groups"] == 1 and len(d["groups_list"][0]["merged_in"]) == 1 and d["keep_apart"] == 1, d
# a wish to be left alone is carried over, an empty field is filled, the customer stays, owners are a decision
d = go(("1", "Mavi Gıda A.Ş.", "", "mavi.example", "", "Bursa", "Müşteri", "A", "1", ""), ("2", "MAVİ GIDA", "", "www.mavi.example", "0224 333 22 11", "", "Aday", "B", "9", "Evet"))
g = d["groups_list"][0]
assert g["stays"].startswith("1 ") and g["because"] == "customer" and any("Do not contact = Evet" in x for x in g["fill_first"]) and any("Telefon" in x for x in g["fill_first"]) and g["decide"] == ["Sahip: A / B (2)"], g
# decided before: silent
assert go(("1", "Mavi Gıda", "", "mavi.example", "", "", "", "", "", ""), ("2", "Mavi Gıda", "", "mavi.example", "", "", "", "", "", ""), known={frozenset(("1", "2")): "apart"})["groups"]["certain"]["groups"] == 0
# common single words in two cities, a sister word, a branch
d = go(("1", "Ege A.Ş.", "", "", "", "İzmir", "", "", "", ""), ("2", "Ege Ltd. Şti.", "", "", "", "Konya", "", "", "", ""), ("3", "Mavi Yapı", "", "mavi.example", "", "Bursa", "", "", "", ""), ("4", "Mavi Yapı Enerji", "", "mavi.example", "", "Bursa", "", "", "", ""), ("5", "Sarı Cam", "3248822939", "", "", "Bursa", "", "", "", ""), ("6", "Sarı Cam Bursa Şubesi", "3248822939", "", "", "Bursa", "", "", "", ""))
assert not d["groups_list"] and d["to_look_at"] == 3, d
# people
P = ["Kişi ID", "Ad", "Soyad", "E-posta", "Hesap adı"]
Q = lambda *L: [dict(zip(P, x), _line=i) for i, x in enumerate(L, 2)]
d = h.brief(h.dupes(Q(("1", "Işıl", "Kaya", "i.kaya@mavi.example", "Mavi"), ("2", "IŞIL", "KAYA", "I.KAYA@mavi.example", "Mavi Gıda"), ("3", "Işıl", "Kaya", "", "Sarı Cam"), ("4", "Can", "Er", "info@sari.example", "Sarı Cam"), ("5", "Ali", "Su", "info@sari.example", "Sarı Cam")), P, "contacts"))
assert d["groups"]["certain"]["groups"] == 1 and d["to_look_at"] >= 1 and all("Can Er" not in str(g) for g in d["groups_list"]), d
t = h.titles([{"U": x} for x in ("Bilgi İşlem Md.", "CFO", "Satın Alma Uzmanı", "Genel Müdür", "Genel Müdür Yardımcısı (Mali İşler)", "Bahçıvan")], "U")
L = {(x["function"], x["level"]) for x in t["read"]}
assert {("IT", "manager"), ("finance", "top"), ("purchasing", "specialist"), ("top management", "top"), ("finance", "director")} <= L and list(t["not_read"]) == ["Bahçıvan"], t
# the made-up exports
F, T = lambda n: h.read(os.path.join(HERE, "files", n)), lambda n: json.load(open(os.path.join(HERE, "truth", n + ".json"), encoding="utf-8"))
one = lambda s: s.split(" ")[0]
def found(d):
    return {frozenset([one(g["stays"]), *map(one, g["merged_in"])]): g["level"] for g in d["groups_list"]}
o, Ho = F("poyraz-acik-firsatlar.csv")
mo = h.guess(Ho); mo["account_id"] = "Firma kayıt no"
D = h.dupes(*F("poyraz-hubspot-firmalar.csv"), opps=(o, mo))
d, t = h.brief(D), T("poyraz")
assert found(d) == {frozenset(g["ids"]): g["level"] for g in t["groups"]}, set(found(d)) ^ {frozenset(g["ids"]) for g in t["groups"]}
assert {frozenset(x["ids"]) for x in t["look"]} == {frozenset((one(x["a"]), one(x["b"]))) for x in d["look_list"]} and {frozenset(x["ids"]) for x in t["apart"]} <= {frozenset((one(x["a"]), one(x["b"]))) for x in d["apart_list"]}
assert len(d["merging_needs_care"]["opportunities_on_both_sides"]) == 1 and len(d["merging_needs_care"]["opt_out_only_on_a_record_that_goes"]) == 2 and d["numbers_of_persons_in_the_tax_column"] == 2
M = h.match(*F("kiyi-fuar-listesi.csv"), *F("kiyi-crm-firmalar.csv"), people=F("kiyi-crm-kisiler.csv"), opt=F("kiyi-ret-listesi.csv"))
got, bad = {x["rec"].line: x["class"] for x in M["rows"]}, []
for i, x in enumerate(T("kiyi")["rows"], 4):
    if got[i] != x["class"].split(" (")[0]:
        bad.append((i, x["class"], got[i]))
assert len(bad) <= 3 and not any("left alone" in b[1] for b in bad), bad
k = h.load_known(os.path.join(HERE, "files", "pusula-decisions-december.csv"))
d, t = h.brief(h.dupes(*F("pusula-companies-2027-01-04.csv"), known=k, since=dt.date(2026, 12, 5))), T("pusula")
assert set(found(d)) == {frozenset(x["ids"]) for x in t["new_duplicates"]} and d["surplus_by_source"][0] == {"source": "Website form", "surplus": 9, "of": 15, "share": "60%"}, d["surplus_by_source"]
# there and back: the workbook with decisions becomes steps
try:
    import openpyxl
except ImportError:
    openpyxl = None
if openpyxl:
    out = tempfile.mkdtemp()
    f = h.write_dupes(D, out, "tr", F("poyraz-hubspot-firmalar.csv")[1], "accounts")[0]
    wb = openpyxl.load_workbook(f)
    assert wb.sheetnames == ["Sıra", "Birleştir", "Birleştirmeden önce", "Bakılacak", "Ayrı kalsın"], wb.sheetnames
    assert wb["Sıra"].max_row == 1 + sum(len(g["records"]) - 1 for g in D["groups"])
    everything = " ".join(str(c.value) for ws in wb for r in ws.iter_rows() for c in r)
    assert not any(h.tax(x["VKN"])[1] == "person" and x["VKN"] in everything for x in F("poyraz-hubspot-firmalar.csv")[0]), "a person's number in the workbook"
    ws = wb["Bakılacak"]
    ws.cell(2, ws.max_column).value = "ayrı"
    wb.save(f)
    p = h.plan(f, 2)
    assert len(p["merge"]) == 13 and len(p["remember_as_apart"]) == 1 and all(len(x) == 1 for s in p["merge"] for x in s["then_merge_in"]) and any("no decision" in x for x in p["still_open"]), (len(p["merge"]), p["remember_as_apart"])
    f = h.write_match(M, out, "tr", F("kiyi-fuar-listesi.csv")[1], mail_list=True)
    gm = [r for r in openpyxl.load_workbook(f if isinstance(f, str) else f[0])["Genel mail"].iter_rows(min_row=2, values_only=True)]
    assert gm and all(r[2] for r in gm) and {r[4] for r in gm} <= {"yeni", "firma bizde var, kişi yeni", "kişi bizde var"} and not any("Aydin" in r[0] for r in gm), gm[:3]
    c = h.write_import(M, out, "Hesap ID=account,Hesap adı=company,Ad=first,Soyad=last,E-posta=email,Telefon=phone,Görev=title,Sahip=owner", "Ece", "tr")
    rows, Hi = h.read(c)
    assert Hi == ["Hesap ID", "Hesap adı", "Ad", "Soyad", "E-posta", "Telefon", "Görev", "Sahip"] and 51 <= len(rows) <= 54 and all(r["Sahip"] == "Ece" for r in rows if not r["Hesap ID"]) and all(r["Ad"] != r["Ad"].upper() for r in rows), (Hi, len(rows))
print("hygiene self-test OK")
