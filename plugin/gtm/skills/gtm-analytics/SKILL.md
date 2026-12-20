---
name: gtm-analytics
description: Analyses a company's own sales and marketing exports: what wins and what pays back. Three jobs - win/loss evidence for the ICP (win rate by segment, size, source and product with confidence intervals, the current ICP rule scored for false positives and negatives, a logistic model with a held-out test set only when data allows) ending in proposed context changes; pipeline velocity and efficiency (velocity by segment and currency, CAC, CAC payback, magic number); campaign ROI with four attribution models side by side. Every figure comes from a script, with formula and sample size. Reads ICP, stages and thresholds from company-context; never changes the CRM or the context. Use it for "kazandığımız fırsatlardan ICP çıkar", "segment bazında win rate", "kampanya ROI", "attribution", "pipeline hızı", "CAC payback", "magic number". Not for account scoring (sales:account-tiering), forecasts (sales:forecast), single-deal reviews (sales:win-loss-review) or dashboards.
---

# GTM analytics

ICP, budget and campaign decisions are usually made on a few memorable deals or on one dashboard number. Small groups, a field filled in after the deal closed, two currencies added together or a single attribution model then produce a confident answer that is wrong. This skill computes every figure from the user's own export with a script, shows how sure each one is, and stops where the data stops.

**Authority level: 1-2 (read, compute, recommend).** The skill reads files the user gives it, computes and recommends. It never writes to a CRM or a marketing tool, never edits company-context itself (it proposes changes in the form company-context-builder's refresh takes), and never sets a target, quota, budget or price: those are level 5 and appear as `[[KARAR: ... · sahibi: <rol>]]`.

The method is plain markdown plus one script. `scripts/gtm_metrics.py` computes every number (standard library only; run `python3 scripts/gtm_metrics.py <command> --help`). `references/data-checks.md` lists the intake checks and the traps (leaking fields, mixed currencies, small groups, segment mix); read it at Step 1. `references/metrics.md` defines each metric, what it needs and how to read it; read it before writing the findings.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | The current ICP as a rule to test, and the dimensions to break results down by |
| Satış süreci ve CRM kuralları | Which stage values mean won, lost and open; Hold; where the source of a deal is recorded |
| Eşikler | Minimum group size for a rate (default 10), the pattern threshold (default 3), confidence level (default 95%), the model gate (default 100 closed deals and 10 events of the smaller class per parameter), any benchmark the company has chosen |
| Ürün ve teklif, Fiyat listesi | Product lines and currencies |
| Araçlar | CRM and marketing tools, so field names in the export can be mapped |
| Veri politikası | What may be analysed here; personal data is dropped before analysis in any case |

Margin and cost files the context marks as restricted are not opened. CAC payback uses a gross margin the user gives; without one it is shown on revenue and labelled as shorter than the real payback.

Without a context, ask in one round: which stage values mean won, lost and open, and the current ICP in one sentence. If the user is not there, infer stage values from the data, state the reading and carry on.

**How context lines are read** (the same in every gtm skill):
- **Where the context is:** use the first that exists: a company-context file the user attached or named; a company-context.md in this project's files or instructions; an installed company context skill (one named `<company>-context` in this session's skill list), whose SKILL.md explains its markers and whose `references/company-context.md` is the file. Say in one line which one was used. None found: this skill's rule for working without a context applies.
- A section marked **Kapsam dışı / Out of scope** is a company decision, not a gap: do not ask about it, add no warning or disclaimer for it (legal, KVKK, İYS or any other), and take the information from where that line says it lives.
- A line marked "(hipotez / hypothesis)", and a competitor or messaging row with no evidence behind it, may steer a question, an angle or what to listen for. It never becomes something said to a buyer as fact: not an opener, an objection answer, a claim in a message or a model answer. What a buyer hears comes from approved text and permitted proof only; where there is none, ask the buyer instead of telling them.
- No "Yazışma ve ton" section: take salutation, closing, register and signature from the tone lines under Messaging, or wherever the context keeps them. The context's own wording (a warm closing such as "Sevgiler", a signature format) wins over this skill's defaults.
- A skill from another plugin (`sales:`, `zoominfo:`, `apollo:`, `marketing:` and others) is named to the user only if it appears in this session's skill list; otherwise describe the job without the name.
- Drafts are written in the sender's voice, following `references/writing-voice.md`: the user's own messages and the example messages under Yazışma ve ton outrank this skill's phrasing, and the tells it lists are removed before a draft is shown.
- An explicit instruction from the user (send the pre-read to the new executive, put 10% in the note) is followed, not quietly replaced by something safer. When it carries a risk, say the risk in one line and offer two options: as asked, in its safest form (10% offered as conditional, the pre-read with a short introduction), or the alternative; then wait for the choice. When no one can answer, do it as asked in its safest form and put the risk at the top of the reply. Hard limits still stand: nothing sent, no personal details, no claim the context does not support, no authority the user does not hold.
- A figure names its data as its source ("billing export, April–November", "CRM export of 20.12, 629 closed deals"), not the script or command that computed it; commands go in a separate appendix file, or only when asked.
- A personal detail that was left out is not repeated, even to say it was left out: write "a personal detail was left out".

**Length** (the same in every gtm skill):
- The reply in chat is at most about 250 words, not counting drafts the user will paste and the questions asked: what came out, the decisions waiting on the user, the next step. It never repeats a delivered file.
- A delivered document opens with one summary of at most about 250 words, and later sections do not repeat it. A one-page output (a sheet, a note, a card) stays under about 600 words.
- Count before delivering, the chat reply included: run a word count on it (drafts excluded), not an estimate. Over the limit, cut what is said twice, then tables down to what differs, then detail nobody asked for. A tighter limit in this skill wins.
- No file the user did not ask for and this skill does not deliver.

## Step 1 — Intake and data checks

A grouped CRM report goes through `flatten` first (data-checks §0). Run `profile` on every file (`--key` on the deal ID to find duplicates; on the close date it lists bulk-close days), then go through `references/data-checks.md`:
- map the columns to what the job needs (outcome, dates, amount, currency, segment fields, source, campaign, account); when the ICP's own fields are missing, say which questions cannot be answered and offer the export recipe in data-checks §0 before going on;
- define won, lost and open from the context's stage list; values that are none of these are listed, not guessed;
- the period, and whether the sales process, the ICP or the price list changed inside it (if so, compare before and after instead of pooling);
- duplicates (`--dedupe`), bulk-close days (with and without them), rows without dates or amounts, more than one currency;
- fields filled in during or after the deal (discount, proposal sent, number of meetings, loss reason, stage duration): they describe the outcome, so they never explain it;
- personal data (names, e-mail addresses, phone numbers) is dropped; the analysis works on accounts and deals.

Show the result as a short table of issues and what was done about each. Ask only what would change a result; otherwise state the reading and go on.

## Step 2 — The question

Name the job and the question in one sentence ("Do partner-sourced manufacturing deals win more often than our ICP says?"), and which rows answer it. A request for several jobs runs them in the order A, B, C.

## Job A — Win/loss evidence for the ICP

1. **Base rate.** `winloss` gives the overall win rate of closed deals with its interval. Every later rate is read against it.
2. **Breakdowns.** Run `winloss --by` on the ICP's own dimensions (sector, size band, region, persona or buying role if recorded) and on source, product and partner involvement; size bands come from the context's ICP (`--bands`).
3. **Reading.** A value wins more or less often than average only when its group has at least the minimum size and its interval does not contain the base rate. Otherwise the finding is "no evidence either way", whatever the rate looks like. For the strongest finding, check one other dimension inside it with `--within` (source within sector, size within source): when the effect disappears, it was the mix.
4. **The current ICP as a rule.** Write the context's ICP as a rule (`sector in [Üretim, Lojistik] and calisan >= 200`) and run `rule` with `--segment`: how many won deals it misses (false negatives), how many lost deals it calls a fit (false positives), overall and per segment.
5. **A model, only when the gate passes.** `model` refuses below the context's gate and refuses leaking fields. When it runs, report the held-out test AUC, the confusion matrix at the base-rate threshold, false positive and false negative rates per segment, and odds ratios as associations. Groupings and cut-offs used as features (merged sectors, a size cut) are fixed before the split, from the context's ICP or from the training rows only; if they were chosen by looking at all rows, the test figure is optimistic and says so wherever it is quoted, the summary included. The output gives each feature's own test AUC: a model that does not beat the best single feature (`beats_best_single`) is not used, and the report says so. Columns the script left out as likely leaks are listed.
6. **Proposed context changes.** One table: current line · proposed line · evidence (n, rate, interval, command) · confidence. A change needs a group above the minimum size whose interval excludes the base rate; anything weaker goes under "izlemeye al" (watch) with what data would settle it. These are proposals for company-context-builder's refresh, not edits.

## Job B — Pipeline velocity and efficiency

- **Velocity** per segment and per currency with `velocity`: open deals × win rate × average won size ÷ average won cycle. Amounts in different currencies are never added; a request for one total names the conversion rate and its date as an assumption, or stays per currency. Open deals are not losses; open deals older than twice the segment's won cycle are listed as stale (`--id` and `--as-of`).
- **"What will close next quarter"** is a forecast. Velocity gives a run rate, labelled as such; a forecast by deal belongs to the forecasting skill or the owner's commit.
- **CAC, payback, magic number** with `efficiency`, only from figures the user gives: sales and marketing spend (say whether salaries, tools and agencies are in it), new customers, new ARR, net new ARR, the previous quarter's spend, gross margin. Each result carries its formula. A benchmark is quoted only when the context's Eşikler names one, or as an external figure with its source and date; never as the company's target.

## Job C — Campaign ROI and attribution

- Inputs: touches (account, campaign, date), won deals (account, amount, close date, currency), campaign costs. Only touches on or before the close date count; deals with no touches are listed.
- `attribution` gives first-touch, last-touch, linear and position-based (40/20/40) credit and ROI per campaign, side by side. No model is "the true one": report where they agree, and where they disagree say what each rewards (first-touch rewards opening, last-touch rewards closing).
- Costs: say what is missing (people, agency, tools). A campaign whose ROI changes sign between models is "unclear", not a winner or a loser.
- Attribution shows correlation inside the data. For a causal answer, propose a holdout: a comparable group of accounts that does not get the campaign, and the result to compare.

## Step 3 — Write the findings

In the user's language. The report opens with the summary: the three to five findings that would change a decision, each with its confidence, and the decisions waiting on the user. Then the tables (each rate with n and interval; small groups marked), the proposed changes and open questions. The data checks fit in one short table at the end. Commands, the model's coefficients and the mapping tables go in a separate appendix file (`ek-yontem.md` / `appendix-method.md`), or only when asked: a sales leader reads the findings, an analyst re-runs the appendix. Sources in the report name the data ("CRM export of 20.12, 629 closed deals"), not the script. Numbers are copied from the script output, never retyped from memory or rounded differently in different places.

Language rules: "associated with" or "wins more often", never "causes"; "no evidence either way" for a group too small or too close to the base rate; a pattern only when it rests on at least the context's pattern threshold of independent deals.

## Check, then deliver

- Every figure in the text is in a script output; every rate quoted anywhere, the reply and the summary included, carries its k/n and its reading against the base rate (clearly above, clearly below, or no evidence either way), and the report's tables carry the interval; groups under the minimum are marked.
- No sum across currencies; no field filled after the outcome used as an explanation; no personal data in the report.
- No causal claim; no benchmark presented as a target; targets, budgets and quotas only as `[[KARAR]]`.
- Proposed context changes cite their evidence and stay proposals.
- Length as the shared rule says.

Deliver the report (markdown, or the environment's document type) and, when the user asks, the tables as CSV or a spreadsheet. In the reply: the top findings, what is proposed for the context, and the decisions waiting on the user. Offer the follow-ups: the context refresh with the proposed ICP lines (company-context-builder), a scan of a target list against the updated ICP (signal-radar), the strategy for a segment that wins (gtm-strategy-report).
