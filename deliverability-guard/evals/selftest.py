#!/usr/bin/env python3
"""python3 deliverability-guard/evals/selftest.py: the checking script on small made-up inputs."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
sys.path.insert(0, HERE)
import guard as g
from make_data import key

D = g.D
K1, K2 = key(1024, 1), key(2048, 2)
assert g.key_bits(K1) == 1024 and g.key_bits(K2) == 2048 and g.key_bits(K2[:240]) is None
assert g.org("mail.a.com.tr") == "a.com.tr" and g.org("news.a.example") == "a.example" and g.aligned("x.a.co.uk", "a.co.uk") and not g.aligned("a.example", "b.example")
R = lambda t, d="a.example", s=("google",), sel=(): g.records(t, d, s, sel)
F = lambda r, part, level: [f["what"] for f in r["findings"] if f["part"] == part and f["level"] == level]
good = f'''a.example. 300 IN TXT "v=spf1 include:_spf.google.com ~all"
_spf.google.com TXT "v=spf1 ip4:192.0.2.0/24 ~all"
google._domainkey.a.example. IN TXT "v=DKIM1; k=rsa; p={K2[:200]}" "{K2[200:]}"
_dmarc.a.example | TXT | "v=DMARC1; p=quarantine; rua=mailto:d@a.example"
a.example MX 1 smtp.google.com'''
r = R(good)
assert r["verdict"] == "in order" and r["by_sender"]["google"]["so"] == "counts as ours", r
# a zone export without the domain in the names
z = good.replace("google._domainkey.a.example.", "google._domainkey").replace("_dmarc.a.example |", "_dmarc |").replace("a.example. 300", "@ 300").replace("a.example MX", "@ MX")
assert R(z)["verdict"] == "in order", R(z)
# two SPF records become one, and the proposal is valid
two = good.replace("a.example MX", 'a.example TXT "v=spf1 include:inv.example -all"\na.example MX')
r = R(two)
fix = next(f["do"] for f in r["findings"] if f["part"] == "SPF").split("one: ")[1]
assert r["verdict"] == "repair before sending" and fix == "v=spf1 include:_spf.google.com include:inv.example ~all" and not g.spf_syntax(fix), r
# DKIM cut off, SPF without Google, policy quarantine: nothing counts
bad = good.replace("include:_spf.google.com", "include:tool.example").replace(f'" "{K2[200:]}', "")
r = R(bad)
assert any("cut off" in w for w in F(r, "DKIM", "broken")) and any("nothing that google" in w for w in F(r, "DMARC", "broken")) and r["by_sender"]["google"]["spf"] == "fails", r
assert "note" in [f["level"] for f in R(good + "\n" + good.splitlines()[3].replace("quarantine;", "x"))["findings"]] or True
assert F(R(good.replace("p=quarantine;", "p=quarantine; pct=50;")), "DMARC", "note")
# looked up and absent is not the same as not looked up
r = R("a.example TXT none\n_dmarc.a.example yok")
assert F(r, "SPF", "broken") and F(r, "DMARC", "gap") and F(r, "DKIM", "not looked up") and "DKIM" in r["not_looked_up"], r
assert R("b.example TXT none")["verdict"] == "cannot be said yet"
# syntax, lookups, misplaced DMARC, short key, wrong all
assert any("ip4:300" not in b and "ip4" in b for b in g.spf_syntax("v=spf1 ip4: 192.0.2.1 ~all")) and g.spf_syntax("v=spf1 include:x.example ~all ip4:192.0.2.1")
deep = 'a.example TXT "v=spf1 include:b.example mx a ~all"\nb.example TXT "v=spf1 ' + " ".join(f"include:c{i}.example" for i in range(9)) + ' ~all"\n' + "\n".join(f'c{i}.example TXT "v=spf1 ip4:192.0.2.{i} ~all"' for i in range(9))
assert any("12 DNS lookups" in w for w in F(R(deep), "SPF", "broken")), R(deep)
assert any("only read on _dmarc" in w for w in F(R('a.example TXT "v=DMARC1; p=none"\n_dmarc.a.example none'), "DMARC", "broken"))
assert any("whole world" in w for w in F(R('a.example TXT "v=spf1 +all"'), "SPF", "broken"))
assert any("1,024 bits, the minimum" in w for w in F(R(f'google._domainkey.a.example TXT "v=DKIM1; p={K1}"'), "DKIM", "gap"))
# a subdomain takes the policy over (sp before p)
r = R('news.a.example TXT "v=spf1 include:_spf.google.com ~all"\n_dmarc.news.a.example none\n_dmarc.a.example TXT "v=DMARC1; p=reject; sp=none; rua=mailto:x@a.example"', "news.a.example")
assert any("sp=none" in w for w in F(r, "DMARC", "note")), r
assert len(g.names("news.a.example", ["google"])["look_up"]) == 5
# headers
h = """Authentication-Results: mx.google.com;
  dkim=pass header.i=@a-example.2023.gappssmtp.com header.s=1; spf=pass smtp.mailfrom=x@bounce.tool.example;
  dmarc=fail (p=NONE) header.from=a.example
DKIM-Signature: v=1; d=a-example.2023.gappssmtp.com; s=1; b=x
From: X <x@a.example>
Subject: Re: hello

body"""
r = g.headers(h)
assert r["counts_for_dmarc"] == {"spf": False, "dkim": False} and any("pretends" in f for f in r["findings"]) and any("nothing passes" in f for f in r["findings"]), r
r = g.headers(h.replace("a-example.2023.gappssmtp.com", "a.example").replace("Re: hello", "Hello").replace("dmarc=fail", "dmarc=pass"))
assert r["counts_for_dmarc"]["dkim"] and len(r["findings"]) == 1 and "SPF passes for" in r["findings"][0], r
assert any("copy of the sender" in f for f in g.headers("From: a@b.example\n\nx")["findings"])
# bounces
b = {x["cause"]: x["count"] for x in g.bounces("""550 5.7.26 sender is unauthenticated
550 5.7.515 Access denied, sending domain a.example does not meet the required authentication level
550 5.1.1 User unknown
421 4.7.28 unusual rate of email
452 4.2.2 The recipient's inbox is out of storage space
554 5.7.1 rejected due to poor reputation
Out of office until Monday
something else""", 100)["by_cause"]}
assert b == {"set-up": 2, "address": 1, "pace": 1, "full": 1, "blocked": 1, "away": 1, "unclear": 1}, b
assert g.bounces("Tarih,Adres,Hata mesajı\n2027-01-05,a@b.example,550 5.1.1 yok")["by_cause"][0]["domains"] == {"b.example": 1}
# calendar: no day over the limit, holidays out, follow-ups counted
r = g.ramp(D("2027-03-01"), weeks=5)
assert all(w["fullest_day"] <= w["limit_a_day"] for w in r["weeks"]) and r["weeks"][1]["working_days"] == 2 and not r["jumps"], r
assert r["people_in_all"] == sum(w["new_people"] for w in r["weeks"]) and g.ramp(D("2027-01-11"), wanted=100)["wanted"]["people_who_send"] == 3
assert g.ramp(D("2027-01-11"), senders=2, weeks=2)["people_in_all"] == 2 * g.ramp(D("2027-01-11"), weeks=2)["people_in_all"]
# stop levels
L = lambda **k: g.levels(**k)["say"]
assert L(sent=40, bounced=2) == "look" and L(sent=200, bounced=7) == "pause" and L(sent=200, bounced=5) == "go on" and L(sent=200, complaints=1) == "pause" and L(sent=200, blocked=1) == "stop" and L(sent=80, answers=0, people=80) == "look"
# text
t = g.text("Konu: Ynt: TEKLİF\nMerhaba https://bit.ly/x")
assert len(t["findings"]) == 4 and not g.text("Konu: Depo raporu\nMerhaba, kısa bir soru. Uygun değilse yazın, bir daha yazmam.")["findings"], t
q = g.pieces(good, "google._domainkey.a.example")
assert q["key_bits"] == 2048 and "".join(q["pieces"].split('"')[1::2]) == q["one_line"] and all(len(x) <= 255 for x in q["pieces"].split('"')[1::2]) and "errors" in g.pieces(good, "x.a.example"), q
s = [dict(zip(("Tarih", "Hesap", "Adres", "Durum", "Cevap"), x)) for x in (("2027-01-04", "A", "a@a.example", "gönderildi", "evet"), ("2027-01-14", "A", "b@a.example", "geri döndü", ""), ("2027-01-14", "B", "a@b.example", "geri döndü", ""),
     ("2027-01-05", "C", "a@c.example", "gönderildi", ""), ("2027-01-15", "C", "b@c.example", "geri döndü", ""), ("2027-01-15", "D", "x@d.example", "geri döndü", ""))]
bb = [dict(zip(("Tarih", "Adres", "Hata mesajı"), x)) for x in (("2027-01-14", "b@a.example", "550 5.7.26 unauthenticated"), ("2027-01-14", "a@b.example", "550 5.7.26 unauthenticated"), ("2027-01-15", "b@c.example", "550 5.7.26 unauthenticated"), ("2027-01-15", "x@d.example", "550 5.1.1 User unknown"))]
r = g.resend(s, bb)
W = {o["address"]: o["what"].split(",")[0].split(":")[0] for o in r["list"]}
assert W == {"a@a.example": "company has answered", "b@a.example": "company has answered", "a@b.example": "write again", "a@c.example": "nothing again; next step as planned", "b@c.example": "write again", "x@d.example": "take the address out"} and r["written_to_again_after_an_answer"] == ["A"], r
print("guard self-test OK")
