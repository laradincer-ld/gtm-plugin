# The campaign plan

## 1. The arithmetic

`campaign.py plan` works from accounts to the goal's stage. Rules for what goes in:

- **Use your own counts.** `{"k": 34, "n": 210}` with the event and date as source. The script turns them into a range. "About 15%" from someone's memory is `reported`; a guess is `assumption` and is listed as such in the plan.
- **Same accounts again?** If last time's list and this one overlap, last time's rate is too good for a second round. Ask, and say it next to the rate.
- **Same unit all the way.** If the last campaign counted invited people and this one counts accounts, convert or say that the rates do not carry over.
- **Same step names.** What counted as a meeting last time has to count as one now.
- **A rate that does not exist** (a channel never used) is not entered. Leave the channel out of the forecast and plan it as a test: how much money at most, what would be learned, when to stop.
- `total` is not the sum of the channels when they reach the same accounts. A channel with accounts of its own gets `"own_accounts": true`.
- `low` takes every rate at its low at once. It is a floor for planning, not a prediction; `high` likewise, and it is not quoted in the first lines without "if every rate goes well at once". A range in the plan is one of these or has its own calculation.
- `accounts_reachable_in_its_days` holds for the days you gave the channel; `..._from_today_to_the_goal_date` is the person's real limit, shorter with `days_to_goal`, because a call in the last week brings no opportunity by the date. Say which one you quote. `per_100_accounts` answers "and with 150?" without another run.
- `most_sensitive` shows where one hour of work changes the result most. That is where the plan puts its effort, usually the follow-up and not the invitation.
- `wins_to_pay_it_back` on revenue is not the same as on margin: say which.

**When the goal does not fit,** the plan does not hide it in a risk table. First sentence: what these accounts and rates give. Then the choices, with their price: more accounts (how many, from where, who finds them), another route with a better rate (partners, existing customers, referrals: only if the context or the data shows one), a later date, or a smaller goal. Recommend one. The person who asked for the number should be able to use the paragraph as it is.

## 2. The offer

The offer is what the reader gets for their time, not the product. Test each candidate:

| Test | Passes | Fails |
| --- | --- | --- |
| Worth it without buying | "You leave with the answers for your own security form" | "Learn about our platform" |
| The reader can do it | In the time given, with what they have at hand | Needs data they would have to ask three teams for |
| Specific to this segment | A question they have to answer this quarter | Would fit any company |
| We can deliver it | In the context's offer, or approved with an owner and hours | Needs a report nobody has written |
| Leads to the next step | The gap it shows is one we close | A prize, a voucher |
| True | The number, date and speaker are certain | "Only ten seats" |

A working session, a check against a list the reader already has to fill in, a comparison of three ways to do something, a plan for their own case: these are cheap to make and easy to say yes to. "A demo" is a next step, not an offer.

## 3. Channels

| Channel | Good at | Not good at | Counts as |
| --- | --- | --- | --- |
| E-mail to named contacts | Starting, reminding | Explaining | Reply, registration |
| Call | Following up on something that happened | First contact in volume | Conversation, meeting |
| Personal LinkedIn message | Reaching one person who does not read e-mail | Volume | Reply |
| Company or personal post | Being seen by people already deciding | Reaching a named list | Registration, not likes |
| Webinar or session | Giving a reason to talk | Filling itself | Attended, then meeting |
| Paid | Reaching accounts with no contact | A forecast without history | Registration from a target account |
| Customers and partners introducing us | The best rate, the smallest number | Volume | Introduction |

Who may be written to, and on what basis, is the context's call (Gönderim altyapısı, Veri politikası). Where it says nothing, one line asks the owner before the start.

## 4. Calendar

- Count back in working days: texts approved, list final, invitation (10-15 before), reminder (2 before), event, follow-up (the next working day), last follow-up (within 10).
- Tuesday to Thursday, not the day before or after a public holiday, and not in the week a religious holiday begins. In Ramazan, no lunch event and nothing late in the afternoon.
- School holidays and local events in the weeks around it: look them up for the readers' city and year.
- When the follow-up after the event needs more days than there are, start calling with the invitation as the reason and go on after the event. Say so; do not plan a queue nobody can work through.
- Leave time after the event: meetings are booked for the week after next, and an opportunity takes another one or two. An event in the last three weeks before the goal's date does not serve the goal.
- Two campaigns to the same accounts in the same month: one waits.
- A follow-up nobody has hours for is planned as fewer invitations, not as hope.

## 5. Before the start

- **Recorded for every account:** campaign name, channel, first touch date, group (campaign or holdout), each stage with its date. Without the first touch date the retro cannot tell old deals from new ones.
- **Holdout:** a tenth to a third of the clean list, set aside by the script (`holdout_pct`), by account and not by person, from the same list and not contacted. A group picked by hand, or from other sectors, proves nothing. With fewer than about 150 accounts it will show nothing; say so and leave it out.
- **Tests:** the script says how many accounts a comparison needs. If there are fewer, choose one version and do not call it a test.
- **Stop or change:** a number and a date agreed now, tied to an early step ("fewer than 8 registrations from the first 60 invitations by 12 March: call the rest instead").
- **Reading date:** last touch plus the usual cycle to the goal's stage.

## 6. The plan's shape

At most three pages and about 1,300 words, internal. The reader has to act on it on Monday: short rows, one idea each; reasoning that changes nothing goes.

1. **Summary** (at most 250 words): what the campaign is, whether the goal fits, what we recommend, then the decisions as a small table (what, owner, by when).
2. **Goal and arithmetic:** one table with low, expected and high; the rates with their counts and source; what the goal would take.
3. **Audience:** usable accounts by segment and owner; what was removed and why; who is left to decide on.
4. **Offer and message:** the offer, why this one, the one-sentence message, what may be used as proof.
5. **Channels and calendar:** one table: date, weekday, what, to whom, who does it, content and speaker included.
6. **Money and people:** cost as a request, hours against capacity.
7. **Rules:** what is recorded, stop or change, reading date.
8. **What could sink it:** two or three risks from this company's own past (what such deals were lost to), each with what we do.
9. **First five working days,** then open questions, each with who can answer.

In a Word file decisions are a plain table (what, owner, by when), not `[[KARAR]]` markers.

A line that would be the same for any company is cut.
