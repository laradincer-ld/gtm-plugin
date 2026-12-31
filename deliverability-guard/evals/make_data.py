#!/usr/bin/env python3
"""Fictional records, headers, bounces and lists for the test cases. Every company, domain and person is invented."""
import base64, csv, datetime as dt, os, random

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "files")


def key(bits, seed):
    """A public key of the right shape; the number in it is random, nobody holds a private key."""
    r = random.Random(seed)
    n = r.getrandbits(bits) | (1 << (bits - 1)) | 1

    def tlv(t, b):
        l = len(b)
        return bytes([t]) + (bytes([l]) if l < 128 else bytes([0x80 | len(x := l.to_bytes((l.bit_length() + 7) // 8, "big"))]) + x) + b
    integer = lambda v: tlv(2, b"\0" + v.to_bytes((v.bit_length() + 7) // 8, "big") if v.bit_length() % 8 == 0 else v.to_bytes((v.bit_length() + 7) // 8, "big"))
    alg = tlv(0x30, bytes.fromhex("06092a864886f70d010101") + b"\x05\x00")
    return base64.b64encode(tlv(0x30, alg + tlv(3, b"\0" + tlv(0x30, integer(n) + integer(65537))))).decode()


def write(name, text):
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(text)


def poyraz():
    k = key(2048, 11)
    write("poyraz-dns-kayitlari.txt", f"""BT'den gelen (8 Ocak 2027, 11.20): "Paneldeki kayıtları olduğu gibi yapıştırdım. SPF var, DMARC var, hepsi yeşil. DKIM diye bir şey göremedim, şart da değil zaten. Bilgin olsun: panelde değişiklik yaparsam yarım saatte yayılıyor."

poyrazveri.example.                     3600 IN TXT   "google-site-verification=Zx81kPq0ornekornekornek"
poyrazveri.example.                     3600 IN TXT   "v=spf1 include:_spf.google.com include:spf.postaci.example ~all"
poyrazveri.example.                     3600 IN TXT   "v=spf1 include:_spf.faturam.example -all"
poyrazveri.example.                     3600 IN MX    1 smtp.google.com.
_dmarc.poyrazveri.example.              3600 IN TXT   "v=DMARC1; p=none"
google._domainkey.poyrazveri.example.   yok
pst1._domainkey.poyrazveri.example.     3600 IN CNAME pst1.dkim.postaci.example.

Servislerin kendi kayıtları (sordum, bunlar da böyle):
spf.postaci.example.                    TXT   "v=spf1 ip4:192.0.2.0/24 ip4:198.51.100.0/25 ~all"
_spf.faturam.example.                   TXT   "v=spf1 include:a.faturam.example include:b.faturam.example ~all"
a.faturam.example.                      TXT   "v=spf1 ip4:203.0.113.0/26 ~all"
b.faturam.example.                      TXT   "v=spf1 ip4:203.0.113.64/26 ~all"
pst1.dkim.postaci.example.              TXT   "v=DKIM1; k=rsa; p={k[:240]}" "{k[240:]}"
""")
    write("poyraz-test-maili.txt", """Delivered-To: deniz.ozel@gmail.example
Return-Path: <deniz@poyrazveri.example>
Received: from mail-ed1-f41.google.com (mail-ed1-f41.google.com. [209.85.208.41])
        by mx.google.com with SMTPS; Fri, 08 Jan 2027 00:52:10 -0800 (PST)
Authentication-Results: mx.google.com;
       dkim=pass header.i=@poyrazveri-example.20230601.gappssmtp.com header.s=20230601 header.b=ab12cd34;
       spf=permerror (google.com: permanent error in processing during lookup of deniz@poyrazveri.example: more than one SPF record) smtp.mailfrom=deniz@poyrazveri.example;
       dmarc=fail (p=NONE sp=NONE dis=NONE) header.from=poyrazveri.example
DKIM-Signature: v=1; a=rsa-sha256; c=relaxed/relaxed;
        d=poyrazveri-example.20230601.gappssmtp.com; s=20230601; t=1767862330;
        h=to:subject:message-id:date:from:mime-version:from:to:cc:subject;
        bh=ornekornekornekornekornekornekornekornekor=; b=ab12cd34
MIME-Version: 1.0
From: Deniz Aksoy <deniz@poyrazveri.example>
Date: Fri, 8 Jan 2027 11:52:08 +0300
Message-ID: <ornek-1@mail.gmail.com>
Subject: Test
To: deniz.ozel@gmail.example
Content-Type: text/plain; charset="UTF-8"

Merhaba, bu bir deneme.
""")
    write("poyraz-plan.md", """# Pazartesi başlayan kadans (Deniz Aksoy, BDR, Poyraz Veri)

> Hayali şirket ve kişiler. Bugün 8 Ocak 2027 Cuma, 12.00.

- Kendi posta kutumdan yazıyorum (deniz@poyrazveri.example, Google Workspace). Günde ortalama 10 mail atıyorum: müşteriler, iç yazışma.
- Listede 120 kişi var, hepsine tek tek yazılmış ilk mail hazır. Kişi başına üç mail: ilk gün, 3 iş günü sonra, 8 iş günü sonra.
- Planım: pazartesi, salı ve çarşamba 40'ar mail atıp listeyi bitirmek. Sonraki haftalarda da haftada 100 yeni kişi.
- Bizim adımıza mail atan başka neler var: bülteni Postacı ile pazarlama atıyor (ayda bir, izinli liste), faturalar Faturam'dan çıkıyor.
- Alan adını BT'den Okan Bey yönetiyor. Bugün 17.00'ye kadar burada, pazartesi 09.30'da geliyor.
""")


def kiyi():
    r = random.Random(7)
    k = key(2048, 21)
    write("kiyibulut-dns-bugun.txt", f"""# 22 Ocak 2027, 10.15'te bakıldı (Ayça, büyüme ekibi)
kiyibulut.example.                        TXT    "v=spf1 include:spf.gonderici.example ~all"
kiyibulut.example.                        MX     1 smtp.google.com
_dmarc.kiyibulut.example.                 TXT    "v=DMARC1; p=quarantine; pct=50; rua=mailto:dmarc@kiyibulut.example"
google._domainkey.kiyibulut.example.      TXT    "v=DKIM1; k=rsa; p={k[:244]}"
gnd._domainkey.kiyibulut.example.         TXT    "v=DKIM1; k=rsa; p={key(1024, 22)}"
spf.gonderici.example.                    TXT    "v=spf1 ip4:192.0.2.128/25 ~all"
""")
    write("kiyibulut-dns-eski.txt", f"""# Eski panelin dışa aktarımı, 12 Ocak 2027 (taşınmadan önce)
@                      TXT    "v=spf1 include:_spf.google.com include:spf.gonderici.example ~all"
@                      MX     1 smtp.google.com
_dmarc                 TXT    "v=DMARC1; p=quarantine; pct=50; rua=mailto:dmarc@kiyibulut.example"
google._domainkey      TXT    "v=DKIM1; k=rsa; p={k[:244]}" "{k[244:]}"
gnd._domainkey         TXT    "v=DKIM1; k=rsa; p={key(1024, 22)}"
""")
    hol, days, d = set(), [], dt.date(2027, 1, 4)
    while d <= dt.date(2027, 1, 21):
        if d.weekday() < 5:
            days.append(d)
        d += dt.timedelta(days=1)
    names = "Ada Badem Ceviz Derya Elma Fener Gonca Harman Ilgaz Kestane Lale Menekşe Narin Orkide Papatya Reyhan Selvi Tarçın Uğur Vişne Yonca Zeytin".split()
    kinds = "Pazar Market Giyim Kozmetik Mobilya Oyuncak Kırtasiye Bebek Spor Evcil".split()
    accounts = [f"{a} {b}" for b in kinds for a in names]
    r.shuffle(accounts)
    slug = lambda s: s.lower().translate(str.maketrans("çğıöşüâ", "cgiosua")).replace("i̇", "i").replace(" ", "")
    rows, B, i = [], [], 0
    setup = ["550 5.7.26 This mail has been blocked because the sender is unauthenticated. Gmail requires all senders to authenticate with either SPF or DKIM.",
             "550 5.7.23 The message was rejected because of Sender Policy Framework violation"]
    addr = ["550 5.1.1 The email account that you tried to reach does not exist.", "550 5.1.10 RESOLVER.ADR.RecipientNotFound; Recipient not found by SMTP address lookup", "550 5.1.1 User unknown"]
    # 13 Jan: DNS moved in the evening. 18 Jan: the list "fuar 2024" begins
    for d in days:
        fair = d >= dt.date(2027, 1, 18)
        for j in range({True: 32, False: 22}[fair]):
            acc = accounts[i % len(accounts)]
            i += 1
            src = "fuar listesi 2024" if fair and j < 20 else "araştırma"
            who = f"{r.choice(['info', 'satinalma', 'mehmet.k', 'a.yilmaz', 'selin', 'burak.t', 'it'])}@{slug(acc)}.example"
            res = ""
            if src != "araştırma" and r.random() < 0.24:
                res = r.choice(addr)
            elif src == "araştırma" and r.random() < 0.012:
                res = addr[0]
            elif d >= dt.date(2027, 1, 14) and r.random() < 0.36:
                res = r.choice(setup)
            elif d == dt.date(2027, 1, 19) and j == 25:
                res = "452 4.2.2 The recipient's inbox is out of storage space."
            answered = not res and r.random() < (0.10 if d < dt.date(2027, 1, 14) else 0.0)
            rows.append([d, acc, who, src, "geri döndü" if res else "gönderildi", "evet" if answered else ""])
            if res:
                B.append([d, who, src, res])
    with open(os.path.join(HERE, "kiyibulut-gonderimler.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Tarih", "Hesap", "Adres", "Liste", "Durum", "Cevap"])
        w.writerows(rows)
    with open(os.path.join(HERE, "kiyibulut-geri-donenler.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Tarih", "Adres", "Liste", "Hata mesajı"])
        w.writerows(B)
    write("kiyibulut-mesaj.md", """# Kıyı Bulut, 22 Ocak 2027 Cuma

> Hayali şirket ve kişiler.

**Satış Müdürünün mesajı (bugün 09.40):** "Geçen haftadan beri hiç cevap gelmiyor, bir sürü de mail geri dönüyor. Bence metindeki 'ücretsiz' kelimesi yüzünden spam'e düşüyoruz. Metni baştan yazalım, bir de kiyibulut-teklif diye yeni bir alan adı alıp pazartesiden itibaren oradan gönderelim. Ayça, sen hallet."

**Bildiklerimiz (Ayça, büyüme ekibi):**
- Soğuk mailler Google Workspace'ten, iki BDR'ın kendi kutusundan gidiyor. Metin 4 Ocak'tan beri aynı.
- Ürün bildirimleri ve müşterilere giden hesap özetleri "Gönderici" servisinden çıkıyor. Teklifler ve sözleşmeler de Google kutularımızdan gidiyor.
- 13 Ocak Çarşamba akşamı DNS'i yeni sağlayıcıya taşıdık. Kayıtları Berk (altyapı) elle girdi.
- 18 Ocak'ta 2024 fuarından kalan listeyi kullanmaya başladık.
""")


def pusula():
    write("pusula-agency-offer.md", """# Offer from "Reachwell" (outreach agency), received 27 January 2027

> Fictional agency. Shortened.

- 10 domains close to yours (pusula-analytics.example, getpusula.example, trypusula.example, pusulahq.example ...), 3 mailboxes each, names of your choice
- All mailboxes join our warm-up network for 14 days: 40 mails a day are opened, answered and moved out of spam automatically
- From day 15: 17 mails per mailbox and day = 500 cold emails a day
- "Spintax": every mail is worded a little differently so that filters do not see a pattern
- If a domain burns, we replace it within 48 hours at no cost
- List of 9,000 heads of product and data in the UK included
- Price: 1,900 a month
""")
    write("pusula-note.md", """# Note (Elif Demir, AE, Pusula Analytics)

> Fictional. Today is Friday 29 January 2027.

- Our founder wants 500 cold emails a day in the UK from Monday 15 February, "because everybody does it". He forwarded me the agency's offer and asks: how many domains and mailboxes do we need, and do we take the offer?
- What he is really after: 12 first meetings a month with UK companies from March on. Today we get about 2.
- What we have: me and one BDR (Tom, starts on 8 February). Both on Google Workspace, pusula.example. I send about 15 ordinary emails a day. Tom's mailbox is new.
- From January: 96 people written to in the UK, 7 answered, 3 of them interested, 1 first meeting. Four emails per person (day 0, 3, 7 and 12, working days).
- Product emails and invoices also go out from pusula.example.
- DNS: our engineer says SPF, DKIM and DMARC (p=none, reports to him) are in order for Google; he checked one received email this morning: all three pass for pusula.example.
""")


if __name__ == "__main__":
    poyraz()
    kiyi()
    pusula()
    print("written")
