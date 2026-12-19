# Data checks and traps

Read at Step 1. Each check either changes the data (a fix you state) or the reading (a caveat you state). List both in the report's appendix.

## Contents
1. Column mapping
2. Outcome and period
3. Duplicates, gaps, currencies
4. Fields that leak the outcome
5. Group size and intervals
6. Segment mix (Simpson's paradox)
7. Personal data
8. What the script reads

## 1. Column mapping

| Job | Needs | Often called |
| --- | --- | --- |
| A | deal ID, outcome or stage, close date, the ICP's dimensions (sector, employees or size band, region), source, product, partner | Opportunity ID, Stage, Close Date, Industry, Employees, Lead Source, Product Family, Partner Account |
| B | outcome, amount, currency, created and closed dates, segment | Amount, Currency, Created Date, Close Date |
| C | touches: account, campaign, date · deals: account, amount, currency, close date · costs: campaign, cost | Campaign Member, Campaign Name, First Responded Date, Actual Cost |

A field that does not exist is not built from other fields by guesswork. Say which question cannot be answered without it.

## 2. Outcome and period

- Won, lost and open come from the context's stage list. Values such as "Closed - No Decision", "Disqualified", "Duplicate" or "Hold" are decided once and stated: usually disqualified and duplicates leave the data, no-decision counts as lost, Hold stays open.
- One period, stated with dates. If the sales process, the ICP, the price list or the team changed inside it, split before and after; a pooled rate describes neither.
- Deals deleted from the CRM are missing from any export; a team that deletes lost deals shows an inflated win rate. Ask once if the rate looks implausibly high.

## 3. Duplicates, gaps, currencies

- Duplicates: same deal ID, or same account, amount and close date. Keep one, say how many were removed.
- Rows missing the outcome, the date or the amount are left out of the calculations that need them, and counted.
- Several currencies: compute per currency. A single total needs a stated rate and date from the user; never a rate from memory.
- Amount fields: check whether they are one-off, monthly or annual (ARR, MRR, total contract value) before comparing deal sizes.

## 4. Fields that leak the outcome

A field filled in during or after the deal describes the outcome; using it to explain wins is circular. Typical: discount given, proposal sent, number of meetings or activities, stage duration, last activity date, loss reason, "competitor" filled only on lost deals, forecast category, close date itself. Pass them to `model --leaky`; keep them out of Job A's breakdowns except as a labelled description of lost deals.

## 5. Group size and intervals

- Every rate comes with n and its Wilson interval (the script computes it). A group under the minimum size (Eşikler, default 10) is shown but marked, and no conclusion rests on it.
- "Different from average" means the group's interval excludes the base rate. Overlapping intervals between two groups do not prove they are the same; they mean the data cannot tell them apart.
- Many breakdowns produce some extreme groups by chance. Prefer the dimensions the ICP already names; a surprise in a dimension nobody asked about is a hypothesis to watch, not a change.

## 6. Segment mix (Simpson's paradox)

A dimension can look strong only because it travels with another: partner deals may win more because partners bring larger manufacturers. For the headline finding, break it down by the one other dimension most likely to explain it. Report whether the effect holds inside each group.

## 7. Personal data

The analysis works on accounts and deals. Drop names, e-mail addresses and phone numbers at intake; do not quote a contact's name in the report. Account names appear only where the user's context allows (internal report: usually fine; anything for a partner or customer: no account names unless the proof permissions allow).

## 8. What the script reads

- CSV with comma, semicolon or tab; UTF-8. Excel files: save as CSV first or read them with a spreadsheet tool and write CSV.
- Numbers: `1.234,56`, `1,234.56`, `₺12.500`, `$1,200`. A single separator followed by exactly three digits is a thousands separator.
- Dates: `2026-03-05`, `05.03.2026`, `05/03/2026`, and with time.
- Every command prints JSON with the formula; copy figures from it into the report.
