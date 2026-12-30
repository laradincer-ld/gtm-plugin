# Scenarios

## 1. What counts as a discount

Everything that makes the customer pay less, later or for more than it bought:

| Looks like | Really is | In the model |
| --- | --- | --- |
| "Three months free" on 12 | 25% off the recurring fee | `free_months`; a published "2 months free" also gets `standard_free_months`, which stays on the line when a discount replaces those months |
| "Setup is on us" | 100% off that line | the line stays, `discount_pct: 100` |
| The bigger plan at the smaller plan's price | the price difference | the bigger plan's list price with its discount |
| 60 or 90 days to pay | the cost of money for the extra days, and a risk | `payment_days`, with `cost_of_money_pct` if given |
| A discount in the first year only | its share of the contract, and a price that jumps in year two | two lines, `to_year: 1` and `from_year: 2` |
| Something that starts later | not a discount: scope moved, and room in the first budget | `from_year` |
| Price fixed for three years | the increases we will not make | say it in words unless the user gives the expected increase |
| Extra person-days, training, a dedicated contact | their list price | an extra line at 100% off |
| Vendor credit or funding | someone else's money, with its own approval | not in the figures until granted; one line in words |

A commitment discount the context grants by rule is `standard_pct`: still a discount, but not a concession of this deal. Two programmes that may not add up (annual billing and a special price) are asked about, not stacked; the page and the note say in words that no rule covers combining them.

## 2. Levers, cheapest first

1. **Answer the reason instead of the number.** A budget cap is met by phasing, a smaller first scope or a later start; a rival offer by comparing the scope; an internal rule by a term the rule accepts.
2. **Term.** The context's own commitment discount. Ask whether the customer can commit before pricing it.
3. **Scope.** Take something out rather than making it free. A line removed is honest; a line at zero sets a price of zero.
4. **Volume or start date.** More users, a second department, a signature by a real date of theirs. A deadline that exists only for our quarter is named internally as ours.
5. **Payment.** Annual prepayment against a discount; never a longer payment term on top of a discount without its own approval.
6. **A reference, a case study, an introduction.** Worth something only if it is written down with a date and the permission rules of the proof section are met.
7. **Price,** last, with its counterpart named.

A give without a get is allowed only when the recommendation says why.

## 3. Reading the output

- `effective_discount_pct`: against list for the same scope and term. This is the number for the approver.
- `approvals`: one line per item, one for the whole deal, one for payment. The highest applies; `above_every_limit` means the context names nobody for it.
- `gross_margin_per_month` and `value_per_month`: for options with different terms.
- `gross_margin`: contract value less the cost of what is delivered. The floor is read on it. `after_waiting_for_payment` shows the margin once a longer payment term is counted; if only that one falls under the floor, say so.
- `room_to_margin_floor`: how far the price can still fall before the floor. Negative: already below it, and the floor's own approver joins the list.
- `cost_may_rise_by`: how far our cost can rise over the term before the floor; the smaller of the two figures. On a deal of two years or more it goes next to the margin: a price fixed for three years with 1% of room does not survive an ordinary cost increase.
- `longest_payment_days_within_floor`: the answer to "can they have 60 days?" before anyone asks. Between the standard term and this number it is the payment approver's decision; past it, the floor's approver is needed too. If nothing says whether the floor counts the wait for payment, name both roles and ask.
- `vs_budget`: the fit with the customer's limit, first year or contract.
- `to_earn_the_reference_margin`: how much bigger the deal has to be at this price to bring the same margin per month. The plainest answer to "it's only ten percent".
- `if_it_ends_after_year_one`: value and margin if a longer deal stops after twelve months.
- `flags`, "without ... the gross margin is": one item carries the deal. It goes in the counterpart line, because the price no longer holds if the customer drops it.
- Other `flags`: nothing in return, below cost, under the floor, a higher approver than the headline suggests. Each one is dealt with in the text.

Cost of the free months counts: we deliver them.

## 4. The page

1. The request in the customer's words, who, when, and the reason behind it (known, assumed or a question).
2. Table: scenario · term · contract value · per month · effective discount · margin % (if available) · what we get · approver. Reference first, request second, recommended marked.
3. Recommendation: two sentences, the counterpart, the stop line. When the recommendation is already at the stop line, say that nothing is left to give, or open above it.
4. What can be said today: nothing that sounds as if the discount is agreed and only the wording is open ("I want to get the wording right"); the message says the answer itself is still to come. No number, no "one all-in price", no "that offer has ended", nothing decided. If a promise was made, the user corrects it in person once the decision is taken.
5. Open questions and what each would change; stale prices; promises to correct. A currency the context does not name stays unnamed in the data file too.

One page, at most 600 words (words in table cells count, table lines do not), in the format the user works in; markdown if nothing says otherwise. Two companies' CFOs in one deal are "our CFO" and "the customer's CFO". Line-level detail stays in the JSON.
