# Outcome-based deals

## 1. The five areas

| Area | Defined means | Ask |
| --- | --- | --- |
| **Outcome** | One measure, its data source, who reads it, the baseline with its period, and how it is corrected when the business grows or shrinks (`baseline` with its growth in the model shows what the total bill alone would say) | "If this works, which number on which report changes? What was it in the last three months? What else moves it?" |
| **Attribution** | A written rule for what counts as ours when others act too | "What are you also planning in this period that would move it?" |
| **Cost** | What the work costs us if nothing happens, from the person who knows; the cost of measuring too, or a note that it is not in | Our own people: days, licences, the cost of measuring |
| **Customer value** | What the change is worth to the customer in their figures, and who there confirms it | "What is one point of this worth to you a year? Who in finance would sign that number?" |
| **Contract structure** | Fixed part, variable part, cap, floor, period, measuring party, dispute rule, early exit, what happens to results that come later | "Who measures, when, and what do we do if we read it differently?" |

"Partly" means there is an answer that one side has not confirmed. It counts as open.

## 2. Structure

- **A fixed part that covers our cost** is the normal starting point. Without one, we lend the customer the project; say so.
- **Variable part** on the value attributed to us, not on the whole change.
- **Cap** so the customer can budget; **floor** so we are paid for work done. Each has a reason that can be said aloud.
- **Period with an end.** Savings are counted for a set number of months, not for ever.
- **Correct for volume:** cost per unit (per query, per order, per user), not the total bill, when the business is moving.
- **What the customer controls** (its own clean-up, a price change by the vendor, closing a branch) is listed as not ours.

## 3. When it is a bad idea

- The result depends mostly on what the customer does.
- The measure can be changed by either side without the other noticing.
- We earn from the thing we are paid to reduce (we resell the consumption we are asked to cut): the conflict is shown to the user, put in the model as `side_effect_pct_of_value`, and the customer hears it from us.
- The value cannot be confirmed by the customer's own finance people.
- The work is small: measuring costs more than it brings.

Then offer a fixed price, or a fixed price with a modest bonus on one measure that is already reported.

## 4. The customer's questions

Their own page opens with one line: the questions are to understand, no offer has been made. While an area is open it asks only what settles that area. Structure is asked, not proposed ("How would you want us both to handle a month we read differently?"); no cap, period or percentage of ours is in it. What we already know from our own files is not asked as if we did not; what we have only assumed is asked, not told. A vendor's price change known only from an internal announcement is first confirmed as public; until then the question is neutral ("which price changes do you expect this year?").

## 5. Next to what the customer proposed

Any share, cap or fixed amount we try is our own trial figure: the page says so, and it is not a price. A structure with a share always has a cap in it. The least we could accept is not where we open.

The page compares our recommendation with the customer's own idea case by case: what they pay in each, and what they pay if nothing happens. If ours costs them more in the likely case, say so to the user, with the reason the customer would accept it. A fixed price is tested the same way (`we_earn_when`): a price that covers the cost can still lose money when we resell what we cut.

## 6. Reading the output

- `if_nothing_happens`: what each side loses in the worst case. If the user would not accept this line, the deal is wrong whatever the expected case says.
- `break_even_value`, `we_earn_when`: the results at which we earn. Compare them with the poor case, not the expected one. When we earn only up to a point, the more we succeed the more we lose: that needs a different deal, not a higher cap.
- `side_effect_pct_of_value`: on the whole result by default; `side_effect_on: attributed` when part of the change would have happened without us.
- `total_bill_against_old_level`: positive means the bill rose although we saved. A customer who looks at the total will say nothing was saved.
- `under_margin_floor`: the fee against our cost and the floor, case by case, with what we lose elsewhere counted as well. A fixed price can pass on the fee and still fail here.
  Say which reading the page uses (on the fee alone, or after what we lose elsewhere), give both when they fall on different sides of the floor, and hold the stop line to the same test.
- `fixed_price_that_holds_the_floor`: the least a plain fixed price has to be, case by case. The cost-plus-floor minimum is only right when nothing happens; when we resell what we cut, take the figure of the expected case or better.
- `growth_pct_per_month` in the baseline is how the bill itself would move without us. When the bill grows more slowly than the volume, use the bill's own pace and run the volume's as a check; say which one is on the page.
- `share_that_must_be_ours_pct`: how much of the result has to count as ours before the case earns. Set it against what the customer plans to do itself; it shows how much the attribution rule is worth.
- `variable.type: share_of_bill_drop`: the fee when it is read on the total bill. Run it whenever the customer said "if the bill falls" and the volume grows.
- `fee_share_of_value_pct`: a customer who hands over more than about half of the result will renegotiate; treat it as a warning, not a rule.
- `cap_reached`: above it, extra effort earns us nothing.
- `ready_to_offer`: false while any area is open. The page then carries the questions, not a price.
