#!/usr/bin/env python3
"""What can be counted in a BDR's calls and mails, a check that every quote is real, a start plan that fits the days there are,
and a test whose questions, key and result belong together. Standard library only.

Usage
  coach.py talk   CALL.txt [CALL2.txt ...] --rep "Name"
        each call: share of words, what was said before the other side spoke its first real sentence, longest stretch, every
        question, two questions at once, a wish to be left alone and what the rep said after it
  coach.py mail   MAILS.txt
        each mail (separated by a line with ---; "Konu:" or "Subject:" on top): length, longest sentence, questions, we and you,
        first sentence, gaps left unfilled, worn phrases, sentences used in several mails
  coach.py quotes NOTE.md FILE [FILE ...]
        every quote in a note of ours has to stand in the material; rewritten lines come after "Bunun yerine:" or "Instead:"
  coach.py change K1 N1 K2 N2
        before and after, for the one thing that was practised: more than chance, or not yet to be seen
  coach.py ramp   ramp.json
        a start plan day by day: working days of this person, hours a day, the coach's hours a week, things used before they are
        ready, a coach who is away, second dates, real contacts before the gate; and how many meetings the first weeks can bring
  coach.py quiz   quiz.json [--sheet | --key]
        checks a test; --sheet prints it without answers, --key with answers, sources and what each part opens
  coach.py grade  quiz.json answers.json
        result by topic and by what the person may do alone; one wrong answer on a must question keeps that part closed
  coach.py --example [ramp|quiz|answers]

Transcripts: one turn per line, "Name: text", with or without a time in front; several calls in one file under lines with #. Counts are a reading aid. They do not say whether
a call was good.
"""
import datetime as dt, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

D = dt.date.fromisoformat
DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def low(s):
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "")


def words(s):
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", s)


def seconds(s):
    """At a calm pace, by syllables (4.5 a second)."""
    return round(len(re.findall(r"[aeiouöüâîû]+", low(s))) / 4.5)


# --- calls -----------------------------------------------------------------------------------------------------------------
TURN = re.compile(r"^\s*(?:[\[(]?(\d{1,2}:\d{2}(?::\d{2})?)[\])]?\s*[-–]?\s*)?([^:\n]{1,50}?)\s*:\s+(.*\S)\s*$")
STOP = re.compile(r"\b(aramayin|aramayiniz|yazmayin|yazmayiniz|rahatsiz etmeyin|silin|siler misiniz|listeden? cikar\w*|(do not|don't|stop) (call|contact|e-?mail|writ)\w*|take (me|us) off|remove (me|us|my))", re.I)
NO = re.compile(r"ilgilenmiyor|istemiyor|ihtiyacimiz yok|vaktim yok|musait degil|gerek yok|not interested|no time|we're fine|no need", re.I)


def calls(path):
    """[(name, lines)]: one file can hold several calls, each under a heading line with # or after a line with ---."""
    out = [(os.path.basename(path), [])]
    for line in open(path, encoding="utf-8-sig"):
        if re.match(r"^\s*(#|-{3,}\s*$)", line):
            out.append((line.strip("# -\n") or f"{os.path.basename(path)}, part {len(out) + 1}", []))
        else:
            out[-1][1].append(line)
    return [(n, l) for n, l in out if any(TURN.match(x) for x in l)]


def turns(lines):
    out = []
    for line in lines:
        m = TURN.match(line)
        if m:
            time, who, text = m.groups()
            if out and out[-1]["who"] == who:
                out[-1]["text"] += " " + text
            else:
                out.append({"time": time, "who": who.strip(), "text": text})
        elif line.strip() and out:
            out[-1]["text"] += " " + line.strip()
    return out


def questions(s):
    return [q.strip() for q in re.findall(r"[^.!?…]*\?", s) if words(q)]


def secs(t):
    p = [int(x) for x in t.split(":")]
    return sum(x * 60 ** i for i, x in enumerate(reversed(p)))


def talk(name, lines, rep):
    T = turns(lines)
    R = [t for t in T if low(t["who"]).startswith(low(rep))]
    O = [t for t in T if t not in R]
    if not R or not O:
        return {"call": name, "error": f"speakers found: {sorted({t['who'] for t in T})}; --rep has to be one of them"}
    wr, wo = sum(len(words(t["text"])) for t in R), sum(len(words(t["text"])) for t in O)
    first = next((i for i, t in enumerate(T) if t not in R and len(words(t["text"])) >= 6), None)
    before = [t for t in T[:first] if t in R] if first is not None else R
    long = max(R, key=lambda t: len(words(t["text"])))
    two = [t["text"] for t in R if len(questions(t["text"])) > 1]
    own = []
    for i, t in enumerate(T):
        q = questions(t["text"])
        if t in R and q:
            rest = t["text"][t["text"].rfind("?") + 1:]
            own.append({"question": q[-1], "turn": i + 1, **({"went_on_for_words": len(words(rest))} if len(words(rest)) > 5 else {}), "answer_words": len(words(T[i + 1]["text"])) if i + 1 < len(T) else 0})
    stop = next((i for i, t in enumerate(T) if t not in R and STOP.search(fold(t["text"]))), None)
    no = [i for i, t in enumerate(T) if t not in R and len(words(t["text"])) <= 12 and NO.search(fold(t["text"]))]
    out = {"call": name, "turns": len(T), "words_of_the_rep": f"{wr} of {wr + wo} ({wr / (wr + wo):.0%})",
           "before_their_first_real_sentence": {"words": sum(len(words(t["text"])) for t in before), "about_seconds": sum(seconds(t["text"]) for t in before), "questions_asked": sum(len(questions(t["text"])) for t in before)},
           "longest_stretch": {"words": len(words(long["text"])), "about_seconds": seconds(long["text"]), "turn": T.index(long) + 1, "starts": " ".join(long["text"].split()[:8])},
           "questions": own, "two_questions_at_once": two}
    times = [t["time"] for t in T if t["time"]]
    if len(times) > 1:
        out["from_to"] = f"{times[0]} to {times[-1]} ({secs(times[-1]) - secs(times[0])} seconds to the last turn)"
    if no:
        out["a_no_in_turns"] = [i + 1 for i in no]
    if stop is not None:
        after = [t for t in T[stop + 1:] if t in R]
        out["asked_to_be_left_alone"] = {"turn": stop + 1, "they_said": T[stop]["text"], "words_of_the_rep_after_it": sum(len(words(t["text"])) for t in after), "rep_said": [t["text"] for t in after]}
    return out


# --- mails -----------------------------------------------------------------------------------------------------------------
WORN = ["umarim bu", "iyi bulur", "umarim iyisiniz", "size ulasmak istedim", "kendimi kisaca tanitayim", "sadece kontrol etmek", "cekinmeden", "memnuniyet duyar", "cozum ortag", "uctan uca", "yenilikci", "sinerji", "hope this email finds", "hope you are well", "hope you're well", "wanted to reach out", "circling back", "touch base", "touching base", "leverage", "streamline", "seamless", "robust", "game-changer", "best-in-class", "just checking in", "quick question", "don't hesitate", "look forward to hearing"]
GAP = re.compile(r"\[\[[^\]\n]*\]\]|\{\{?[^}\n]*\}\}?|\[(ad|isim|name|first name|company|şirket|firma)\]|<(name|company|ad)>|xxx", re.I)
fold = lambda s: low(s).translate(str.maketrans("şçğüöâîû", "scguoaiu"))


def mails(path):
    raw = open(path, encoding="utf-8-sig").read()
    M, seen = [], {}
    for i, b in enumerate([x.strip("\n") for x in re.split(r"^\s*-{3,}\s*$", raw, flags=re.M) if x.strip()], 1):
        head, subj, body = [], None, []
        for line in b.split("\n"):
            m = re.match(r"^\s*(konu|subject)\s*:\s*(.*)$", line, re.I)
            if m and subj is None:
                subj = m.group(2).strip()
            elif not any(x.strip() for x in body) and re.match(r"^\s*(#|(kime|to|kimden|from|tarih|date|gönderildi|sent|mail|e-mail|cevap|reply|sonuç|result)\b[^.]{0,80}:?)", line, re.I):
                head.append(line.strip("# ").strip())
            else:
                body.append(line)
        text = "\n".join(body).strip()
        S = [s.strip() for s in re.split(r"(?<=[.!?…])\s+|\n+", text) if words(s)]
        real = [s for s in S if len(words(s)) > 3]
        W = [low(w) for w in words(text)]
        W = [w.split("'")[0].split("’")[0] if re.match(r"(i|we|you)['’]", w) else w for w in W]
        we = [w for w in W if w in ("biz", "bizim", "bize", "bizi", "bizde", "we", "our", "us", "ours", "i", "my", "ben", "benim") or (len(w) > 5 and re.search(r"[aeiouöü]m[iuü]z(i|u|ü|a|e|da|de|dan|den|in|la|le|un|ün)?$", w))]
        you = [w for w in W if w in ("siz", "sizin", "size", "sizi", "sizde", "sizden", "you", "your", "yours") or (len(w) > 5 and not w.startswith("deniz") and re.search(r"[aeiouöü]n[iuü]z(i|u|ü|a|e|da|de|dan|den|in|la|le|un|ün)?$", w))]
        for s in real:
            seen.setdefault(re.sub(r"\W+", " ", low(s)).strip(), []).append(i)
        f = fold(text)
        M.append({"mail": i, **({"head": head} if head else {}), "subject": subj, "subject_words": len(words(subj or "")), "words": len(W), "sentences": len(S), "longest_sentence_words": max((len(words(s)) for s in S), default=0),
                  "questions": questions(text), "we_words": len(we), "you_words": len(you), "first_sentence": next((s for s in real), None), "links": len(re.findall(r"https?://|www\.", text)),
                  **({"gaps_left": [m.group(0) for m in GAP.finditer(text)]} if GAP.search(text) else {}), **({"worn": [w for w in WORN if w in f]} if any(w in f for w in WORN) else {})})
    return {"mails": M, "same_sentence_in_several": [{"sentence": s, "mails": m} for s, m in seen.items() if len(set(m)) > 1], "note": "we and you are counted by words and endings, a rough picture"}


# --- quotes ----------------------------------------------------------------------------------------------------------------
Q = re.compile(r"[“„]([^“”„]{2,}?)[”“]|\"([^\"\n]{2,}?)\"|«([^»]{2,}?)»")
NEW = re.compile(r"(bunun yerine|şöyle|yerine|yeni hali|prova|deneyin|instead|try|rewritten|new line|say|öneri|sorun|sorusu|ask)\b[^\"“«„]{0,60}:\s*$", re.I)


def norm(s):
    return " ".join(words(low(s)))


def quotes(note, files):
    src = {os.path.basename(f): norm(open(f, encoding="utf-8-sig").read()) for f in files}
    text, ok, bad, new = open(note, encoding="utf-8-sig").read(), 0, [], 0
    for n, line in enumerate(text.split("\n"), 1):
        fresh = False
        for m in Q.finditer(line):
            q = next(x for x in m.groups() if x)
            if NEW.search(line[:m.start()]) or fresh:
                new, fresh = new + 1, True
                continue
            parts = [norm(x) for x in re.split(r"…|\.\.\.|\[[^\]]*\]", q) if norm(x)]
            if not parts:
                continue
            if any(all(p in s for p in parts) for s in src.values()):
                ok += 1
            elif len(" ".join(parts).split()) > 1:
                bad.append({"line": n, "quote": q})
    return {"quotes_found": ok, "marked_as_rewritten": new, "not_in_the_material": bad, "read": "a quote that is not in the material is corrected or loses its marks; a line of ours stands after \"Bunun yerine:\" or \"Instead:\""}


def change(k1, n1, k2, n2):
    f = math.lgamma
    c = lambda n, k: f(n + 1) - f(k + 1) - f(n - k + 1)
    t, tot = k1 + k2, n1 + n2
    p = lambda x: math.exp(c(n1, x) + c(n2, t - x) - c(tot, t))
    p0 = p(k1)
    v = min(1.0, sum(p(x) for x in range(max(0, t - n2), min(t, n1) + 1) if p(x) <= p0 * (1 + 1e-9)))
    return {"before": f"{k1} of {n1}", "after": f"{k2} of {n2}", "p": round(v, 3), "say": "more than chance" if v < 0.1 else "goes in this direction, can still be chance" if k2 / n2 != k1 / n1 else "no difference", "note": "for a habit the counted moments are enough to talk about; the test only keeps us from celebrating or worrying too early"}


# --- the first weeks -------------------------------------------------------------------------------------------------------
RAMP = {
    "person": "new BDR", "start": "2027-05-03", "end": "2027-06-01", "country": "TR", "holidays": [],
    "work_days": ["mon", "tue", "wed", "thu", "fri"], "hours_a_day": 7,
    "coaches": [{"name": "sales manager", "hours_a_week": 4, "away": [["2027-05-24", "2027-05-26"]]}, {"name": "colleague", "hours_a_week": 2}],
    "ready": [{"what": "mailbox", "on": "2027-05-03"}, {"what": "CRM", "on": "2027-05-06"}],
    "items": [
        {"id": "T1", "on": "2027-05-04", "what": "test: what may be said, who decides on price, opt-outs", "kind": "gate", "hours": 1, "coach_hours": 0.5, "second": "2027-05-06"},
        {"on": "2027-05-07", "what": "first ten mails, read by the coach before they go", "kind": "contact", "hours": 3, "coach_hours": 1, "by": "colleague", "needs": ["mailbox", "CRM", "T1"]}],
    "new_people_a_day": [{"from": "2027-05-07", "count": 3}, {"from": "2027-05-17", "count": 6}, {"from": "2027-05-24", "count": 9}],
    "full_pace": 12, "contact_to_meeting": {"k": 21, "n": 420}, "days_to_meeting": 14, "asked_for_meetings": 10,
}


def ramp(p):
    a, b = D(p["start"]), D(p["end"]) if p.get("end") else D(p["start"]) + dt.timedelta(days=29)
    hol, warn = pc.holidays(p.get("country", "TR"), {a.year, b.year}, p.get("holidays", []))
    wd = [d[:3].lower() for d in p.get("work_days", DAYS[:5])]
    off = lambda d: DAYS[d.weekday()] not in wd or (pc.not_working(d, hol) and DAYS[d.weekday()] not in ("sat", "sun"))
    days = [d for d in (a + dt.timedelta(days=i) for i in range((b - a).days + 1)) if not off(d)]
    lost = [f"{d} {hol[d] if isinstance(hol, dict) and d in hol else ''}".strip() for d in (a + dt.timedelta(days=i) for i in range((b - a).days + 1)) if DAYS[d.weekday()] in wd and d not in days]
    E, per, coach = [], {}, {}
    C = {c["name"]: c for c in ([p["coach"]] if "coach" in p else []) + p.get("coaches", [])} or {"the coach": {"name": "the coach"}}
    main = next(iter(C.values()))
    ready = {x["what"]: D(x["on"]) for x in p.get("ready", [])}
    ids = {x["id"]: x for x in p["items"] if x.get("id")}
    gates = [D(x["on"]) for x in p["items"] if x.get("kind") == "gate"]
    contacts = [D(x["on"]) for x in p["items"] if x.get("kind") == "contact"] + [D(x["from"]) for x in p.get("new_people_a_day", []) if x["count"] > 0]
    for x in p["items"]:
        d = D(x["on"])
        if not a <= d <= b:
            E.append(f"{d} {x['what']}: outside the plan")
        elif d not in days:
            E.append(f"{d} {x['what']}: not a working day of this person")
        per[d] = per.get(d, 0) + x.get("hours", 0)
        w = d - dt.timedelta(days=d.weekday())
        who = x.get("by", main["name"])
        coach[(w, who)] = coach.get((w, who), 0) + x.get("coach_hours", 0)
        if x.get("coach_hours") and who not in C:
            E.append(f"{d} {x['what']}: {who} is not among the coaches")
        elif x.get("coach_hours") and any(D(f) <= d <= D(t) for f, t in C[who].get("away", [])):
            E.append(f"{d} {x['what']}: {who} is away")
        for n in x.get("needs", []):
            r = ready.get(n) or (D(ids[n]["on"]) if n in ids else None)
            if r is None:
                E.append(f"{d} {x['what']}: needs {n}, which is nowhere in the plan")
            elif r > d:
                E.append(f"{d} {x['what']}: needs {n}, ready on {r}")
    maybe = {}
    for x in p["items"]:
        if x.get("kind") == "gate" and not x.get("second"):
            E.append(f"{x['on']} {x['what']}: no second date")
        elif x.get("second"):
            d = D(x["second"])
            if d not in days:
                E.append(f"{d} second date of \"{x['what']}\": not a working day of this person")
            elif d <= D(x["on"]):
                E.append(f"{d} second date of \"{x['what']}\": not after the first")
            w = d - dt.timedelta(days=d.weekday())
            who = x.get("second_by", x.get("by", main["name"]))
            maybe[(w, who)] = maybe.get((w, who), 0) + x.get("coach_hours", 0)
            if x.get("coach_hours") and any(D(f) <= d <= D(t) for f, t in C.get(who, {}).get("away", [])):
                E.append(f"{d} second date of \"{x['what']}\": {who} is away")
    for d, h in sorted(per.items()):
        if h > p.get("hours_a_day", 8):
            E.append(f"{d}: {h:g} hours planned, the day has {p.get('hours_a_day', 8)}")
    for w, who in sorted(set(coach) | set(maybe)):
        h, m, have = coach.get((w, who), 0), maybe.get((w, who), 0), C.get(who, {}).get("hours_a_week")
        if have is not None and h > have:
            E.append(f"week of {w}: {h:g} hours of {who}, there are {have}")
        elif have is not None and h + m > have:
            E.append(f"week of {w}: {h:g} hours of {who}, {m:g} more if a second date is needed, there are {have}")
    if contacts and not gates:
        E.append("real contacts, but no gate before them")
    elif contacts and min(contacts) < min(gates):
        E.append(f"first real contact on {min(contacts)}, first gate on {min(gates)}")
    weeks = sorted({d - dt.timedelta(days=d.weekday()) for d in days})
    chk = {D(x["on"]) - dt.timedelta(days=D(x["on"]).weekday()) for x in p["items"] if x.get("kind") in ("gate", "check")}
    for w in weeks:
        if w not in chk:
            E.append(f"week of {w}: nothing is looked at together")
    out = {"working_days": len(days), "first_and_last": [str(days[0]), str(days[-1])], "lost_to_holidays": lost,
           "by_week": [{"week_of": str(w), "days": sum(1 for d in days if d - dt.timedelta(days=d.weekday()) == w), "planned_hours": round(sum(h for d, h in per.items() if d - dt.timedelta(days=d.weekday()) == w), 1), "coach_hours": {who: round(h, 2) for (v, who), h in sorted(coach.items()) if v == w and h}} for w in weeks]}
    N = sorted(p.get("new_people_a_day", []), key=lambda x: x["from"])
    if N:
        by = {d: next((x["count"] for x in reversed(N) if D(x["from"]) <= d), 0) for d in days}
        tot = sum(by.values())
        for w in out["by_week"]:
            w["new_people"] = sum(n for d, n in by.items() if str(d - dt.timedelta(days=d.weekday())) == w["week_of"])
        out["new_people"] = tot
        if p.get("full_pace") and max(by.values()) > p["full_pace"]:
            E.append(f"{max(by.values())} new people a day is more than the full pace of {p['full_pace']}")
        r = p.get("contact_to_meeting")
        if r:
            k, n = (r["k"], r["n"]) if isinstance(r, dict) else (r, 1)
            lag = p.get("days_to_meeting", 14)
            inside = sum(x for d, x in by.items() if d + dt.timedelta(days=lag) <= b)
            m = lambda x: round(x * k / n, 1)
            out["meetings"] = {"rate": f"{k} of {n}" if n > 1 else k, "from_all_contacts_of_these_weeks": m(tot), "held_before_the_end": m(inside), "read": "averages at the team's pace; a beginner is rarely there in the first weeks"}
            if p.get("asked_for_meetings"):
                out["meetings"]["asked_for"] = p["asked_for_meetings"]
                out["meetings"]["people_that_would_take"] = round(p["asked_for_meetings"] * n / k)
    out["problems"], out["careful"] = E, warn
    return out


# --- the test --------------------------------------------------------------------------------------------------------------
QUIZ = {
    "title": "Test before the first mails", "lang": "en", "pass": 0.8, "minutes": 25,
    "opens": {"write": "writes to new people without review", "price": "answers questions about price"},
    "questions": [
        {"id": 1, "topic": "Who we write to", "type": "choice", "opens": "write", "must": True, "q": "Three bakeries are on your list. Which one do you take off?", "options": {"a": "The one with six shops in two cities", "b": "The one with a single shop", "c": "The one that left us two years ago"}, "answer": "b", "why": "we begin at three shops", "source": "ICP, line 2"},
        {"id": 2, "topic": "Price", "type": "situation", "opens": "price", "must": True, "q": "On the phone somebody says: 'With 10% off I'll sign today.' What do you say?", "points": ["no promise", "who decides, and by when they hear from us", "a question that keeps the talk going"], "why": "only the sales manager grants a discount", "source": "Discounts, line 1"}],
}
ANSWERS = {"1": "b", "2": {"points": [1, 1, 0], "note": "did not ask anything"}}
TXT = {"tr": {"name": "Ad", "date": "Tarih", "time": "Süre: {} dakika", "pass": "Geçme: {}", "must": "zorunlu", "pts": "puan", "ans": "Cevap", "why": "Neden", "src": "Kaynak", "exp": "Cevapta olması gerekenler", "opens": "Neyi açar", "key": "cevap anahtarı", "line": "Cevabınız:", "all": "Zorunlu soruların tamamı ve toplamın en az %{}'i"},
       "en": {"name": "Name", "date": "Date", "time": "Time: {} minutes", "pass": "To pass: {}", "must": "must", "pts": "points", "ans": "Answer", "why": "Why", "src": "Source", "exp": "What the answer has to contain", "opens": "What it opens", "key": "answer key", "line": "Your answer:", "all": "every must question and at least {}% of all points"}}
top = lambda q: 1 if q["type"] == "choice" else len(q["points"])


def check_quiz(z):
    E, W, Qs = [], [], z["questions"]
    ids = [str(q["id"]) for q in Qs]
    if len(set(ids)) < len(ids):
        E.append("the same number twice")
    for q in Qs:
        n = f"question {q['id']}"
        if not q.get("source"):
            E.append(f"{n}: no source in the context")
        if q["type"] == "choice":
            o = q.get("options", {})
            if q.get("answer") not in o:
                E.append(f"{n}: the answer is not one of the options")
            if len(o) < 3:
                E.append(f"{n}: fewer than three options")
            if any(re.search(r"hepsi|hiçbiri|all of (the|these)|none of", x, re.I) for x in o.values()):
                W.append(f"{n}: \"all\" or \"none\" as an option can be guessed")
            if len(set(map(low, o.values()))) < len(o):
                E.append(f"{n}: the same option twice")
        elif not q.get("points"):
            E.append(f"{n}: nothing says what a good answer contains")
        if q.get("must") and not q.get("opens"):
            E.append(f"{n}: a must question that opens nothing")
        if q.get("opens") and q["opens"] not in z.get("opens", {}):
            E.append(f"{n}: opens \"{q['opens']}\", which is not explained")
        if re.search(r"\b(değil|değildir|yapmaz|not|never|except|hariç)\b", q["q"], re.I) and q["type"] == "choice":
            W.append(f"{n}: asked with a negation; make it stand out or turn it round")
    C = [q for q in Qs if q["type"] == "choice" and q.get("answer") in q.get("options", {})]
    if len(C) >= 4:
        long = sum(len(q["options"][q["answer"]]) == max(map(len, q["options"].values())) for q in C)
        if long > len(C) / 2:
            W.append(f"the right option is the longest in {long} of {len(C)}")
        count = {k: sum(q["answer"] == k for q in C) for k in {q["answer"] for q in C}}
        if max(count.values()) > len(C) / 2:
            W.append(f"the same letter is right in {max(count.values())} of {len(C)}")
    sit = sum(q["type"] == "situation" for q in Qs)
    if sit < len(Qs) / 3:
        W.append(f"{sit} of {len(Qs)} questions are situations; a third at least shows what somebody would do")
    for k in z.get("opens", {}):
        mine = [q for q in Qs if q.get("opens") == k]
        if not any(q.get("must") for q in mine):
            E.append(f"\"{k}\" has no must question")
    musts = sum(bool(q.get("must")) for q in Qs)
    if musts > len(Qs) / 2:
        W.append(f"{musts} of {len(Qs)} are must questions; then none is")
    topics = {}
    for q in Qs:
        topics[q["topic"]] = topics.get(q["topic"], 0) + 1
    return {"questions": len(Qs), "points": sum(map(top, Qs)), "must": [q["id"] for q in Qs if q.get("must")], "topics": topics, "situations": sit, "errors": E, "look_at": W}


def sheet(z, key):
    t, pct = TXT.get(z.get("lang", "tr"), TXT["en"]), round(100 * z.get("pass", 0.8))
    L = [f"# {z['title']}" + (f" · {t['key']}" if key else ""), ""]
    L += ([] if key else [f"{t['name']}: ____________________   {t['date']}: ____________", ""]) + [f"{t['time'].format(z['minutes'])} · {t['pass'].format(t['all'].format(pct))}" if z.get("minutes") else t["pass"].format(t["all"].format(pct)), ""]
    if key and z.get("opens"):
        L += [f"- **{k}**: {v}" for k, v in z["opens"].items()] + [""]
    topic = None
    for q in z["questions"]:
        if q["topic"] != topic:
            topic = q["topic"]
            L += [f"## {topic}", ""]
        n = top(q)
        tag = [f"{n} {t['pts']}"] + ([t["must"]] if q.get("must") else []) + ([q["opens"]] if key and q.get("opens") else [])
        L += [f"**{q['id']}.** {q['q']} *({', '.join(tag)})*", ""]
        if q["type"] == "choice":
            L += [f"- {k}) " + (f"**{v}**" if key and k == q["answer"] else v) for k, v in q["options"].items()] + [""]
        elif not key:
            L += [t["line"], "", ""]
        if key:
            if q["type"] == "choice":
                L += [f"{t['ans']}: **{q['answer']}**", ""]
            else:
                L += [f"{t['exp']}:"] + [f"- {x} (1)" for x in q["points"]] + [""]
            L += [f"{t['why']}: {q['why']}" if q.get("why") else "", f"{t['src']}: {q['source']}", ""]
    return "\n".join(x for i, x in enumerate(L) if not (x == "" and i and L[i - 1] == "")) + "\n"


def grade(z, a):
    rows, miss = [], []
    for q in z["questions"]:
        v = a.get(str(q["id"]))
        if v is None or v == "":
            miss.append(q["id"])
            got = 0
        elif q["type"] == "choice":
            got = int(low(v if isinstance(v, str) else v.get("answer", "")).strip(") .") == low(q["answer"]))
        else:
            got = sum(v["points"]) if isinstance(v.get("points"), list) else v["points"]
            if got > top(q):
                raise ValueError(f"question {q['id']}: more points than there are")
        rows.append({"id": q["id"], "topic": q["topic"], "got": got, "of": top(q), "must": bool(q.get("must")), "opens": q.get("opens"), "full": got == top(q)})
    tot, of = sum(r["got"] for r in rows), sum(r["of"] for r in rows)
    T = {}
    for r in rows:
        x = T.setdefault(r["topic"], [0, 0])
        x[0] += r["got"]
        x[1] += r["of"]
    need = z.get("pass", 0.8)
    O = {}
    for k, v in z.get("opens", {}).items():
        mine = [r for r in rows if r["opens"] == k]
        wrong = [r["id"] for r in mine if r["must"] and not r["full"]]
        s = sum(r["got"] for r in mine) / (sum(r["of"] for r in mine) or 1)
        O[v] = {"open": not wrong and s >= need, "points": f"{sum(r['got'] for r in mine)} of {sum(r['of'] for r in mine)}", **({"must_questions_not_right": wrong} if wrong else {})}
    wrong = [r["id"] for r in rows if r["must"] and not r["full"]]
    return {"points": f"{tot} of {of} ({tot / of:.0%})", "needed": f"{need:.0%} and every must question", "passed": tot / of >= need and not wrong, "must_questions_not_right": wrong,
            "may_do_alone": O, "by_topic": {k: f"{x} of {y}" for k, (x, y) in T.items()}, "ask_again": [r["id"] for r in rows if not r["full"]], "not_answered": miss}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    js = lambda f: json.load(open(f, encoding="utf-8"))
    try:
        c = argv[0]
        if c == "--example":
            res = {"ramp": RAMP, "quiz": QUIZ, "answers": ANSWERS}[argv[1] if len(argv) > 1 else "ramp"]
        elif c == "talk":
            i = argv.index("--rep")
            res = [talk(n, l, argv[i + 1]) for j, f in enumerate(argv) if j > 0 and j not in (i, i + 1) for n, l in calls(f)] or {"errors": ["no line of the form \"Name: text\" found"]}
        elif c == "mail":
            res = mails(argv[1])
        elif c == "quotes":
            res = quotes(argv[1], argv[2:])
        elif c == "change":
            res = change(*map(int, argv[1:5]))
        elif c == "ramp":
            res = ramp(js(argv[1]))
        elif c == "quiz":
            z = js(argv[1])
            res = check_quiz(z)
            if len(argv) > 2:
                if res["errors"]:
                    print(json.dumps(res, ensure_ascii=False, indent=1))
                    return 1
                print(sheet(z, argv[2] == "--key"))
                return 0
        elif c == "grade":
            res = grade(js(argv[1]), js(argv[2]))
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
