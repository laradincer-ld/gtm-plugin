"""Checks event.py on the made-up fair. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import event as h
F = lambda n: os.path.join(HERE, "files", n)
import spec
c = h.calendar("2027-02-25", 1, "own", "GB", dt.date(2027, 1, 11))
assert c["steps"][0]["day"] == "2027-01-14" and all(dt.date.fromisoformat(s["day"]).weekday() < 5 for s in c["steps"]) and c["too_late"] == 0, c
s = h.staff({"days": [{"day": "2027-02-11", "from": "10:00", "to": "18:00"}], "people": [{"name": "A", "day": "2027-02-11", "from": "10:00", "to": "18:00"}, {"name": "B", "day": "2027-02-11", "from": "10:00", "to": "14:00"}], "goal_talks": 60})
assert s["conversations_possible"] == 23 and not s["goal_reached"] and len(s["too_few_people"]) == 4, s
R = {"name": "Ad soyad", "company": "Firma", "mail": "E-posta", "note": "Not", "out": [{"field": "Firma", "op": "contains", "value": ["Üniversite", "Öğrenci", "Yedekpro", "Poyraz Veri", "Dergi"], "why": "left out"}],
     "points": [{"field": "Not", "op": "contains", "value": ["teklif", "fiyat", "demo ist", "gelin", "arayın", "görüş", "nisan", "mart"], "points": 5, "why": "asked"}, {"field": "Not", "op": "contains", "value": ["imzalam"], "points": -9, "why": "signed"}],
     "groups": [{"name": "1", "from": 5, "within_days": 2}, {"name": "2", "from": -99, "within_days": 10}]}
team = [{"name": "Deniz", "per_day": 6}, {"name": "Burak", "per_day": 6}, {"name": "Ceren", "per_day": 6, "only_known": True, "off": ["2027-02-%d" % d for d in range(15, 20)]}]
S = h.sort(spec.table(F("poyraz-fuar-kartlari.csv")), R, team, "2027-02-12", spec.table(F("poyraz-crm-firmalar.csv")), spec.table(F("poyraz-ret-listesi.csv")), "TR", "tr")
T = json.load(open(os.path.join(HERE, "truth", "poyraz.json")))
K = lambda x: T["by_number"][x["row"]["No"]]["kind"]
from collections import Counter
left = Counter(K(x) for x, w in S["left"])
assert len(S["rows"]) + len(S["left"]) == T["cards"] and left["out"] == 5 and left["refused"] == 2 and len(S["left"]) == 10, left
one = [K(x) for x in S["rows"] if x["group"]["name"] == "1"]
assert one.count("hot") + one.count("again") == 8 and "cold" not in one and "signed" not in one, one
assert all(x["status"] for x in S["rows"] if K(x) in ("customer", "deal")) and all(x["due"] >= dt.date(2027, 2, 22) for x in S["rows"] if x["owner"] == "Ceren"), "owners"
assert all(x["due"].weekday() < 5 for x in S["rows"]) and max(Counter((x["owner"], x["due"]) for x in S["rows"]).values()) <= 6
print("event-playbook self-test OK")
