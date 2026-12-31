#!/usr/bin/env python3
"""Checks the spoken lines of a cold-call kit and reads a call log. Standard library only. Public holidays come from
plan_check.py next to this file.

Usage
  call_kit.py check kit.json                      seconds per line, missing parts, facts that may not be said, several or closed
                                                  questions, figures, objections without an answer, a source or a point to let go
  call_kit.py stats calls.csv [--by opener|version|who|persona|hour|weekday] [--country TR] [--hours 9-18] [--list]
                                                  how far the calls got, with the base and the range of every rate; where most are lost;
                                                  openers (or versions, hours ...) side by side; objections counted; mistakes
                                                  in the log and calls that should not have been made; what we still owe
                                                  somebody; with --list the people never reached
  call_kit.py look --before 14/38 --people 40     after a change: how many of the next 40 have to get past that place before it is
                                                  more than chance, and how many mean that nothing has changed
  call_kit.py size --from 0.10 --to 0.20          people to reach per variant before such a difference can be seen
  call_kit.py --example

kit.json
  "language": "tr" or "en", "persona", "syllables_per_second": 4.5 for tr, 4.0 for en, about 3.5 in a language that is not yours (a calm voice
                on the phone; time yourself and change it)
  "facts"       [{"id": "E1", "text", "status": "approved", "own" (true about us or the list, e.g. where the number is from), "proof", "anonymous
                proof", "published" (by us, not confirmed for calls), "hypothesis",
                "internal", "expired" or "rejected" (the context says otherwise), "source"}]
  "partial"     true for a card that is only being changed: nothing is reported as missing
  "never_say"   words that may not be heard outside: customer names without permission, rejected claims
  "lines"       [{"id": "O1", "part": one of PARTS below, "text", "uses": ["E1"], "asks_hypothesis": true when a hypothesis is asked as a
                question, "variant": "A" (a reason with a variant belongs to that opener), "reason_follows": false for an
                opener that goes straight to the question}]
  "objections"  [{"id": "I1", "words", "heard": times in our own calls, or null (not counted, or only expected; "source" says which), "source", "answer", "question", "uses", "let_go": when we stop}]

calls.csv    one row per dial; Turkish or English headings: Tarih/Date, Saat/Time, Hesap/Account, Kişi (rol)/Contact (role), Arayan/Caller,
             Persona, Açılış/Opener (variant), Nereye kadar/Got to, Sonuç/Outcome, İtiraz/Objection, Sürüm/Version (of the card), Not/Note
  Got to     ulaşılamadı/not reached · açılış/opener · neden/reason · sorular/questions · teklif/ask · toplantı/meeting: the last part that was
             reached. Santral/switchboard counts as not reached.
"""
import csv, datetime as dt, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

PARTS = {"opener": 12, "reason": 18, "question": 10, "follow-up": 10, "answer": 15, "ask": 12, "voicemail": 25, "switchboard": 12, "exit": 10, "mail": 50}  # most seconds
NEEDED = {"opener": 1, "reason": 1, "question": 3, "ask": 1, "voicemail": 1, "switchboard": 1, "exit": 1}
TALK = 30            # seconds the caller may talk before the first question
STATUS = ("approved", "own", "proof", "anonymous proof", "published", "hypothesis", "internal", "expired", "rejected")
STAGES = ("not reached", "opener", "reason", "questions", "ask", "meeting")
STAGE_WORDS = {"ulaşilamadi": 0, "not reached": 0, "santral": 0, "switchboard": 0, "sesli mesaj": 0, "voicemail": 0, "açiliş": 1, "opener": 1, "neden": 2, "reason": 2,
               "sorular": 3, "questions": 3, "teklif": 4, "ask": 4, "toplanti": 5, "meeting": 5}
HEAD = {"date": ("tarih", "date"), "time": ("saat", "time"), "account": ("hesap", "account"), "person": ("kişi (rol)", "kişi", "contact (role)", "contact"),
        "who": ("arayan", "caller"), "persona": ("persona",), "opener": ("açılış", "opener"), "got": ("nereye kadar", "got to"), "outcome": ("sonuç", "outcome"),
        "objection": ("itiraz", "objection"), "version": ("sürüm", "version"), "note": ("not", "note")}
STOP = r"aramayin|listeden çikar|listenizden çikar|\bret\b|opt.?out|do not call|don't call|remove me"
OPEN_TR = r"\b(ne|neyi|neye|neden|niye|nasil|kim|kimi|kime|kimler|kimin|kiminle|hangi|hangisi|kaç|kaçta|nerede|nereden|nereye|ne zaman|ne kadar|ne sıklıkla)\b"
CLOSED_EN = r"^(is|are|do|does|did|have|has|can|could|would|will|was|were|should)\b"

EXAMPLE = {
    "language": "en", "persona": "finance manager, 200-1,000 people",
    "facts": [{"id": "E1", "text": "reads supplier invoices and books them the same day", "status": "approved", "source": "context, Messaging"},
              {"id": "E2", "text": "invoices are typed in by hand", "status": "hypothesis", "source": "context, ICP"}],
    "never_say": ["Example Foods"],
    "lines": [
        {"id": "O1", "part": "opener", "text": "Hi Sam, this is Alex from Example Ledger, we haven't spoken before. May I tell you in half a minute why I'm calling?"},
        {"id": "N1", "part": "reason", "text": "I speak to finance managers with several sites. We read their supplier invoices and book them the same day.", "uses": ["E1"]},
        {"id": "S1", "part": "question", "text": "How does an invoice get into your books today?", "uses": ["E2"], "asks_hypothesis": True},
        {"id": "S2", "part": "question", "text": "What happens when one is late at the end of the month?"},
        {"id": "S3", "part": "question", "text": "What would have to change for you to look at this again?"},
        {"id": "A1", "part": "ask", "text": "Shall we take twenty minutes on Tuesday at ten and look at your last closing?"},
        {"id": "V1", "part": "voicemail", "text": "Hi Sam, Alex from Example Ledger. I had one question about how invoices reach your books. I'll send you two lines by e-mail."},
        {"id": "C1", "part": "switchboard", "text": "Hello, Alex from Example Ledger. Who looks after supplier invoices at your place?"},
        {"id": "X1", "part": "exit", "text": "Understood, thank you for telling me. Have a good day."}],
    "objections": [
        {"id": "I1", "words": "Just send me an e-mail.", "heard": None, "source": "typical, not from our calls", "answer": "Gladly.", "question": "So that it's not a brochure: is it more the typing or the checking that costs you time?", "let_go": "after that answer; the mail goes out today"}],
}


def low(s):
    """For comparing only: all four letters i become one, so that ISO, İSO, Ilgaz and ILGAZ are found in any sentence."""
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "").strip()


def syllables(text, lang):
    t = re.sub(r"\[\[(.*?)\]\]|\{(.*?)\}", lambda m: " Ayşe " if len((m.group(1) or m.group(2) or "").split()) < 2 else f" {m.group(1) or m.group(2)} ", text)      # a gap with an example in it counts as said
    t = re.sub(r"\b(\d{1,2})[.:]00\b", r"\1", t)                                                    # 10.00 is said "ten"
    t = re.sub(r"\b[BCÇDFGĞHJKLMNPRSŞTVYZXWQ]{2,4}\b", lambda m: " a" * len(m.group()) + " ", t)      # BT is spelled
    t = re.sub(r"\d+", lambda m: " iki " * len(m.group()) if lang == "tr" else " seven " * len(m.group()), t)
    if lang == "tr":
        return len(re.findall(r"[aeıioöuüâîû]", low(t)))
    n = 0
    for w in re.findall(r"[a-z']+", t.lower()):
        k = len(re.findall(r"[aeiouy]+", w))
        n += max(1, k - (1 if w.endswith("e") and not w.endswith("le") and k > 1 else 0))
    return n


def check(k):
    lang, rate = k.get("language", "tr"), k.get("syllables_per_second") or (4.5 if k.get("language", "tr") == "tr" else 4.0)
    errs, flags, notes, facts = [], [], [], {f.get("id"): f for f in k.get("facts", [])}
    for f in facts.values():
        if f.get("status") not in STATUS:
            errs.append(f"fact {f.get('id')}: status is one of {', '.join(STATUS)}")
        if not f.get("source"):
            errs.append(f"fact {f.get('id')}: source missing")
    lines = list(k.get("lines", []))
    for x in lines:
        if x.get("part") not in PARTS:
            errs.append(f"line {x.get('id')}: part is one of {', '.join(PARTS)}")
        if not x.get("text"):
            errs.append(f"line {x.get('id')}: text missing")
    for o in k.get("objections", []):
        if not o.get("words") or not o.get("answer"):
            errs.append(f"objection {o.get('id')}: words and answer are both needed")
    if errs:
        return {"errors": errs}
    for o in k.get("objections", []):
        lines.append({"id": o["id"], "part": "answer", "text": " ".join(v for v in (o["answer"], o.get("question")) if v), "uses": o.get("uses", []), "asks_hypothesis": o.get("asks_hypothesis")})
        if not o.get("question"):
            notes.append(f"{o['id']}: the answer ends without a question; fine when it lets them go")
        if not o.get("let_go"):
            flags.append(f"{o['id']} \"{o['words']}\": when do we let go?")
        if not o.get("source"):
            flags.append(f"{o['id']} \"{o['words']}\": from our own calls or typical? write the source")
        if re.match(r"\s*(ama|fakat|but|yes but|evet ama)\b", low(o["answer"])):
            flags.append(f"{o['id']}: the answer begins with 'but'")
    seen, out = {}, []
    for x in lines:
        text, part, w = x["text"], x["part"], x["id"]
        sec = round(syllables(text, lang) / rate, 1)
        out.append({"id": w, "part": part, "seconds": sec, "words": len(text.split())})
        if sec > PARTS[part]:
            flags.append(f"{w} ({part}): about {sec} seconds, at most {PARTS[part]}")
        q = text.count("?")
        if q > (2 if part == "ask" else 1):
            flags.append(f"{w} ({part}): {q} questions in one breath")
        if part in ("question", "follow-up"):
            last = re.split(r"[.!:]\s", text)[-1].strip()
            closed = not re.search(OPEN_TR, low(last)) if lang == "tr" else bool(re.match(CLOSED_EN, last.lower()))
            if q and closed:
                notes.append(f"{w}: can be answered with yes or no; fine to confirm, weak to learn something")
            if not q and part == "question":
                flags.append(f"{w}: a question without a question mark")
            if re.search(r"\b(bütçe\w*|budget|kaç (?:kişi|çalişan|eps|kullanici)\w*|how many (?:people|employees|users)|who decides|karari kim)", low(text)):
                notes.append(f"{w}: a survey question; it belongs into the meeting")
        for u in x.get("uses", []):
            f = facts.get(u)
            if not f:
                flags.append(f"{w}: no fact called {u}")
            elif f["status"] == "hypothesis" and not (x.get("asks_hypothesis") and (q or re.search(r"whether|find out|merak ed|öğrenmek ist|acaba|diye sor|m[iuü] diye", low(text)))):
                flags.append(f"{w}: {u} is a hypothesis and is said as a fact; ask it")
            elif f["status"] == "published":
                said = f"{u} is published but not confirmed for calls; ask its owner"
                notes += [] if said in notes else [said]
            elif f["status"] in ("internal", "expired", "rejected"):
                flags.append(f"{w}: {u} is {f['status']} and is not said to anybody outside")
        for n in k.get("never_say", []):
            if low(n) and low(n) in low(text):
                flags.append(f"{w}: says \"{n}\"")
        money = re.findall(r"%\s?\d+|\d+\s?%|yüzde \w+|\w+ per ?cent|half price|yarı fiyat\w*|[€$£₺]\s?\d[\d.,]*|\d[\d.,]*\s?(?:bin |milyon )?(?:TL|TRY|USD|EUR|GBP|lira|dolar|euro|avro)\b|indirim\w*|discount\w*", text, re.I)
        if money:
            flags.append(f"{w}: speaks of {', '.join(money)}; price and discount do not belong in a first call unless the context allows it")
        claims = re.findall(r"certifi\w*|guarante\w*|SOC ?2|ISO ?\d+|sertifika\w*|garanti\w*|en iyi\w*|en hızlı\w*|\bthe best\b|leading|lider\w*", text, re.I)
        if claims:
            flags.append(f"{w}: speaks of {', '.join(claims)}; word for word in the context?")
        t = low(text)
        if any(p in t for p in ("bad time", "good time to talk", "rahatsiz ediyorum", "rahatsiz ettim", "müsait miydiniz", "müsait misiniz")):
            notes.append(f"{w}: asks for a no before they know why you are calling")
        if any(p in t for p in ("how have you been", "how've you been", "as we discussed", "following up on our", "görüşmeyeli", "konuştuğumuz gibi", "geçen görüşmemiz")):
            flags.append(f"{w}: sounds as if you had spoken before")
        key = re.sub(r"\W+", "", t)
        if key in seen:
            flags.append(f"{w} and {seen[key]} are the same line")
        seen[key] = w
    for o in k.get("objections", []):                              # words to say that stand in "let_go"
        said = " ".join(re.findall(r"[\"“](.+?)[\"”]", o.get("let_go") or ""))
        flags += [f"{o['id']}, let go: says \"{n}\"" for n in k.get("never_say", []) if low(n) and low(n) in low(said)]
        if re.search(r"%|indirim|discount|\d+\s?(?:TL|USD|EUR|GBP)", said, re.I):
            flags.append(f"{o['id']}, let go: speaks of price")
    why_asked = {o["id"]: o["words"] for o in k.get("objections", [])}
    asked = {}                                                     # the question of the opener is not asked a second time
    for x in lines:
        for s in re.findall(r"[^.!?:;,]+\?", x["text"]):
            words = {w for w in re.findall(r"\w{4,}", low(s))}
            if x["part"] == "opener" and len(words) >= 3:
                asked[x["id"]] = words
            elif x["part"] == "answer":
                for o, w in asked.items():
                    if "niye soruyor" in low(why_asked.get(x["id"], "")) or "why do you ask" in low(why_asked.get(x["id"], "")):
                        continue
                    if len(words & w) >= 0.7 * min(len(words), len(w)) and len(words) >= 3:
                        flags.append(f"{x['id']}: asks the question of {o} again; they have just heard it")
    have = {p: sum(x["part"] == p for x in lines) for p in PARTS}
    if not k.get("partial"):
        have["question"] += any(x["part"] == "opener" and "?" in x["text"] and x.get("reason_follows") is False for x in lines)      # it is the first question
        flags += [f"missing: {n - have[p]} {p}" for p, n in NEEDED.items() if have[p] < n]
    own = [o for o in k.get("objections", []) if o.get("heard")]
    if k.get("objections") and not own:
        notes.append("no objection comes from your own calls yet; say so, and replace them after the first blocks")
    ranked = [o["id"] for o in sorted(k.get("objections", []), key=lambda o: -(o.get("heard") or 0))]
    sec, talk = {o["id"]: o["seconds"] for o in out}, {}
    why = [x for x in lines if x["part"] == "reason"]
    for x in lines:
        if x["part"] == "opener":
            mine = [r for r in why if r.get("variant") in (None, "", x.get("variant"))]
            talk[x["id"]] = round(sec[x["id"]] + (sum(sec[r["id"]] for r in mine) if x.get("reason_follows", True) else 0), 1)
            if talk[x["id"]] > TALK:
                flags.append(f"{x['id']}: about {talk[x['id']]} seconds of talking before the first question, at most {TALK}")
    return {"lines": out, "seconds_before_the_first_question": talk,
            "objections_by_how_often_heard": ranked, "flags": flags, "notes": notes}


# ---------- log ----------
def read(path):
    raw = open(path, encoding="utf-8-sig", newline="").read()
    rows = list(csv.reader(raw.splitlines(), delimiter=";" if raw.split("\n")[0].count(";") > raw.split("\n")[0].count(",") else ","))
    head = [low(h) for h in rows[0]]
    col = {}
    for k, names in HEAD.items():
        for n in names:
            if low(n) in head:
                col[k] = head.index(low(n))
                break
    miss = [k for k in ("date", "account", "person", "got") if k not in col]
    if miss:
        sys.exit(f"{path}: no column for {', '.join(miss)}; found {', '.join(rows[0])}")
    return [{k: r[i].strip() if i < len(r) else "" for k, i in col.items()} for r in rows[1:] if any(c.strip() for c in r)]


def wilson(k, n, z=1.96):
    if not n:
        return None
    p, d = k / n, 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def share(k, n):
    r = wilson(k, n)
    return {"k": k, "n": n, "rate": None if not n else round(k / n, 3), "range": None if not r else [round(r[0], 3), round(r[1], 3)]}


def fisher(a, n1, b, n2, digits=3):
    """Two-sided exact test for a of n1 against b of n2."""
    t, N = a + b, n1 + n2
    p = lambda x: math.comb(n1, x) * math.comb(n2, t - x) / math.comb(N, t)
    p0 = p(a)
    return round(sum(p(x) for x in range(max(0, t - n2), min(n1, t) + 1) if p(x) <= p0 * (1 + 1e-9)), digits)


def size(p1, p2):
    """People reached per variant for 80% power at 5% (two-sided)."""
    m = (p1 + p2) / 2
    return math.ceil((1.96 * math.sqrt(2 * m * (1 - m)) + 0.8416 * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p1 - p2) ** 2)


def look(k, n, m):
    """Of the next m people: from how many on is it more than chance against k of n; up to how many has nothing changed?"""
    up = next((x for x in range(m + 1) if x / m > k / n and fisher(x, m, k, n, 9) <= 0.05), None)
    same = max((x for x in range(m + 1) if x / m <= k / n), default=0)
    return {"before": share(k, n), "next_people": m, "better_from": up, "not_better_up_to": same,
            "between": "keep the new line and go on counting", "counts": "people who really heard the new line, not dials"}


def funnel(rows):
    n = [sum(r["_s"] >= i for r in rows) for i in range(6)]
    names = ("reached", "past the opener", "answered questions", "got as far as the ask", "meeting")
    return [{"step": names[i - 1], **share(n[i], n[i - 1])} for i in range(1, 6)], n


def stats(rows, by="opener", country="TR", hours=(9, 18), names=False):
    flags, log, good = [], [], []
    for i, r in enumerate(rows, 2):
        s = STAGE_WORDS.get(low(r["got"]))
        try:
            d = dt.date.fromisoformat(r["date"])
        except ValueError:
            log.append(f"row {i}: date {r['date']!r} is not YYYY-MM-DD")
            continue
        if s is None:
            log.append(f"row {i} ({r['account']}): how far it got is {r['got'] or 'empty'}; not counted")
            continue
        good.append({**r, "_s": s, "_d": d, "_row": i})
        if "toplanti" in low(r.get("outcome")) and "yok" not in low(r.get("outcome")) and s < 5:
            log.append(f"row {i} ({r['account']}): outcome says meeting, how far says {r['got']}")
    if not good:
        return {"errors": ["no usable rows"], "log": log}
    hol = pc.holidays(country, {r["_d"].year for r in good})[0]
    stop = {}
    for r in sorted(good, key=lambda r: (r["_d"], r.get("time", ""))):
        key = (low(r["account"]), low(r["person"]))
        if key in stop:
            flags.append(f"row {r['_row']}: {r['person']} at {r['account']} was called on {r['_d']} after asking on {stop[key]} not to be called")
        if re.search(STOP, low(r.get("outcome")) + " " + low(r.get("objection"))):
            stop.setdefault(key, r["_d"])
        w = pc.not_working(r["_d"], hol)
        if w:
            flags.append(f"row {r['_row']}: called on {r['_d']} ({w})")
        m = re.match(r"(\d{1,2})[:.](\d\d)", r.get("time", ""))
        r["hour"] = f"{int(m.group(1)):02d}" if m else ""
        if m and not hours[0] <= int(m.group(1)) < hours[1]:
            flags.append(f"row {r['_row']}: called at {r['time']}, outside {hours[0]}-{hours[1]}")
        r["weekday"] = r["_d"].strftime("%A")
    steps, n = funnel(good)
    lost = max(((n[i] - n[i + 1], i) for i in range(1, 5)), default=(0, 1))
    out = {"dialled": n[0], "steps": steps, "meetings_per_100_reached": None if not n[1] else round(100 * n[5] / n[1], 1),
           "most_reached_people_lost": {"after": STAGES[lost[1]], "people": lost[0], "of": n[1]}}
    groups = {}
    for r in good:
        groups.setdefault(r.get(by) or "(empty)", []).append(r)
    side = []
    for g, rs in sorted(groups.items(), key=lambda x: -len(x[1])):
        m = funnel(rs)[1]
        side.append({by: g, "dialled": m[0], "reached": m[1], "past_opener": share(m[2], m[1]), "questions": share(m[3], m[1]), "meetings": share(m[5], m[1])})
    out["by_" + by] = side
    real = [x for x in side if x[by] != "(empty)" and x["reached"]]
    if by in ("opener", "version") and len(real) > 1:
        a, b = real[:2]
        t = {f"{a[by]} against {b[by]}": {k: fisher(a[k]["k"], a[k]["n"], b[k]["k"], b[k]["n"]) for k in ("past_opener", "meetings")}}
        out["could_be_chance"] = {"p": t, "reading": "above 0.05 the difference can well be chance" + ("; fewer than 100 people reached per opener: directional only" if min(a["reached"], b["reached"]) < 100 else "")}
    count, where, said = {}, {}, {}
    for r in good:
        for o in re.split(r"\s*[|/]\s*", r.get("objection", "")):
            if o:
                said.setdefault(low(o), o)
                count[low(o)] = count.get(low(o), 0) + 1
                where.setdefault(low(o), []).append(STAGES[r["_s"]])
    out["objections"] = [{"words": said[o], "times": c, "ended_after": {s: where[o].count(s) for s in STAGES if s in where[o]}} for o, c in sorted(count.items(), key=lambda x: (-x[1], x[0]))]
    best = {}
    for r in good:
        k = (low(r["account"]), low(r["person"]))
        best[k] = max(best.get(k, 0), r["_s"])
    out["who_is_left"] = {"called": len(best), "never_reached": sum(v == 0 for v in best.values()), "asked_us_to_stop": len(stop),
                          "note": "is that enough people for the next look?"}
    owed = [r for r in good if re.search(r"bilgi gönder|bilgi iste|send info|tekrar ara|call back|mail at", low(r.get("outcome")))]
    out["we_owe_them_something"] = [f"{r['date']} {r['account']}, {r['person']}: {r['outcome']}" for r in owed]
    if names:
        out["never_reached"] = [f"{r['account']}, {r['person']}" for r in {(low(r["account"]), low(r["person"])): r for r in good}.values() if best[(low(r["account"]), low(r["person"]))] == 0]
    return {**out, "should_not_have_happened": flags, "log": log}


def main(argv):
    def v(k, d=None):
        return argv[argv.index(k) + 1] if k in argv else d
    if "--example" in argv:
        print(json.dumps(EXAMPLE, ensure_ascii=False, indent=1))
        return 0
    if len(argv) > 1 and argv[0] == "check":
        res = check(json.load(open(argv[1], encoding="utf-8")))
    elif len(argv) > 1 and argv[0] == "stats":
        h = v("--hours", "9-18").split("-")
        res = stats(read(argv[1]), v("--by", "opener"), v("--country", "TR"), (int(h[0]), int(h[1])), "--list" in argv)
    elif argv and argv[0] == "look" and v("--before") and v("--people"):
        k, n = map(int, v("--before").split("/"))
        res = look(k, n, int(v("--people")))
    elif argv and argv[0] == "size" and v("--from") and v("--to"):
        a, b = float(v("--from")), float(v("--to"))
        res = {"reached_per_variant": size(a, b), "together": 2 * size(a, b), "meaning": f"to see a change from {a:.0%} to {b:.0%} in four of five tests"}
    else:
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if res.get("errors") else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
