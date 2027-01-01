# The inputs

`capacity.py --example` prints a plan file with every field. Only goal, deal, rates and team are needed; the rest makes the answer better.

## 1. Where each number comes from

| Input | Count it like this | The usual mistake |
| --- | --- | --- |
| Deal size | Signed deals of the same kind, last 12 months, as a list | One large deal lifts the average. Give both: with it and without it. Contract value and yearly value mixed |
| Opportunity to signature | Won out of all closed (won and lost), same kind, same source | Lost deals that nobody closed are missing, so the rate is too good. Win rate by amount used for a count |
| Meeting to opportunity | Meetings *held* out of which an opportunity was opened, only meetings old enough | Meetings booked instead of held. "Opportunity" opened in the CRM for every meeting |
| Contact to meeting | People contacted by all channels, and how many of them had a meeting; per person, not per mail | Mails as the base. Warm requests counted in |
| Days between the steps | Won deals: opened to signed, as quartiles | The average of all open deals. Only the fast ones |
| Contacts a day | People newly contacted a day by one person who also follows up, over whole weeks | The best day times 220 |
| Open deals | Each with amount, chance, expected date | The stage's default chance for a deal that has not moved for months |
| Sellers | First meetings a week each can take well, deals each can carry at once; ask them | Nobody asks |
| Market | Companies that fit, people per company, less customers, open deals, those who said no, those contacted in the last months | The number from a database, unfiltered |
| New people | Start date, share of full pace in months 1, 2, 3, 4 | Full pace from day one |
| Leave and other duties | Working days of leave; share of the week for outreach | 260 days a year |

`deals` and `rate` count from a CSV. Amounts in several currencies are not added. Rows with a status that fits neither won nor lost are reported, not guessed.

## 2. When a number is missing

In this order: our own records of a neighbouring kind (named as such); an estimate by the person who does the work, as low, expected, high; a guess of ours with a wide range. Then the calculation is run with the low and the high value as well: if the decision is the same, the number does not matter now and that is worth a sentence. If the decision flips, finding this number out comes first.

An outside benchmark is at most a check on an assumption. It was measured with other buyers, other lists and another way of counting.

## 3. Small samples

| Counted | The true rate can lie between |
| --- | --- |
| 1 of 50 | 0.4% and 10% |
| 3 of 30 | 3% and 26% |
| 8 of 20 | 22% and 61% |
| 20 of 400 | 3% and 8% |

Three such rates multiplied make a range from a third to three times the middle. The script carries this through; the text says it. It is the reason why "how many deals" is answered with a range, and why a rate from fewer than about 30 cases decides no hire by itself.

## 4. Counting twice

- An open deal that came from a partner is an open deal, not again a partner deal.
- Meetings that are booked now belong to people already contacted.
- Renewals and growth of customers are not new business unless the goal says so.
- A person who works half for outreach and half on requests has a share of 0.5 here.
