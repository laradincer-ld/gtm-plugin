"""Checks incident.py: times, service level, messages, rescue plan. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import incident as h
F = lambda n: os.path.join(HERE, "files", n)
d = tempfile.mkdtemp()
p = os.path.join(d, "e.csv")
open(p, "w", encoding="utf-8").write("time;what;kind;source\n2027-01-14 11:15;mail;told;mail\n2027-01-14 09:12;errors;start;tool\n14.01.2027 09:31;seen;noticed;chat\n2027-01-14 13:20;works;fixed;\n")
t = h.times(p, 60)
assert t["until_noticed"] == "19 min" and t["from_noticed_to_told"] == "1 h 44 min" and t["down_minutes"] == 248 and t["longest_silence"]["longer_than_agreed"] and t["not_in_order_in_the_file"] and t["without_a_source"] == 1, t
s = h.sla("2027-01", 99.9, 95, 20, [[99.9, 5], [99.0, 10]], "24x7")
assert s["counted"] == 75 and s["allowed_minutes"] == 44.6 and not s["met"] and s["step_in_the_table"]["table_says_percent"] == 5, s
m = os.path.join(d, "m.txt")
open(m, "w", encoding="utf-8").write("Merhaba Hakan Bey, kısa süreli bir kesinti oldu, Google kaynaklı. Kredi vereceğiz, bir daha yaşanmayacak.")
b = h.message(m, "unknown", [], 170)
assert len(b["does_not_belong"]) >= 4 and len(b["missing"]) >= 3, b
open(m, "w", encoding="utf-8").write("Merhaba Hakan Bey, 09:12'den beri üç depoda sipariş ekranı açılmıyor. Nedenini henüz bilmiyoruz. Ekip bir önceki sürüme dönmek için çalışıyor. Saat 11:45'te yeniden yazacağım.")
g = h.message(m, "unknown", ["Yasin"], 170)
assert g["ok"], g
P = {"renewal": "2027-04-30", "notice": "2027-03-31", "country": "GB", "measures": [{"what": "users", "now": 6, "target": 15, "by": "2027-03-26", "ours": "E", "theirs": "P", "source": "x", "confirmed": True}, {"what": "b", "now": "", "target": 1, "by": "2027-03-01", "ours": "E", "theirs": "", "source": "x"}], "steps": [{"what": "call", "by": "2027-02-06", "ours": "E"}]}
r = h.rescue(P, dt.date(2027, 1, 18))
j = " ".join(r["to_put_right"])
assert "too late to change" in j and "no value of today" in j and "nobody on their side" in j and "no working day" in j and "sees nothing" in j and r["days_until_notice"] == 72, r
print("escalation-handler self-test OK")
