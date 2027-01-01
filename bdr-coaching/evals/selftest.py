#!/usr/bin/env python3
"""python3 bdr-coaching/evals/selftest.py: the coaching script on small made-up calls, mails, plans and tests."""
import copy, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import coach as c

T = tempfile.mkdtemp()
def put(name, text):
    p = os.path.join(T, name)
    open(p, "w", encoding="utf-8").write(text)
    return p

# calls: several in one file, questions, a wish to be left alone
p = put("a.txt", """# Bir
[00:00] Can: Merhaba, ben Can. Kahveyi nereden alıyorsunuz? Marketten mi, çünkü çoğu ofis marketten alıyor aslında.
[00:12] Müşteri: Evet.
# İki
Can: Merhaba, kahveyi nereden alıyorsunuz?
Müşteri: İki yerden alıyoruz, biri kapandı, şimdi yenisine bakıyoruz.
Can: Ne zaman karar verirsiniz?
Müşteri: Bakın, artık LÜTFEN ARAMAYIN.
Can: Peki ama bir mail atayım mı size yine de?
""")
L = c.calls(p)
assert [n for n, _ in L] == ["Bir", "İki"], L
a, b = (c.talk(n, l, "can") for n, l in L)
assert a["questions"][0]["went_on_for_words"] == 8 and a["two_questions_at_once"] == [], a
assert a["questions"][0]["answer_words"] == 1 and "asked_to_be_left_alone" not in a, a
assert b["asked_to_be_left_alone"]["turn"] == 4 and b["asked_to_be_left_alone"]["words_of_the_rep_after_it"] == 9, b
assert b["before_their_first_real_sentence"]["words"] == 4 and b["questions"][0]["answer_words"] == 8, b
assert "error" in c.talk("x", L[0][1], "Deniz")
for s in ("please don't email me again", "take me off your list", "beni listeden çıkarın", "bir daha aramayın"):
    assert c.STOP.search(c.fold(s)), s
for s in ("aramanız iyi oldu", "I will call you"):
    assert not c.STOP.search(c.fold(s)), s
# mails
m = c.mails(put("m.md", """# Mails
Mail 1 · shop
Subject: coffee
Hi {name},

I'm Can from Beans. We sell coffee. Would you like a demo?
---
Konu: kahve
Merhaba Ece Hanım,

Ofisiniz taşındı. Kahveniz nerede kaldı?
---
Subject: again
I'm Can from Beans. Just checking in.
"""))
x, y, z = m["mails"]
assert x["head"] == ["Mails", "Mail 1 · shop"] and x["gaps_left"] == ["{name}"] and x["subject"] == "coffee" and x["we_words"] == 2, x
assert y["you_words"] == 2 and y["questions"] == ["Kahveniz nerede kaldı?"] and y["subject"] == "kahve", y
assert z["worn"] == ["just checking in"] and m["same_sentence_in_several"][0]["mails"] == [1, 3], m
# quotes
n = put("n.md", """“Kahveyi nereden alıyorsunuz?” iyi bir soru.
Müşteri "iki yerden alıyoruz … yenisine bakıyoruz" dedi.
Sonra "her gün ararım" dedi.
Bunun yerine: “Hangi kahveyi içiyorsunuz?”
""")
r = c.quotes(n, [p])
assert r["quotes_found"] == 2 and r["marked_as_rewritten"] == 1 and [q["line"] for q in r["not_in_the_material"]] == [3], r
# before and after
assert c.change(1, 10, 9, 10)["say"] == "more than chance" and "chance" in c.change(2, 5, 3, 5)["say"] and c.change(1, 4, 2, 8)["say"] == "no difference"
# first weeks: three days a week, a holiday, things not ready, the coach's hours
R = {"start": "2027-03-01", "end": "2027-03-14", "country": "TR", "work_days": ["mon", "tue", "thu"], "hours_a_day": 6, "coach": {"name": "M", "hours_a_week": 1},
     "ready": [{"what": "CRM", "on": "2027-03-04"}],
     "items": [{"id": "G", "on": "2027-03-02", "what": "test", "kind": "gate", "hours": 1, "coach_hours": 1, "second": "2027-03-04"}, {"on": "2027-03-08", "what": "mails", "kind": "contact", "hours": 2, "coach_hours": 0.5, "needs": ["CRM", "G"]}],
     "new_people_a_day": [{"from": "2027-03-08", "count": 4}], "contact_to_meeting": {"k": 10, "n": 100}, "days_to_meeting": 14, "asked_for_meetings": 5}
r = c.ramp(R)
assert r["working_days"] == 4 and r["new_people"] == 4 and r["meetings"]["held_before_the_end"] == 0 and r["meetings"]["people_that_would_take"] == 50, r
assert r["problems"] == ["week of 2027-03-01: 1 hours of M, 1 more if a second date is needed, there are 1", "week of 2027-03-08: nothing is looked at together"] and len(r["lost_to_holidays"]) == 2, r
S = copy.deepcopy(R)
S["items"][1].update({"on": "2027-03-01", "coach_hours": 3, "hours": 9})
S["items"].append({"on": "2027-03-10", "what": "x", "needs": ["Y"]})
S["items"][0]["second"] = "2027-03-03"
e = " | ".join(c.ramp(S)["problems"])
for s in ("needs CRM, ready on 2027-03-04", "needs G, ready on 2027-03-02", "9 hours planned, the day has 6", "4 hours of M, there are 1", "first real contact on 2027-03-01", "2027-03-10 x: not a working day", "needs Y, which is nowhere", "2027-03-03 second date of \"test\": not a working day"):
    assert s in e, (s, e)
# the test
q = c.check_quiz(c.QUIZ)
assert not q["errors"] and q["points"] == 4, q
B = copy.deepcopy(c.QUIZ)
B["questions"][0].update({"answer": "z", "must": False, "source": ""})
e = " | ".join(c.check_quiz(B)["errors"])
assert "no source" in e and "not one of the options" in e and '"write" has no must question' in e, e
s, k = c.sheet(c.QUIZ, False), c.sheet(c.QUIZ, True)
assert "no promise" not in s and "ICP" not in s and "**The one with" not in s and "no promise" in k and "ICP, line 2" in k and "**The one with a single shop**" in k, s
g = c.grade(c.QUIZ, c.ANSWERS)
assert g["points"].startswith("3 of 4") and not g["passed"] and g["may_do_alone"]["writes to new people without review"]["open"] and not g["may_do_alone"]["answers questions about price"]["open"] and g["ask_again"] == [2], g
assert c.grade(c.QUIZ, {"1": "B"})["not_answered"] == [2]
r = c.ramp(c.RAMP)
assert r["by_week"][0]["coach_hours"] == {"colleague": 1, "sales manager": 0.5}, r["by_week"][0]
A = copy.deepcopy(c.RAMP)
A["items"].append({"on": "2027-05-25", "what": "talk", "kind": "check", "hours": 1, "coach_hours": 1})
assert any("sales manager is away" in x for x in c.ramp(A)["problems"])
print("coach self-test OK")
