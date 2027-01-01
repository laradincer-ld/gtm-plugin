#!/usr/bin/env python3
"""Count the words and minutes of sales material, look for internal facts in a partner's file, add up the time a plan takes.
Standard library; reads .md, .txt, .docx, .pptx (text, tables, notes and comments), .xlsx.

Usage
  kit.py words FILE ... [--page 450] [--wpm 130]
        words, minutes when spoken, the longest sentences, and whether a page is still one page
  kit.py leak  FILE ... --words LIST.txt
        every place where one of these words or figures stands, also in notes, comments and hidden sheets; one word or figure a line
  kit.py hours PLAN.json
        hours for each colleague in each week of a start plan, and days that are no working days
        PLAN: {"from": "2027-02-01", "country": "TR", "max_per_week": 3, "items": [{"what": "...", "day": "2027-02-02", "hours": 1, "with": ["Ayşe"]}]}
"""
import datetime as dt, json, os, re, sys, zipfile
import plan_check as pc


def parts(path):
    """[(where, text)], with everything a reader can find in the file, not only what one sees."""
    e = path.lower().rsplit(".", 1)[-1]
    if e not in ("docx", "pptx", "xlsx"):
        return [(f"line {i}", l) for i, l in enumerate(open(path, encoding="utf-8-sig", errors="replace").read().split("\n"), 1)]
    out = []
    with zipfile.ZipFile(path) as z:
        for n in sorted(z.namelist()):
            if not n.endswith(".xml") or not re.search(r"(word/(document|comments|footnotes|endnotes|header|footer)|ppt/(slides/slide|notesSlides/|comments)|xl/(sharedStrings|worksheets/|comments|workbook)|docProps/)", n):
                continue
            x = z.read(n).decode("utf-8", "replace")
            where = re.sub(r"(word/|ppt/|xl/|docProps/|slides/|worksheets/|\.xml)", "", n)
            for p in re.split(r"</(?:w:p|a:p|si|c|dc:\w+|cp:\w+|Company|Manager)>", x):
                t = "".join(re.findall(r">([^<]+)<", p + "<")).strip()
                if n.endswith("workbook.xml"):
                    t = " ".join(re.findall(r'name="([^"]+)"[^>]*', p))
                if t:
                    out.append((where, re.sub(r"&amp;", "&", t)))
    return out


def body(path):
    return "\n".join(t for w, t in parts(path) if not re.search(r"(comment|notes|docProps|core|app|workbook|header|footer)", w))


def words(path, page, wpm):
    t = re.sub(r"^\|?[\s:|-]+\|?$", "", body(path), flags=re.M)
    t = re.sub(r"[#*_`|>]", " ", t)
    n = len(re.findall(r"[^\W_]+(?:['’.,-][^\W_]+)*", t))
    S = sorted((s.strip() for s in re.split(r"(?<=[.!?:])\s+|\n", t) if s.strip()), key=lambda s: -len(s.split()))
    return {"file": os.path.basename(path), "words": n, "minutes_when_spoken": round(n / wpm, 1), "one_page": n <= page, "sentences_over_25_words": [s[:110] + " …" for s in S if len(s.split()) > 25][:5]}


def fold(s):
    return s.replace("İ", "i").replace("I", "ı").lower().replace("ı", "i").translate(str.maketrans("şğüöçâîû", "sguocaiu"))


def leak(path, L):
    hits = []
    for w, t in parts(path):
        for x in L:
            f = re.escape(fold(x))
            f = (r"(?<![\w.,])" + f + r"(?![\d.,]*\d)") if re.fullmatch(r"[%\d.,\s]+", x) else r"\b" + f
            if re.search(f, fold(t)):
                hits.append({"where": w, "word": x, "text": t[:140]})
    return hits


def hours(P):
    W, off = {}, []
    D = [dt.date.fromisoformat(i["day"]) for i in P["items"]]
    hol, warn = pc.holidays(P.get("country", "TR"), {d.year for d in D}, P.get("holidays", ()))
    for it, d in zip(P["items"], D):
        if pc.not_working(d, hol):
            off.append(f"{it['day']} ({pc.not_working(d, hol)}): {it['what']}")
        k = (d - dt.date.fromisoformat(P["from"])).days // 7 + 1
        for p in it.get("with", []):
            W.setdefault(p, {}).setdefault(f"week {k}", 0)
            W[p][f"week {k}"] += it.get("hours", 0)
    m = P.get("max_per_week", 3)
    return {"hours": W, "too_much": [f"{p}, {k}: {h} hours" for p, ws in W.items() for k, h in ws.items() if h > m], "no_working_day": off, "calendar": warn, "all": {p: sum(ws.values()) for p, ws in W.items()}}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    files, skip = [], False
    for a in argv[1:]:
        if skip or a.startswith("--"):
            skip = a.startswith("--")
            continue
        files.append(a)
    try:
        if argv[0] == "words":
            r = [words(f, int(v("--page", 450)), float(v("--wpm", 130))) for f in files]
        elif argv[0] == "leak":
            L = [x.strip() for x in open(v("--words"), encoding="utf-8-sig") if x.strip()]
            r = {os.path.basename(f): leak(f, L) or "nothing found" for f in files}
        elif argv[0] == "hours":
            r = hours(json.load(open(files[0], encoding="utf-8")))
        else:
            print(__doc__)
            return 2
    except (ValueError, KeyError, IndexError, FileNotFoundError, TypeError, zipfile.BadZipFile) as e:
        print(json.dumps({"errors": [f"{type(e).__name__}: {e}"]}, ensure_ascii=False))
        return 1
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
