#!/usr/bin/env python3
"""Self-test for scripts/campaign.py; figures worked out by hand. core/build.py runs it before packaging."""
import copy, csv, json, os, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import campaign as c  # noqa: E402

FX = lambda x, s="measured": {"low": x, "expected": x, "high": x, "status": s, "source": "test"}
# one channel, fixed rates: 200 x 10% x 50% x 40% = 4; one opportunity from 50 accounts; 6 needs 300; 1000 / 4 = 250 each
P = {"start": "2027-02-01", "end": "2027-02-12", "country": "TR", "goal": {"stage": "opp", "count": 6, "by": "2027-03-01"}, "accounts_available": 200, "budget": 900,
     "channels": [{"name": "A", "accounts": 200, "cost": 1000, "owner": "BDR", "units": 220, "units_per_day": 20, "steps": [{"to": "reply", "rate": FX(0.1)}, {"to": "meeting", "rate": FX(0.5)}, {"to": "opp", "rate": FX(0.4, "assumption")}]}],
     "deal": {"value": 5000, "margin_pct": 20, "cycle_days": 30, "win_rate": FX(0.25)}, "meeting_slots_per_week": 1}
x = c.plan(P)
assert x["goal"]["total"] == {"low": 4, "expected": 4, "high": 4} and x["goal"]["accounts_needed_at_expected_rates"] == 300 and not x["goal"]["in_reach"]["high"], x["goal"]
assert x["channels"][0]["what_the_money_buys"]["meeting"] == {"expected": 10, "cost_each": 100}
assert x["channels"][0]["accounts_for_one_opp"] == 50 and x["money"]["cost_per_opp"]["expected"] == 250 and x["money"]["wins_to_pay_it_back"] == 1 and x["money"]["over_budget_by"] == 100, x["money"]
wk = x["channels"][0]["work"]
assert (wk["days_needed"], wk["days_there_are"], wk["fits"]) == (11, 10, False), wk   # 1-12 February: ten working days
assert wk["accounts_reachable_in_its_days"] == 181 and wk["accounts_reachable_from_today_to_the_goal_date"] == 381 and "unused_days_before_it_starts" not in wk, wk   # 10 x 20 / 1.1; 1 February - 1 March is 21 days: 21 x 20 / 1.1
pace = copy.deepcopy(P); pace["channels"][0]["past_pace"] = {"accounts": 130, "weeks": 13}
pw = c.plan(pace)
assert pw["channels"][0]["work"]["accounts_a_week"] == {"this_plan": 100, "last_time": 10, "accounts_at_last_time_s_pace": 20} and any("last time it was 10" in f for f in pw["flags"]), pw["channels"][0]["work"]   # 200 accounts in two weeks
late = c.plan(dict(copy.deepcopy(P), days_to_goal=14, lang="tr", calendar=[{"name": "x", "date": "2027-02-02", "owner": "B"}]))
assert late["channels"][0]["work"]["last_useful_day"] == "2027-02-15" and late["channels"][0]["work"]["accounts_reachable_from_today_to_the_goal_date"] == 200 and late["calendar"][0]["weekday"] == "Salı", late   # 11 days x 20 / 1.1
assert x["goal"]["per_100_accounts"]["expected"] == 2 and x["readable"]["wins_settle_by"] == "2027-03-14"
assert c.plan(dict(copy.deepcopy(P), deal=dict(P["deal"], cycle_from="opportunity")))["readable"]["wins_settle_by"] == "2027-03-31"
assert c.plan(dict(copy.deepcopy(P), today="2027-01-25"))["channels"][0]["work"]["unused_days_before_it_starts"] == 5
assert x["meetings"]["expected_and_high"] == [10, 10] and not x["meetings"]["fits"], x["meetings"]
assert any("A: opp" in n for n in x["notes"]) and any("over the budget" in f for f in x["flags"]) and any("out of reach" in f for f in x["flags"])
# two channels on the same 200 accounts: 1 - (1 - .02)(1 - .02) = 3.96%, so 7.92, not 8; on their own accounts: 8
two = copy.deepcopy(P); two["channels"].append(dict(copy.deepcopy(P["channels"][0]), name="B"))
assert c.plan(two)["goal"]["total"]["expected"] == 7.9 and "not added up" in " ".join(c.plan(two)["notes"])
assert c.plan(two)["meetings"]["expected_and_high"] == [19.5, 19.5]      # 200 x (1 - .95 x .95), not 20
two["channels"][1].pop("cost")
assert "cost_per_opp" not in c.plan(two)["money"] and c.plan(two)["money"]["cost_missing_for"] == ["B"]
two["channels"][1]["own_accounts"] = True
assert c.plan(two)["goal"]["total"]["expected"] == 8
# our own counts: 1 of 210 is thin; its 80% range by Wilson: centre .0086053, half-width .0071799, so 0.14% to 1.58%
one = copy.deepcopy(P); one["channels"][0]["steps"] = [{"to": "opp", "rate": {"k": 1, "n": 210, "status": "measured", "source": "webinar"}}]
o = c.plan(one)["channels"][0]
lo, hi = c.wilson(1, 210, 1.2816)
assert (round(100 * lo, 2), round(100 * hi, 2)) == (0.14, 1.58) and o["thin_counts"] == ["opp (1 of 210)"], (lo, hi)
nog = copy.deepcopy(P); nog["goal"] = {"stage": "opp"}
assert "in_reach" not in c.plan(nog)["goal"] and c.plan(nog)["goal"]["total"]["expected"] == 4 and not any("goal" in f for f in c.plan(nog)["flags"])
# refusals: no source, wrong last step, rates out of order
bad = copy.deepcopy(P); bad["channels"][0]["steps"][0]["rate"].pop("source"); bad["channels"][0]["steps"][-1]["to"] = "won"
assert len(c.plan(bad)["errors"]) == 2, c.plan(bad)
bad = copy.deepcopy(P); bad["channels"][0]["steps"][0]["rate"].update(low=0.3)
assert "low <= expected" in c.plan(bad)["errors"][0]
# dates: 10 March 2027 is Ramazan Bayramı; ten working days before Wednesday 24 March skip it (9-11 March): 5 March
ev = dict(copy.deepcopy(P), today="2027-01-05", event="2027-03-10", calendar=[])
assert any("Ramazan" in f for f in c.plan(ev)["flags"])
ev.update(event="2027-03-24", calendar=[{"name": "Invitation", "workdays_before_event": 10, "owner": "M"}, {"name": "Calls", "workdays_after_event": 1}, {"name": "Old", "date": "2027-01-04", "owner": "M"}])
k = {v["name"]: v for v in c.plan(ev)["calendar"]}
assert (k["Invitation"]["date"], k["Calls"]["date"], k["Calls"]["owner"], k["Old"]["problem"]) == ("2027-03-05", "2027-03-25", "nobody named", "in the past"), k
hd = c.plan(dict(copy.deepcopy(P), days_to_goal=21, goal={"stage": "opp", "count": 6, "by": "2027-03-31"}))
assert hd["channels"][0]["work"]["last_useful_day"] == "2027-03-08", hd["channels"][0]["work"]   # 10 March is a holiday
# a test: 10% against 15% needs 686 in each group (80% power, 5%)
assert c.sample(0.10, 0.15) == 686
assert "Ramazan" in c.plan(dict(copy.deepcopy(P), event="2027-02-17"))["event"]["note"] and "note" not in c.plan(dict(copy.deepcopy(P), event="2027-02-03"))["event"]   # Ramazan 8 February - 8 March 2027
assert any("meeting slots not checked" in n for n in c.plan(dict(copy.deepcopy(P), meeting_step="görüşme"))["notes"])
assert c.plan(dict(copy.deepcopy(P), test={"what": "x", "base_rate": 0.1, "accounts": 200}))["test"]["smallest_rate_that_could_be_seen"] > 0.2
t = c.plan(dict(copy.deepcopy(P), test={"what": "subject", "base_rate": 0.10, "hoped_rate": 0.15, "accounts": 200}))["test"]
assert not t["can_be_read"] and c.sample(0.10, t["smallest_rate_that_could_be_seen"]) <= 100

# names and domains
assert c.norm_name("GÖKSU ENERJİ A.Ş.") == c.norm_name("Göksu Enerji") == "goksu enerji" and c.norm_name("Yatırım San. ve Tic. Ltd. Şti.") == "yatirim"
assert c.norm_domain("https://www.Acme.example/tr") == c.norm_domain("info@acme.example") == "acme.example" and c.norm_domain("x@gmail.com") == ""
assert (c.number("1.250"), c.number("1,250"), c.number("12,5"), c.number("")) == (1250, 1250, 12.5, None)
# the fictional list: 148 rows, 96 usable; the reasons as they were planted
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(HERE, "files", "nirengi-")
    A = {"list": f + "hedef-liste.csv", "account": "firma", "domain": "alan_adi", "contact": "e_posta", "owner": "hesap_sahibi", "name": "n", "out": os.path.join(d, "a.csv"), "removed": os.path.join(d, "b.csv"), "holdout_pct": 10,
         "exclude": [{"file": f + "ret-listesi.csv", "reason": "opted out", "account": "firma", "domain": "alan_adi"}, {"file": f + "mevcut-musteriler.csv", "reason": "customer", "account": "musteri", "domain": "alan_adi"},
                     {"file": f + "acik-firsatlar.csv", "reason": "open deal", "account": "firma", "domain": "alan_adi", "only_if": {"column": "durum", "in": ["açık"]}}],
         "rules": [{"column": "calisan", "min": 250}, {"column": "sektor", "in": ["finans", "enerji"]}]}
    if os.path.exists(A["list"]):
        y = c.audience(A)
        why = y["removed_by_first_reason"]
        assert (y["rows"], y["clean_accounts"], y["removed_rows"], y["holdout_accounts"], y["campaign_accounts"]) == (148, 96, 52, 10, 86), y
        assert (why["opted out"], why["customer"], why["open deal"], why["calisan: outside (250-)"], why["duplicate"]) == (6, 10, 7, 12, 6) and sum(v for k, v in why.items() if k.startswith("sektor")) == 11, why
        assert y["clean_rows_with_a_general_mailbox"] == 96 and not any(r["firma"].isupper() for r in csv.DictReader(open(A["out"], encoding="utf-8-sig"))), y   # the duplicate written properly is kept
        assert y["same_first_word_as_opted_out"]["count"] == 19 and "group" in y["same_first_word_as_opted_out"]["note"], y["same_first_word_as_opted_out"]
        A2 = dict(A, lang="tr", add_columns=["kanal", "ilk_temas"], mark=[{"file": f + "acik-firsatlar.csv", "label": "kaybedilmiş fırsat", "account": "firma", "domain": "alan_adi", "only_if": {"column": "durum", "in": ["kaybedildi"]}}])
        y2 = c.audience(A2)
        assert y2["marked"] == {"kaybedilmiş fırsat": 4} and y2["clean_accounts"] == 96 and y2["removed_by_first_reason"]["tekrar"] == 6, y2
        rd = lambda: list(csv.DictReader(open(A["out"], encoding="utf-8-sig"), delimiter=";"))
        assert rd()[0]["ilk_temas"] == ""
        assert sum("önce bakın" in r["not"] for r in rd()) == 19
        assert sum("kaybedilmiş fırsat" in r["not"] for r in rd()) == 4
        c.audience(dict(A, order_by=[{"column": "sektor", "first": ["Enerji", "Finans"]}, {"column": "calisan", "desc": True}]))
        L = list(csv.DictReader(open(A["out"], encoding="utf-8-sig")))
        assert not any(r["note"] for r in L[:77]) and all(r["note"] for r in L[77:]), "19 rows to look at first come last"
        L = [(r["sektor"], int(r["calisan"])) for r in L[:77]]
        assert L[0][0] == "Enerji" and L[-1][0] == "Finans" and L[0][1] == max(v for s, v in L if s == "Enerji") and L == sorted(L, key=lambda v: (v[0] != "Enerji", -v[1])), L[:3]
        c.audience(A)
        g = [r["group"] for r in csv.DictReader(open(A["out"], encoding="utf-8-sig"))]
        assert g.count("holdout") == 10 and c.audience(A) == y and g == [r["group"] for r in csv.DictReader(open(A["out"], encoding="utf-8-sig"))]   # the same accounts every time
        assert "errors" in c.audience(dict(A, account="nope"))
        # the retro: two LinkedIn deals are older than the campaign; 4 of 120 against 1 of 58; holdout 1 of 60
        q = {"as_of": "2026-12-30", "goal_stage": "opp", "cycle_days": 60, "goal": 9, "costs": {"E-posta": 12000}, "plan": {"E-posta": {"reply": 0.3}},
             "accounts": {"file": os.path.join(HERE, "files", "kiyibulut-kampanya-hesaplari.csv"), "account": "firma", "channel": "kanal", "group": "grup", "holdout": "kontrol", "first_touch": "ilk_temas",
                          "stages": [["touched", "ilk_temas"], ["reply", "yanit"], ["meeting", "gorusme"], ["opp", "firsat_acilis"]], "amount": "firsat_tutari_try"}}
        z = c.results(q)
        w = {v["channel"]: v for v in z["channels"]}
        assert w["E-posta"]["counts"] == {"touched": 120, "reply": 14, "meeting": 8, "opp": 4} and w["E-posta"]["amount"] == 447000 and w["E-posta"]["cost_per_opp"] == 3000, w
        assert w["LinkedIn reklamı"]["counts"] == {"touched": 58, "reply": 3, "meeting": 2, "opp": 1} and w["LinkedIn reklamı"]["amount"] == 108000 and sum(v["amount"] for v in z["taken_out_already_moving"]) == 960000, w
        assert z["goal"] == {"planned": 9, "reached": 5, "with_those_already_moving": 7} and z["channels_compared"][0]["reading"].startswith("no difference")
        assert (z["holdout"]["campaign_pct"], z["holdout"]["holdout_pct"]) == (2.8, 1.7) and "cannot be shown" in z["holdout"]["reading"]
        assert (z["maturity"]["cycle_ends_on"], z["maturity"]["read_again_on"], z["maturity"]["days_since"]) == ("2027-01-01", "2027-01-04", 58)   # 1 January is a holiday, then a weekend
        assert z["maturity"]["by_channel"] == {"E-posta": "2027-01-01", "LinkedIn reklamı": "2026-12-25"} and z["holdout"]["holdout_range_pct"][1] == 8.9, z["maturity"]
        # a holdout account whose deal is older than the campaign leaves the comparison too: 0 of 59
        rows = list(csv.DictReader(open(q["accounts"]["file"], encoding="utf-8")))
        for v in rows:
            if v["grup"] == "kontrol" and v["firsat_acilis"]:
                v["firsat_acilis"] = "2026-09-01"
        alt = os.path.join(d, "alt.csv")
        with open(alt, "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, rows[0].keys()); wr.writeheader(); wr.writerows(rows)
        za = c.results(dict(q, accounts=dict(q["accounts"], file=alt)))
        assert (za["holdout"]["accounts"], za["holdout"]["opp"]) == (59, 0) and any("holdout accounts had" in v for v in za["flags"]), za["holdout"]
        assert "the_plan_s_own_rates_gave" not in z["goal"] and any("balance_by" in n for n in z["notes"])
        # the plan's own rates: 120 x .1 x .5 x .5 = 3, 60 x .15 x .6 x .5 = 2.7 (the plan had 60 accounts, old deals included): 5.7 against a goal of 9
        q2 = dict(q, plan={"E-posta": {"reply": 0.1, "meeting": 0.5, "opp": 0.5}, "LinkedIn reklamı": {"reply": 0.15, "meeting": 0.6, "opp": 0.5}}, changes=[{"date": "2026-10-26", "what": "subject"}, {"date": "2026-10-26", "what": "form"}], balance_by=["kanal"])
        z2 = c.results(q2)
        assert z2["goal"]["the_plan_s_own_rates_gave"] == 5.7 and any("never in the plan" in f for f in z2["flags"]), z2["goal"]
        em = next(v for v in z2["before_and_after_a_change"] if v["channel"] == "E-posta")
        assert em["before"]["touched"] == em["after"]["touched"] == 60 and em["before"]["reply"] + em["after"]["reply"] == 14 and any("several things changed" in n for n in z2["notes"]), em
        # 3 of 58 against 15%: the 95% range ends at 14.1%, one more reply and it would not
        li = next(v for v in z2["channels"] if v["channel"] == "LinkedIn reklamı")["steps"][0]
        assert li["against_plan"] == "below plan" and "fragile" in li, li
        assert li["if_the_old_deals_accounts_are_counted"] == {"count": 5, "of": 60, "rate_pct": 8.3} and "counting them changes" in li["fragile"], li
        assert z2["groups_alike"]["kanal"]["holdout"] == {"": 60}
        # broke at: 14 of 120 replied where the plan said 30% (36): 4 x (36 / 14 - 1) = 6.3 results
        assert w["E-posta"]["broke_at"] == {"step": "reply", "results_it_cost": 6.3}, w["E-posta"]["broke_at"]
# difference of two rates (Newcombe 1998, method 10): 56/70 against 48/80 is 20 points, 5.2 to 33.4
assert c.diff(56, 70, 48, 80) == (20.0, 5.2, 33.4), c.diff(56, 70, 48, 80)
print("campaign self-test OK")
