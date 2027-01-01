"""Checks vendor.py on the made-up archive. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import vendor as h
F = lambda n: os.path.join(HERE, "files", n)
Q = [{"belge": a, "kosul": b, "zorunlu": "evet"} for a, b in (("Faaliyet belgesi", "son 3 ay içinde alınmış"), ("SGK borcu yoktur yazısı", "son 15 gün"), ("İmza sirküleri", "noter onaylı"), ("ISO 27001 sertifikası", ""), ("Yetkili kimlik fotokopisi", ""), ("Son iki yılın bilançosu", ""), ("Vergi levhası", "güncel"))]
r = h.papers(Q, h.table(F("poyraz-belge-arsivi.csv")), dt.date(2027, 1, 29))
S = {x["paper"]: x for x in r["papers"]}
assert S["Faaliyet belgesi"]["state"] == "too old" and S["Faaliyet belgesi"]["must_be_from"] == "2026-10-29" and S["SGK borcu yoktur yazısı"]["state"] == "missing" and S["ISO 27001 sertifikası"]["state"] == "run out" and S["Vergi levhası"]["state"] == "ready", {k: v["state"] for k, v in S.items()}
assert "ask_first" in S["Yetkili kimlik fotokopisi"] and "ask_first" in S["Son iki yılın bilançosu"] and "paper_form" in S["İmza sirküleri"]
assert h.papers(Q[:1], h.table(F("poyraz-belge-arsivi.csv")), dt.date(2027, 1, 25))["papers"][0]["state"] == "ready"
n = h.numbers("7001234560", "TR18 0000 6000 0000 0012 3456 78", "0700123456000015", "a@gmail.com", "poyrazveri.example")
assert n["vkn"] == "can be right" and n["iban"].startswith("can be") and n["mersis"] == "can be right" and n["mail"].startswith("a private"), n
n = h.numbers("7001234561", "TR18 0000 6000 0000 0012 3456 87", "0700123457000015", None, None)
assert n["vkn"].startswith("wrong") and n["iban"].startswith("wrong"), n
assert h.numbers("12345678901", None, None, None, None)["vkn"].startswith("a person")
s = [x["what"] for x in h.soon(h.table(F("poyraz-belge-arsivi.csv")), dt.date(2027, 1, 18), 60)]
assert any("ISO" in x and "runs out" in x for x in s) and any("Faaliyet" in x for x in s) and not any("Vergi levhası" in x for x in s), s
print("vendor-onboarding-pack self-test OK")
