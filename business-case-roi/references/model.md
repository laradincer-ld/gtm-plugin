# The model

## Contents
1. Input fields
2. Benefit types
3. Scenarios
4. TCO
5. Executive summary layout
6. Reading the output

## 1. Input fields

One JSON file. Amounts are per month unless the field says one-off; months count from 1 (the first month of the contract).

| Field | Meaning |
| --- | --- |
| `currency` | One currency for the whole model |
| `months` | Period, usually the contract term (36 for three years) |
| `annual_discount_rate` | For NPV; 0 when the buyer gives none (say so) |
| `investment[]` | `name`, `monthly` (+ `from_month`, `to_month`) or `one_off` (+ `month`), `source` |
| `current_costs[]` | `name`, `monthly`, `replaced_from_month` (null if it continues), `status`, `source` |
| `benefits[]` | `name`, either `monthly` or `people` × `hours_per_person_month` × `value_per_hour` × `improvement`; `from_month`, `ramp_months`, `status`, `source` |
| `scenarios` | Optional weights by status; the defaults are below |

`python3 scripts/roi_model.py --example` prints a filled example.

## 2. Benefit types

- **Avoided cost:** a current cost that stops (a licence, maintenance, a server). Cash; enters TCO through `current_costs` with `replaced_from_month`.
- **Time:** hours saved × the value of an hour. The value of an hour comes from the buyer (salary cost or a rate they use), never from us. Not cash unless the buyer will reduce cost because of it; the summary says which.
- **Incident or risk:** cost of an outage or a penalty × how often it happens × the reduction. Labelled as an expected value.
- **Revenue:** more orders, faster launches. Only when the buyer gives the figure; usually estimated.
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
6. The decision asked for and the next step.

## 6. Reading the output

- `payback_month` null: the case does not pay back within the period in that scenario.
- `break_even_benefit_factor` 0.6: 60% of the scenario's benefits cover the investment.
- `sensitivity_expected`: the row with the largest change in payback is the input to verify first.
- `warning`: every benefit is an estimate; the conservative case counts none.
