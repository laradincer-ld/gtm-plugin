# When something has gone wrong

## 1. From sign to cause

| Sign | Likely cause | What shows it | First step |
| --- | --- | --- | --- |
| Refused with 5.7.26, 5.7.515, "unauthenticated", "SPF", "DMARC" | Set-up; often a change of DNS or a new tool | The date it began; `records`; `headers` | Stop outreach from this domain, repair, test |
| "User unknown", "does not exist" (5.1.1, 5.1.10) | The source of the addresses | Which list, how old, who filled it | Stop that list; check the rest before it is used; never guess an address |
| "Unusual rate", "try again later" (4.7.28) | Too much in a short time | Mails by day and hour | Pause today, go on with half |
| "Blocked", "poor reputation", a blocklist by name | Volume, list or complaints of the last weeks; or somebody else using our name | Blocklist page named in the message; DMARC reports; who else sends | Stop; cause first, then the form of that receiver |
| "Mailbox full" | Theirs | | Once more in a week |
| Only one company refuses | Its own filter or a rule | The same text goes through elsewhere | A call; no second mail from another address |
| No bounces, but answers stopped | Spam folder, or list and text changed, or the time of year | A mail to our own mailboxes; answers of people by first week (outreach-analytics) | Test first; only then change something |
| Our own colleagues get "from us" mails we did not send | Somebody uses our name | DMARC reports | IT; DMARC towards quarantine once our own services are in line |

Codes that start with 4 are temporary: the server tries again by itself. Codes that start with 5 are final.

## 2. Two causes at once

Lay all bounces on the calendar by cause. A set-up fault starts on one day and hits every receiver that checks; a bad list starts with the first mail to that list and hits only it. If both began in the same week, two repairs are needed, and stopping one does not tell anything about the other.

## 3. Asking somebody who changed something

No blame, one question: "On which day was [the DNS / the tool / the list] changed, and what was there before?" The old value is usually in the provider's history or in an old mail. The record of what changed is worth more than any checking tool.

## 4. The way back

| Step | When allowed | How much |
| --- | --- | --- |
| Test | repair published and seen by `records` | three mails to our own mailboxes, headers in order |
| Known contacts | the same day | ordinary mail as usual |
| Outreach, small | one working day without a refusal | half of the old daily number, to addresses that were checked |
| Outreach as before | a week under the stop levels | the old number, not more |

A mail that was refused has not been read: that person gets the mail once more, with the tracker saying so. A mail that was accepted is not repeated, even if it may lie in the spam folder: go on with the next step.

## 5. What is told to whom

- The team, on the day: what stops, what goes on (telephone, LinkedIn, ordinary customer mail), until when.
- The manager: what happened, since when, how many mails did not arrive, what is done by which day. No "the filters have changed" unless it is shown.
- Customers: only if invoices or answers to them were lost. Then a call.
