#!/usr/bin/env python3
"""Duplicates, a new list against the CRM, and the state of the data, from exports. Standard library; openpyxl for .xlsx if it is there.

Usage
  hygiene.py columns FILE
        which column is what (id, name, tax number, domain, e-mail, phone, city, owner, status, opt-out ...); check it first
  hygiene.py profile FILE [--map map.json] [--today 2027-01-04]
        how full each column is, what has the wrong form, values written in several ways, records nobody touched
  hygiene.py dupes   FILE [--kind accounts|contacts] [--map map.json] [--opps opps.csv] [--known decisions.csv] [--since DATE] [--out DIR] [--lang tr|en]
        groups that are the same company or person, in three degrees of certainty, each with its reason; who stays; what has to be
        filled in first; what only looks alike; --known leaves out pairs somebody has already decided; --since shows only groups
        with a record created after that day. With --out a workbook (or CSV files) with a column for the decision
  hygiene.py match   NEW.csv --in CRM.csv [--contacts CRM_CONTACTS.csv] [--optout LIST.csv] [--map-new m.json] [--map m.json] [--out DIR] [--lang tr|en] [--mail-list]
                     [--import-columns "Hesap ID=account,Hesap adı=company,Ad=first,Soyad=last,E-posta=email,Telefon=phone,Görev=title,İl=city,Sahip=owner" --new-owner NAME]
        each row of a new list: new, known, customer, asked to be left alone, twice in the list, to be looked at, not usable. With
        --import-columns also the file to import, in the CRM's own headings: only new people, known companies with their number;
        with --mail-list also a sheet of those who can get one general message: no refusal, no customer, nobody doubtful
  hygiene.py plan    DECISIONS.xlsx|csv [--at-once 3] [--out DIR]
        the filled-in workbook back: the order of merging, in steps the CRM can do, and the pairs to remember for next month
  hygiene.py titles  FILE [--column NAME]
        job titles as function and level; what could not be read
  hygiene.py name    "A" "B"
        what the two names become and how they compare

Certain: same tax number or same domain or phone together with the same name; same personal e-mail address. Likely: one proof and a
close name. Look: only one of them. Two different tax numbers are never one company. Nothing is changed in the CRM.
"""
import csv, datetime as dt, io, json, os, re, sys, unicodedata

TR = str.maketrans("ıİşŞğĞüÜöÖçÇâÂîÎûÛ", "iissgguuooccaaiiuu")
fold = lambda s: str(s or "").translate(TR).lower().replace("\u0307", "")
SURE, LIKELY, LOOK, APART = "certain", "likely", "look", "apart"
FREE = {"gmail", "hotmail", "outlook", "yahoo", "icloud", "yandex", "windowslive", "live", "mynet", "msn", "gmx", "proton", "protonmail", "aol"}
BOX = {"info", "bilgi", "iletisim", "contact", "hello", "hi", "office", "ofis", "sales", "satis", "destek", "support", "admin", "mail", "muhasebe", "finans", "ik", "hr", "satinalma", "purchasing", "noreply", "team", "marketing", "pazarlama", "merkez", "accounts"}
LEGAL = r"\b(anonim sirketi|anonim sti|limited sirketi|kollektif sirketi|a s|as|ltd sti|ltd|limited|sti|sirketi|sanayi ve ticaret|sanayii|sanayi|ticaret|san|tic|ithalat|ihracat|ith|ihr|ve|and|the|inc|llc|llp|plc|gmbh|bv|b v|ag|corp|corporation|co|company)\b"
SHORT = {"mak": "makine", "makina": "makine", "makinalari": "makine", "makineleri": "makine", "tekst": "tekstil", "teks": "tekstil", "loj": "lojistik", "ins": "insaat", "amb": "ambalaj", "kim": "kimya", "oto": "otomotiv", "otom": "otomotiv", "elk": "elektrik", "muh": "muhendislik", "paz": "pazarlama", "bil": "bilisim", "tekn": "teknoloji", "end": "endustri", "mad": "madencilik", "nak": "nakliyat", "gid": "gida", "mob": "mobilya", "met": "metal", "plas": "plastik", "hold": "holding", "holdings": "holding", "group": "grup", "logistics": "lojistik", "foods": "food", "svcs": "services", "intl": "international"}
SISTER = {"holding", "grup", "pazarlama", "enerji", "lojistik", "insaat", "sigorta", "ambalaj", "gayrimenkul", "yatirim", "perakende", "magazacilik", "turizm", "tarim", "international", "properties", "retail", "services", "energy", "capital", "foundation", "vakfi"}
BRANCH = {"sube", "subesi", "fabrika", "fabrikasi", "depo", "deposu", "bolge", "mudurlugu", "tesis", "tesisi", "branch", "site", "plant", "warehouse", "depot", "office", "ofisi", "magaza", "magazasi", "store"}
NAMES = {
    "id": ["kayit no", "kayit id", "id", "record id", "account id", "hesap id", "hesap no", "company id", "contact id", "kisi id", "lead id", "musteri no"],
    "name": ["firma adi", "firma", "firmasi", "kurulus", "sirket", "sirket adi", "hesap adi", "hesap", "account name", "company name", "company", "account", "musteri", "unvan firma", "kurum"],
    "tax": ["vkn", "vergi no", "vergi numarasi", "vergi kimlik no", "tax number", "tax id", "vat", "vat number", "company number"],
    "web": ["web", "website", "web sitesi", "alan adi", "domain", "url", "company domain name"],
    "email": ["e posta", "eposta", "email", "e mail", "mail", "e posta adresi", "email address"],
    "phone": ["telefon", "tel", "phone", "phone number", "cep", "gsm", "mobile", "telefon no"],
    "city": ["il", "sehir", "city", "town"],
    "owner": ["sahip", "hesap sahibi", "sorumlu", "owner", "account owner", "record owner"],
    "status": ["durum", "tur", "hesap turu", "status", "type", "account type", "lifecycle stage"],
    "opt_out": ["ret", "do not contact", "iletisim izni yok", "opt out", "email opt out", "unsubscribed", "yazmayin", "aranmasin"],
    "created": ["olusturma", "olusturma tarihi", "created", "created date", "create date", "kayit tarihi", "eklenme"],
    "last": ["son aktivite", "son temas", "last activity", "last activity date", "last contacted"],
    "opps": ["acik firsat", "acik firsat sayisi", "open opportunities", "open deals"],
    "activities": ["aktivite", "aktivite sayisi", "activities", "number of activities"],
    "source": ["kaynak", "source", "lead source", "original source", "record source"],
    "by": ["olusturan", "created by"],
    "parent": ["ana firma", "parent", "parent account", "parent company"],
    "first": ["ad", "first name", "isim"], "surname": ["soyad", "last name", "soyadi", "surname"],
    "person": ["ad soyad", "adi soyadi", "ad soyadi", "kisi", "contact", "contact name", "full name", "yetkili", "ilgili kisi", "katilimci"],
    "title": ["unvan", "gorev", "gorevi", "unvani", "title", "job title", "pozisyon", "position"],
    "account_id": ["firma id", "bagli hesap", "hesap id", "hesap no", "account id", "company id", "associated company id", "account record id", "firma kayit no"],
}
T = {"tr": {"work": "Sıra", "w": ["Sıra", "Kesinlik", "Kalan ID", "Kalan", "Sahip", "Birleşen ID", "Birleşen", "Onun sahibi", "Önce yaz", "Önce karar", "Yapıldı"], "merge": "Birleştir", "look": "Bakılacak", "apart": "Ayrı kalsın", "fill": "Birleştirmeden önce", "certain": "kesin", "likely": "büyük olasılıkla", "lk": "bakılacak", "apart_": "ayrı", "stays": "kalan", "goes": "birleşen", "group": "Grup", "how": "Kesinlik", "role": "Kalan mı", "why": "Neden", "dec": "Karar (birleştir / ayrı)", "col": "Alan", "new": "Yazılacak değer", "from": "Nereden", "now": "Kalan kayıtta", "note": "Not"},
     "en": {"work": "Order", "w": ["No.", "Certainty", "Stays ID", "Stays", "Owner", "Merge in ID", "Merge in", "Its owner", "Set first", "Decide first", "Done"], "merge": "Merge", "look": "Look at", "apart": "Keep apart", "fill": "Before merging", "certain": "certain", "likely": "likely", "lk": "look at", "apart_": "apart", "stays": "stays", "goes": "merged in", "group": "Group", "how": "Certainty", "role": "Stays?", "why": "Why", "dec": "Decision (merge / apart)", "col": "Field", "new": "Value to set", "from": "From", "now": "In the record that stays", "note": "Note"}}


# --- reading ---------------------------------------------------------------------------------------------------------------
def mojibake(s):
    """Broken letters put right, word by word (Ã¼ -> ü), and an i with a loose dot."""
    s = unicodedata.normalize("NFC", s).replace("i\u0307", "i")
    if not re.search(r"[ÃÄÅ].", s):
        return s
    def one(w):
        for enc in ("cp1252", "latin-1", "cp1254"):
            try:
                return w.encode(enc).decode("utf-8")
            except (UnicodeEncodeError, UnicodeDecodeError):
                pass
        return w
    return " ".join(map(one, s.split(" ")))


def read(path, sheet=None):
    if path.lower().endswith((".xlsx", ".xlsm")):
        import openpyxl
        wb = openpyxl.load_workbook(path, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        R = [["" if v is None else (v.date().isoformat() if isinstance(v, dt.datetime) else str(v)) for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        raw = open(path, "rb").read()
        for enc in ("utf-8-sig", "cp1254"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        head = text.split("\n", 1)[0]
        R = list(csv.reader(io.StringIO(text), delimiter=max(",;\t", key=head.count)))
    at = [i for i, r in enumerate(R, 1) if any(c.strip() for c in r)]      # the line in the file, empty ones counted
    R = [R[i - 1] for i in at]
    # the heading is the first line in which at least two cells are filled and the line below has as many
    h = next((i for i, r in enumerate(R[:10]) if sum(bool(c.strip()) for c in r) >= max(2, 0.6 * max(len([c for c in x if c.strip()]) for x in R[:20]))), 0)
    H = [c.strip() or f"column {i + 1}" for i, c in enumerate(R[h])]
    return [dict(zip(H, [c.strip() for c in r] + [""] * (len(H) - len(r))), _line=i) for i, r in zip(at[h + 1:], R[h + 1:])], H


def guess(H, kind=None):
    f = {h: re.sub(r"[^a-z0-9]+", " ", fold(h)).strip() for h in H}
    m = {}
    own = next((h for h in H if f[h] in ("kisi id", "kisi no", "contact id", "lead id")), None)
    if own:      # a list of people: its own number, not the company's
        m["id"] = own
    for k, names in NAMES.items():
        if k in m or (k == "account_id" and not own and "person" not in m and "first" not in m):
            continue
        for n in names:
            c = next((h for h in H if f[h] == n and h not in m.values()), None)
            if c:
                m[k] = c
                break
    return m


# --- making values comparable ----------------------------------------------------------------------------------------------
def name(s):
    s = re.sub(r"\(.*?\)", " ", mojibake(str(s or "")))
    s = re.sub(r"[^a-z0-9 ]", " ", re.sub(r"(?<=\b[a-z])\.(?=[a-z]\b)", " ", fold(s).replace("&", " ve ").replace("'", "").replace("’", "")))
    s = re.sub(r"\s+", " ", s).strip()
    t = re.sub(r"\s+", " ", re.sub(LEGAL, " ", s)).strip() or s
    return [SHORT.get(w, w) for w in t.split()]


def domain(s):
    s = re.sub(r"^https?://", "", fold(s).strip()).split("/")[0].split("@")[-1].split("?")[0].strip(" .")
    s = s[4:] if s.startswith("www.") else s
    return s if "." in s and base(s) not in FREE else ""


def base(d):
    p = [x for x in d.split(".")]
    while len(p) > 1 and p[-1] in ("com", "net", "org", "tr", "co", "uk", "eu", "io", "de", "gov", "biz", "info", "ai", "example", "ltd"):
        p.pop()
    return p[-1] if p else d


def mail(s):
    s = fold(s).strip().strip("<>;, ")
    return s if re.fullmatch(r"[^@\s,;]+@[^@\s,;]+\.[a-z]{2,}", s) else ""


def phone(s):
    d = re.sub(r"\D", "", str(s or ""))
    d = re.sub(r"^(00)", "", d)
    if d.startswith("90") and len(d) == 12:
        d = d[2:]
    elif d.startswith("44") and len(d) >= 11:
        d = d[2:]
    d = d.lstrip("0")
    return d[:10] if 9 <= len(d) <= 14 and len(set(d)) > 2 else ""


def vkn_ok(d):
    if not re.fullmatch(r"\d{10}", d):
        return False
    s = 0
    for i in range(9):
        t = (int(d[i]) + 9 - i) % 10
        v = (t * 2 ** (9 - i)) % 9
        s += 9 if t and not v else v
    return (10 - s % 10) % 10 == int(d[9])


def tax(s):
    """(number for comparing, kind): ten digits are a company, eleven belong to a person and are never printed."""
    d = re.sub(r"[^0-9A-Za-z]", "", str(s or "")).upper()
    if not d or set(d) <= {"0"} or d in ("1111111111", "9999999999", "1234567890"):
        return "", "empty"
    if re.fullmatch(r"\d{11}", d):
        return "", "person"
    return d, "ok" if len(d) >= 7 else "short"


def day(s):
    s = str(s or "").strip()
    for f in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            return dt.datetime.strptime(s[:19], f).date()
        except ValueError:
            continue
    return None


YES = lambda s: fold(s).strip() in ("evet", "e", "yes", "y", "true", "1", "x", "var", "do not contact", "opted out", "unsubscribed", "ret")


def slip(a, b):
    """One letter missing, added, wrong or swapped; two in a word of nine letters or more."""
    if min(len(a), len(b)) < 5 or abs(len(a) - len(b)) > 2:
        return False
    row, prev = list(range(len(b) + 1)), None
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            c = min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y))
            if prev and i > 1 and j > 1 and x == b[j - 2] and a[i - 2] == y:
                c = min(c, prev[j - 2] + 1)
            new.append(c)
        prev, row = row, new
    return row[-1] <= (2 if min(len(a), len(b)) >= 9 else 1)


def near(a, b, first):
    """A writing mistake; for every word but the first also a short form (Elekt. for Elektronik)."""
    k = min(len(a), len(b))
    return a == b or slip(a, b) or (not first and 3 <= k <= 5 and (a.startswith(b) or b.startswith(a)))



def compare(a, b):
    """same, typo, shorter (with the words only one of them has), different."""
    if not a or not b:
        return "different", []
    if a == b or "".join(a) == "".join(b):
        return "same", []
    if sorted(a) == sorted(b):
        return "same", []
    left, extra = list(b), []
    hit = 0
    for w in a:
        m = next((x for x in left if x == w), None) or next((x for x in left if near(w, x, w == a[0] or x == b[0])), None)
        if m:
            left.remove(m)
            hit += 1
        else:
            extra.append(w)
    if not extra and not left:
        return "typo", []
    if hit and (not extra or not left):
        return "shorter", extra or left
    if len(a) != len(b) and slip("".join(a), "".join(b)):      # written together, with a slip
        return "typo", []
    return ("partly" if hit and a[0] == b[0] else "different"), extra + left


# --- records ---------------------------------------------------------------------------------------------------------------
class Rec:
    def __init__(self, row, m):
        g = lambda k: row.get(m[k], "") if k in m else ""
        self.row, self.line, self.m = row, row["_line"], m
        self.id = g("id") or f"line {self.line}"
        self.label = mojibake(g("name"))
        self.core = name(g("name"))
        self.tax, self.taxkind = tax(g("tax"))
        self.mail = mail(g("email"))
        self.dom = domain(g("web")) or (domain(self.mail) if self.mail else "")
        self.phone, self.city = phone(g("phone")), fold(g("city")).strip()
        self.owner, self.status, self.opt = g("owner"), g("status"), YES(g("opt_out"))
        self.created, self.last = day(g("created")), day(g("last"))
        num = lambda s: int(re.sub(r"\D", "", s) or 0)
        self.opps, self.acts = num(g("opps")), num(g("activities"))
        p = g("person") or " ".join(x for x in (g("first"), g("surname")) if x)
        self.person = mojibake(p)
        self.who = re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", re.sub(r"\b(bey|hanim|mr|mrs|ms|dr|prof|av)\b\.?", " ", fold(self.person)))).strip()
        self.title, self.acc = g("title"), g("account_id")
        self.customer = bool(re.search(r"\b(musteri|customer|aktif musteri)\b", fold(self.status))) and not re.search(r"eski|former|kayip|lost|aday|potansiyel|prospect", fold(self.status))
        self.full = sum(bool(v) for k, v in row.items() if k != "_line")


def pair(a, b, busy):
    """(degree, reason) for two companies, or None."""
    how, extra = compare(a.core, b.core)
    dom, like = bool(a.dom) and a.dom == b.dom, bool(a.dom and b.dom) and a.dom != b.dom and base(a.dom) == base(b.dom)
    domx = bool(a.dom and b.dom) and not dom and not like
    tel = bool(a.phone) and a.phone == b.phone and a.phone not in busy
    city, cityx = bool(a.city) and a.city == b.city, bool(a.city and b.city) and a.city != b.city
    near_ = how in ("same", "typo", "shorter")
    w = {"same": "same name", "typo": "almost the same name", "shorter": f"one name has more: {' '.join(extra)}", "partly": "the same first word only", "different": "different names"}[how]
    if a.tax and b.tax and a.tax != b.tax:
        if near_ or dom or (how == "partly" and (tel or like)):
            return APART, f"{w}, but two different tax numbers: two legal entities" + (", perhaps one group (same domain)" if dom else "")
        return None
    if a.tax and a.tax == b.tax:
        if set(extra) & BRANCH and how == "shorter":
            return LOOK, f"same tax number, one is a branch or site ({' '.join(extra)}): one record, or a child record?"
        return (SURE if how in ("same", "typo") else LIKELY), "same tax number" + ("" if how == "same" else f", {w}")
    if how in ("same", "typo"):
        if dom or (tel and not domx and how == "same"):
            return SURE, f"{w}, same {'domain' if dom else 'phone'}"
        if tel or like or (city and not domx and how == "same"):
            return LIKELY, f"{w}, " + ("same phone" if tel else "the domains differ only in their ending" if like else "same city, nothing speaks against it")
        if len(a.core) == 1 and cityx:
            return LOOK, f"{w} of one word, different cities: can be two companies"
        return LOOK, f"{w}, " + ("different domains" if domx else "different cities" if cityx else "same city" if city else "nothing else to compare")
    if how == "shorter":
        if set(extra) & BRANCH:
            return (LOOK, f"{w}: a branch or site?") if dom or tel or city else None
        if set(extra) & SISTER:
            return (LOOK, f"{w}: can be a sister company" + (", same domain" if dom else ", same phone" if tel else "")) if dom or tel or like else None
        if dom or tel:
            return LIKELY, f"{w}, same {'domain' if dom else 'phone'}"
        if like or (city and len(a.core) + len(b.core) > 3 and not domx):
            return LOOK, f"{w}, " + ("the domains differ only in their ending" if like else "same city")
        return None
    if dom:
        return LOOK, f"same domain, {w}: a group, a brand name or an old name?"
    if tel and how == "partly":
        return LOOK, f"same phone, {w}"
    return None


def person_pair(a, b):
    if a.mail and a.mail == b.mail:
        if a.mail.split("@")[0] in BOX:
            return None if a.who != b.who else (LIKELY, "same name, same shared mailbox")
        if a.who and b.who and compare(a.who.split(), b.who.split())[0] in ("different",):
            return LOOK, "same e-mail address, different names"
        return SURE, "same e-mail address"
    if not a.who or not b.who or " " not in a.who or " " not in b.who:
        return None
    how = "same" if a.who == b.who else "typo" if compare(a.who.split(), b.who.split())[0] == "typo" else None
    if not how:
        return None
    w = "same name" if how == "same" else "almost the same name"
    same_co = (a.acc and a.acc == b.acc) or (a.core and b.core and compare(a.core, b.core)[0] in ("same", "typo")) or (a.dom and a.dom == b.dom)
    if a.phone and a.phone == b.phone:
        return SURE if how == "same" else LIKELY, f"{w}, same phone" + ("" if same_co else ", another company: has this person moved?")
    if same_co:
        return (LIKELY if how == "same" else LOOK), f"{w}, same company"
    return (LOOK, "same name at another company: moved, or two people?") if how == "same" else None


def blocks(R, kind):
    B = {}
    for i, r in enumerate(R):
        K = set()
        if kind == "contacts":
            K |= {("m", r.mail)} if r.mail else set()
            K |= {("w", r.who)} if r.who else set()
            K |= {("s", r.who.split()[-1][:4], r.core[0] if r.core else r.dom)} if r.who else set()
        else:
            K |= {("t", r.tax)} if r.tax else set()
            K |= {("d", base(r.dom))} if r.dom else set()
            K |= {("p", r.phone)} if r.phone else set()
            K |= {("n", r.core[0][:4])} if r.core else set()
            K |= {("j", "".join(r.core)[:6])} if r.core else set()
            K |= {("l", r.core[0][1:5])} if r.core and len(r.core[0]) > 5 else set()
            K |= {("s", re.sub("[aeiou]", "", r.core[0])), ("c", r.city, r.core[0][0], r.core[-1])} if r.core and len(r.core[0]) > 4 else set()
        for k in K:
            B.setdefault(k, []).append(i)
    seen = set()
    for k, l in B.items():
        for x in range(len(l)):
            for y in range(x + 1, len(l)):
                if (l[x], l[y]) not in seen:
                    seen.add((l[x], l[y]))
                    yield l[x], l[y]


def load_known(path):
    K = {}
    if path:
        rows, H = read(path)
        m = {fold(h): h for h in H}
        a, b, d = m.get("id_a", H[0]), m.get("id_b", H[1]), m.get("decision", m.get("karar", H[2]))
        for r in rows:
            K[frozenset((r[a], r[b]))] = "apart" if re.search(r"ayri|apart|degil|not|different", fold(r[d])) else "merge"
    return K


def stays(G):
    """Who stays: a customer before all others, then open opportunities, then clearly more work done (steps of five), then tax number
    and domain, then the rest. A few activities do not make a half-empty record the better one."""
    k = lambda r: (r.customer, r.opps > 0, r.opps, r.acts // 5, bool(r.tax), bool(r.dom), r.acts, r.last or dt.date.min, r.full, -(r.created or dt.date.max).toordinal())
    return max(G, key=k)


def why_stays(s, G):
    o = [r for r in G if r is not s]
    if s.customer and not all(r.customer for r in o):
        return "customer"
    if s.opps and not all(r.opps for r in o):
        return "has the open opportunity"
    if s.acts // 5 > max((r.acts // 5 for r in o), default=0):
        return "most activities"
    if (s.tax and not all(r.tax for r in o)) or (s.dom and not all(r.dom for r in o)):
        return "has the tax number or the domain"
    if s.acts > max((r.acts for r in o), default=0):
        return "most activities"
    if s.last and all(not r.last or r.last < s.last for r in o):
        return "last activity"
    if s.full > max(r.full for r in o):
        return "most fields filled"
    return "oldest or equal: free choice"


def before(s, G, m, H):
    """What the record that stays must get before the merge, and what somebody has to decide."""
    F, C = [], []
    inv = {v: k for k, v in m.items()}
    skip = {"id", "created", "last", "activities", "opps", "by", "source"}
    N = {"tax": lambda v: tax(v)[0], "web": domain, "email": mail, "phone": phone, "name": lambda v: " ".join(name(v)), "city": lambda v: fold(v).strip()}
    for h in H:
        k = inv.get(h)
        if k in skip or h == "_line":
            continue
        if k == "opt_out":
            if any(r.opt for r in G) and not s.opt:
                F.append({"field": h, "value": next(r.row[h] for r in G if r.opt), "from": next(r.id for r in G if r.opt), "now": s.row.get(h, ""), "note": "a wish to be left alone holds for the merged record"})
            continue
        vals = [(r, r.row.get(h, "")) for r in G if r is not s and r.row.get(h, "")]
        own = s.row.get(h, "")
        f = N.get(k, lambda v: fold(v).strip())
        if k == "tax" and any(tax(v)[1] == "person" for _, v in vals + [(s, own)]):
            continue
        if not own and vals:
            F.append({"field": h, "value": vals[0][1], "from": vals[0][0].id, "now": "", "note": ""})
        elif own and k != "name" and not (k == "status" and s.customer):
            other = [(r, v) for r, v in vals if f(v) != f(own)]
            if other:
                C.append({"field": h, "stays": own, "others": [f"{v} ({r.id})" for r, v in other], "kind": "owner" if k == "owner" else "value"})
    return F, C


def dupes(rows, H, kind="accounts", m=None, known=None, since=None, opps=None):
    m = {**guess(H, kind), **(m or {})}
    R = [Rec(r, m) for r in rows]
    if kind == "accounts" and "name" not in m or kind == "contacts" and not ("person" in m or "first" in m or "email" in m):
        raise ValueError(f"no column for the {'company name' if kind == 'accounts' else 'person'}; columns: {H}")
    tel = {}
    for r in R:
        if r.phone:
            tel.setdefault(r.phone, set()).add(" ".join(r.core[:1]))
    busy = {p for p, s in tel.items() if len(s) > 3}      # a switchboard, an accountant, a made-up number
    known, E, look, apart, old = known or {}, [], [], [], 0
    for i, j in blocks(R, kind):
        a, b = R[i], R[j]
        k = known.get(frozenset((a.id, b.id)))
        p = person_pair(a, b) if kind == "contacts" else pair(a, b, busy)
        if not p:
            continue
        if k == "apart":
            old += 1
            continue
        if p[0] == APART:
            apart.append((i, j, p[1]))
        elif p[0] == LOOK:
            look.append((i, j, p[1]))
        else:
            E.append((i, j, *p))
    up = list(range(len(R)))
    def root(x):
        while up[x] != x:
            up[x] = up[up[x]]
            x = up[x]
        return x
    members = {i: {i} for i in range(len(R))}
    no = {frozenset((i, j)) for i, j, _ in apart} | {frozenset((i, j)) for i in range(len(R)) for j in () }
    decided = {k for k, v in known.items() if v == "apart"}
    for i, j, d, w in sorted(E, key=lambda e: e[2] != SURE):
        a, b = root(i), root(j)
        if a == b:
            continue
        if kind == "accounts" and d == LIKELY and any(compare(R[x].core, R[y].core)[0] in ("different", "partly") and not (R[x].tax and R[x].tax == R[y].tax) and not (R[x].dom and R[x].dom == R[y].dom) for x in members[a] for y in members[b]):
            look.append((i, j, w + "; but it does not fit the others in the group"))
            continue
        taxes = {R[x].tax for x in members[a] | members[b] if R[x].tax}
        if len(taxes) > 1 or any(frozenset((R[x].id, R[y].id)) in decided or frozenset((x, y)) in no for x in members[a] for y in members[b]):
            look.append((i, j, w + "; but joining them would put two different companies together"))
            continue
        up[b] = a
        members[a] |= members.pop(b)
    groups = []
    for g in members.values():
        if len(g) < 2:
            continue
        G = [R[x] for x in sorted(g)]
        edges = [(i, j, d, w) for i, j, d, w in E if i in g and j in g]
        # certain only if the certain pairs alone hold the group together
        sure, left = {min(g)}, True
        while left:
            left = False
            for i, j, d, _ in edges:
                if d == SURE and (i in sure) != (j in sure):
                    sure |= {i, j}
                    left = True
        s = stays(G)
        F, C = before(s, G, m, H)
        groups.append({"level": SURE if sure == g else LIKELY, "stays": s, "records": G, "why": list(dict.fromkeys(f"{R[i].id}–{R[j].id}: {w}" for i, j, _, w in edges)), "why_stays": why_stays(s, G), "fill": F, "decide": C})
    ing = {id(r): n for n, g in enumerate(groups) for r in g["records"]}
    def pairs(L):
        out, seen = [], set()
        for i, j, w in L:
            a, b = R[i], R[j]
            if id(a) in ing and ing.get(id(a)) == ing.get(id(b)):
                continue
            key = frozenset((ing.get(id(a), a.id), ing.get(id(b), b.id)))      # one line for two groups, not one for each pair
            if key not in seen:
                seen.add(key)
                out.append({"a": a, "b": b, "why": w})
        return out
    look, apart = pairs(look), pairs(apart)
    if since:
        new = lambda r: r.created and r.created >= since
        groups = [g for g in groups if any(map(new, g["records"]))]
        look = [x for x in look if new(x["a"]) or new(x["b"])]
        apart = [x for x in apart if new(x["a"]) or new(x["b"])]
    groups.sort(key=lambda g: (g["level"] != SURE, -len(g["records"]), g["stays"].label))
    twice = []
    if opps:
        by = {}
        for o in opps[0]:
            mo = opps[1]
            by.setdefault(o.get(mo["account_id"]) or " ".join(name(o.get(mo.get("name", ""), ""))), []).append(o)
        for g in groups:
            L = [(r, o) for r in g["records"] for o in by.get(r.id, [])]
            if len({r.id for r, _ in L}) > 1:
                twice.append({"group": [r.id for r in g["records"]], "name": g["stays"].label, "opportunities": [{"account": r.id, **{k: v for k, v in o.items() if k != "_line"}} for r, o in L]})
    return {"map": m, "records": R, "groups": groups, "look": look, "apart": apart, "already_decided": old, "opps_on_both_sides": twice, "since": since, "busy_phones": len(busy), "person_ids": sum(r.taxkind == "person" for r in R)}


def count_sources(D):
    """Where the surplus records come from: of each group, all but the one created first; with --since only records from then on."""
    S, A, since = {}, {}, D["since"]
    old = lambda r: since and not (r.created and r.created >= since)
    for r in D["records"]:
        if old(r):
            continue
        k = r.row.get(D["map"].get("source", ""), "") or "(empty)"
        A[k] = A.get(k, 0) + 1
    for g in D["groups"]:
        o = sorted(g["records"], key=lambda r: r.created or dt.date.min)
        for r in o[1:]:
            if old(r):
                continue
            k = r.row.get(D["map"].get("source", ""), "") or "(empty)"
            S[k] = S.get(k, 0) + 1
    return [{"source": k, "surplus": v, "of": A[k], "share": f"{v / A[k]:.0%}"} for k, v in sorted(S.items(), key=lambda x: -x[1])]


def brief(D):
    G = D["groups"]
    one = lambda r: f"{r.id} {r.person}, {r.label}".strip(" ,") if r.person else f"{r.id} {r.label}"
    return {"columns_used": D["map"], "records": len(D["records"]),
            "groups": {lv: {"groups": sum(g["level"] == lv for g in G), "surplus_records": sum(len(g["records"]) - 1 for g in G if g["level"] == lv)} for lv in (SURE, LIKELY)},
            "to_look_at": len(D["look"]), "keep_apart": len(D["apart"]), "pairs_already_decided": D["already_decided"],
            "merging_needs_care": {"opt_out_only_on_a_record_that_goes": [one(g["stays"]) for g in G if any("left alone" in f["note"] for f in g["fill"])],
                                   "different_owners": [one(g["stays"]) for g in G if any(c["kind"] == "owner" for c in g["decide"])],
                                   "customer_and_other": [one(g["stays"]) for g in G if g["stays"].customer and not all(r.customer for r in g["records"])],
                                   "more_than_three_records": [one(g["stays"]) for g in G if len(g["records"]) > 3],
                                   "opportunities_on_both_sides": D["opps_on_both_sides"]},
            "surplus_by_source": count_sources(D) if "source" in D["map"] else "no column for the source",
            "numbers_of_persons_in_the_tax_column": D["person_ids"], "phones_shared_by_many_left_out": D["busy_phones"],
            "groups_list": [{"level": g["level"], "stays": one(g["stays"]), "because": g["why_stays"], "merged_in": [one(r) for r in g["records"] if r is not g["stays"]], "why": g["why"][:4], **({"fill_first": [f"{f['field']} = {f['value']} ({f['from']})" + (f": {f['note']}" if f["note"] else "") for f in g["fill"]]} if g["fill"] else {}), **({"decide": [f"{c['field']}: {c['stays']} / {', '.join(c['others'])}" for c in g["decide"]]} if g["decide"] else {})} for g in G],
            "look_list": [{"a": one(x["a"]), "b": one(x["b"]), "why": x["why"]} for x in D["look"]], "apart_list": [{"a": one(x["a"]), "b": one(x["b"]), "why": x["why"]} for x in D["apart"]]}


# --- writing ---------------------------------------------------------------------------------------------------------------
def book(path, sheets, valid=None):
    try:
        import openpyxl
        from openpyxl.styles import Font, PatternFill, Alignment
        from openpyxl.utils import get_column_letter
        from openpyxl.worksheet.datavalidation import DataValidation
    except ImportError:
        out = []
        for n, (H, rows) in sheets.items():
            p = f"{os.path.splitext(path)[0]} - {n}.csv"
            with open(p, "w", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f, delimiter=";")
                w.writerow(H)
                w.writerows(rows)
            out.append(p)
        return out
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for n, (H, rows) in sheets.items():
        ws = wb.create_sheet(n[:31])
        ws.append(H)
        shade, prev = False, None
        for r in rows:
            ws.append([v if isinstance(v, (int, float)) else str(v) for v in r])
            if H[0] in (T["tr"]["group"], T["en"]["group"]) and len(rows) > len({x[0] for x in rows}):
                shade = shade != (r[0] != prev)
                prev = r[0]
                if shade:
                    for c in ws[ws.max_row]:
                        c.fill = PatternFill("solid", fgColor="F2F4F7")
        for c in ws[1]:
            c.font, c.fill, c.alignment = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="1F3A5F"), Alignment(wrap_text=True, vertical="top")
        for i, h in enumerate(H, 1):
            w = max([len(str(h))] + [len(str(r[i - 1])) for r in rows[:300]])
            ws.column_dimensions[get_column_letter(i)].width = min(max(10, w + 2), 48)
            if valid and h in valid and rows:
                v = DataValidation(type="list", formula1='"' + ",".join(valid[h]) + '"', allow_blank=True)
                ws.add_data_validation(v)
                v.add(f"{get_column_letter(i)}2:{get_column_letter(i)}{len(rows) + 1}")
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
                if isinstance(c.value, str):
                    c.number_format = "@"
        ws.freeze_panes, ws.auto_filter.ref = "A2", ws.dimensions
    wb.save(path)
    return [path]


WHY_TR = [("same name of one word, different cities: can be two companies", "tek kelimelik aynı ad, farklı iller: iki ayrı firma olabilir"), ("almost the same name of one word, different cities: can be two companies", "tek kelimelik neredeyse aynı ad, farklı iller: iki ayrı firma olabilir"),
          ("almost the same name", "ad neredeyse aynı"), ("same name at another company: moved, or two people?", "aynı ad başka firmada: iş mi değiştirdi, iki ayrı kişi mi?"), ("same name", "ad aynı"), ("same tax number", "vergi numarası aynı"), ("but two different tax numbers: two legal entities", "ama iki farklı vergi numarası: iki ayrı tüzel kişi"),
          ("perhaps one group (same domain)", "belki aynı grup (alan adı aynı)"), ("one is a branch or site", "biri şube ya da tesis"), ("one record, or a child record?", "tek kayıt mı, alt kayıt mı?"), ("same domain, different names", "alan adı aynı, adlar farklı"), ("same domain", "alan adı aynı"), ("same phone", "telefon aynı"), ("same city, nothing speaks against it", "il aynı, aksini gösteren bir şey yok"), ("same city", "il aynı"), ("the domains differ only in their ending", "alan adlarının yalnız uzantısı farklı"),
          ("different domains", "alan adları farklı"), ("different cities", "iller farklı"), ("nothing else to compare", "karşılaştıracak başka bilgi yok"), ("one name has more", "birinin adında fazladan var"), ("a branch or site?", "şube ya da tesis mi?"), ("can be a sister company", "kardeş şirket olabilir"), ("a group, a brand name or an old name?", "grup, marka adı ya da eski ad olabilir"), ("the same first word only", "yalnız ilk kelime aynı"), ("different names", "adlar farklı"),
          ("same e-mail address", "e-posta aynı"), ("same shared mailbox", "ortak posta kutusu aynı"), ("same company", "firma aynı"), ("another company: has this person moved?", "firma farklı: iş mi değiştirdi?"), ("but it does not fit the others in the group", "ama gruptaki ötekilere uymuyor"), ("but joining them would put two different companies together", "ama birleştirmek iki farklı firmayı tek kayda koyar"), ("a wish to be left alone holds for the merged record", "ret isteği birleşen kayıtta da geçerli"),
          ("customer", "müşteri"), ("has the open opportunity", "açık fırsat onda"), ("most activities", "en çok aktivite"), ("has the tax number or the domain", "vergi numarası ya da alan adı onda"), ("last activity", "en son aktivite"), ("most fields filled", "en dolu kayıt"), ("oldest or equal: free choice", "en eski ya da eşit: seçim serbest")]


def tr(s, lang):
    if lang == "tr":
        for a, b in WHY_TR:
            s = s.replace(a, b)
    return s


def write_dupes(D, out, lang, H, kind):
    t, os_ = T[lang], os.makedirs(out, exist_ok=True)
    m = D["map"]
    show = [m[k] for k in (("person", "first", "surname", "title", "name", "email", "phone") if kind == "contacts" else ("name", "tax", "web", "email", "phone", "city")) if k in m] + [m[k] for k in ("owner", "status", "opt_out", "opps", "last", "source") if k in m]
    hide = lambda r, h: "" if h == m.get("tax") and r.taxkind == "person" else mojibake(r.row.get(h, ""))
    rows, fill, n = [], [], 0
    for g in D["groups"]:
        n += 1
        for r in sorted(g["records"], key=lambda r: r is not g["stays"]):
            first = r is g["stays"]
            rows.append([n, t[g["level"]], t["stays"] if first else t["goes"], r.id] + [hide(r, h) for h in show] + [tr(g["why_stays"] if first else "; ".join(w.split(": ", 1)[1] for w in g["why"] if r.id in w.split(": ")[0].split("–")), lang), ""])
        for f in g["fill"]:
            fill.append([n, g["stays"].id, g["stays"].label or g["stays"].person, f["field"], f["now"], f["value"], f["from"], tr(f["note"], lang)])
        for c in g["decide"]:
            fill.append([n, g["stays"].id, g["stays"].label or g["stays"].person, c["field"], c["stays"], "?", "; ".join(c["others"]), "karar gerekli" if lang == "tr" else "to be decided"])
    two = lambda L: [[i, x["a"].id, x["a"].label or x["a"].person, x["b"].id, x["b"].label or x["b"].person] + [hide(x[k], h) for h in ([m["name"]] if kind == "contacts" and "name" in m else [m[y] for y in ("city", "web") if y in m]) for k in "ab"] + [tr(x["why"], lang), ""] for i, x in enumerate(L, 1)]
    h2 = [t["group"], "ID A", "A", "ID B", "B"] + [f"{h} {k}" for h in ([m["name"]] if kind == "contacts" and "name" in m else [m[y] for y in ("city", "web") if y in m]) for k in "AB"] + [t["why"], t["dec"]]
    yes = ["birleştir", "ayrı"] if lang == "tr" else ["merge", "apart"]
    # one line for each merge: what the person who does it works down and ticks off. The easy ones first, then the ones that matter
    twice = {i for x in D["opps_on_both_sides"] for i in x["group"]}
    G2 = sorted(enumerate(D["groups"], 1), key=lambda x: (x[1]["level"] != SURE, bool(x[1]["decide"]) + 2 * (x[1]["stays"].id in twice), len(x[1]["fill"])))
    nm = lambda r: (r.person + (", " if r.person and r.label else "") + r.label) if kind == "contacts" else r.label
    work = []
    for n, g in G2:
        s = g["stays"]
        dec = [f"{c['field']}: {c['stays']} / {', '.join(c['others'])}" for c in g["decide"] if not (kind == "accounts" and c["field"] == m.get("city"))] + (["iki açık fırsat: aynı iş mi?" if lang == "tr" else "two open opportunities: the same deal?"] if s.id in twice else [])
        for i, r in enumerate(x for x in g["records"] if x is not s):
            work.append([len(work) + 1, t[g["level"]], s.id, nm(s), s.owner, r.id, nm(r), r.owner, "; ".join(f"{f['field']} = {f['value']}" for f in g["fill"]) if not i else "", "; ".join(dec) if not i else "", ""])
    S = {t["work"]: (t["w"], work), t["merge"]: ([t["group"], t["how"], t["role"], "ID"] + show + [t["why"], t["dec"]], rows)}
    if fill:
        S[t["fill"]] = ([t["group"], "ID", m.get("name", "Name"), t["col"], t["now"], t["new"], t["from"], t["note"]], fill)
    if D["look"]:
        S[t["look"]] = (h2, two(D["look"]))
    if D["apart"]:
        S[t["apart"]] = (h2[:-1], [r[:-1] for r in two(D["apart"])])
    return book(os.path.join(out, ("tekrar-kayitlar" if lang == "tr" else "duplicates") + ("-kisiler" if kind == "contacts" and lang == "tr" else "-contacts" if kind == "contacts" else "") + ".xlsx"), S, {t["dec"]: yes})


# --- a new list against the CRM --------------------------------------------------------------------------------------------
def match(new, Hn, crm, Hc, mn=None, mc=None, people=None, opt=None):
    mn, mc = {**guess(Hn), **(mn or {})}, {**guess(Hc), **(mc or {})}
    N, C = [Rec(r, mn) for r in new], [Rec(r, mc) for r in crm]
    P = [Rec(r, guess(people[1], "contacts")) for r in people[0]] if people else []
    by_id = {r.id: r for r in C}
    O_mail, O_dom, O_name = set(), set(), []
    if opt:
        mo = guess(opt[1])
        for r in (Rec(x, mo) for x in opt[0]):
            if r.mail:
                O_mail.add(r.mail)
            elif r.core:
                O_name.append(r)
                O_dom |= {r.dom} if r.dom else set()
    O_mail |= {p.mail for p in P if p.opt and p.mail}
    O_who = {(p.who, " ".join(p.core)) for p in P if p.opt and p.who}
    idx = {}
    for i, r in enumerate(C):
        for k in {("t", r.tax), ("d", base(r.dom) if r.dom else ""), ("n", r.core[0][:4] if r.core else ""), ("p", r.phone), ("l", r.core[0][1:5] if r.core and len(r.core[0]) > 5 else "")}:
            if k[1]:
                idx.setdefault(k, []).append(i)
    rank = {SURE: 0, LIKELY: 1, LOOK: 2, APART: 3}
    seen, out = {}, []
    for r in N:
        x = {"rec": r, "account": None, "person": None, "note": []}
        raw_mail = r.row.get(mn.get("email", ""), "")
        if raw_mail and not r.mail:
            x["note"].append("e-mail address not valid: " + raw_mail)
        if not r.core and not r.mail:
            out.append({**x, "class": "not usable"})
            continue
        key = ("m", r.mail) if r.mail and r.mail.split("@")[0] not in BOX else ("w", r.who, " ".join(r.core)) if r.who else ("c", " ".join(r.core), r.dom)
        alt = ("w", r.who, " ".join(r.core)) if r.who else key
        if key in seen or alt in seen:
            out.append({**x, "class": "twice in the list", "note": x["note"] + [f"same as line {(seen.get(key) or seen.get(alt)).line}"]})
            continue
        seen[key] = seen[alt] = r
        cand = {i for k in (("t", r.tax), ("d", base(r.dom) if r.dom else ""), ("n", r.core[0][:4] if r.core else ""), ("p", r.phone), ("l", r.core[0][1:5] if r.core and len(r.core[0]) > 5 else "")) if k[1] for i in idx.get(k, [])}
        hits = sorted(((p, C[i]) for i in cand if (p := pair(r, C[i], set()))), key=lambda h: (rank[h[0][0]], not h[1].customer, -h[1].acts))
        best = hits[0] if hits else None
        who = [p for p in P if (r.mail and p.mail == r.mail and r.mail.split("@")[0] not in BOX)] or [p for p in P if r.who and p.who == r.who and ((p.core and compare(p.core, r.core)[0] in ("same", "typo", "shorter")) or (p.acc and best and best[0][0] in (SURE, LIKELY) and p.acc == best[1].id))]
        moved = [p for p in P if r.who and " " in r.who and p.who == r.who and p not in who]
        if who:
            x["person"] = who[0]
        if best and best[0][0] in (SURE, LIKELY):
            x["account"], x["why"] = best[1], best[0]
        if len({h[1].id for h in hits if h[0][0] == hits[0][0][0]}) > 1 and best[0][0] in (SURE, LIKELY):
            x["note"].append("also fits " + ", ".join(h[1].id for h in hits[1:4] if h[0][0] == best[0][0]) + ": twice in the CRM?")
        acc = x["account"]
        if (r.mail and r.mail in O_mail) or (who and who[0].opt) or (r.who, " ".join(r.core)) in O_who or (r.dom and r.dom in O_dom) or any(compare(o.core, r.core)[0] in ("same", "typo") and not (o.dom and r.dom and base(o.dom) != base(r.dom)) for o in O_name) or (acc and acc.opt):
            cl = "asked to be left alone"
            x["note"].append("the person" if (r.mail in O_mail or (who and who[0].opt) or (r.who, " ".join(r.core)) in O_who) else "the company")
        elif acc and acc.customer:
            cl = "customer"
        elif who:
            cl = "person known"
        elif acc:
            cl = "company known"
        elif best and best[0][0] == LOOK:
            cl, x["account"], x["why"] = "to be looked at", best[1], best[0]
        else:
            cl = "new"
            if best:
                x["note"].append(f"looks like {best[1].id} {best[1].label}, {best[0][1]}")
        if moved and cl != "asked to be left alone":
            x["note"].append("the same name is at " + "; ".join(f"{p.label or p.acc} ({p.id})" + (", asked to be left alone there" if p.opt else "") for p in moved[:2]) + ": has the person moved?")
            if any(p.opt for p in moved):
                cl = "to be looked at"
        out.append({**x, "class": cl})
    return {"map_new": mn, "map_crm": mc, "rows": out, "dotted": any("İ" in str(v) for r in new for k, v in r.items() if k != "_line")}


CLASS_TR = {"new": "yeni", "company known": "firma bizde var, kişi yeni", "person known": "kişi bizde var", "customer": "müşterimiz", "asked to be left alone": "ret vermiş", "twice in the list": "listede iki kez", "to be looked at": "bakılacak", "not usable": "kullanılamaz"}
NOTE_TR = [("e-mail address not valid", "e-posta geçersiz"), ("same as line", "şu satırla aynı:"), ("also fits", "şunlara da uyuyor:"), ("twice in the CRM?", "CRM'de iki kez mi?"), ("the same name is at", "aynı ad şurada da var:"), ("has the person moved?", "iş mi değiştirdi?"), (", asked to be left alone there", ", orada ret vermiş"), ("looks like", "şuna benziyor:"), ("the person", "kişi"), ("the company", "firma")]


def proper(s, dotted=False):
    """A name written in capitals or small letters only, as one would write it; Turkish letters kept.
    dotted: the list writes İ somewhere, so a plain I in capitals is an ı, even in a name without another Turkish letter."""
    s = re.sub(r"\s+", " ", mojibake(s)).strip()
    if s and (s == s.upper() or s == s.lower()):
        up = {"i": "İ", "ı": "I"}
        turkish = bool(re.search(r"[ıİşŞğĞüÜöÖçÇ]", s)) or (dotted and s == s.upper())
        foreign = lambda w: bool(re.search(r"[QWX]|TH|PH|ING$", w))
        L = lambda w: "".join("i" if c == "İ" else "ı" if c == "I" and turkish and not foreign(w) else c.lower() for c in w)
        U = lambda w: (up.get(w[0], w[0].upper()) if turkish else w[0].upper()) + w[1:] if w else w
        s = " ".join("A.Ş." if re.fullmatch(r"(a\.?ş\.?|a\.?s\.)", L(w)) else w if re.search(r"\.\w", w) else U(L(w)) for w in s.split(" "))
    return s


def write_match(M, out, lang, Hn, mail_list=False):
    os.makedirs(out, exist_ok=True)
    mn = M["map_new"]
    nt = lambda l: "; ".join(l) if lang == "en" else "; ".join([(lambda z: [z := z.replace(a, b) for a, b in NOTE_TR][-1])(tr(x, lang)) for x in l])
    c = lambda s: CLASS_TR[s] if lang == "tr" else s
    keep = [h for h in Hn if h != "_line"]
    extra = ["Sınıf", "CRM kaydı", "CRM'deki ad", "Sahip", "Neden", "Not"] if lang == "tr" else ["Class", "CRM record", "Name in the CRM", "Owner", "Why", "Note"]
    clean = lambda r, h: proper(r.row[h], M["dotted"]) if h in (mn.get("name"), mn.get("person"), mn.get("first"), mn.get("surname"), mn.get("city")) else (r.mail or mojibake(r.row[h])) if h == mn.get("email") else ("" if h == mn.get("tax") and r.taxkind == "person" else mojibake(r.row[h]))
    line = lambda x: [clean(x["rec"], h) for h in keep] + [c(x["class"]), x["account"].id if x["account"] else "", x["account"].label if x["account"] else "", (x["account"].owner if x["account"] else x["person"].owner if x["person"] else ""), tr(x["why"][1], lang) if x.get("why") else "", nt(x["note"])]
    L = lambda *cl: [line(x) for x in M["rows"] if x["class"] in cl]
    H = keep + extra
    S = {}
    for n, cl in ((("Yüklenecek", "Import"), ("new", "company known")), (("Sahibine iletilecek", "To their owner"), ("customer", "person known")), (("Bakılacak", "Look at"), ("to be looked at",)), (("Yüklenmeyecek", "Not imported"), ("asked to be left alone", "twice in the list", "not usable"))):
        if L(*cl):
            S[n[lang == "en"]] = (H, L(*cl))
    if mail_list:   # one message to all: nobody who said no, no customer, nobody doubtful, nobody without an address
        rows = [[proper(x["rec"].person, M["dotted"]), x["account"].label if x["account"] else proper(x["rec"].label, M["dotted"]), x["rec"].mail, (x["account"].owner if x["account"] else x["person"].owner if x["person"] else ""), c(x["class"])] for x in M["rows"] if x["class"] in ("new", "company known", "person known") and x["rec"].mail]
        S["Genel mail" if lang == "tr" else "General mail"] = (["Ad soyad", "Firma", "E-posta", "Sahip", "Sınıf"] if lang == "tr" else ["Name", "Company", "E-mail", "Owner", "Class"], rows)
    return book(os.path.join(out, "liste-eslesmesi.xlsx" if lang == "tr" else "list-check.xlsx"), S)


def write_import(M, out, spec, owner, lang):
    """The people to import, in the headings of the CRM. Another field of the list can be named after the equals sign as well."""
    H = [x.split("=", 1) for x in spec.split(",")]
    rows = []
    for x in M["rows"]:
        if x["class"] not in ("new", "company known"):
            continue
        r, a = x["rec"], x["account"]
        p = proper(r.person, M["dotted"]).split(" ")
        tel = f"+90 {r.phone[:3]} {r.phone[3:6]} {r.phone[6:8]} {r.phone[8:]}" if len(r.phone) == 10 and lang == "tr" else r.row.get(M["map_new"].get("phone", ""), "")
        V = {"account": a.id if a else "", "company": a.label if a else proper(r.label, M["dotted"]), "first": " ".join(p[:-1]) or p[0], "last": p[-1] if len(p) > 1 else "", "email": r.mail, "phone": tel, "title": proper(r.title), "city": proper(r.row.get(M["map_new"].get("city", ""), ""), M["dotted"]), "owner": (a.owner if a else "") or owner or ""}
        rows.append([V[k] if k in V else r.row.get(k, k) for _, k in H])
    path = os.path.join(out, "yuklenecek-kisiler.csv" if lang == "tr" else "people-to-import.csv")
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";" if lang == "tr" else ",")
        w.writerow([h for h, _ in H])
        w.writerows(rows)
    return path


# --- the state of the data -------------------------------------------------------------------------------------------------
def profile(rows, H, m=None, today=None):
    m = {**guess(H), **(m or {})}
    inv, n, C, today = {v: k for k, v in m.items()}, len(rows), [], today or dt.date.today()
    for h in H:
        V = [r[h] for r in rows if r[h]]
        k = inv.get(h)
        c = {"column": h, "is": k, "filled": f"{len(V)} of {n} ({len(V) / n:.0%})"}
        bad = {"email": lambda v: not mail(v), "phone": lambda v: not phone(v), "web": lambda v: not domain(v) and "." not in v, "created": lambda v: not day(v), "last": lambda v: not day(v)}.get(k)
        if bad:
            b = [v for v in V if bad(v)]
            if b:
                c["wrong_form"] = {"count": len(b), "examples": b[:3]}
        if k == "tax":
            kinds = [tax(v)[1] for v in V]
            c["ten_digits_right"] = sum(vkn_ok(re.sub(r"\D", "", v)) for v in V)
            c["ten_digits_but_check_digit_wrong"] = sum(bool(re.fullmatch(r"\d{10}", re.sub(r"\D", "", v))) and not vkn_ok(re.sub(r"\D", "", v)) for v in V)
            c["eleven_digits_a_person_s_number"], c["placeholder"] = kinds.count("person"), kinds.count("empty")
        if k == "email":
            c["free_mail"], c["shared_mailboxes"] = sum(bool(mail(v)) and base(mail(v).split("@")[1]) in FREE for v in V), sum(mail(v).split("@")[0] in BOX for v in V if mail(v))
        if k in ("created", "last"):
            d = [x for x in map(day, V) if x]
            c["from_to"] = [str(min(d)), str(max(d))] if d else None
            if sum(x > today for x in d):
                c["in_the_future"] = sum(x > today for x in d)
            if k == "last":
                c["older_than_a_year"] = sum((today - x).days > 365 for x in d)
        if k in ("name", "person", "first"):
            c["all_capitals"], c["broken_letters"] = sum(v == v.upper() and len(v) > 3 for v in V), sum(mojibake(v) != v for v in V)
        D = {}
        for v in V:
            D[v] = D.get(v, 0) + 1
        if 1 < len(D) <= 40 and len(D) < 0.5 * max(1, len(V)) and k not in ("id", "email", "phone", "name", "created", "last", "web", "tax"):
            c["values"] = dict(sorted(D.items(), key=lambda x: -x[1]))
            G = {}
            for v in D:
                G.setdefault(re.sub(r"[^a-z0-9]", "", fold(mojibake(v))), []).append(v)
            s = [v for v in G.values() if len(v) > 1]
            if s:
                c["same_value_written_differently"] = s
        C.append(c)
    return {"records": n, "columns": C}


# --- titles ----------------------------------------------------------------------------------------------------------------
FUNC = [("information security", r"bilgi guvenlig|siber|ciso|security|bgys"), ("IT", r"\bbt\b|\bit\b|bilgi islem|bilgi teknoloji|bilisim|\bcio\b|\bcto\b|sistem|network|altyapi|infrastructure|yazilim|software|teknoloji|technology"), ("data", r"\bveri\b|\bdata\b|analitik|analytics|\bbi\b"), ("finance", r"mali|muhasebe|finans|finance|\bcfo\b|accounting|controller|butce"), ("purchasing", r"satin ?alma|purchas|procurement|tedarik"), ("human resources", r"insan kaynak|\bik\b|\bhr\b|human|people|talent"), ("marketing", r"pazarlama|marketing|\bcmo\b|marka|brand"), ("sales", r"satis|sales|ticari|commercial|is gelistirme|business development"), ("operations", r"operasyon|operations|uretim|production|fabrika|plant|lojistik|logistics|\bcoo\b"), ("product", r"\burun\b|product"), ("legal", r"hukuk|legal|kvkk|uyum|compliance"), ("top management", r"genel mudur|\bceo\b|kurucu|founder|owner|yonetim kurulu|baskan|president|managing director|sahibi|ortak|partner\b")]
LEVEL = [("top", r"\b(ceo|cfo|cto|cio|ciso|cmo|coo|genel mudur(?! yard)|kurucu|founder|president|baskan(?! yard)|yonetim kurulu|managing director|sahibi|owner|ortak)\b|chief"), ("director", r"direktor|director|\bvp\b|vice president|gmy|genel mudur yard|baskan yard|head of"), ("manager", r"mudur|\bmd\b|\bmdr\b|manager|yonetici|lead\b|lider|sef\b|supervisor"), ("specialist", r"uzman|specialist|analist|analyst|muhendis|engineer|sorumlu|officer|executive|danisman|consultant|developer|admin"), ("assistant", r"asistan|assistant|stajyer|intern|sekreter")]


def titles(rows, col):
    N, U = {}, {}
    for r in rows:
        v = mojibake(r[col])
        f = re.sub(r"[^a-z0-9 ]", " ", fold(v))
        if not f.strip():
            continue
        fu = next((n for n, p in FUNC if re.search(p, f)), None)
        le = next((n for n, p in LEVEL if re.search(p, f)), None)
        (N if fu and le else U).setdefault((fu, le) if fu and le else v, []).append(v)
    return {"read": [{"function": a, "level": b, "count": len(v), "written_as": sorted(set(v))[:8]} for (a, b), v in sorted(N.items(), key=lambda x: -len(x[1]))], "not_read": {k: len(v) for k, v in sorted(U.items(), key=lambda x: -len(x[1]))}}


# --- decisions back --------------------------------------------------------------------------------------------------------
def plan(path, at_once=3):
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True)
    lang = "tr" if T["tr"]["merge"] in wb.sheetnames else "en"
    t, steps, keep, open_ = T[lang], [], [], []
    G = {}
    for r in read(path, t["merge"])[0]:
        G.setdefault(r[t["group"]], []).append(r)
    fill = {}
    if t["fill"] in wb.sheetnames:
        for r in read(path, t["fill"])[0]:
            fill.setdefault(r[t["group"]], []).append(r)
    for n, L in G.items():
        s = [r for r in L if fold(r[t["role"]]) == fold(t["stays"])]
        say = [fold(r[t["dec"]]) for r in L]
        if len(s) != 1:
            open_.append(f"{t['group']} {n}: {len(s)} records marked as staying, one is needed")
            continue
        go = [r for r in L if r is not s[0] and not re.search("ayri|apart", fold(r[t["dec"]]))]
        for r in L:
            if r is not s[0] and re.search("ayri|apart", fold(r[t["dec"]])):
                keep.append([s[0]["ID"], r["ID"], "apart"])
        if re.search("ayri|apart", fold(s[0][t["dec"]])):
            keep += [[s[0]["ID"], r["ID"], "apart"] for r in go]
            continue
        if not any(say) and fold(L[0][t["how"]]) != fold(t["certain"]):
            open_.append(f"{t['group']} {n}: no decision")
            continue
        if not go:
            continue
        q = [r for r in fill.get(n, []) if r[t["new"]] == "?"]
        if q:
            open_.append(f"{t['group']} {n}: still to be decided: {', '.join(r[t['col']] for r in q)}")
        k = at_once - 1
        steps.append({"group": n, "stays": s[0]["ID"], "first_set": [f"{r[t['col']]} = {r[t['new']]}" for r in fill.get(n, []) if r[t["new"]] != "?"], "then_merge_in": [[r["ID"] for r in go[i:i + k]] for i in range(0, len(go), k)]})
    more = []
    if t["look"] in wb.sheetnames:
        for r in read(path, t["look"])[0]:
            d = fold(r[t["dec"]])
            if re.search("ayri|apart", d):
                keep.append([r["ID A"], r["ID B"], "apart"])
            elif re.search("birlestir|merge", d):
                more.append([r["ID A"], r["ID B"]])
            else:
                open_.append(f"{t['look']} {r[t['group']]}: no decision")
    return {"merge": steps, "pairs_decided_to_merge_from_the_look_list": more, "remember_as_apart": keep, "still_open": open_}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    v = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
    js = lambda k: json.load(open(v(k), encoding="utf-8")) if v(k) else None
    lang = v("--lang", "tr")
    try:
        c = argv[0]
        if c == "columns":
            rows, H = read(argv[1])
            m = guess(H)
            res = {"records": len(rows), "read_as": m, "not_used": [h for h in H if h not in m.values()], "first_rows": [{h: r[h] for h in H if not (h == m.get("tax") and tax(r[h])[1] == "person")} for r in rows[:2]]}
        elif c == "profile":
            res = profile(*read(argv[1]), js("--map"), dt.date.fromisoformat(v("--today")) if v("--today") else None)
        elif c == "dupes":
            rows, H = read(argv[1])
            kind, op = v("--kind", "accounts"), None
            if v("--opps"):
                o, Ho = read(v("--opps"))
                mo = guess(Ho)
                if "account_id" not in mo:
                    mo["account_id"] = mo.get("id") or Ho[0]
                op = (o, {**mo, **(js("--map-opps") or {})})
            D = dupes(rows, H, kind, js("--map"), load_known(v("--known")), dt.date.fromisoformat(v("--since")) if v("--since") else None, op)
            res = brief(D)
            if v("--out"):
                res = {"files": write_dupes(D, v("--out"), lang, H, kind), **res}
        elif c == "match":
            n, c_ = read(argv[1]), read(v("--in"))
            M = match(*n, *c_, js("--map-new"), js("--map"), read(v("--contacts")) if v("--contacts") else None, read(v("--optout")) if v("--optout") else None)
            K = {}
            for x in M["rows"]:
                K.setdefault(x["class"], []).append(f"line {x['rec'].line}: {x['rec'].label} / {x['rec'].person}" + (f" -> {x['account'].id} {x['account'].label} ({x['account'].owner})" if x["account"] else "") + (f"; {x['why'][1]}" if x.get("why") else "") + ("; " + "; ".join(x["note"]) if x["note"] else ""))
            files = write_match(M, v("--out"), lang, n[1], "--mail-list" in argv) if v("--out") else []
            if v("--import-columns") and v("--out"):
                files.append(write_import(M, v("--out"), v("--import-columns"), v("--new-owner"), lang))
            res = {**({"files": files} if files else {}), "columns_new": M["map_new"], "columns_crm": M["map_crm"], "count": {k: len(l) for k, l in K.items()}, "rows": K}
        elif c == "plan":
            res = plan(argv[1], int(v("--at-once", 3)))
            if v("--out"):
                os.makedirs(v("--out"), exist_ok=True)
                p = os.path.join(v("--out"), "kararlar.csv" if lang == "tr" else "decisions.csv")
                with open(p, "w", encoding="utf-8-sig", newline="") as f:
                    w = csv.writer(f, delimiter=";")
                    w.writerow(["id_a", "id_b", "decision", "day"])
                    w.writerows([*r, dt.date.today().isoformat()] for r in res["remember_as_apart"])
                res["file"] = p
        elif c == "titles":
            rows, H = read(argv[1])
            res = titles(rows, v("--column") or guess(H)["title"])
        elif c == "name":
            a, b = name(argv[1]), name(argv[2])
            res = {"a": a, "b": b, "compare": compare(a, b)}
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
