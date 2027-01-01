"""Checks rfp.py on its example and on the made-up form. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import rfp as h
F = lambda n: os.path.join(HERE, "files", n)
r = h.check(h.EXAMPLE, dt.date(2026, 10, 5), [])
assert r["fits"] == {"yes": 1, "partly": 1, "no": 0, "open": 1} and r["run_out_on_the_day"] and not r["clean"], r
A = [{"id": "1", "question": "Do you encrypt data at rest?", "answer": "Yes, we always use AES-256.", "fits": "yes", "source": "x", "limit": "3 words"}, {"id": "2", "question": "Is data encrypted at rest?", "answer": "Yes, AES-128, planned for May. Acme uses it.", "fits": "yes", "source": ""}]
r = h.check(A, dt.date(2027, 1, 1), ["Acme"])
assert r["too_long"] and r["promises"] and r["without_a_source"] == ["2"] and r["names_that_may_not_be_given"] and r["says_yes_but_reads_otherwise"] == ["2"] and r["answered_in_two_ways"], r
s = h.score([{"name": "a", "weight": 60, "ours": 0.5}, {"name": "b", "weight": 40, "ours": None}, {"name": "c", "weight": 0, "must": True, "ours": 0}])
assert s["ours_now"] == 30 and s["at_best"] == 70 and s["must_haves_not_met"] == ["c"], s
try:
    import openpyxl
except ImportError:
    openpyxl = None
if openpyxl:
    q = h.read(F("ege-market-guvenlik-formu.xlsx"))["questions"]
    assert len(q) == 25 and q[0]["place"] == "Sorular!E5" and q[0]["codes"] == {"yes": "E", "partly": "K", "no": "H"} and q[0]["limit"] == "400 characters" and sum(x["must"] for x in q) == 18, q[0]
    m = h.match(q, h.grid(F("kiyi-cevap-kutuphanesi.csv"))[0][1])
    near = {x["id"]: x["nearest"][0]["question"] if x["nearest"] else None for x in m["matches"]}
    assert near["5.2"] == near["2.5"] == "Veriler şifreleniyor mu?" and near["4.1"].startswith("VERBİS") and near["5.3"] is None, near
    out = os.path.join(tempfile.mkdtemp(), "x.xlsx")
    a = [{**q[0], "answer": "Kısmen. Deneme.", "fits": "partly"}, {**q[1], "answer": "", "fits": "open"}]
    f = h.fill(F("ege-market-guvenlik-formu.xlsx"), a, out)
    ws = openpyxl.load_workbook(out)["Sorular"]
    assert f["written"] == 1 and f["left_empty"] == ["1.2"] and ws["D5"].value == "K" and ws["E5"].value == "Kısmen. Deneme." and ws["E6"].value is None and ws["B5"].value.startswith("ISO"), f
print("rfp-response self-test OK")
