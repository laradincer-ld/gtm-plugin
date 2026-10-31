# Step 3 snippet from SKILL.md, extended: the snippet has no annual type, so annual items
# (pentest, training licence, retainer) would be misclassified as one-time. Executor adds "freq".
from decimal import Decimal as D, ROUND_HALF_UP
def money(x): return D(x).quantize(D("0.01"), rounding=ROUND_HALF_UP)
def calc(name, lines, commit_disc=None):
    one = sum(money(D(l["p"])*l["q"]) for l in lines if l["f"]=="once")
    mon = sum(money(D(l["p"])*l["q"]) for l in lines if l["f"]=="month")
    ann = sum(money(D(l["p"])*l["q"]) for l in lines if l["f"]=="year")
    fy = one + mon*12 + ann
    print(f"== {name}")
    for l in lines: print(f"  {l['i']}: {l['p']} x {l['q']} ({l['f']}) = {money(D(l['p'])*l['q'])}")
    print(f"  one-time={one} monthly={mon} (x12={mon*12}) annual={ann} FIRST-YEAR={fy}")
    if commit_disc:
        for months, pct in commit_disc:
            m2 = money(mon*(1-D(pct)))
            print(f"  commit {months}m @{pct}: monthly={m2} yearly={m2*12} first-year={one+m2*12+ann} SOC-contract-total={m2*months}")
    return fy
t1 = [dict(i="SOC Gelismis",p="8900",q=1,f="month"),dict(i="Kurulum Gelismis",p="18000",q=1,f="once"),
      dict(i="Sizma testi",p="14500",q=1,f="year"),dict(i="Egitim",p="35",q=800,f="year")]
fy1 = calc("T1 v1", t1, commit_disc=[(24,"0.08"),(36,"0.12")])
print("  budget gap vs 150000:", fy1-150000, " incident retainer optional:", 9600)
t2 = [dict(i="SOC Gelismis",p="8900",q=1,f="month"),dict(i="Kurulum Gelismis",p="18000",q=1,f="once"),
      dict(i="Egitim",p="35",q=600,f="year"),dict(i="Olay mudahale",p="9600",q=1,f="year")]
fy2 = calc("T2 v2", t2, commit_disc=[(36,"0.12")])
print("  delta v1->v2:", fy2-fy1)
a = [dict(i="SOC Standard",p="4800",q=1,f="month"),dict(i="Setup Standard",p="12000",q=1,f="once"),dict(i="Pentest base 50 IP",p="14500",q=1,f="year")]
b = [dict(i="SOC Advanced",p="8900",q=1,f="month"),dict(i="Setup Advanced",p="18000",q=1,f="once"),dict(i="Pentest base 50 IP",p="14500",q=1,f="year")]
calc("T3 option A", a); calc("T3 option B", b)
