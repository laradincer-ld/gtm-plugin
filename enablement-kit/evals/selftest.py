"""Checks kit.py: words, leaks in hidden places, hours. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import kit as h
F = lambda n: os.path.join(HERE, "files", n)
d = tempfile.mkdtemp()
p = os.path.join(d, "a.md")
open(p, "w", encoding="utf-8").write("# Başlık\n\nYedek nerede duruyor? " + "kelime " * 30 + ".\n")
w = h.words(p, 20, 130)
assert w["words"] == 34 and not w["one_page"] and len(w["sentences_over_25_words"]) == 1, w
open(p, "w", encoding="utf-8").write("Marjımız %14, yılda 140 iş. LODOS ile çalıştık. 22 kişi.\n")
L = ["%14", "Lodos", "22%", "marj", "4"]
got = sorted(x["word"] for x in h.leak(p, L))
assert got == ["%14", "Lodos", "marj"], got
try:
    import docx
except ImportError:
    docx = None
if docx:
    D = docx.Document(); D.add_paragraph("Temiz sayfa"); t = D.add_table(1, 1); t.cell(0, 0).text = "kazanma oranı %22"; D.core_properties.comments = "Aday-C"
    q = os.path.join(d, "a.docx"); D.save(q)
    assert {x["word"] for x in h.leak(q, ["%22", "aday-c", "Bulutix"])} == {"%22", "aday-c"}, h.leak(q, ["%22", "aday-c"])
r = h.hours({"from": "2027-03-01", "country": "TR", "max_per_week": 3, "items": [{"what": "a", "day": "2027-03-02", "hours": 2, "with": ["A"]}, {"what": "b", "day": "2027-03-04", "hours": 2, "with": ["A"]}, {"what": "c", "day": "2027-03-10", "hours": 1, "with": ["B"]}]})
assert r["too_much"] == ["A, week 1: 4 hours"] and r["no_working_day"][0].startswith("2027-03-10"), r
print("enablement-kit self-test OK")
