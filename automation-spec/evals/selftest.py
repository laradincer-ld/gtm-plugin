"""Checks spec.py on its example and on the made-up form records. Run by core/build.py."""
import datetime as dt, json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import spec as h
F = lambda n: os.path.join(HERE, "files", n)
r = h.check(json.loads(json.dumps(h.EXAMPLE)))
assert r["ready"] and not r["blocks_it"], r
S = json.loads(json.dumps(h.EXAMPLE))
S["steps"][3].pop("approval"); S["steps"][1]["writes"] = ["end date"]; S["leave_out"] = S["leave_out"][:2]; S.pop("off")
S["steps"].append({"do": "offer 10% discount", "app": "Mailbox", "kind": "write", "on_failure": "x"})
b = " ".join(h.check(S)["blocks_it"])
assert all(w in b for w in ("without a person looking", "start itself again", "not left out", "switched off", "money or terms")), b
# the rules over the records: the made-up truth is known
T = json.load(open(os.path.join(HERE, "truth", "poyraz.json")))
P = {"leave_out": [{"field": "E-posta", "op": "empty", "why": "empty"}, {"field": "E-posta", "op": "contains", "value": "@poyrazveri", "why": "test"}, {"field": "E-posta", "op": "in", "value": "@ret", "why": "refused"}, {"field": "E-posta", "op": "in", "value": "@must", "why": "customer"}, {"field": "Mesaj", "op": "contains", "value": ["staj", "iş başvuru", "bitirme"], "why": "job"}],
     "key_columns": [], "pause": {"per": "E-posta", "days": 30}, "routing": [{"if": [{"field": "İl", "op": "in", "value": ["İstanbul", "Kocaeli", "Bursa", "Tekirdağ", "Sakarya"]}], "to": "Deniz"}, {"to": "Burak"}], "limits": {"per_day": 8}}
L = {"ret": {h.fold(next(iter(r.values()))) for r in h.table(F("poyraz-ret-listesi.csv"))}, "must": {h.fold(r["Alan adı"]) for r in h.table(F("poyraz-musteriler.csv"))}}
r = h.replay(P, h.table(F("poyraz-form-kayitlari.csv")), "Tarih", "Kayıt no", L)
K = T["kinds"]
got = {x["why"]: x["records"] for x in r["left_out"]}
assert got == {k: K[k] for k in ("empty", "test", "refused", "customer", "job")}, (got, K)
assert r["through"] == K["good"] and sum(r["held_back"].values()) == K["again"] and r["goes_to"]["Deniz"] == T["marmara_of_good"], (r["through"], r["held_back"], r["goes_to"])
assert h.holds({"field": "x", "op": "within_days", "value": 30}, {"x": "20.12.2026"}, dt.date(2027, 1, 4), {}) and h.holds({"field": "x", "op": "over", "value": 1000}, {"x": "1.250,50"}, None, {})
v = h.volume({"tool": "Zapier", "steps": h.EXAMPLE["steps"]}, 200, 0.5, 750, 20, "workspace")
assert v["tasks_per_month"] == 400 and v["enough"]
assert h.volume({"tool": "Google Apps Script", "steps": []}, 30000, 1, None, 30, "consumer")["enough"] is False
e = h.effect(0.1, 0.2, 400)
assert 190 <= e["each_group_needs"] <= 205, e
print("automation-spec self-test OK")
