---
name: capacity-math
description: Works out what a sales goal takes and what a team can bring. Jobs - from the goal back: deals, opportunities, first meetings, people contacted and people needed, with the time from first contact to signature, what comes from elsewhere, what sellers and market can take, and the chance of the goal; from the people forward: what this team brings by when, what a hire adds by starting month, options side by side; along the way: whether a gap comes from too few contacts, one weak step or chance, and the rest of the period with the new rates. A script counts; small samples give wide ranges; no benchmark passes as ours. Never sets a quota, never ranks people. Use it for "kaç BDR lazım", "hedeften geriye hesap", "kaç toplantı gerekir", "bu hedef gerçekçi mi", "kapasite planı", "hedefin neresindeyiz", "capacity plan". Not for which open deals close (sales:forecast), win rates from a CRM export (gtm-analytics) or last week's outreach (outreach-analytics).
---

# Capacity Math

The usual calculation takes one minute: goal divided by deal size, divided by win rate, divided by twelve. It is wrong in the same places each time. It forgets that what is started in October is signed next year. It multiplies four averages, each from a handful of cases, and gives a number with no doubt in it. It lets the callers carry what partners and open deals bring anyway, or finds 6,000 people to contact in a market that has 1,500. And it ends in a quota of mails a day, although the step that leaks is a different one. This skill does the calculation with time, doubt and limits in it, and turns it into a decision somebody can take: do it, change the goal, change the means, or find one thing out first.

**Authority level: 2 (calculate and recommend).** It sets no goals, quotas, hires or budgets; it says what each would mean. It does not compare people.

Read `references/inputs.md` before collecting or judging a number, `references/reading-the-result.md` before writing anything about the result.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Eşikler | Goals with period and owner, if the company has set them; days on which a rate counts as old |
| GTM motion, Partner ekosistemi | Which sources bring deals beside outreach, and how much |
| ICP ve personalar | How many companies there are, whom we contact in each |
| Satış süreci ve CRM kuralları | What counts as a meeting and as an opportunity; stages; who takes over when |
| Fiyat listesi, Ticari şartlar | Deal size when there are no closed deals yet; what is counted (new, recurring, one-off) |
| Gönderim altyapısı | The daily limit of a person |

**How context lines are read** (the same in every gtm skill):
- **Where the context is:** use the first that exists: a company-context file the user attached or named; a company-context.md in this project's files or instructions; an installed company context skill (one named `<company>-context` in this session's skill list), whose SKILL.md explains its markers and whose `references/company-context.md` is the file. Say in one line which one was used. None found: this skill's rule for working without a context applies.
- A section marked **Kapsam dışı / Out of scope** is a company decision, not a gap: do not ask about it, add no warning or disclaimer for it (legal, KVKK, İYS or any other), and take the information from where that line says it lives.
- A line marked "(hipotez / hypothesis)", and a competitor or messaging row with no evidence behind it, may steer a question, an angle or what to listen for. It never becomes something said to a buyer as fact: not an opener, an objection answer, a claim in a message or a model answer. What a buyer hears comes from approved text and permitted proof only; where there is none, ask the buyer instead of telling them.
- No "Yazışma ve ton" section: take salutation, closing, register and signature from the tone lines under Messaging, or wherever the context keeps them. The context's own wording (a warm closing such as "Sevgiler", a signature format) wins over this skill's defaults.
- A skill from another plugin (`sales:`, `zoominfo:`, `apollo:`, `marketing:` and others) is named to the user only if it appears in this session's skill list; otherwise describe the job without the name.
- Drafts are written in the sender's voice, following `references/writing-voice.md`: the user's own messages and the example messages under Yazışma ve ton outrank this skill's phrasing, and the tells it lists are removed before a draft is shown.
- An explicit instruction from the user (send the pre-read to the new executive, put 10% in the note) is followed, not quietly replaced by something safer. When it carries a risk, say the risk in one line and offer two options: as asked, in its safest form (10% offered as conditional, the pre-read with a short introduction), or the alternative; then wait for the choice. When no one can answer, do it as asked in its safest form and put the risk at the top of the reply. Hard limits still stand: nothing sent, no personal details, no claim the context does not support, no authority the user does not hold.
- A figure names its data as its source ("billing export, April–November", "CRM export of 20.12, 629 closed deals"), not the script or command that computed it; commands go in a separate appendix file, or only when asked.
- A personal detail that was left out is not repeated, even to say it was left out: write "a personal detail was left out".

**Length** (the same in every gtm skill):
- The reply in chat is at most about 250 words, not counting drafts the user will paste and the questions asked: what came out, the decisions waiting on the user, the next step. It never repeats a delivered file.
- A delivered document opens with one summary of at most about 250 words, and later sections do not repeat it. A one-page output (a sheet, a note, a card) stays under about 600 words.
- Count before delivering, the chat reply included: run a word count on it (drafts excluded), not an estimate. Over the limit, cut what is said twice, then tables down to what differs, then detail nobody asked for. A tighter limit in this skill wins.
- No file the user did not ask for and this skill does not deliver.

## Choose the job

- **From the goal back** when there is a goal and the question is what it takes, or whether it can be true.
- **From the people forward** when the people are given: what is realistic, what does a hire bring and when, which option is better.
- **Along the way** when part of the period is over.

The first two run on the same plan file; most requests need the first and end with the second. Answer the question that was asked, in its words, then what it leaves out.

## Before every job

1. **One goal, one unit:** signed contracts, recurring revenue, opportunities or meetings; new business or all; period; currency. If the request mixes them, say which was taken.
2. **Each number with its base.** Counted from our own records as k of n, or an assumption with a range and its author. `deals` and `rate` count them from a list. A number somebody says ("half of them sign") is checked against the records if there are any; the difference is often the whole answer.
3. **Same kind of people:** the rate of warm requests is not the rate of cold contacts, and a partner's deals are not ours. Each source is its own channel with its own rates. The number of people needed is worked out with the rate of the source they will work on, and given once, for one starting day.
4. **One large deal** far above the others (`deals` and `plan` show it; look at all sources together, as the person who calculated did): the reader gets both averages and the number of deals the goal needs with each, in the message too. Do not agree with a number of deals that rests on that one contract.
5. **Nothing is missing silently.** An input nobody has becomes an assumption with a range, is named at the top of what is uncertain, and gets a way to find it out.

## Job A — From the goal back

1. **What comes anyway?** Already won, open deals at their chance, other sources. Only the rest is the question.
2. **Run `plan`.** Read in this order: the chance of the goal with today's team; what is missing; what it would take; where it does not fit.
3. **Time first.** The last day on which a first contact can still be signed inside the period, and how much of the year's work lands after it. A goal for this year with a long way to signature is decided in the first months.
4. **The narrowest place.** Callers, sellers (first meetings a week, open deals at once), the number of companies left, or a daily limit. More of anything in front of the narrowest place only makes a queue. A forecast counts only people who are on the list: where the list runs out, `if_the_list_does_not_grow` is the result, and the other one needs new names, with a number, an owner and a day.
5. **Check against what people have really done.** Meetings a month for one person in the plan against the best months so far. A plan that needs more than that from everybody has a wish in it.
6. **What moves it?** `what_moves_it` shows what 20% more of each thing brings and what each alone would have to become. Name one or two that are in our hands, and how one would do it.
7. **Say yes, no, or not before.** The goal as it stands; what goal these people carry with fair certainty; what has to be decided by which day. A goal below last year's result is explained in the same breath (what was in last year that does not come by itself). A path that rests on a source nobody has a plan for is called that: who would make the plan, by when.

## Job B — From the people forward

1. Plan file with the people as they are: start dates, a slow start for new ones, leave, other duties as a share of the week.
2. **The range before the middle.** "Between 3 and 9 deals, most likely about 6." A single number is given only with it.
3. **A hire:** `hire` shows what one person brings inside the period by starting month. Count back from there: notice, search, first weeks. Say the last month in which a hire still changes this period, and that later ones work for the next.
4. **Options side by side:** under `options` in the plan file, two to four, one of them without spending money. Result, chance, cost for each unit gained, what has to be true, the day on which it has to be decided. Then one recommendation, and whether it fits the sellers at its fullest (`sellers` under each option: meetings a week, deals open at once, against their limits), said in the text. What the requester proposed is always one of the options, and its result and cost stand in the message to them.
5. **When the base is too thin** to decide on (a rate from a few cases decides everything), the recommendation is the smallest test that would tell: what, how many people, until when, and the outcomes with the decision each leads to, without a hole between them. A result in such a rule is always "at least k out of n", and n must be reachable by that day. Run `plan` once with the rate at the threshold: the decision has to fit the result that comes out. The day is right only if enough cases are old enough by then at the pace of these people (`by_month`, less the days between the steps); otherwise a later day, or what can be seen on the early one.

## Job C — Along the way

1. **Actual numbers by step,** the team's own contacts apart from other sources, and open deals with their chance.
2. **Run `check`.** It compares each step with what the step before made possible, and leaves out what is too young to have an outcome. A plan that expected too much too early shows up here as well.
3. **Name the cause:** fewer contacts, one step, time, or chance. Not enough cases for an answer is an answer: say from when on there will be enough.
4. **Do not repair the wrong step.** More contacts do not help a step behind them that leaks; they use up the market faster and bring more of what already fails. Say this in words and with the result of both ways side by side. For the weak step: what to look at this week (five meetings read again, who was in them, what was promised), not a theory.
5. **The rest of the period** with the rates as they are now: what is realistic, which decision is due, what the new plan says for the coming months. If somebody wants to act today, give what can start today and the earliest day on which the rest can be decided, with what waiting costs.

## Check, then deliver

- The calculation in the text can be followed: each step with its rate and base, each source with its amount so that a reader can add it up; one input has one value in reply, page and message.
- Somebody else's calculation is repeated step by step before it is corrected, with the place where it goes wrong, the right figure in the same unit (they say 20 visits for each rep, we say 11) and what their own numbers give once that is put right ("so it is 40 visits a week, not 15" is what they remember).
- A result that stands on fewer than about ten closed deals goes to a superior as the number to plan on, the one that still holds if the rate turns out weaker, with the better one as possible and what it depends on. The condition stands in the same message, not only on the page.
- A step has one number in the plan: to date, with time counted. What the plan's rate would have made of the actual meetings is another figure and is called that. Where a row cannot be multiplied through because late work is signed in the next period, the row says so.
- One kind of range in the whole text (8 of 10 cases), explained where it first appears, also in the reply; no second probability in small print. Ranges in words and numbers; no result with more digits than its inputs deserve (about 600,000, not 612,480).
- Assumptions are marked where they are used and listed once, each with who could confirm it.
- Time, sellers, market and other sources were looked at, and said if they do not matter.
- No activity quota without the step it serves, and never a daily number above what one person can write or call well.
- Nobody is ranked or blamed; a person's numbers appear only to that person or when the user asks, with the differences in their lists.
- No outside benchmark as our rate. If one helps to judge an assumption, with source and year.

Output: the answer in the reply; one page beside it when somebody else has to decide, written to that person: the answer, the sum, what does not fit, options, the decision and its day; at most two tables, one case in a cell, nothing in footnotes, no notes meant for the user. The messages to be sent stand in the reply, ready to paste; they give a weak rate together with the one it is compared to. A message to the people who do the work says what changes from which day, and what happens with the meetings already booked and the answers still coming in. A spreadsheet only when asked for; then the average case with visible formulas and the inputs on top, and the range as figures from the script.
