# Data checks and traps

Read at Step 1. Each check either changes the data (a fix you state) or the reading (a caveat you state). List both in the report's appendix.

## Contents
0. Getting a usable export
1. Column mapping
2. Outcome and period
3. Duplicates, gaps, currencies
4. Fields that leak the outcome
5. Group size and intervals
6. Segment mix (Simpson's paradox)
7. Personal data
8. What the script reads

## 0. Getting a usable export

- **Ask for a tabular report.** A grouped or summary CRM report (Salesforce "Summary" or "Matrix") puts the header lower down, adds subtotal rows and writes a grouped value such as Stage or Owner only on a group's first row. Ask for the same report in tabular format; when only the grouped file exists, run `flatten` (it finds the header row, drops subtotal and footer rows, fills grouped columns down) and compare a few groups with the original before going on.
- **Export recipe (Salesforce opportunities).** One row per opportunity with: Opportunity ID, Account Name (or Account ID), Stage, Close Date, Created Date, Amount and its currency (or Amount (converted) and the org's corporate currency), Type or Revenue Type (new, expansion, renewal), Lead Source, Product Family or Product Line, Industry, Employees or a size band (Business Size Type), Region or Billing Country, Owner, Partner Account if partners are tracked, Loss Reason (description only, never an explanation). Job A cannot test an ICP without the ICP's own fields (sector, size, region); when they are missing, say which question cannot be answered and offer this list for a new export before running anything else.

## 1. Column mapping

| Job | Needs | Often called |
| --- | --- | --- |
| A | deal ID, outcome or stage, close date, the ICP's dimensions (sector, employees or size band, region), source, product, partner | Opportunity ID, Stage, Close Date, Industry, Employees, Lead Source, Product Family, Partner Account |
| B | outcome, amount, currency, created and closed dates, segment | Amount, Currency, Created Date, Close Date |
| C | touches: account, campaign, date · deals: account, amount, currency, close date · costs: campaign, cost | Campaign Member, Campaign Name, First Responded Date, Actual Cost |

A field that does not exist is not built from other fields by guesswork. Say which question cannot be answered without it.

One exception, stated in the report: a field written inside another in a fixed way (the product line in the opportunity name, "Kıyı - GWS 120"). Use the real field when it exists (Revenue Type, Product Family). Otherwise map it with `map --from <column> --to <new column> --rules 'gcp=GCP,workspace=Workspace'`, with the keyword table written before looking at results; the output's table and unmatched count go in the appendix, and unmatched rows stay their own group, never a guess.

## 2. Outcome and period

- Won, lost and open come from the context's stage list. Values such as "Closed - No Decision", "Disqualified", "Duplicate" or "Hold" are decided once and stated: usually disqualified and duplicates leave the data, no-decision counts as lost, Hold stays open.
- One period, stated with dates. If the sales process, the ICP, the price list or the team changed inside it, split before and after; a pooled rate describes neither.
- Deals deleted from the CRM are missing from any export; a team that deletes lost deals shows an inflated win rate. Ask once if the rate looks implausibly high.
- **Bulk closes.** Many deals closed lost on the same day or few days are usually a pipeline clean-up, not lost sales. `profile` lists spike days on a date column (`--outcome` and `--lost` show how many were lost). Report the win rate with and without them (`--exclude 'Close Date=2026-06-30'`), and say which one the findings use.

## 3. Duplicates, gaps, currencies

- Duplicates: same deal ID, or same account, amount and close date. `profile --key` finds them; `--dedupe <ID column>` (or `--dedupe` alone for identical rows) drops them in `winloss`, `rule`, `model` and `velocity` and reports how many.
- IDs: `profile` marks a column whose values are all different as `looks_like_id`; an ID such as D0001 is text, never a number.
- Rows missing the outcome, the date or the amount are left out of the calculations that need them, and counted.
- Several currencies: compute per currency. A single total needs a stated rate and date from the user; never a rate from memory.
- A converted amount column (Salesforce "Amount (converted)") is one currency, but the export does not say which: ask, or take it from the context, and write it in the report.
- Amount fields: check whether they are one-off, monthly or annual (ARR, MRR, total contract value) before comparing deal sizes.

## 4. Fields that leak the outcome

A field filled in during or after the deal describes the outcome; using it to explain wins is circular. Typical: discount given, proposal sent, number of meetings or activities, stage duration, last activity date, loss reason, "competitor" filled only on lost deals, forecast category, close date itself, and any field required only from a certain stage (an amount required from Proposal onwards is empty on deals lost earlier, so "amount empty" predicts a loss). Pass known ones to `model --leaky`. The script also catches the rest: a column filled far more often in one outcome than the other is flagged in `winloss` and left out of `model` (`--keep` overrides, with a reason in the report). Keep them out of Job A's breakdowns except as a labelled description of lost deals.

## 5. Group size and intervals

- Every rate comes with n and its Wilson interval (the script computes it). A group under the minimum size (Eşikler, default 10) is shown but marked, and no conclusion rests on it.
- "Different from average" means the group's interval excludes the base rate. Overlapping intervals between two groups do not prove they are the same; they mean the data cannot tell them apart.
- Many breakdowns produce some extreme groups by chance. Prefer the dimensions the ICP already names; a surprise in a dimension nobody asked about is a hypothesis to watch, not a change.

## 6. Segment mix (Simpson's paradox)

A dimension can look strong only because it travels with another: partner deals may win more because partners bring larger manufacturers. For the headline finding, break it down by the one other dimension most likely to explain it: `winloss --by <finding> --within <other>` repeats the table inside each group against that group's own rate. Report whether the effect holds inside each group.

## 7. Personal data

The analysis works on accounts and deals. Drop names, e-mail addresses and phone numbers at intake; do not quote a contact's name in the report. Account names appear only where the user's context allows (internal report: usually fine; anything for a partner or customer: no account names unless the proof permissions allow).

## 8. What the script reads

- CSV with comma, semicolon or tab; UTF-8. Excel files: `flatten` reads .xlsx (with openpyxl installed) and writes a flat CSV; otherwise save as CSV first.
- Numbers: `1.234,56`, `1,234.56`, `₺12.500`, `$1,200`. A single separator followed by exactly three digits is a thousands separator.
- Dates: `2026-03-05`, `05.03.2026`, `05/03/2026`, and with time.
- Every command prints JSON with the formula; copy figures from it into the report.
