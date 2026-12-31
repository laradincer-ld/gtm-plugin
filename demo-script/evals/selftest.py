#!/usr/bin/env python3
"""Self-test for scripts/demo_check.py; core/build.py runs it before packaging."""
import copy, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import demo_check as c  # noqa: E402

E = c.EXAMPLE
x = c.check(E, 20)
# 4 + 12 + 8 + 12 + 6 = 42 of 45; open for them: 12 + 3 free = 15
assert x["minutes"] == {"meeting": 45, "planned": 42, "free": 3, "open_for_their_questions": 15} and not x["flags"], x["flags"]
assert [r["clock"] for r in x["run_sheet"]] == ["14:00-14:04", "14:04-14:16", "14:16-14:24", "14:24-14:36", "14:36-14:42"] and x["days_left"] == 8
# twenty minutes: opening 3, the first moment 12, next step 5
assert [(p["id"], p["minutes"]) for p in x["short_version"]["parts"]] == [("S1", 3), ("S2", 12), ("S5", 5)] and x["short_version"]["minutes_left"] == 0


def flags(change, short=None):
    d = copy.deepcopy(E)
    change(d)
    out = c.check(d, short)
    assert "errors" not in out, out
    return " | ".join(out["flags"])


def part(d, i):
    return d["parts"][i]


# too long; the main thing late; nobody asked; no question for a long time
assert "take 62.0 minutes" in flags(lambda d: part(d, 3).update(minutes=32))
def late(d):
    d["parts"].insert(1, {"id": "S9", "name": "About us", "minutes": 10, "kind": "show", "say": "word " * 900})
    d["minutes"] = 60
f = flags(late)
assert "starts at minute 14.0" in f and "S9 About us: nobody asked for this" in f and "900 words take 6.7 of its 10 minutes" not in f, f     # 900 / 135 = 6.67, under 70%
assert "take 7.4 of its 10 minutes" in flags(lambda d: (late(d), d["parts"][1].update(say="word " * 1000)))
assert "S2 goes 12.0 minutes without a question" in flags(lambda d: part(d, 1).update(questions=["one"]))
assert "20.0 minutes without a question to them (S2 to S3)" in flags(lambda d: (part(d, 1).pop("questions"), part(d, 2).pop("questions")))
# questions: 3 free + 4 = 7 of 45, a fifth is 9
assert "7.0 of 45 minutes are open" in flags(lambda d: (part(d, 3).update(minutes=4), part(d, 1).update(minutes=20, questions=["a", "b", "c"])))
# features: unverified, planned, above the plan they look at
assert "S3: EU storage is not confirmed" in flags(lambda d: d["features"][1].update(status="to verify"))
assert "does not exist yet" in flags(lambda d: d["features"][1].update(status="roadmap"))
assert "is in Enterprise, they are looking at Business" in flags(lambda d: d["features"][1].update(plan="Enterprise"))
# environment: late, no owner, no fallback
def env(d):
    d["environment"][0].update(by="2027-01-19", owner="", fallback="")
f = flags(env)
assert "nobody named" in f and "ready by 2027-01-19, the demo is on 2027-01-19" in f and "no fallback" in f, f
# people and needs
assert "CFO: nothing in the demo is for them" in flags(lambda d: d["people"].append({"role": "CFO", "coming": "yes"}))
assert "built on an assumption" in flags(lambda d: d["needs"][0].update(status="assumed"))
assert "is not shown" in flags(lambda d: part(d, 1).update(needs=["N2"]))
assert "leaves out what matters most" in flags(lambda d: part(d, 1).update(minutes=14, questions=["a", "b"]), 20)
# somebody who comes at half past: the part for them starts at minute 16
f = flags(lambda d: d["people"][1].update(arrives=30))
assert "S3 Where the data lives is for IT security and starts at minute 16.0; they come at 30" in f, f
assert "they leave at 20" in flags(lambda d: d["people"][1].update(leaves=20))
# stage directions are not spoken; a part told shorter; an open plan; things they may ask about
d = copy.deepcopy(E); d["parts"][1]["say"] = "[wait until the replay has loaded] One two three."; d["parts"][1]["short_minutes"] = 8; d.pop("offer_plan")
d["features"].append({"name": "GA import", "status": "to verify"})
y = c.check(d, 20)
assert y["run_sheet"][1]["words"] == 3 and y["short_version"]["minutes_left"] == 4 and y["short_version"]["parts"][1]["minutes"] == 8, y["short_version"]
n = " | ".join(y["notes"])
assert "needs at least Free" in n and "GA import (to verify)" in n and "leaves 0.0 minutes for their questions" in " | ".join(x["notes"]), n
# two versions of the main scene while a feature is being verified
v = copy.deepcopy(E); v["parts"][1]["variant"] = "a"; v["parts"].insert(2, dict(copy.deepcopy(E["parts"][1]), id="S2b", name="The same without it", variant="b", minutes=9))
v["environment"][0]["needed_for"] = ["S2"]
assert "check each with --variant" in c.check(v)["errors"][0]
va, vb = c.check(v, None, "a"), c.check(v, None, "b")
assert [p["id"] for p in va["run_sheet"]] == ["S1", "S2", "S3", "S4", "S5"] and vb["minutes"]["planned"] == 39 and not vb["not_ready"] and va["not_ready"], (va, vb)
assert "is in Enterprise" not in flags(lambda d: (d["features"][1].update(plan="Enterprise"), part(d, 2).update(plan_said=True)))
# the end
assert "keep five" in flags(lambda d: part(d, 4).update(minutes=3)) and "not the next step" in flags(lambda d: d["parts"].pop())
assert "not asked for" in flags(lambda d: part(d, 4).pop("questions"))
# refusals
bad = copy.deepcopy(E); bad["parts"][1]["features"] = ["AI insights"]; bad["needs"][0].pop("source"); bad["parts"][2]["id"] = "S2"
e = " | ".join(c.check(bad)["errors"])
assert "not in the features list" in e and "said, but no source" in e and "used twice" in e, e
print("demo_check self-test OK")
