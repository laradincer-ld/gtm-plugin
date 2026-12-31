#!/usr/bin/env python3
"""Self-test for scripts/reply_check.py; core/build.py runs it before packaging."""
import copy, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import reply_check as c  # noqa: E402

E = c.EXAMPLE
x = c.plan(E)
assert not x["flags"] and not x["notes"], x
assert [r["id"] for r in x["answer_in_this_order"]] == ["Y2", "Y1", "Y3"]
do = {(s["person"], s["step"]): s["do"] for s in x["steps"]}
# 5 January is a Tuesday; back on Monday 18 January, first message on the 19th; the second step keeps its two working days
assert do == {("CIO", 2): "stop", ("IT Manager", 2): "stop", ("CFO", 1): "pause", ("Data Lead", 2): "move to 2027-01-19 Tuesday", ("Data Lead", 3): "move to 2027-01-21 Thursday"}, do


def run(change):
    d = copy.deepcopy(E)
    change(d)
    out = c.plan(d)
    assert "errors" not in out, out
    return out


Y = lambda d, i: d["replies"][i]
flags = lambda change: " | ".join(run(change)["flags"])
assert run(lambda d: d["steps"][3].update(date="2027-01-06"))["do_not_send_today"] == ["Example Retail, Data Lead: E-mail of 2027-01-06, now 2027-01-19 Tuesday"] and not x["do_not_send_today"]
# a refusal of somebody with a colleague in the plan; for the whole company everybody stops
both = lambda d: d["steps"].append({"account": "Example Steel", "person": "Plant Manager", "step": 1, "date": "2027-01-12", "channel": "E-mail", "status": "pending", "by": "Colleague"})
assert "Plant Manager at Example Steel in the plan: hold until the owner" in flags(both) and {s["person"]: s["do"] for s in run(both)["steps"]}["Plant Manager"].startswith("hold until the owner")
busy = {"busy": {"BDR": [["2027-01-08T14:00", "2027-01-08T15:00"]], "AE": [["2027-01-08T16:15", "2027-01-08T18:00"]]}}
assert [f.split(": ", 1)[1] for f in run(lambda d: d.update(busy))["flags"]] == ["2027-01-08T14:00 clashes with BDR (14:00-15:00)", "2027-01-08T16:00 clashes with AE (16:15-18:00)"]
out = run(lambda d: (both(d), Y(d, 1).update(whole_company=True)))
assert {s["person"]: s["do"] for s in out["steps"]}["Plant Manager"] == "stop" and not out["flags"], out
# a refusal hidden in another class wins; steps of two of ours are named
out = run(lambda d: (Y(d, 0).update({"class": "no", "also": ["opt out"], "slots": [], "draft": "Could I ask why?"}), d["steps"][0].update(by="Colleague"), d["steps"].append(dict(d["steps"][0], step=3, by="BDR"))))
assert out["answer_in_this_order"][0]["id"] in ("Y1", "Y2") and "asks something of somebody who said no" in " | ".join(out["flags"]) and "steps of BDR and Colleague stop" in " | ".join(out["notes"]), out
# written to after a refusal; suppression list against the plan
assert "had already asked us to stop on 2026-12-01" in flags(lambda d: d["suppression"].append({"account": "Example Steel", "person": "CIO", "date": "2026-12-01"}))
assert "who is on the suppression list" in flags(lambda d: d["suppression"].append({"account": "Example Foods", "person": "CFO", "date": "2026-12-01"}))
# late answers: the reply of Monday is read on Wednesday
assert "Y1: meeting, waiting for 2 working days" in flags(lambda d: Y(d, 0).update(received="2027-01-04"))
# same person twice: what they wrote themselves beats the automatic answer, whatever came last
out = run(lambda d: d["replies"].append(dict(Y(d, 2), id="Y4", received="2027-01-04", **{"class": "question", "said": "What is it?"}, back_on=None)))
assert out["same_person_twice"] == ["Y3"], out
# away without a day; bounce stops only e-mail
assert "no day given for the return" in flags(lambda d: Y(d, 2).pop("back_on"))
out = run(lambda d: Y(d, 2).update({"class": "bounced"}))
assert [(s["step"], s["do"]) for s in out["steps"] if s["person"] == "Data Lead"] == [(2, "stop")], out
# not now: 23 April 2027 is a holiday on a Friday; no day; a day in the past
out = run(lambda d: Y(d, 0).update({"class": "not now", "also": [], "slots": [], "come_back": "2027-04-23"}))
assert out["come_back"][0]["day"].startswith("2027-04-26 Monday (moved from 2027-04-23, 23 Nisan"), out
assert "without a day to come back" in flags(lambda d: Y(d, 0).update({"class": "not now", "also": [], "slots": []}))
# referral to somebody already in the plan
assert "one thread, not two" in flags(lambda d: Y(d, 0).update({"class": "referral", "also": [], "slots": [], "to": "cfo"}))
# times: Good Friday 2027 is 26 March; Istanbul is three hours ahead of London until 28 March, then two
uk = lambda s: (lambda d: (d.update(as_of="2027-03-22"), Y(d, 0).update(slots=[s], tz_theirs="Europe/London", country_theirs="GB", received="2027-03-22")))
assert "2027-03-26T16:00 is not a working day (Good Friday, theirs)" in flags(uk("2027-03-26T16:00"))
assert "08:30-09:00 in their time" in flags(uk("2027-03-30T10:30")) and "07:30-08:00 in their time" in flags(uk("2027-03-25T10:30"))
d = copy.deepcopy(E); uk("2027-03-25T15:00")(d); c.plan(d); assert Y(d, 0)["_shown"] == ["Thursday 25 March 12:00 their time (15:00 ours)"], Y(d, 0)
assert "offered the same time" in flags(lambda d: Y(d, 2).update({"class": "meeting", "slots": ["2027-01-08T14:15"]}))
assert "today or past" in flags(lambda d: Y(d, 0).update(slots=["2027-01-06T14:00"]))
assert flags(lambda d: d.update(free={"AE": [["2027-01-08T13:00", "2027-01-08T15:00"]]})) == "Y1: 2027-01-08T16:00 is not in the free times of AE"
# a word to us alone changes nothing for that person, only for the one to be left out
out = run(lambda d: Y(d, 0).update({"class": "aside", "also": [], "slots": [], "keep_out": ["CFO"]}))
assert {s["person"]: s["do"] for s in out["steps"] if s["account"] == "Example Foods"} == {"CFO": "hold until IT Manager agrees"} and "others_there" not in out["answer_in_this_order"][1], out
# drafts
assert "names %10" in flags(lambda d: Y(d, 0).update(draft="Size %10 indirim yaparız.")) and "asks 2 questions" in flags(lambda d: Y(d, 0).update(draft="When? Where?"))
assert "has 121 words (limit 90)" in flags(lambda d: Y(d, 0).update(draft="word " * 121)) and "words" not in flags(lambda d: Y(d, 0).update(asked=3, draft="word " * 130))
assert "speaks of soc 2" in flags(lambda d: Y(d, 0).update(draft="We are SOC 2 ready."))
# two written messages of one person both count; somebody to be left out is held until they agree
out = run(lambda d: (d["replies"].append(dict(Y(d, 0), id="Y5", also=[], slots=[], draft="", keep_out=["CFO"], **{"class": "question"})), Y(d, 0).update(slots=["2027-01-09T14:00"])))
assert not out["same_person_twice"] and "Y1 and Y5 are from the same person" in " | ".join(out["notes"]) and "not a working day (Saturday" in " | ".join(out["flags"]), out
assert [s["do"] for s in out["steps"] if s["person"] == "CFO"] == ["hold until IT Manager agrees"] and "tell BDR to hold the E-mail to CFO, without IT Manager's reason" in " | ".join(out["notes"]), out
# words to days: April 2027 begins on a Thursday, so the second week starts on the 5th; 9-11 March is a holiday
w = lambda *a: c.when(["when", *a])["day"]
assert w("--month", "2027-04") == "2027-04-06 Tuesday" and w("--quarter", "2027-Q2") == "2027-04-06 Tuesday" and w("--month", "2027-02") == "2027-02-09 Tuesday" and w("--month", "2027-03") == "2027-03-15 Monday"
assert w("--weeks", "3", "--from", "2027-01-06") == "2027-01-27 Wednesday" and w("--after", "2027-03-11") == "2027-03-15 Monday" and w("--day", "2027-04-23") == "2027-04-26 Monday"
# finished in a month: April 2027 ends on a Friday, so its last week; January 2027 ends on a Sunday; December 2026 on a Thursday
assert w("--done-in", "2027-04") == "2027-04-27 Tuesday" and w("--done-in", "2027-01") == "2027-01-26 Tuesday" and w("--done-in", "2026-12") == "2026-12-22 Tuesday"
assert "names yüzde 20" in flags(lambda d: Y(d, 0).update(draft="Size yüzde 20 veririz.")) and "names 5 bin lira" in flags(lambda d: Y(d, 0).update(draft="Aylığı 5 bin lira."))
# the copy we give back
new = copy.deepcopy(E["steps"])
assert len(c.verify(E, E["steps"], new)["problems"]) == 5
for s, st, day_ in zip(new, ("stopped", "on hold", "stopped", "pending", "pending"), (None, None, None, "2027-01-19", "2027-01-21")):
    s.update(status=st, date=day_ or s["date"])
assert c.verify(E, E["steps"], new)["ok"], c.verify(E, E["steps"], new)
new.append({"account": "Example Steel", "person": "CIO", "step": 9, "date": "2027-01-30", "channel": "E-mail", "status": "pending"})
b = c.verify(E, E["steps"], new[1:])["problems"]
assert len(b) == 3 and b[0].startswith("row lost: Example Foods, IT Manager") and "who asked us to stop" in b[1] and b[2].endswith("Saturday"), b
assert c.low("KIRIKKALE Isı") == c.low("Kırıkkale ISI") == "kirikkale isi" and c.low("Taslak hazır") in c.OPEN and c.low("BEKLİYOR") in c.OPEN
# the tracker's sheet as CSV, semicolons and Turkish capitals
with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
    f.write("Kadans;Hesap;Kişi (rol);Adım;Tarih;Kanal;Durum\nK1;EXAMPLE STEEL;CIO;2;2027-01-07;Telefon;Bekliyor\nK1;Example Steel;CIO;1;2027-01-04;E-posta;gönderildi\n")
out = c.plan(E, c.read_steps(f.name)); os.unlink(f.name)
assert [(s["channel"], s["do"]) for s in out["steps"]] == [("Telefon", "stop")], out
assert c.plan(dict(E, replies=[dict(Y(E, 0), received="January")]))["errors"]
# the come-back list
R = {"country": "TR", "returns": [
    {"id": "D1", "account": "A", "person": "CIO", "said": "in April", "said_on": "2027-01-10", "come_back": "2027-04-06", "reason": "new plant opened", "reason_date": "2027-03-20"},
    {"id": "D2", "account": "B", "person": "CFO", "said": "in March", "said_on": "2027-01-10", "come_back": "2027-03-16", "reason": "old news", "reason_date": "2026-12-01"},
    {"id": "D3", "account": "C", "person": "CIO", "said": "April", "come_back": "2027-04-07", "blocked": "opted out"},
    {"id": "D4", "account": "D", "person": "CIO", "said": "after go-live", "come_back": "2027-04-07", "condition": "go-live", "condition_met": False},
    {"id": "D5", "account": "A", "person": "Data Lead", "said": "April", "come_back": "2027-04-08"},
    {"id": "D6", "account": "E", "person": "CIO", "said": "May", "come_back": "2027-05-11"},
    {"id": "D7", "account": "F", "person": "CIO", "said": "April", "come_back": "2027-04-06", "done_on": "2027-04-01"}]}
o = c.due(R, "2027-04-05")
assert [(r["id"], r["write_on"]) for r in o["write"]] == [("D2", "2027-04-05 Monday"), ("D1", "2027-04-06 Tuesday"), ("D5", "2027-04-08 Thursday")] and o["write"][0]["overdue"] == "14 working days", o
assert [r["id"] for r in o["blocked"]] == ["D3"] and [r["id"] for r in o["waiting_for_a_condition"]] == ["D4"] and [r["id"] for r in o["later"]] == ["D6"], o
f = " | ".join(o["flags"])
assert "D2 B: the reason is 125 days old" in f and "D5 A: nothing new to say yet" in f and "D5 and D1: two people at A" in f, f
S = copy.deepcopy(R); S["suppression"] = [{"account": "B", "person": "cfo", "date": "2027-02-10"}]
S["returns"][1]["draft"] = "x"; S["returns"][3]["condition_day"] = "2027-05-01"; S["returns"][0].update(postponed=2, draft="Planı ekte gönderiyorum. Uygun mu? Yoksa yaza mı?"); S["returns"][5]["promised"] = {"what": "sample plan", "by": "2027-03-01"}
o = c.due(S, "2027-04-05"); f = " | ".join(o["flags"])
assert o["blocked"][0]["why"] == "opted out on 2027-02-10" and "D2 B: there is a draft for somebody" in f and o["waiting_for_a_condition"][0]["new_day"] == "2027-05-04 Tuesday", o      # 1 May 2027 is a Saturday
assert o["promised"] == [{"id": "D6", "account": "E", "person": "CIO", "what": "sample plan", "send_by": "2027-04-06 Tuesday", "late": True}] and "not now for the 2. time" in f and "something is attached" in f and "asks 2 questions" in f, o
assert [r["write_on"] for r in c.due(dict(R, per_day=1), "2027-04-06")["write"]] == ["2027-04-06 Tuesday", "2027-04-07 Wednesday", "2027-04-08 Thursday"]
print("reply_check self-test OK")
