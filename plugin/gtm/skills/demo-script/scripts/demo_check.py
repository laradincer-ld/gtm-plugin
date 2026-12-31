#!/usr/bin/env python3
"""Checks a demo plan before it is given: time, needs, people, questions, features, environment. Standard library only.

Usage
  demo_check.py check demo.json [--short 20] [--variant a]    the run sheet with clock times, what does not fit, what nobody asked for, who
                                                sees nothing for them, what is shown but not confirmed, what is not ready;
                                                and which parts stay when only 20 minutes are left
  demo_check.py --example                       print an example demo.json

demo.json
  "minutes"      length of the meeting        "start": "14:00" (optional, gives clock times)
  "today", "demo_on"                          YYYY-MM-DD
  "language"     tr or en: speaking pace used for the talk track (120 and 135 words a minute, clicking included)
  "needs"        [{"id": "N1", "text", "status": "said" or "assumed", "said_by", "source", "rank": 1}]  rank 1 matters most
  "people"       [{"role", "needs": ["N1"], "coming": "yes", "invited" or "unknown", "arrives": 30, "leaves": 45}]
                  arrives and leaves in minutes from the start, when somebody is not there all the time
  "parts"        in order: [{"id": "S1", "name", "minutes", "kind": "open", "show", "ask", "answer" or "close",
                  "needs": ["N1"], "for": ["role"], "features": ["Funnel"], "moment": true when this is what they should remember,
                  "say": "the words to be spoken", "questions": ["to the buyer"], "keep": 1}]
                  keep: 1 stays in the shortest version, 2 next, 3 goes first; open and close always stay
                  "short_minutes": how long the part is in the short version, when it can be told shorter
                  "variant": "a" or "b" for a part that depends on something still to be verified: check each with --variant
                  "plan_said": true when the words name the higher package
                  stage directions in [brackets] inside "say" are not counted as spoken
  "features"     [{"name", "status": "confirmed", "to verify", "roadmap" or "not offered", "plan", "source"}]
  "offer_plan"   the plan or package they would buy, left out while it is open    "plans": from smallest to largest
  "environment"  [{"item", "needed_for": ["S2"], "status": "ready", "to do" or "unknown", "owner", "by", "fallback"}]
"""
import datetime as dt, json, re, sys

KINDS = ("open", "show", "ask", "answer", "close")
FEATURE = ("confirmed", "to verify", "roadmap", "not offered")
PACE = {"tr": 120, "en": 135}
EXAMPLE = {
    "minutes": 45, "start": "14:00", "today": "2027-01-11", "demo_on": "2027-01-19", "language": "en",
    "needs": [{"id": "N1", "text": "see where mobile visitors leave the checkout", "status": "said", "said_by": "Head of E-commerce", "source": "call of 15 December", "rank": 1},
              {"id": "N2", "text": "know where the data is stored", "status": "said", "said_by": "Head of E-commerce, about IT", "source": "call of 15 December", "rank": 2}],
    "people": [{"role": "Head of E-commerce", "needs": ["N1"], "coming": "yes"}, {"role": "IT security", "needs": ["N2"], "coming": "invited"}],
    "parts": [
        {"id": "S1", "name": "What we heard", "minutes": 4, "kind": "open", "say": "You told us mobile conversion fell after the redesign and nobody can say why. Is that still the question?", "questions": ["What has changed since December?"]},
        {"id": "S2", "name": "Where they leave", "minutes": 12, "kind": "show", "needs": ["N1"], "for": ["Head of E-commerce"], "features": ["Funnel"], "moment": True, "keep": 1, "say": "This is a shop like yours.", "questions": ["Which step would you look at first?", "Who would act on this?"]},
        {"id": "S3", "name": "Where the data lives", "minutes": 8, "kind": "show", "needs": ["N2"], "for": ["IT security"], "features": ["EU storage"], "keep": 2, "say": "Data stays in Frankfurt if you choose so.", "questions": ["What does your form ask first?"]},
        {"id": "S4", "name": "Their questions", "minutes": 12, "kind": "answer", "keep": 2},
        {"id": "S5", "name": "Next step", "minutes": 6, "kind": "close", "questions": ["Who else has to see this before you decide?"]}],
    "features": [{"name": "Funnel", "status": "confirmed", "plan": "Free", "source": "context, Product and offer"}, {"name": "EU storage", "status": "confirmed", "plan": "Free", "source": "security docs"}],
    "offer_plan": "Business", "plans": ["Free", "Growth", "Business", "Enterprise"],
    "environment": [{"item": "Demo shop with a broken address form", "needed_for": ["S2"], "status": "to do", "owner": "Solutions engineer", "by": "2027-01-15", "fallback": "Screenshots of the same three screens"}],
}


def r(x, n=1):
    return None if x is None else round(x + 0.0, n)


def check(d, short=None, variant=None):
    errs = []
    kinds = sorted({p["variant"] for p in d.get("parts", []) if p.get("variant")})
    if kinds and variant not in kinds:
        return {"errors": [f"this plan has the variants {', '.join(kinds)}: check each with --variant"]}
    if kinds:
        d = dict(d, parts=[p for p in d["parts"] if p.get("variant") in (None, variant)])
        gone = {p["id"] for p in d["parts"]}
        d["environment"] = [dict(e, needed_for=[x for x in e.get("needed_for", []) if x in gone]) for e in d.get("environment", []) if not e.get("needed_for") or set(e["needed_for"]) & gone]
    if not isinstance(d.get("minutes"), (int, float)) or d["minutes"] <= 0:
        errs.append("minutes: how long is the meeting?")
    parts, needs = d.get("parts", []), {n.get("id"): n for n in d.get("needs", [])}
    if not parts:
        errs.append("parts: none given")
    ids = [p.get("id") for p in parts]
    if len(set(ids)) != len(ids):
        errs.append("parts: an id is used twice")
    feats = {f.get("name"): f for f in d.get("features", [])}
    people = {p.get("role"): p for p in d.get("people", [])}
    for p in parts:
        w = f"{p.get('id')} {p.get('name', '')}".strip()
        if p.get("kind") not in KINDS:
            errs.append(f"{w}: kind is one of {', '.join(KINDS)}")
        if not isinstance(p.get("minutes"), (int, float)) or p["minutes"] <= 0:
            errs.append(f"{w}: minutes missing")
        errs += [f"{w}: no need called {n}" for n in p.get("needs", []) if n not in needs]
        errs += [f"{w}: {n!r} is not in the people list" for n in p.get("for", []) if n not in people]
        errs += [f"{w}: {n!r} is not in the features list; add it with its status and source" for n in p.get("features", []) if n not in feats]
    for n in needs.values():
        if n.get("status") not in ("said", "assumed"):
            errs.append(f"need {n.get('id')}: status is said or assumed")
        elif n["status"] == "said" and not n.get("source"):
            errs.append(f"need {n.get('id')}: said, but no source")
    for f in feats.values():
        if f.get("status") not in FEATURE:
            errs.append(f"feature {f.get('name')}: status is one of {', '.join(FEATURE)}")
        elif f["status"] == "confirmed" and not f.get("source"):
            errs.append(f"feature {f.get('name')}: confirmed, but no source")
    for e in d.get("environment", []):
        errs += [f"environment, {e.get('item')}: no part called {x}" for x in e.get("needed_for", []) if x not in ids]
    if errs:
        return {"errors": errs}

    flags, notes, sheet = [], [], []
    slot, pace = d["minutes"], PACE.get(d.get("language", "en"), 135)
    clock = dt.datetime.strptime(d["start"], "%H:%M") if d.get("start") else None
    at = 0.0
    quiet, quiet_from, worst = 0.0, None, (0.0, None, None)
    for p in parts:
        row = {"id": p["id"], "name": p["name"], "from": r(at), "to": r(at + p["minutes"]), "minutes": p["minutes"], "kind": p["kind"]}
        if clock:
            f = lambda m: (clock + dt.timedelta(minutes=m)).strftime("%H:%M")
            row["clock"] = f"{f(at)}-{f(at + p['minutes'])}"
        words = len(re.sub(r"\[[^\]]*\]", " ", p.get("say", "")).split())
        if words:
            row["words"], row["speaking_minutes"] = words, r(words / pace)
            if words / pace > 0.7 * p["minutes"]:
                flags.append(f"{p['id']} {p['name']}: {words} words take {r(words / pace)} of its {p['minutes']} minutes; nothing is left for clicking and for their reaction")
        # how long the buyer only listens
        q = len(p.get("questions", []))
        if p["kind"] in ("ask", "answer") or q:
            run = quiet + (0 if p["kind"] in ("ask", "answer") else p["minutes"] / q)      # questions spread over the part
            if run > worst[0]:
                worst = (run, quiet_from or p["id"], p["id"])
            quiet, quiet_from = 0.0, None
        else:
            quiet_from = quiet_from or p["id"]
            quiet += p["minutes"]
            if quiet > worst[0]:
                worst = (quiet, quiet_from, p["id"])
        at += p["minutes"]
        sheet.append(row)
    total = at
    if total > slot:
        flags.append(f"the parts take {r(total)} minutes, the meeting has {slot}")
    theirs = sum(p["minutes"] for p in parts if p["kind"] in ("ask", "answer"))
    free = max(0, slot - total)
    if (theirs + free) < 0.2 * slot:
        flags.append(f"{r(theirs + free)} of {slot} minutes are open for their questions; keep at least a fifth ({r(0.2 * slot)})")
    if worst[0] > 10:
        flags.append(f"{r(worst[0])} minutes without a question to them ({worst[1]} to {worst[2]})" if worst[1] != worst[2] else f"{worst[2]} goes {r(worst[0])} minutes without a question; split it or ask in between")

    ranked = sorted(needs.values(), key=lambda n: n.get("rank", 99))
    shown = {n for p in parts if p["kind"] == "show" for n in p.get("needs", [])}
    start_of = {row["id"]: row["from"] for row in sheet}
    if ranked:
        top = ranked[0]
        first = next((start_of[p["id"]] for p in parts if p["kind"] == "show" and top["id"] in p.get("needs", [])), None)
        limit = min(10, slot / 3)
        if first is None:
            flags.append(f"the most important need is not shown: {top['id']} {top['text']}")
        elif first > limit:
            flags.append(f"what matters most to them ({top['id']}) starts at minute {r(first)}; bring it into the first {r(limit)}")
        if top["status"] == "assumed":
            flags.append(f"the demo is built on an assumption ({top['id']} {top['text']}): ask before you show")
    missing = [f"{n['id']} {n['text']}" for n in ranked[1:] if n["id"] not in shown and not any(n["id"] in p.get("needs", []) for p in parts)]
    if missing:
        notes.append("needs with no part (say so, or say when they come): " + "; ".join(missing))
    for p in parts:
        if p["kind"] == "show" and not p.get("needs"):
            flags.append(f"{p['id']} {p['name']}: nobody asked for this; take it out or keep it for a question")
    if [p for p in parts if p["kind"] == "show"] and not any(p.get("moment") for p in parts):
        flags.append("no part is marked as the moment they should remember")
    if sum(bool(p.get("moment")) for p in parts) > 3:
        flags.append(f"{sum(bool(p.get('moment')) for p in parts)} moments to remember: at most three will be")
    for role, x in people.items():
        mine = [p["id"] for p in parts if role in p.get("for", []) or set(x.get("needs", [])) & set(p.get("needs", []))]
        if not mine:
            flags.append(f"{role}: nothing in the demo is for them; ask them something, or do not take their hour")
        for p in parts:
            if role in p.get("for", []):
                a, b = start_of[p["id"]], start_of[p["id"]] + p["minutes"]
                if x.get("arrives") and a < x["arrives"]:
                    flags.append(f"{p['id']} {p['name']} is for {role} and starts at minute {r(a)}; they come at {x['arrives']}")
                if x.get("leaves") and b > x["leaves"]:
                    flags.append(f"{p['id']} {p['name']} is for {role} and ends at minute {r(b)}; they leave at {x['leaves']}")
        if x.get("coming") != "yes":
            notes.append(f"{role}: not confirmed ({x.get('coming', 'unknown')}); part of the plan if they do not come: " + (", ".join(p["id"] for p in parts if p.get("for") == [role]) or "nothing changes"))

    used = []
    order = d.get("plans", [])
    for p in parts:
        for n in p.get("features", []):
            f = feats[n]
            if n not in used:
                used.append(n)
            if f["status"] != "confirmed":
                flags.append({"to verify": f"{p['id']}: {n} is not confirmed; check it before the demo or leave it out",
                              "roadmap": f"{p['id']}: {n} does not exist yet; not on the screen, and only named as planned if that may be said",
                              "not offered": f"{p['id']}: {n} is not something we offer; take it out"}[f["status"]])
            if f.get("plan") in order and d.get("offer_plan") in order and order.index(f["plan"]) > order.index(d["offer_plan"]) and not p.get("plan_said"):
                flags.append(f"{p['id']}: {n} is in {f['plan']}, they are looking at {d['offer_plan']}: say so while showing it, or leave it out")
    if order and not d.get("offer_plan"):
        have = [order.index(feats[n]["plan"]) for n in used if feats[n].get("plan") in order]
        if have:
            notes.append(f"the plan is still open: everything shown needs at least {order[max(have)]}")
    ask = [f"{f['name']} ({f['status']})" for f in feats.values() if f["name"] not in used and f.get("status") in ("to verify", "roadmap")]
    if ask:
        notes.append("not shown, but they may ask; have the answer ready: " + "; ".join(ask))
    if len(used) > 7:
        flags.append(f"{len(used)} features in {slot} minutes: a tour, not a demo")

    todo = []
    for e in d.get("environment", []):
        if e.get("status") != "ready":
            t = {"item": e["item"], "status": e.get("status", "unknown"), "owner": e.get("owner") or "nobody named", "by": e.get("by"), "needed_for": e.get("needed_for", []), "fallback": e.get("fallback") or "none"}
            todo.append(t)
            if not e.get("owner"):
                flags.append(f"not ready and nobody named: {e['item']}")
            if e.get("by") and d.get("demo_on") and e["by"] >= d["demo_on"]:
                flags.append(f"{e['item']}: ready by {e['by']}, the demo is on {d['demo_on']}")
        if e.get("needed_for") and not e.get("fallback"):
            flags.append(f"no fallback if this fails: {e['item']}")
    covered = {x for e in d.get("environment", []) for x in e.get("needed_for", [])}
    bare = [p["id"] for p in parts if p["kind"] == "show" and p["id"] not in covered]
    if bare:
        notes.append("shown parts with no line in the environment list: " + ", ".join(bare))
    if parts[-1]["kind"] != "close":
        flags.append("the last part is not the next step")
    elif parts[-1]["minutes"] < 5:
        flags.append(f"{parts[-1]['minutes']} minutes for the next step; keep five")
    elif not parts[-1].get("questions"):
        flags.append("the next step is not asked for: write the question")

    res = {"minutes": {"meeting": slot, "planned": r(total), "free": r(free), "open_for_their_questions": r(theirs + free)}, "run_sheet": sheet,
           "features_shown": used, "not_ready": todo, "flags": flags, "notes": notes}
    if d.get("today") and d.get("demo_on"):
        res["days_left"] = (dt.date.fromisoformat(d["demo_on"]) - dt.date.fromisoformat(d["today"])).days
    if short:
        keep = [p for p in parts if p["kind"] in ("open", "close")]
        left = short - sum(min(p["minutes"], 3 if p["kind"] == "open" else 5) for p in keep)
        for p in sorted((p for p in parts if p["kind"] not in ("open", "close")), key=lambda p: (p.get("keep", 3), parts.index(p))):
            m = p.get("short_minutes", p["minutes"])
            if p.get("keep", 3) < 3 and m <= left:
                keep.append(p)
                left -= m
        keep.sort(key=parts.index)
        res["short_version"] = {"minutes": short, "parts": [{"id": p["id"], "name": p["name"], "minutes": min(p["minutes"], 3) if p["kind"] == "open" else min(p["minutes"], 5) if p["kind"] == "close" else p.get("short_minutes", p["minutes"])} for p in keep],
                                "minutes_left": r(left), "dropped": [f"{p['id']} {p['name']}" for p in parts if p not in keep]}
        if left < 3 and not any(p["kind"] in ("ask", "answer") for p in keep):
            notes.append(f"the {short:g}-minute version leaves {r(left)} minutes for their questions: give the first moment \"short_minutes\"")
        if ranked and not any(ranked[0]["id"] in p.get("needs", []) for p in keep):
            flags.append(f"the {short:g}-minute version leaves out what matters most to them ({ranked[0]['id']}): make that part shorter")
    return res


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if "--example" in argv:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    if argv[0] != "check" or len(argv) < 2:
        print(__doc__)
        return 2
    short = float(argv[argv.index("--short") + 1]) if "--short" in argv else None
    variant = argv[argv.index("--variant") + 1] if "--variant" in argv else None
    res = check(json.load(open(argv[1], encoding="utf-8")), short, variant)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
