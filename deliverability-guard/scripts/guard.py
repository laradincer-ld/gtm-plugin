#!/usr/bin/env python3
"""Checks what decides whether our mail arrives: the domain's records, one received mail, bounces, the pace and the text.
Standard library only. It looks nothing up and sends nothing: records and headers are pasted into a file.

Usage
  guard.py names   DOMAIN [--sends google,microsoft] [--selectors s1,s2]
        what to look up, name by name, and what to do with the answer
  guard.py records --domain D --file records.txt [--sends google,microsoft,Mailer=spf.mailer.example] [--selectors s1,s2]
        SPF, DKIM, DMARC and MX of the domain that stands in From: what is broken, what is a gap, what was not looked up.
        One record per line in nearly any form: dig output, a zone file, "name TXT value", "name | TXT | value"; "none" or
        "yok" as the value means looked up and not there. Included SPF records pasted along are counted too
  guard.py pieces  --file records.txt --name google._domainkey.D [--domain D]
        the value of a long record ready to publish: as one line and cut into pieces of 255 characters. Keys are copied with
        this, never typed
  guard.py headers --file mail.txt
        one received mail with its full headers ("Show original"): SPF, DKIM and DMARC as the receiver saw them, alignment
  guard.py bounces --file bounces.csv [--sent 240]
        bounce messages (one per line, or a CSV with a column message/error/reason) by cause: address, set-up, pace, blocked, full
  guard.py ramp    --start 2027-01-11 [--begin 5] [--add 5] [--per-day 30] [--steps 0,3,7,12] [--weeks 6] [--senders 1]
                   [--usual 0] [--wanted-new 40] [--country TR] [--off 2027-01-20,2027-01-21]
        calendar for a new domain or mailbox: mails a day and new people a week, with the follow-ups counted in; with
        --wanted-new how many people would have to send for that many new contacts a week. --begin, --add and --per-day are our
        own settings, no provider's rule
  guard.py watch   --steps tracker.csv [--stop stop.csv] --as-of 2027-01-22 [--days 14] [--per-day 30]
  guard.py watch   --sent 240 [--bounced 9] [--stops 4] [--complaints 1] [--blocked 0] [--answers 6]
        the stop levels: go on, look, pause or stop, with the count behind each. Levels: --bounce 3 --refuse 2 (percent)
  guard.py resend  --sends sends.csv --bounces bounces.csv [--out list.csv]
        after a fault: who is written to again (refused because of our set-up; first those whose company got nothing at all), who
        gets the next step, whose address is taken out, whose company has answered and gets no cold mail. Columns by heading:
        date, company, address, status, answer, list
  guard.py text    --file mail.txt [--html]
        the mail itself: links, pictures, false Re:, who writes, how to say no, length. No list of "spam words"
"""
import base64, csv, datetime as dt, io, json, math, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_check as pc

SENDERS = {"google": {"spf": "_spf.google.com", "dkim": ["google"], "own": "gappssmtp.com", "mx": ("google.com", "googlemail.com")},
           "microsoft": {"spf": "spf.protection.outlook.com", "dkim": ["selector1", "selector2"], "own": "onmicrosoft.com", "mx": ("mail.protection.outlook.com", "mx.microsoft")}}
TWO_PART = ("com.tr", "org.tr", "net.tr", "edu.tr", "gov.tr", "gen.tr", "web.tr", "bel.tr", "k12.tr", "av.tr", "dr.tr", "co.uk", "org.uk", "me.uk", "ltd.uk", "plc.uk", "ac.uk", "com.au", "net.au",
            "co.nz", "co.za", "co.in", "co.jp", "com.br", "com.mx", "com.ar", "co.il", "com.sg", "com.cy", "com.ua", "com.pl")
NONE = ("none", "yok", "no record", "kayit yok", "nxdomain", "not found", "bulunamadi", "nodata", "-")
D = dt.date.fromisoformat


def low(s):
    return str(s or "").replace("İ", "i").replace("I", "i").lower().replace("ı", "i").replace("\u0307", "").strip()


def org(domain):
    """The organisation's domain: the last two parts, three where the ending has two (com.tr). An approximation."""
    p = domain.lower().strip(".").split(".")
    return ".".join(p[-3:] if ".".join(p[-2:]) in TWO_PART else p[-2:])


def aligned(a, b, strict=False):
    a, b = (a or "").lower().strip("."), (b or "").lower().strip(".")
    return bool(a and b) and (a == b if strict else org(a) == org(b))


# --- records ---------------------------------------------------------------------------------------------------------------
def parse(text, domain=""):
    """{(name, type): [values]} and the names that were looked up and have nothing."""
    rec, empty, odd = {}, set(), []
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip().strip("|").strip()
        if not line or line.startswith((";", "#", "//", ">", "```", "---")):
            continue
        line = re.sub(r"\s*\|\s*", " ", line)
        line = re.sub(r"^@(?=\s)", domain, line) if domain else line
        m = re.match(r'^([A-Za-z0-9_*.\-]+?)\.?:?\s+(?:\d+\s+)?(?:IN\s+)?(TXT|CNAME|MX|SPF|A|AAAA|NS)\b:?\s*(.*)$', line, re.I)
        if m:
            name, typ, val = m.group(1).lower(), m.group(2).upper(), m.group(3).strip()
        else:
            m = re.match(r'^([A-Za-z0-9_*.\-]+\.[A-Za-z0-9\-]+)\.?[:\s]+(.*)$', line)
            if not m or not re.search(r"v=|k=rsa|p=", m.group(2)) and low(m.group(2)) not in NONE:
                odd.append(f"line {n}: {raw.strip()[:70]}")
                continue
            name, typ, val = m.group(1).lower(), "TXT", m.group(2).strip()
        if domain and not name.endswith(domain) and re.search(r"(^|\.)_(dmarc|domainkey)$|^_dmarc(\.[a-z0-9\-]+)?$|^[a-z0-9\-]+$", name) and not re.search(r"\.[a-z0-9\-]+\.[a-z]{2,}$", name):
            name = f"{name}.{domain}"                 # zone exports leave the domain out
        if low(val).strip('"') in NONE or not val:
            empty.add((name, typ))
            continue
        q = re.findall(r'"((?:[^"\\]|\\.)*)"', val)
        val = "".join(q) if q else val
        rec.setdefault((name, "TXT" if typ == "SPF" else typ), []).append(val.strip())
    return rec, empty, odd


def spf_count(name, rec, seen=()):
    """DNS lookups an SPF record costs, as far as the included records were pasted; and the includes nobody pasted."""
    vals = [v for v in rec.get((name, "TXT"), []) if low(v).startswith("v=spf1")]
    if not vals:
        return None, {name}
    n, unknown = 0, set()
    for t in vals[0].split()[1:]:
        t = t.lstrip("+-~?").lower()
        m = re.match(r"(include:|redirect=)(\S+)", t)
        if m:
            n += 1
            if m.group(2) in seen:
                continue
            k, u = spf_count(m.group(2).strip("."), rec, seen + (name,))
            n += k or 0
            unknown |= u
        elif re.match(r"(a|mx|ptr)([:/]|$)|exists:", t):
            n += 1
    return n, unknown


def spf_syntax(v):
    bad, after = [], False
    toks = v.split()
    for t in toks[1:]:
        b = t.lstrip("+-~?").lower()
        if after and not b.startswith(("redirect=", "exp=")):
            bad.append(f"'{t}' stands after 'all' and is never read")
        if b == "all":
            after = True
        elif b.startswith("v=spf1"):
            bad.append("'v=spf1' stands inside the record a second time")
        elif re.match(r"(include:|exists:|redirect=|exp=)[^\s:=]+\.[^\s]+$", b) or re.match(r"(a|mx|ptr)([:/]\S+)?$", b):
            pass
        elif re.match(r"ip4:\d{1,3}(\.\d{1,3}){3}(/\d{1,2})?$", b) or re.match(r"ip6:[0-9a-f:.]+(/\d{1,3})?$", b):
            pass
        else:
            bad.append(f"'{t}' is not valid SPF")
    return bad


def key_bits(p):
    """Length of an RSA key from the p= part of a DKIM record; None when it cannot be read (cut off, not RSA)."""
    try:
        der = base64.b64decode(re.sub(r"\s", "", p) + "===")

        def tlv(i):
            t, l = der[i], der[i + 1]
            i += 2
            if l & 0x80:
                k = l & 0x7F
                l = int.from_bytes(der[i:i + k], "big")
                i += k
            return t, i, l
        t, i, l = tlv(0)                        # SubjectPublicKeyInfo
        if i + l > len(der):
            return None
        t, j, k = tlv(i)
        if t == 0x30:                            # algorithm, then a bit string with the key
            t, j2, k2 = tlv(j + k)
            t, i, l = tlv(j2 + 1)
            t, j, k = tlv(i)
        n = int.from_bytes(der[j:j + k], "big")
        return n.bit_length()
    except Exception:
        return None


def tags(v):
    return {k.strip().lower(): x.strip() for k, _, x in (p.partition("=") for p in v.split(";")) if k.strip()}


def records(text, domain, sends=(), selectors=()):
    domain, base = domain.lower().strip("."), org(domain)
    rec, empty, odd = parse(text, domain)
    use, F = {}, []
    for s in sends:
        name, _, host = s.partition("=")
        use[name.strip()] = SENDERS.get(name.strip().lower(), {"spf": host.strip().lower() or None, "dkim": [], "own": None, "mx": ()})

    def add(part, level, what, do=None):
        F.append({"part": part, "level": level, "what": what, **({"do": do} if do else {})})
    looked = lambda n, t="TXT": (n, t) in rec or (n, t) in empty

    # SPF
    spf = [v for v in rec.get((domain, "TXT"), []) if low(v).startswith("v=spf1")]
    near = [v for v in rec.get((domain, "TXT"), []) if "spf" in low(v)[:12] and not low(v).startswith("v=spf1")]
    if len(spf) > 1:
        terms, end = [], "~all"
        for v in spf:
            for t in v.split()[1:]:
                if t.lstrip("+-~?").lower() == "all":
                    end = "-all" if t.startswith("-") and all(x.split()[-1].startswith("-") for x in spf) else "~all"
                elif t not in terms:
                    terms.append(t)
        add("SPF", "broken", f"{len(spf)} SPF records on {domain}: only one is allowed, so SPF fails for every mail", "delete both and publish one: v=spf1 " + " ".join(terms + [end]))
    elif not spf:
        if near:
            add("SPF", "broken", f"a record that looks like SPF but does not start with v=spf1: {near[0][:80]}")
        elif looked(domain):
            hosts = [f"include:{u['spf']}" for u in use.values() if u.get("spf")]
            add("SPF", "broken", f"no SPF record on {domain}", ("publish: v=spf1 " + " ".join(hosts) + " ~all") if hosts else "one record that names every service that sends for this domain")
        else:
            add("SPF", "not looked up", f"no TXT record of {domain} in what was pasted")
    if len(spf) == 1:
        v = spf[0]
        for b in spf_syntax(v):
            add("SPF", "broken", b)
        n, unknown = spf_count(domain, rec)
        if n > 10:
            add("SPF", "broken", f"{n} DNS lookups, the limit is 10: SPF fails as a whole", "take out what no longer sends for this domain; put a service on its own subdomain")
        elif unknown:
            add("SPF", "gap" if n >= 8 else "note", f"{n} DNS lookups at least, the limit is 10; not counted inside: {', '.join(sorted(unknown))}", "look these up too, or use a checker that counts them")
        else:
            add("SPF", "gap" if n >= 9 else "fine", f"{n} of 10 DNS lookups used")
        last = [t for t in v.split() if t.lstrip("+-~?").lower() == "all"]
        if not last and "redirect=" not in v.lower():
            add("SPF", "gap", "the record has no 'all' at the end: who is not named is neither allowed nor refused", "end it with ~all")
        elif last and (last[0].lower() in ("all", "+all")):
            add("SPF", "broken", "'+all' allows the whole world to send as this domain", "~all instead")
        elif last and last[0].startswith("?"):
            add("SPF", "gap", "'?all' says nothing about others", "~all instead")
        if re.search(r"\bptr\b", v):
            add("SPF", "gap", "'ptr' should no longer be used", "take it out")
        inc = [m.lower().strip(".") for m in re.findall(r"(?:include:|redirect=)(\S+)", v, re.I)]
        for name, u in use.items():
            if u.get("spf") and u["spf"] not in inc:
                add("SPF", "gap", f"{name} sends for us but {u['spf']} is not in the record", f"add include:{u['spf']} (unless {name} sends with its own return address: then DKIM has to carry it)")
        known = {u.get("spf") for u in use.values()}
        rest = [i for i in inc if i not in known]
        if use and rest:
            add("SPF", "note", f"also allowed to send as {domain}: {', '.join(rest)}", "does each of them still send for us? If nobody knows, ask before taking it out")

    # DKIM
    sel = list(dict.fromkeys([s for u in use.values() for s in u["dkim"]] + list(selectors)
                             + [n[:-len("._domainkey." + domain)] for (n, t) in list(rec) + list(empty) if n.endswith("._domainkey." + domain)]))
    good = []
    for s in sel:
        name = f"{s}._domainkey.{domain}"
        if (name, "CNAME") in rec:
            target = rec[(name, "CNAME")][0].strip(".").lower()
            if (target, "TXT") not in rec:
                add("DKIM", "note", f"{s}: points to {target}; the key there was not looked up", "one received mail with its headers shows whether it signs")
                good.append((s, None))
                continue
            vals = rec[(target, "TXT")]
        else:
            vals = rec.get((name, "TXT"), [])
        vals = [v for v in vals if "p=" in v]
        if not vals:
            own = next((u["own"] for u in use.values() if s in u["dkim"]), None)
            if looked(name) or looked(name, "CNAME"):
                add("DKIM", "gap", f"{s}: no key published" + (f"; without it the mail is signed as {own}, which does not count for {domain}" if own else ""), "switch DKIM on where the mail is sent from and publish the key it shows")
            else:
                add("DKIM", "not looked up", f"{name}")
            continue
        t = tags(vals[0])
        if not t.get("p"):
            add("DKIM", "broken", f"{s}: the key is empty, which means it was withdrawn")
            continue
        if t.get("k", "rsa").lower() == "rsa":
            bits = key_bits(t["p"])
            if bits is None:
                add("DKIM", "broken", f"{s}: the key cannot be read; it is probably cut off", "publish it again; a long key is split into several strings of up to 255 characters")
                continue
            if bits < 1024:
                add("DKIM", "broken", f"{s}: {bits} bits, receivers ask for 1,024 at least", "a new key with 2,048 bits")
                continue
            add("DKIM", "fine" if bits >= 2048 else "gap", f"{s}: key of {bits:,} bits" + ("" if bits >= 2048 else ", the minimum; 2,048 is recommended"), None if bits >= 2048 else "a new key with 2,048 bits at the next change")
        else:
            add("DKIM", "note", f"{s}: key type {t['k']}; not every receiver can check it, keep an RSA key beside it")
        if "y" in t.get("t", "").split(":"):
            add("DKIM", "gap", f"{s}: marked as a test (t=y)", "take t=y out when signing works")
        good.append((s, t))
    if not sel:
        add("DKIM", "not looked up", "no selector known", "send one mail to a Gmail address, open 'Show original' and read s= in DKIM-Signature; or name the service that sends")

    # DMARC: on the domain itself, else on the organisation's domain
    where = f"_dmarc.{domain}"
    dm = [v for v in rec.get((where, "TXT"), []) if low(v).startswith("v=dmarc1")]
    inherited = False
    if not dm and base != domain and rec.get((f"_dmarc.{base}", "TXT")):
        dm, inherited = [v for v in rec[(f"_dmarc.{base}", "TXT")] if low(v).startswith("v=dmarc1")], True
    policy = None
    if len(dm) > 1:
        add("DMARC", "broken", f"{len(dm)} DMARC records: receivers then ignore both", "keep one")
    elif not dm:
        wrong = rec.get((where, "TXT"))
        misplaced = [v for v in rec.get((domain, "TXT"), []) if low(v).startswith("v=dmarc1")]
        if wrong:
            add("DMARC", "broken", f"the record does not start with v=DMARC1: {wrong[0][:60]}")
        elif misplaced:
            add("DMARC", "broken", f"the DMARC record stands on {domain}; it is only read on {where}", f"move it to {where}")
        elif looked(where):
            add("DMARC", "gap", f"no DMARC record on {where}", f"start with: v=DMARC1; p=none; rua=mailto:<a mailbox somebody reads>")
        else:
            add("DMARC", "not looked up", where)
    else:
        t = tags(dm[0])
        policy = (t.get("sp") if inherited and t.get("sp") else t.get("p", "")).lower()
        if inherited:
            add("DMARC", "note", f"taken over from {base} ({'sp' if t.get('sp') else 'p'}={policy})")
        if policy not in ("none", "quarantine", "reject"):
            add("DMARC", "broken", f"p={policy or 'missing'} is not a policy", "p=none, quarantine or reject")
        else:
            add("DMARC", "fine", f"p={policy}" + (": reports only, nothing is held back" if policy == "none" else ""))
        rua = [m.strip() for m in t.get("rua", "").split(",") if m.strip()]
        if not rua:
            add("DMARC", "gap", "no rua=: nobody learns who sends as this domain", "rua=mailto:<a mailbox somebody reads>")
        for m in rua:
            if not m.lower().startswith("mailto:") or "@" not in m:
                add("DMARC", "broken", f"rua={m}: has to be mailto:name@domain")
            elif not aligned(m.split("@")[-1].split("!")[0], domain):
                ext = m.split("@")[-1].split("!")[0].lower()
                nm = f"{base if inherited else domain}._report._dmarc.{ext}"
                add("DMARC", "note", f"reports go to another domain ({ext})" + ("" if (nm, "TXT") in rec else f"; that only works if {nm} says v=DMARC1"))
        for old in ("pct", "rf", "ri"):
            if old in t:
                add("DMARC", "note", f"{old}= is no longer part of the standard (RFC 9989, May 2026) and may be ignored" + ("; do not count on the policy covering only a part" if old == "pct" else ""))
        for k, n in (("adkim", "DKIM"), ("aspf", "SPF")):
            if t.get(k, "r").lower() == "s":
                add("DMARC", "note", f"{k}=s: {n} counts only for exactly {base if inherited else domain}, not for subdomains")

    # MX
    mx = [v.split()[-1].strip(".").lower() for v in rec.get((domain, "MX"), [])]
    if mx == [""] or any(v.split()[-1] == "." for v in rec.get((domain, "MX"), [])):
        add("MX", "broken", f"{domain} says it takes no mail: answers and bounces are lost")
    elif mx:
        who = [k for k, s in SENDERS.items() if any(m.endswith(s["mx"]) for m in mx)]
        add("MX", "fine", f"answers arrive at {mx[0]}" + (f" ({who[0]})" if who else ""))
        for w in who:
            if use and w not in [k.lower() for k in use]:
                add("MX", "note", f"mail is received at {w}, but {w} was not named as a sender: do people send from there too?")
    elif looked(domain, "MX"):
        add("MX", "broken", f"no MX on {domain}: answers and bounces do not arrive", "a mailbox that somebody reads, on this domain")
    else:
        add("MX", "not looked up", domain)

    broken = [f for f in F if f["level"] == "broken"]
    signs = any(f["part"] == "DKIM" and f["level"] in ("fine", "gap") and "key of" in f["what"] for f in F)
    if policy in ("quarantine", "reject") and any(f["part"] == "SPF" for f in broken) and not signs:
        add("DMARC", "broken", f"p={policy} while neither SPF nor DKIM is known to work: our own mail is held back or refused", "repair SPF or DKIM first; until then p=none")
        broken.append(F[-1])
    # sender by sender: does anything count for our name?
    by = {}
    lookups = spf_count(domain, rec)[0] if len(spf) == 1 else None
    for name, u in use.items():
        inc = len(spf) == 1 and u.get("spf") and re.search(r"(include:|redirect=)" + re.escape(u["spf"]) + r"(\s|$)", spf[0].lower())
        s = "passes" if inc and lookups <= 10 and not spf_syntax(spf[0]) else "fails"
        d = [next((f for f in F if f["part"] == "DKIM" and f["what"].startswith(x + ":")), None) for x in u["dkim"]]
        k = "not looked up" if not u["dkim"] or not any(d) else "signs with our name" if any(x and x["level"] in ("fine", "note") or x and "key of" in x["what"] for x in d) else "no valid key of ours"
        by[name] = {"spf": s, "dkim": k, "so": "counts as ours" if s == "passes" or k == "signs with our name" else "find its DKIM selector: read one mail it sent" if k == "not looked up" else
                    "nothing counts for our name" + ("; the DMARC policy then puts its mail into spam or refuses it" if policy in ("quarantine", "reject") else "")}
        if by[name]["so"].startswith("nothing") and policy in ("quarantine", "reject"):
            add("DMARC", "broken", f"p={policy}, and nothing that {name} sends counts as ours: its mail goes to spam or is refused", "repair SPF or DKIM for it today; if that takes longer, p=none until then")
            broken.append(F[-1])
    unknown = sorted({f["part"] for f in F if f["level"] == "not looked up"})
    gaps = [f for f in F if f["level"] == "gap"]
    verdict = "repair before sending" if broken else "cannot be said yet" if {"SPF", "DKIM"} <= set(unknown) or (unknown and not signs) else "can send, close the gaps" if gaps else "in order"
    order = {"broken": 0, "gap": 1, "not looked up": 2, "note": 3, "fine": 4}
    return {"domain": domain, "verdict": verdict, "not_looked_up": unknown, **({"by_sender": by} if by else {}), "findings": sorted(F, key=lambda f: order[f["level"]]), **({"lines_not_understood": odd} if odd else {}),
            "note": "records show what is published, not what a mail does: confirm with one received mail (headers)"}


def pieces(text, name, domain=""):
    rec, _, _ = parse(text, domain)
    v = rec.get((name.lower().strip("."), "TXT"))
    if not v:
        return {"errors": [f"{name} is not in the file"]}
    v = v[0]
    p = tags(v).get("p")
    return {"name": name, "characters": len(v), "one_line": v, "pieces": " ".join('"' + v[i:i + 255] + '"' for i in range(0, len(v), 255)), "ends_with": v[-12:], **({"key_bits": key_bits(p)} if p else {})}


def names(domain, sends=(), selectors=()):
    domain = domain.lower().strip(".")
    sel = [x for s in sends for x in SENDERS.get(s.split("=")[0].strip().lower(), {"dkim": []})["dkim"]] + list(selectors)
    out = [{"name": domain, "type": "TXT", "for": "SPF (the line with v=spf1)"}, {"name": domain, "type": "MX", "for": "where answers arrive"},
           {"name": f"_dmarc.{domain}", "type": "TXT", "for": "DMARC"}]
    if org(domain) != domain:
        out.append({"name": f"_dmarc.{org(domain)}", "type": "TXT", "for": "DMARC, taken over by the subdomain"})
    out += [{"name": f"{s}._domainkey.{domain}", "type": "TXT", "for": "DKIM key"} for s in dict.fromkeys(sel)]
    return {"look_up": out, "how": ["dig +noall +answer NAME TYPE   (or: nslookup -type=TYPE NAME)", "without a terminal: a public DNS lookup page, one name at a time", "nothing there: write NAME TYPE none"],
            "selector_unknown": None if sel else "send one mail to a Gmail address, open 'Show original', read s= in DKIM-Signature"}


# --- one received mail -----------------------------------------------------------------------------------------------------
def headers(text):
    head = re.split(r"\r?\n\r?\n", text.strip(), maxsplit=1)[0]
    head = re.sub(r"\r?\n[ \t]+", " ", head)
    H = [(k.lower(), v.strip()) for k, v in re.findall(r"^([A-Za-z][A-Za-z0-9\-]*):[ \t]*(.*)$", head, re.M)]
    get = lambda k: next((v for n, v in H if n == k), "")
    dom = lambda s: (re.findall(r"@([A-Za-z0-9.\-]+)", s) or [""])[-1].lower().strip(".")
    frm, F = dom(get("from")), []
    ar = get("authentication-results") or get("arc-authentication-results")
    res = {k: [(r.lower(), d.lower()) for r, d in re.findall(k + r"\s*=\s*([a-z]+)([^;]*)", ar, re.I)] for k in ("spf", "dkim", "dmarc")}
    mfrom = (re.findall(r"smtp\.mailfrom=(?:[^\s;@]*@)?([a-z0-9.\-]+)", ar, re.I) or [""])[0] or dom(get("return-path"))
    signed = list(dict.fromkeys([d for d in re.findall(r"\bd=([A-Za-z0-9.\-]+)", " ".join(v for n, v in H if n == "dkim-signature"))]))
    passed = [m.lower() for r, d in res["dkim"] if r == "pass" for m in re.findall(r"header\.(?:i|d)=@?(?:[^\s;@]*@)?([a-z0-9.\-]+)", d)]
    spf = res["spf"][0][0] if res["spf"] else None
    dk = {"passed_for": passed, "signed_as": signed, "selector": (re.findall(r"\bs=([A-Za-z0-9._\-]+)", " ".join(v for n, v in H if n == "dkim-signature")) or [None])[0]}
    spf_ok, dkim_ok = spf == "pass" and aligned(mfrom, frm), any(aligned(d, frm) for d in passed)
    dmarc = res["dmarc"][0][0] if res["dmarc"] else None
    if not ar:
        F.append("no Authentication-Results: this is the copy of the sender, or the headers were cut; take the mail from the receiver's mailbox")
    if spf == "pass" and not spf_ok:
        F.append(f"SPF passes for {mfrom}, not for {frm}: it does not count for DMARC")
    if spf and spf != "pass":
        F.append(f"SPF: {spf} for {mfrom}")
    if passed and not dkim_ok:
        F.append(f"DKIM passes for {', '.join(passed)}, not for {frm}: it does not count for DMARC")
    if not res["dkim"] and ar:
        F.append("no DKIM signature was checked")
    for r, d in res["dkim"]:
        if r not in ("pass", "none"):
            F.append(f"DKIM: {r}")
        if r == "none":
            F.append("DKIM: none, the mail is not signed")
    if ar and not (spf_ok or dkim_ok):
        F.append(f"nothing passes for {frm}: with a DMARC policy of quarantine or reject this mail is held back or refused")
    if re.match(r"(re|fwd?|ynt|ilt)\s*:", get("subject"), re.I) and not (get("in-reply-to") or get("references")):
        F.append("the subject pretends to be an answer (Re:/Fwd:) but the mail is none")
    if get("reply-to") and not aligned(dom(get("reply-to")), frm):
        F.append(f"answers go to another domain ({dom(get('reply-to'))})")
    return {"from": frm, "spf": spf, "return_path": mfrom, "dkim": dk, "dmarc": dmarc, "counts_for_dmarc": {"spf": spf_ok, "dkim": dkim_ok},
            "one_click_unsubscribe": bool(re.search(r"https://", get("list-unsubscribe")) and "one-click" in get("list-unsubscribe-post").lower()), "findings": F}


# --- bounces ---------------------------------------------------------------------------------------------------------------
CAUSES = [  # first match wins
    ("set-up", r"5\.7\.26|[45]\.7\.(?:27|30|31|32|40|25|23|29)\b|5\.7\.515|unauthenticated|not authenticated|authentication level|dmarc|spf (?:check |)fail|dkim (?:check |)fail|isn.t aligned|ptr record|5\.7\.23\b"),
    ("pace", r"4\.7\.28|4\.7\.0\b|rate.?limit|too many (?:messages|connections|recipients)|unusual rate|throttl|try again later|5\.4\.5|daily (?:user )?sending (?:limit|quota)|4\.7\.500|exceeded .*limit"),
    ("blocked", r"5\.7\.1\b.*(?:spam|block|reputation|policy|reject|unsolicited)|unsolicited|blocklist|blacklist|spamhaus|barracuda|proofpoint|5\.7\.(?:50[1-9]|51[1-3]|60[4-9]|70[5-8]|750)|banned|poor reputation|low reputation|detected as spam|message (?:was )?(?:rejected|blocked).*spam|content.*(?:rejected|spam)"),
    ("address", r"5\.1\.(?:1|0|10|2|3|6)\b|user unknown|no such user|does(?:n.t| not) exist|unknown (?:user|recipient)|recipient (?:address )?rejected|address not found|adres bulunamadi|invalid recipient|mailbox (?:unavailable|not found)|disabled|inactive|account.*(?:closed|suspended)|5\.2\.1|domain not found|nxdomain|host unknown|no mx"),
    ("full", r"[45]\.2\.2|quota|mailbox (?:is )?full|over quota|storage"),
    ("away", r"out of office|auto.?reply|otomatik yanit"),
]
MEANS = {"set-up": "our domain fails a check: stop all sending from it, repair, test with one mail", "pace": "too much at once: pause today, go on with fewer a day",
         "blocked": "the receiver does not want our mail: stop, find out why before anything else goes out", "address": "the address is wrong or gone: take it out, never guess another; many of them mean the source of the list is bad",
         "full": "try once more in a week", "away": "not a bounce", "unclear": "read it by hand"}


def bounces(text, sent=None):
    first = text.strip().splitlines()[0]
    items = []
    if re.search(r"[,;\t]", first) and re.search(r"message|error|reason|mesaj|hata|neden|bounce|yanit", low(first)):
        d = ";" if first.count(";") > first.count(",") else "\t" if "\t" in first else ","
        for r in csv.DictReader(io.StringIO(text.strip()), delimiter=d):
            k = {low(x): (v or "") for x, v in r.items() if x}
            msg = next((v for n, v in k.items() if re.search(r"message|error|reason|mesaj|hata|neden|yanit|bounce", n)), "")
            who = next((v for n, v in k.items() if re.search(r"mail|address|adres|recipient|alici|domain|alan", n) and v != msg), "")
            when = next((v for n, v in k.items() if re.search(r"date|tarih|time", n)), "")
            items.append((who, when, msg))
    else:
        for line in text.strip().splitlines():
            if line.strip():
                m = re.search(r"[\w.+\-]+@([\w.\-]+)", line)
                items.append((m.group(0) if m else "", (re.findall(r"\d{4}-\d\d-\d\d", line) or [""])[0], line.strip()))
    out = {}
    for who, when, msg in items:
        c = next((c for c, rx in CAUSES if re.search(rx, low(msg))), "unclear")
        out.setdefault(c, []).append({"to": who, "date": when[:10], "message": msg[:160]})
    real = sum(len(v) for c, v in out.items() if c != "away")
    res = {"messages": len(items), "bounced": real, "by_cause": [{"cause": c, "count": len(v), "means": MEANS[c], "domains": dict(sorted(((d, sum(x["to"].split("@")[-1] == d for x in v)) for d in {x["to"].split("@")[-1] for x in v if x["to"]}), key=lambda x: -x[1])[:6]),
                                                                  "days": sorted({x["date"] for x in v if x["date"]}), "examples": [x["message"] for x in v[:2]]} for c, v in sorted(out.items(), key=lambda x: -len(x[1]))]}
    if sent:
        res["share"] = f"{real} of {sent}, {real / sent:.1%}"
        res["bad_addresses"] = f"{len(out.get('address', []))} of {sent}, {len(out.get('address', [])) / sent:.1%}"
    return res


# --- pace ------------------------------------------------------------------------------------------------------------------
def ramp(start, begin=5, add=5, per_day=30, steps=(0, 3, 7, 12), weeks=6, senders=1, usual=0, wanted=None, country="TR", off=()):
    hol = pc.holidays(country, {start.year, start.year + 1})[0]
    offs, days, d = {D(x) for x in off}, [], start
    while len(days) < weeks * 5 + max(steps) + 5:
        if not pc.not_working(d, hol) and d not in offs:
            days.append(d)
        d += dt.timedelta(days=1)
    monday = start - dt.timedelta(days=start.weekday())
    week_of = [(d - monday).days // 7 for d in days]
    cap = [max(0, min(per_day, begin + add * min(w, weeks - 1)) - usual) for w in week_of]
    load, new_of, table = [0] * len(days), {}, {}
    most = math.ceil(max(cap) / len(steps))
    for w in range(weeks):                      # the largest even number of new people a day whose follow-ups still fit later
        idx = [i for i, x in enumerate(week_of) if x == w]
        if not idx:
            continue
        n = most
        while n > 0:
            plus = {}
            for i in idx:
                for s in steps:
                    if i + s < len(days):
                        plus[i + s] = plus.get(i + s, 0) + n
            if all(load[k] + v <= cap[k] for k, v in plus.items()):
                break
            n -= 1
        if n:
            for k, v in plus.items():
                load[k] += v
        new_of[w] = n
        table[w] = {"week_of": str(monday + dt.timedelta(weeks=w)), "working_days": len(idx), "limit_a_day": cap[idx[0]], "new_people_a_day": n, "new_people": n * len(idx)}
    for w, r in table.items():
        tot = [load[i] for i, x in enumerate(week_of) if x == w]
        r["mails"], r["fullest_day"] = sum(tot), max(tot)
    rows = list(table.values())
    if senders > 1:
        for r in rows:
            r["all_senders"] = {"new_people": r["new_people"] * senders, "mails": r["mails"] * senders}
    steady = max(0, per_day - usual) / len(steps)
    out = {"settings": {"begin": begin, "add_each_week": add, "per_day": per_day, "mails_per_person": len(steps), "senders": senders, "already_sent_a_day": usual}, "weeks": rows, "people_in_all": sum(r["new_people"] for r in rows) * senders,
           "later_on": f"about {steady:.1f} new people a day and sender, {steady * 5:.0f} a week: every person started brings {len(steps) - 1} more mails",
           "jumps": [r["week_of"] for a, r in zip(rows, rows[1:]) if r["limit_a_day"] > 2 * a["limit_a_day"]],
           "note": "counted as if nobody answered; begin, add and per_day are our own settings, not a provider's rule"}
    if wanted:
        out["wanted"] = {"new_people_a_week": wanted, "mails_a_week": wanted * len(steps), "people_who_send": math.ceil(wanted * len(steps) / (max(1, per_day - usual) * 5))}
    return out


# --- stop levels -----------------------------------------------------------------------------------------------------------
def levels(sent, bounced=0, stops=0, complaints=0, blocked=0, setup=0, answers=None, people=None, bounce=3.0, refuse=2.0):
    L = []

    def lv(what, k, of, limit):
        pct = 100 * k / of if of else 0
        state = "pause" if k >= 3 and pct > limit else "look" if k and pct > limit else "go on"
        L.append({"what": what, "count": f"{k} of {of}", "percent": round(pct, 1), "level": f"{limit:g}%", "say": state, **({"why": "over the level, but fewer than three: look at each one"} if state == "look" else {})})
    lv("undelivered", bounced, sent, bounce)
    lv("asked us to stop", stops, people or sent, refuse)
    if complaints:
        L.append({"what": "complaints", "count": complaints, "say": "pause", "why": "one is enough to look at the list and the text"})
    if blocked:
        L.append({"what": "refused as unwanted (blocked)", "count": blocked, "say": "stop", "why": "going on makes it worse"})
    if setup:
        L.append({"what": "refused because of our set-up", "count": setup, "say": "stop", "why": "every further mail fails the same way"})
    if answers is not None and people and people >= 50 and answers == 0:
        L.append({"what": "nobody answers", "count": f"0 of {people} people", "say": "look", "why": "either the text or the spam folder: send the same mail to two or three mailboxes of our own at other providers"})
    rank = ["go on", "look", "pause", "stop"]
    return {"say": max((x["say"] for x in L), key=rank.index), "levels": L}


def watch(rows, people, as_of, days=14, per_day=30, bounce=3.0, refuse=2.0):
    import outreach as o
    a = as_of - dt.timedelta(days=days - 1)
    mail = lambda c: any(w in low(c) for w in ("e-posta", "eposta", "mail"))
    m = [x for x in rows if x["_done"] and mail(x["channel"]) and a <= x["_d"] <= as_of]
    per, before = {}, {}
    for x in rows:
        if x["_done"] and mail(x["channel"]) and x["_d"] <= as_of:
            before[x["_d"]] = before.get(x["_d"], 0) + 1
    for d, n in sorted(before.items()):
        if d >= a:
            past = [v for k, v in before.items() if d - dt.timedelta(days=7) <= k < d]
            per[str(d)] = {"mails": n, **({"over_the_limit": True} if n > per_day else {}), **({"jump": f"{n} after {max(past)} at most in the week before"} if past and n > 2 * max(past) and n >= 10 else {})}
    b = [x for x in m if "bounced" in o.classes(x["outcome"]) or low(x["status"]) in ("ulaşmadi", "bounced")]
    text = " ".join(low(x["outcome"]) for x in m)
    ks = {x["_k"] for x in m}
    st = [k for k, p in people.items() if p["stopped"] and a <= p["stopped"] <= as_of]
    ks |= set(st)
    ripe = [k for k in ks if people[k]["first"] and (as_of - people[k]["first"]).days >= 7]
    ans = sum(1 for k in ripe if o.has(people[k], o.HUMAN))
    res = levels(len(m), len(b), len(st), len(re.findall(r"şikayet|complain|spam (?:olarak|diye)|marked as spam", text)), 0, 0, ans, len(ripe), bounce, refuse)
    for x in res["levels"]:
        if x["what"] == "asked us to stop":
            x["count"], x["percent"] = f"{len(st)} of {len(ks)} people", round(100 * len(st) / len(ks), 1) if ks else 0
            x["say"] = "pause" if len(st) >= 3 and x["percent"] > refuse else "look" if st and x["percent"] > refuse else "go on"
            if x["say"] != "look":
                x.pop("why", None)
    rank = ["go on", "look", "pause", "stop"]
    res["say"] = max((x["say"] for x in res["levels"]), key=rank.index)
    waiting = [x for x in rows if x["_open"] and mail(x["channel"])]
    nxt = {}
    for x in waiting:
        nxt[str(max(x["_d"], as_of))] = nxt.get(str(max(x["_d"], as_of)), 0) + 1
    return {"from": str(a), "to": str(as_of), **res, "mails_by_day": per, "undelivered": [f"{x['person']} at {x['account']} ({x['_d']})" for x in b],
            "planned_by_day": dict(sorted(nxt.items())[:15]), "planned_over_the_limit": [d for d, n in sorted(nxt.items()) if n > per_day]}


def table_of(path):
    raw = open(path, encoding="utf-8-sig", newline="").read()
    f = raw.split("\n")[0]
    return list(csv.DictReader(io.StringIO(raw), delimiter=";" if f.count(";") > f.count(",") else ","))


def resend(sends, bounced):
    def col(r, rx, but=()):
        return next((k for k in r if re.search(rx, low(k)) and k not in but), None)
    if not sends:
        return {"errors": ["no rows"]}
    r = sends[0]
    c = {"date": col(r, r"date|tarih"), "address": col(r, r"address|adres|e-?mail|e-?posta|alici|recipient"), "company": col(r, r"company|account|hesap|firma|sirket|şirket"), "status": col(r, r"status|durum"), "answer": col(r, r"answer|repl|cevap|yanit"), "list": col(r, r"list|kaynak|source")}
    miss = [k for k in ("date", "address", "company") if not c[k]]
    if miss:
        return {"errors": [f"no column for {k}" for k in miss]}
    b = {}
    if bounced:
        x = bounced[0]
        bd, ba, bm = col(x, r"date|tarih"), col(x, r"address|adres|e-?mail|e-?posta|alici|recipient"), col(x, r"message|error|reason|mesaj|hata|neden")
        for q in bounced:
            b[(q[bd][:10], low(q[ba]))] = next((n for n, rx in CAUSES if re.search(rx, low(q[bm]))), "unclear")
    yes = lambda s: low(s) not in ("", "-", "no", "hayir", "yok", "0")
    firms = {}
    for q in sorted(sends, key=lambda q: q[c["date"]]):
        cause = b.get((q[c["date"]][:10], low(q[c["address"]])))
        if not cause and c["status"] and re.search(r"geri|bounce|ulaşmadi|failed|return", low(q[c["status"]])):
            cause = "unclear"
        firms.setdefault(q[c["company"]], []).append({"date": q[c["date"]][:10], "to": q[c["address"]], "cause": cause, "list": q[c["list"]] if c["list"] else "", "answered": bool(c["answer"] and yes(q[c["answer"]]))})
    out = []
    for f, ms in firms.items():
        got = [m for m in ms if not m["cause"] or m["cause"] == "away"]
        ans = any(m["answered"] for m in ms)
        for m in ms:
            if m["cause"] == "address":
                what = "take the address out"
            elif ans:
                what = "company has answered: no cold mail, read the answer first"
            elif m["cause"] in ("set-up", "blocked", "pace"):
                what = "write again, first" if not got else "write again, later (the company has had another mail)"
            elif m["cause"] == "full":
                what = "try once more in a week"
            elif m["cause"]:
                what = "read the message by hand"
            else:
                what = "nothing again; next step as planned"
            out.append({"company": f, "address": m["to"], "date": m["date"], "list": m["list"], "cause": m["cause"] or "", "what": what})
    n = {}
    for o in out:
        n[o["what"]] = n.get(o["what"], 0) + 1
    many = sorted((f for f, ms in firms.items() if len(ms) > 1), key=lambda f: -len(firms[f]))
    again = sorted({f for f, ms in firms.items() for i, m in enumerate(ms) if any(p["answered"] for p in ms[:i])})
    return {"mails": len(out), "companies": len(firms), "what": dict(sorted(n.items(), key=lambda x: -x[1])), "companies_written_to_more_than_once": len(many), "written_to_again_after_an_answer": again, "list": out}


# --- the text --------------------------------------------------------------------------------------------------------------
def text(t, html=False):
    subject = (re.findall(r"^(?:subject|konu)\s*:\s*(.*)$", t, re.I | re.M) or [""])[0]
    body = re.sub(r"^(?:subject|konu|from|to|kimden|kime)\s*:.*$", "", t, flags=re.I | re.M)
    F = []
    links = re.findall(r"(?:https?://|www\.)[^\s)>\"']+", body)
    hosts = {re.sub(r"^www\.", "", re.sub(r"^https?://", "", l).split("/")[0].lower()) for l in links}
    if re.match(r"(re|fwd?|ynt|ilt)\s*:", subject, re.I):
        F.append("subject starts like an answer: only allowed when it is one")
    letters = re.sub(r"[^A-Za-zÇĞİÖŞÜçğıöşü]", "", subject)
    if len(letters) > 8 and sum(c.isupper() for c in letters) > 0.7 * len(letters):
        F.append("subject in capitals")
    if re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", subject):
        F.append("picture characters in the subject")
    if len(links) > 2:
        F.append(f"{len(links)} links in a first mail: one at most, or none")
    if any(h in ("bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "cutt.ly", "rb.gy", "is.gd") for h in hosts):
        F.append("shortened link: the reader cannot see where it leads")
    for shown, target in ([(re.sub(r"<[^>]+>", "", b), a) for a, b in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', body, re.I | re.S)] if html else re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body)):
        m = re.search(r"([a-z0-9\-]+\.)+[a-z]{2,}", shown.lower())
        if m and org(m.group(0)) != org(re.sub(r"^https?://", "", target).split("/")[0]):
            F.append(f"the link says {m.group(0)} but leads to {re.sub(r'^https?://', '', target).split('/')[0]}")
    if html and re.search(r"display\s*:\s*none|font-size\s*:\s*0|color\s*:\s*#?fff(?:fff)?\b", body, re.I):
        F.append("hidden text")
    if html and re.search(r'<img[^>]+(?:width|height)\s*=\s*"?1\b', body, re.I):
        F.append("a tracking pixel")
    img = len(re.findall(r"<img\b", body, re.I))
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    if img and words < 60 * img:
        F.append(f"{img} picture(s) and only {words} words")
    no = bool(re.search(r"yazmamam|yazmayay|yazmam|istemezseniz|listeden|abonelik|ret\b|unsubscribe|opt.?out|stop writing|won.t write|not write again|rather not hear|prefer (?:me )?not", low(body)))
    if not no:
        F.append("no sentence that says how to say no")
    return {"subject": subject, "words": words, "links": sorted(hosts), "pictures": img, "says_how_to_refuse": no, "findings": F, "note": "words like 'free' or 'offer' are not counted: no provider publishes such a list"}


def main(argv):
    cmds = ("names", "records", "pieces", "headers", "bounces", "ramp", "watch", "resend", "text")
    if not argv or argv[0] not in cmds:
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2

    def v(k, d=None):
        return argv[argv.index(k) + 1] if k in argv else d
    lst = lambda k: [x.strip() for x in v(k, "").split(",") if x.strip()]
    rd = lambda: open(v("--file"), encoding="utf-8-sig").read()
    num = lambda k, d=0: int(v(k, d))
    c = argv[0]
    if c == "names":
        res = names(argv[1], lst("--sends"), lst("--selectors"))
    elif c == "records":
        res = records(rd(), v("--domain"), lst("--sends"), lst("--selectors"))
    elif c == "pieces":
        res = pieces(rd(), v("--name"), v("--domain", ""))
    elif c == "headers":
        res = headers(rd())
    elif c == "bounces":
        res = bounces(rd(), int(v("--sent")) if "--sent" in argv else None)
    elif c == "ramp":
        res = ramp(D(v("--start")), num("--begin", 5), num("--add", 5), num("--per-day", 30), tuple(int(x) for x in v("--steps", "0,3,7,12").split(",")), num("--weeks", 6), num("--senders", 1), num("--usual", 0),
                   int(v("--wanted-new")) if "--wanted-new" in argv else None, v("--country", "TR"), lst("--off"))
    elif c == "resend":
        res = resend(table_of(v("--sends")), table_of(v("--bounces")) if "--bounces" in argv else [])
        if "--out" in argv and "list" in res:
            with open(v("--out"), "w", newline="", encoding="utf-8-sig") as f:
                w = csv.DictWriter(f, ["company", "address", "date", "list", "cause", "what"])
                w.writeheader()
                w.writerows(sorted(res.pop("list"), key=lambda o: (o["what"], o["date"])))
            res["written"] = v("--out")
    elif c == "watch" and "--steps" in argv:
        import outreach as o
        rows, people, _ = o.load([v("--steps")], v("--stop"), None)
        res = watch(rows, people, D(v("--as-of")), num("--days", 14), num("--per-day", 30), float(v("--bounce", 3)), float(v("--refuse", 2)))
    elif c == "watch":
        res = levels(num("--sent"), num("--bounced"), num("--stops"), num("--complaints"), num("--blocked"), num("--setup"), int(v("--answers")) if "--answers" in argv else None, num("--people") or num("--sent"), float(v("--bounce", 3)), float(v("--refuse", 2)))
    else:
        res = text(rd(), "--html" in argv)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
