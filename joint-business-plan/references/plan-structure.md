# Structure of the outputs

## Contents
1. The customer version
2. The internal page
3. The session and the invitation
4. After the session
5. The quarterly page
6. Light version for a scaled account

## Files

A document the customer can edit for the customer version (Word or a doc when the environment makes them, landscape if the tables need it, otherwise markdown), the internal page and the session paper as separate files, and the plan data as JSON. Never the internal page and the customer version in one file; the reply lists internal files (the JSON too: it holds the refused ideas) apart from the customer's. The file properties name the user's company as author or nobody, not a tool. Body text at 10 pt or more: cut words before shrinking the type.

## 1. The customer version

Two pages, about 900 words at most (words in table cells count, table lines do not), in the customer's language, readable by someone who was not in the room. Order:

1. **Header:** both companies, period, version, date, status ("Draft for our session on 21 January" / "Agreed on 21 January with the CDO and the CFO"). Prepared by: the user's role, only if known; no blank to fill in.
2. **Summary,** three to five sentences: what the customer wants to reach, what we do together, what has to be decided now.
3. **Goals,** in number order (a number missing because a goal moved to later is explained in one line): # · goal in their words (source) · measure · where it stands today (value, date, source, status) · target and date · owner on their side. A missing target reads "to be set in the session". A target measured as an average needs its whole window: for a three-month average on 9 July the changes are live by early April, or the date moves.
4. **What we do together:** # · goal · initiative and what changes when it is done · owner (customer) · owner (us) · start – end · first milestone · depends on · status. Late items carried over come first and say "carried over from …". Each says once whether it is in what the customer already pays for or needs its own scope and price, the follow-on work included (a review may be included, the changes it recommends may not). Something the customer expected to be included and is not (check the business case and the discovery notes) is told to the user at the top of the reply, before the customer reads it in a plan.
5. **By quarter:** one line per quarter, what finishes and which review falls in it. Public holidays, freezes and the busy season named where they shaped a date; work that runs during a freeze says what it does not touch. When a price or an approval comes shortly before the work starts, that is one of the risks in item 8.
6. **What each side brings:** two short lists with dates.
7. **How we work:** the meetings, who attends, what each decides, who to call when something is stuck.
8. **What could get in the way:** two to four risks as shared problems, each with what we do about it. If the contract ends inside the period, one neutral line: "The current term ends on 31 March 2027; items after that date depend on the term continuing."
9. **Later:** what waits and what would bring it in. Leave the section out if it is empty.
10. **Changes:** version, date, what changed, from version 0.2 on.

Not in it: anything from the internal page, a note about what was left out, the script or its warnings.

**What our side brings** is worded as proposed until the user confirms it ("our technical account manager, proposed"). Dates that nobody has agreed are marked proposed in the header once ("all dates are proposals until the session"), not in every cell.

## 2. The internal page

Under about 600 words, titled internal:
- **Filter table** (growth-filter.md, section 4).
- **Commercial reading:** contract and commitment dates, the last working day for notice, and where they fall in the plan (a notice day that falls before or right after the session is raised by the user with whoever signs, before the session and outside the plan: put it at the top of the reply, with a two-line draft that asks for that talk by a date before the notice day); what the plan does to our revenue if the user gave figures, reductions included; who approves what the customer has asked for. If there is a business case, compare its payback month with the contract end: a case that pays back after the first term is a question the customer's finance lead may ask, and a renewal nobody has decided.
- **Contracts the plan closes** (an old host, a tool being replaced): end date and last day for notice (`contracts_to_end` in the JSON). An unknown notice period is asked before the session, not in it.
- **What the business case assumed:** each saving or benefit it counted, and where it is now: a goal, an initiative, a question for the session, or dropped. A saving that carries the case and that nobody at the customer has mentioned is a question for the session.
- **People:** who supports it, who has to be convinced and of what, who has not met us; by role.
- **Confirm before the session:** each thing our side is about to bring, and the colleague's role who has to say yes.
- **Do not say:** the two to four lines most likely to slip out in this room (a credit, a price, a rumour about a competitor, a result nobody measured).
- **Gaps:** what was missing and how it affects the plan.

## 3. The session and the invitation

A customer-facing page: it can be forwarded as it is, and our own notes for the room go on the internal page. 60-90 minutes. Order: their view first (what changed since the goals were set), goals and baselines, late items, initiatives one by one with owners, dates and rhythm, what is out. For each block: minutes, the decision the customer makes, and one or two open questions. End with who writes the next version by when.

Attendees by role: whoever owns the goals, the day-to-day owner, the budget owner if money is involved; from our side, the people whose time is in the plan.

The invitation draft: why now in the customer's terms, what they will decide, what to bring (the missing baseline, an owner's name), the draft attached. It asks for corrections, not approval. No price; the contract only as the one "our proposal" line, when the user chose it and the session will touch it. The draft is its own file or in the reply, never on the agenda page.

## 4. After the session

- Version up, in the same form: a one-page plan stays about one page; new are only the open items and the change log. Every line with its status and, when agreed, role and date.
- Same file type as the version the customer saw. Someone's absence may appear as dates, never with the reason.
- **Open items:** item · what is open · who settles it · by when.
- Change log: what the customer changed or refused, in one line each with a neutral reason ("no new work in this unit for now, at your request"): never without a reason, never with the private one.
- What still has to be defined for a measure (what counts as "a decision that used the data") is an open item in the plan, not only on the internal page.
- An owner nobody confirmed aloud reads "to confirm", in the plan too. A target is written with today's value beside it ("from 44% today to 40%"), so it cannot be read as the current figure.
- Follow-up draft within one working day, about 200 words: what was agreed, what is open with owners and dates, the next meeting. Nothing else: no refused item, no promise made at the door.
- Internal page: a table of what was said, by whom (role) and how it was recorded, instead of the filter table; promises beyond authority and who decides; the customer's reasons that stay inside; what our side now owes.

## 5. The quarterly page

One page the customer can read: a few lines on the whole; goals (measure, baseline, now, target, share of the way against share of time, reading, source); initiatives (done, late, blocked: on whose side, what unblocks it); what has to be settled before the review (who, by when); decisions for the review (stop, change, clarify, add). A value older than 90 days is measured again before it is called a result. One line explains the two shares in plain words.

## 6. Light version for a scaled account

One page: two goals (three when the customer named three), up to three initiatives, two reviews a year, no internal filter table unless there were candidates to refuse. Same rules on owners, baselines and agreement.
