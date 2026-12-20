# Consumption, commitments and data checks

## Data checks (before any figure)

- **Currency:** one currency per table. Mixed currencies are reported, never converted without a rate the user gives with its date.
- **Months:** state the review period; a missing month in the export is listed, not filled. A partial current month is left out of trends and named.
- **Credits, refunds, discounts:** kept as their own line. Whether credits count toward a commitment depends on the contract: ask or say "check the contract"; the script takes `--credits-reduce` when they do not.
- **List or net:** say which the export shows (list price, after discounts, after credits). Do not mix.
- **Scope:** which billing accounts or projects are in; a project missing from the export is named.

## Reading a commitment

`qbr_metrics.py commit` gives:
- **Consumed share against time elapsed:** 40% of the commitment after 50% of the term is behind pace. The script calls it behind, on pace or ahead with a ±5 point band; a context threshold replaces the band.
- **Monthly spend needed** to reach the commitment from now.
- **Run rate:** the last three months carried forward to the end date, and the gap. It is a run rate, not a forecast: seasonality, a planned migration or a shutdown change it, and the deck says so.
- **Shortfall** (`--shortfall-pct`, the share the contract bills on the unused amount) and **next-term sizing** (`--size-months`, run rate × months): both from the projection, both labelled. Never compute them by hand.
- **Credits:** with `--credits` and no `--credits-reduce` the output carries a `credits_note`; run both ways when the contract is unclear and show which one the deck uses.
- **Partial month:** the script leaves the current month out by default (system date, or `--today`); `--as-of` is the last complete month.
- **Refunds:** negative rows are counted in `negative_rows`; say what they are before reading a month's change. A change against a zero or negative base has no percentage.

What the customer sees: pace, the monthly spend needed and what is planned that changes it (a migration, a new workload). What stays internal: the shortfall cost to them if the contract has one and our reading of renewal risk, unless the user decides to raise it in the room.

## Usage patterns worth a slide

- **Top movers:** the services whose spend changed most quarter on quarter, with the reason if known (a project, a fix, a new workload); unknown reasons are questions for the customer, not guesses.
- **Optimisation:** idle or oversized resources, storage classes, committed-use options, query cost patterns, only where the data shows them. Name the saving as a range from the data or as "to be measured"; never invent a percentage.
- **Seats:** licences bought against active users; idle licences are shown, with the choice (adoption plan or right-size) left to the customer.

## Vendor programmes

Credits, funding or a vendor's team in the review appear only as the context's partner section records them; no programme benefit is promised.
