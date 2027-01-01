"""Checks sponsors.py on the made-up accounts. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import sponsors as h
F = lambda n: os.path.join(HERE, "files", n)
r = h.match(h.table(F("karayel-hesaplar.csv")), h.table(F("karayel-yoneticiler.csv")), dt.date(2027, 1, 18), 3, 120)
W = {x["account"]: x for x in r["proposal"]}
assert W["Poyrazoğlu Perakende"]["executive"] == "Nermin Alkan" and W["Helios Energy"]["executive"] == W["Anka Sigorta"]["executive"] == "Jale Simin" and W["Marti Turizm"]["executive"] != "Nermin Alkan", {k: v["executive"] for k, v in W.items()}
assert "warning" in W["Çamlıca Gıda"] and "warning" in W["Defne Lojistik"] and W["Defne Lojistik"]["value"] == 620000
n = {}
for x in r["proposal"]:
    n[x["executive"]] = n.get(x["executive"], 0) + 1
assert n.get("Kemal Artun", 0) <= 2 and n.get("Nermin Alkan", 0) <= 3 and n.get("Tarık Oral", 0) <= 1 and n.get("Jale Simin", 0) <= 2, n
L = [{"Hesap": "A", "Yönetici": "X", "Tarih": "2026-12-01", "promise": "plan", "by": "2026-12-20", "done": "hayır", "next": ""}, {"Hesap": "B", "Yönetici": "X", "Tarih": "2027-03-20", "promise": "visit", "by": "2027-04-10", "done": "", "next": "2027-04-12"}]
k = h.look(L, dt.date(2027, 4, 1), 90)
assert k["accounts"][0]["account"] == "A" and k["accounts"][0]["quiet"] and k["accounts"][0]["late"] and k["accounts"][1]["next"] == "2027-04-12" and k["executives"]["X"]["late_promises"] == 1, k
print("exec-sponsor-program self-test OK")
