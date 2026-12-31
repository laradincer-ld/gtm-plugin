#!/usr/bin/env python3
"""Self-test for scripts/call_kit.py; core/build.py runs it before packaging."""
import copy, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import call_kit as c  # noqa: E402

x = c.check(c.EXAMPLE)
assert not x["flags"] and len(x["notes"]) == 1, x


def run(change):
    d = copy.deepcopy(c.EXAMPLE)
    change(d)
    out = c.check(d)
    assert "errors" not in out, out
    return " | ".join(out["flags"]), " | ".join(out["notes"])


L = lambda d, i: d["lines"][i]
# syllables: a Turkish word has as many as vowels; "yedekleri iki yerde" = 4 + 2 + 2
assert c.syllables("Yedekleri iki yerde", "tr") == 8 and c.syllables("İzmir'de 12 TB", "tr") == 3 + 4 + 2 and c.syllables("Saat 10.00", "tr") == 2 + 4 and c.syllables("like a table", "en") == 1 + 1 + 2
assert "O1 (opener): about" in run(lambda d: L(d, 0).update(text="word " * 60))[0]
assert "2 questions in one breath" in run(lambda d: L(d, 2).update(text="When did you look? And how?"))[0]
assert "S2: can be answered with yes or no" in run(lambda d: L(d, 3).update(text="Do you check invoices?"))[1]
tr = {"language": "tr", "facts": [], "lines": [{"id": "S1", "part": "question", "text": "Yedekler aynı binada mı duruyor?"}, {"id": "S2", "part": "question", "text": "En son ne zaman denediniz?"}]}
out = c.check(tr)
assert "S1: can be answered" in " | ".join(out["notes"]) and "S2: can" not in " | ".join(out["notes"]) and "missing: 1 opener" in out["flags"] and "missing: 1 question" in out["flags"], out
# a hypothesis said as a fact; internal; a name; a figure; a claim
assert "E2 is a hypothesis and is said as a fact" in run(lambda d: L(d, 1).update(uses=["E2"]))[0]
assert "E1 is internal" in run(lambda d: d["facts"][0].update(status="internal"))[0]
assert 'N1: says "Example Foods"' in run(lambda d: L(d, 1).update(text="Example Foods works with us."))[0]
assert "speaks of 20%" in run(lambda d: L(d, 5).update(text="There is 20% in it."))[0] and "yüzde 20, indirim" in " | ".join(c.check(dict(tr, lines=[{"id": "A", "part": "ask", "text": "Yüzde 20 indirim yaparız."}]))["flags"]).lower()
assert "word for word in the context" in run(lambda d: L(d, 1).update(text="We are the best and ISO 27001 certified."))[0]
assert "as if you had spoken before" in run(lambda d: L(d, 0).update(text="Hi Sam, how have you been?"))[0] and "asks for a no" in run(lambda d: L(d, 0).update(text="Hi, did I catch you at a bad time?"))[1]
# the same letter in all its forms; a gap in the talking time; a card that is only being changed
assert 'says "ISO"' in " ".join(c.check(dict(tr, never_say=["ISO", "Ilgaz Enerji"], lines=[{"id": "A", "part": "ask", "text": "Yanımızda ISO belgesi ve ILGAZ ENERJİ var, görüşelim mi?"}]))["flags"]) and 'says "Ilgaz Enerji"' in " ".join(c.check(dict(tr, never_say=["Ilgaz Enerji"], lines=[{"id": "A", "part": "ask", "text": "Yanımızda ılgaz enerji var."}]))["flags"])
assert x["seconds_before_the_first_question"] == {"O1": x["seconds_before_the_first_question"]["O1"]} and 13 < x["seconds_before_the_first_question"]["O1"] < 17
two = lambda d: (d["lines"].append(dict(L(d, 0), id="O2", variant="B")), L(d, 0).update(variant="A"), L(d, 1).update(text="word " * 110))
assert "seconds of talking before the first question" in run(two)[0]
assert not [f for f in c.check(dict(tr, partial=True))["flags"] if "missing" in f]
assert "let go: speaks of price" in run(lambda d: d["objections"][0].update(let_go='say "then 20% off" and stop'))[0]
assert "E1 is published" in run(lambda d: d["facts"][0].update(status="published"))[1]
assert not run(lambda d: L(d, 5).update(text="Shall we? Tuesday or Friday?"))[0]
assert not run(lambda d: (L(d, 0).update(text="Hi Sam, Alex here. How does an invoice get into your books today?", reason_follows=False), d["lines"].pop(2)))[0] and "missing: 1 question" in run(lambda d: d["lines"].pop(2))[0]
assert c.syllables("[[AD]] Bey", "tr") == 3 and c.syllables("[[yeni fabrikanızı gördüm]]", "tr") == 2 + 5 + 2
again = lambda d: (L(d, 0).update(text="Hi Sam, Alex from Example Ledger. How does an invoice get into your books today?"), d["objections"][0].update(question="How does an invoice get into the books today?"))
assert "I1: asks the question of O1 again" in run(again)[0] and "again" not in run(lambda d: (again(d), d["objections"][0].update(words="Why do you ask?")))[0]
# after a change: 14 of 38 before; of the next 40, 24 are more than chance (p 0.046), 23 are not (0.075)
assert (c.look(14, 38, 40)["better_from"], c.look(14, 38, 40)["not_better_up_to"]) == (24, 14) and c.fisher(24, 40, 14, 38, 9) <= 0.05 < c.fisher(23, 40, 14, 38, 9), c.look(14, 38, 40)
assert "survey question" in run(lambda d: L(d, 3).update(text="How many people work there?"))[1]
# objections
o = lambda k, v: run(lambda d: d["objections"][0].update({k: v}))
assert "when do we let go" in o("let_go", "")[0] and "write the source" in o("source", "")[0] and "begins with 'but'" in o("answer", "But it is quick.")[0] and "without a question" in o("question", "")[1]
assert "own calls yet" not in o("heard", 4)[1]
assert c.check(dict(c.EXAMPLE, lines=[{"id": "Z", "part": "joke", "text": "x"}]))["errors"]

# the log
with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
    f.write("Tarih;Saat;Hesap;Kişi (rol);Arayan;Açılış;Nereye kadar;Sonuç;İtiraz\n"
            "2027-01-12;10:05;A;BT Müdürü;Deniz;A;açılış;ilgilenmiyor;vaktim yok\n"
            "2027-01-12;10:15;B;BT Müdürü;Deniz;B;Toplantı;toplantı 19 Ocak;\n"
            "2027-01-12;10:20;C;BT Müdürü;Deniz;A;ULAŞILAMADI;;\n"
            "2027-01-12;10:25;D;CIO;Deniz;B;sorular;ücretsiz deneme sordu;mail atın | fiyatı ne\n"
            "2027-01-13;18:25;A;BT Müdürü;Deniz;A;neden;bir daha aramayın;vaktim yok\n"
            "2027-01-14;10:25;A;BT Müdürü;Onur;B;açılış;;\n"
            "2027-01-16;10:25;E;CIO;Deniz;B;;;\n")
rows = c.read(f.name); os.unlink(f.name)
s = c.stats(rows)
assert s["dialled"] == 6 and [(p["k"], p["n"]) for p in s["steps"]] == [(5, 6), (3, 5), (2, 3), (1, 2), (1, 1)] and s["meetings_per_100_reached"] == 20.0, s
assert s["most_reached_people_lost"] == {"after": "opener", "people": 2, "of": 5} and s["objections"][0] == {"words": "vaktim yok", "times": 2, "ended_after": {"opener": 1, "reason": 1}}, s
assert len(s["should_not_have_happened"]) == 2 and "called on 2027-01-14 after asking on 2027-01-13" in s["should_not_have_happened"][1] and "row 8 (E)" in s["log"][0], s
assert "D" not in " ".join(s["should_not_have_happened"][1].split(" at ")[1:2])[:1]        # "ücretsiz" holds "ret" and is no refusal
assert s["we_owe_them_something"] == [] and "never_reached" not in s and c.stats(rows, names=True)["never_reached"] == ["C, BT Müdürü"] and c.stats([dict(rows[0], outcome="Bilgi gönder", objection="Kalkan'la ÇALIŞIYORUZ")])["we_owe_them_something"] == ["2027-01-12 A, BT Müdürü: Bilgi gönder"], s
assert c.stats([dict(rows[0], objection="Kalkan'la ÇALIŞIYORUZ")])["objections"][0]["words"] == "Kalkan'la ÇALIŞIYORUZ"
assert s["who_is_left"] == {"called": 4, "never_reached": 1, "asked_us_to_stop": 1, "note": "is that enough people for the next look?"}, s
assert [g["hour"] for g in c.stats(rows, by="hour")["by_hour"]] == ["10", "18"]
# Fisher: 1 of 10 against 9 of 10; sample size from 10% to 20%
assert c.fisher(1, 10, 9, 10) == 0.001 and c.fisher(3, 23, 1, 21) == 0.609 and c.size(0.10, 0.20) == 199, (c.fisher(1, 10, 9, 10), c.fisher(3, 23, 1, 21), c.size(0.1, 0.2))
print("call_kit self-test OK")
