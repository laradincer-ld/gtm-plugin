# The model

## Contents
1. Input fields
2. Benefit types
3. Scenarios
4. TCO
5. Executive summary layout
6. Reading the output
7. Comparing options

## 1. Input fields

One JSON file. Amounts are per month unless the field says one-off; months count from 1 (the first month of the contract).

| Field | Meaning |
| --- | --- |
| `currency` | One currency per model file; an option billed in two currencies is two files (see 7) |
| `months` | Period, usually the contract term (36 for three years) |
| `annual_discount_rate` | For NPV; 0 when the buyer gives none (say so) |
| `first_term_months` | Optional: the length of the first contract when it is shorter than the period; the output then gives the position at its end |
| `investment[]` | `name`, `monthly` (+ `from_month`, `to_month`) or `one_off` (+ `month`), `source`, `status` (`agreed` when signed, `quoted`, `estimated` when it is our sizing) |
| `current_costs[]` | `name`, `monthly`, `replaced_from_month` (null if it continues), `status`, `source` |
| `benefits[]` | `name`, either `monthly` or `people` × `hours_per_person_month` × `value_per_hour` × `improvement`; `from_month`, `ramp_months`, `status`, `source`; for something that happens once a year (a campaign night, a licence audit) `yearly` with `first_month`, the model month it first falls in, instead of a monthly average; optional `kind` (`revenue`) and `margin` (the buyer's gross margin, 0-1, with its source in `source`) |
| `scenarios` | Optional weights by status; the defaults are below |

`python3 scripts/roi_model.py --example` prints a filled example.

## 2. Benefit types

- **Avoided cost:** a current cost that stops (a licence, maintenance, a server). Cash; enters TCO through `current_costs` with `replaced_from_month`.
- **Time:** hours saved × the value of an hour. The value of an hour comes from the buyer (salary cost or a rate they use), never from us. Not cash unless the buyer will reduce cost because of it; the summary says which.
- **Incident or risk:** cost of an outage or a penalty × how often it happens × the reduction. Labelled as an expected value.
- **Revenue:** more orders, faster launches. Only when the buyer gives the figure; usually estimated. Mark it `kind: revenue` and multiply by the buyer's gross margin (`margin`); without a margin the script warns, and the summary labels payback as revenue payback.
- **Ramp:** benefits rarely start at full on day one; use `ramp_months` (adoption, migration).

## 3. Scenarios

| Case | verified | customer-stated | estimated |
| --- | --- | --- | --- |
| conservative | 100% | 50% | 0% |
| expected | 100% | 100% | 50% |
| optimistic | 100% | 100% | 100% |

Other weights are allowed when the user asks, written into the JSON and stated in the summary.

## 4. TCO

Status quo: every current cost for the period. Proposal: the investment plus current costs until they stop. Time, risk and revenue benefits are not in TCO; they are in ROI. A buyer who asks "what will we spend" gets TCO; one who asks "is it worth it" gets ROI. Show both, never merged.

## 5. Executive summary layout

1. One sentence: the decision and the return in the conservative case ("A 3-year Workspace move for 120 users pays back in month 9 in the conservative case").
2. The problem today, in the buyer's words, with the cost of doing nothing.
3. The investment (one-off and monthly), from the proposal or the dated price list.
4. Three cases in one small table: total benefit, net, ROI, payback month.
5. What carries the case: the two or three inputs the sensitivity check names, their status, how to confirm them.
6. The decision asked for and the next step, with its date (the one already agreed in discovery, if there is one).

Also in the summary, because finance will find them anyway:
- **What would shrink the main benefit** (part of the lost orders came back later), with the result at half of it.
- **What the buyer asked for and this price does not include** (a report, a test, training), in one line.
- No sentence that reads as a guarantee when quoted alone: "the move is expected to prevent it (our assumption)", not "it will not happen after the move".
- Our internal question numbers (Q1…) stay out of customer files; those number their own questions, and each question says truthfully whether its answer changes the result.
- In a spreadsheet, the exchange rate and the inputs sit in cells and the totals are formulas over them, checked against the script's output.

## 6. Reading the output

- `payback_month` null: the case does not pay back within the period in that scenario.
- `break_even_benefit_factor` 0.6: 60% of the scenario's benefits cover the investment.
- `extra_monthly_benefit_to_break_even` 31,667: the scenario needs that much more benefit every month of the period to reach net 0; quote this, never a hand-worked figure.
- `sensitivity_expected`: the row with the largest change in payback is the input to verify first.
- `warning`: every benefit is an estimate; the conservative case counts none.
- `at_first_term_end`: where the case stands when the first contract ends. If payback comes later, say so to the user; it goes in the summary only as the plain month.
- `investment_note`: our own sizing counts in full in every case; run again with the signed amounts.

## 7. Comparing options

When the buyer weighs several ways to solve the same problem (renew the servers, move them to colocation, move to the cloud), write one model per option, and one per currency inside an option, over the same months. Then a spec file:

```json
{"months": 36, "options": [
  {"name": "Renewal", "parts": ["renewal.json"]},
  {"name": "Colocation", "parts": ["colocation.json"]},
  {"name": "Cloud", "parts": ["cloud-usd.json", "cloud-try.json"]}]}
```

`python3 scripts/roi_model.py compare spec.json` returns for each option the cash cost (investment plus current costs until they stop) per currency and per year, the ranking of the one-currency options, and for each two-currency option the break-even exchange rate against each one-currency option: the average rate below which it costs less. No rate is ever assumed; the summary gives the break-even rate and asks for the buyer's budget rate. Benefits that differ between options (time saved, risk) are compared with each option's own `roi_model.py` run, never added into the cash comparison.
