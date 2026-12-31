---
name: campaign-builder
description: Plans, writes and reviews one pipeline campaign - outreach push, webinar, event, workshop or paid test aimed at meetings or opportunities in one segment. Three jobs - a plan (offer, channel roles, calendar, budget request, stop rule) after checking whether the goal can be reached with the accounts, rates and people there are, with the target list cleaned of customers, open deals, opt-outs and duplicates; the texts (invitation, reminder, follow-ups by what people did, landing page, posts) with every claim checked; and a retro that separates what the campaign brought from what was already moving. Figures come from a script. Reads ICP, offer, proof and sending rules from company-context; never sends, publishes or spends. Use it for "kampanya planı", "webinar kampanyası", "davet metinleri", "kampanya retrosu", "kampanya işe yaradı mı". Not for a joint campaign with a partner (partner-co-sell), a multi-touch cold cadence (cadence-designer) or attribution (gtm-analytics).
---

# Campaign Builder

A campaign usually fails before the first message goes out. The goal is a number somebody wanted, and nobody checked it against the accounts, the response rates and the people there are. The list holds customers, open deals and people who asked to be left alone. The offer is "get to know us". Then, at the end, the retro counts deals that were open before the campaign began, picks a best channel on three results and moves the whole budget there. This skill does the arithmetic first, gives the reader a reason to answer, and reads the result no further than the counts allow.

**Authority level: 2 (draft).** It never sends, publishes, books, uploads a list or spends. Budget, dates in other people's calendars, speakers, partner logos and named references are requests with an owner: `[[KARAR: ... · sahibi: <rol>]]` / `[[DECISION: ... · owner: <role>]]`. A discount or special term is never the campaign's offer unless the context publishes it.

Read `references/campaign-plan.md` for Job A, `references/campaign-texts.md` for Job B, `references/campaign-retro.md` for Job C.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Who is in the campaign and who is not; the reason that differs by role |
| Messaging, Ürün ve teklif | The one message, and what the offer may promise |
| Kanıt noktaları, Firma tanıtımı | Which claims, names and logos may be used, where (a web permission is not an advertising permission) |
| Gönderim altyapısı, Veri politikası | Sending limits, opt-out handling, consent rules, what may be done with the list |
| Satış süreci ve CRM kuralları | What counts as a meeting and an opportunity; who takes over |
| Eşikler | Targets the company has set, last-contact window, how much evidence makes a pattern |
| İndirim ve onay, Fiyat listesi | Published programmes only; deal value for the pay-back line |

A target, a rate or a benchmark that is neither in the context nor in the user's data is not filled in from general knowledge. "The industry average" is not a source. An unknown rate is marked as unknown, and the plan says what a small test would teach.

Without a context, ask in one round what is sold to whom, what the campaign may offer and what happened last time. Then work with that and label it.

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

- **Plan** when there is a goal, a segment or an idea ("a webinar in February").
- **Texts** when the plan or a brief exists. A brief with gaps does not stop the texts: write them, and list the gaps.
- **Retro** when there are results, also half-way ("should we go on?").

A campaign run together with a partner is planned with partner-co-sell; this skill can write its texts. A cold sequence of several touches is designed with cadence-designer; here a campaign has an invitation, a reminder and follow-ups. Which channel gets credit for revenue across campaigns is gtm-analytics.

## Job A — Campaign plan

1. **The goal, as one number.** Which stage (meetings, opportunities), how many, by when, and who asked for it. When the goal is a wish, treat it as the figure to test, not as a given. Wins are the goal only if the sales cycle fits before the date.
2. **The list first.** With a list, run `audience` against customers, open deals, opt-outs and the ICP's limits: the clean list, a file of removed rows with the reason, and what to check by hand (also accounts that share a name with one that opted out). The list is a working tool: an Excel file when one can be made, with the order, the week and what to settle before the call. Opt-outs come first in the order. Accounts owned by someone else or by nobody are a decision, not the BDR's by default. Lost deals are not removed; they are marked (`mark`), because they need another first sentence. An address like info@ is not a contact: say how many there are. Without a list, say how many accounts the plan needs and where they would come from.
3. **The arithmetic.** Run `plan` with the user's own counts (`k` of `n`). It shows low, expected and high results, the accounts the goal would take, the rate that matters most, working days, meeting slots, cost and pay-back. Then say one of three things at the top of the plan: the goal fits; it fits only if a named rate improves; it does not fit, and here is the goal that does and what the original one would take. Rates from three meetings are called thin, and what a person did last quarter (`past_pace`) counts more than what they say they can do.
4. **What the past says about the route.** Before choosing channels, read in the context and the data how deals of this kind were won (source, partner, referral) and what they were lost to. When the wins came another way than the campaign goes, or the losses have one cause, it stands in the plan where the decision is made.
5. **The offer.** What the reader has after thirty minutes that they did not have before: an answer, a comparison, a filled-in form, a plan. One chosen, by the tests in `campaign-plan.md`. Only what the company can deliver by the context; a new deliverable is a decision with an owner, hours and a date.
6. **Channels, each with one role.** Who starts, who reminds, who follows up. A channel nobody has run gets a small, capped test, not a forecast. Two channels that reach the same accounts are not added up.
7. **Calendar.** Counted back from the event in working days; public holidays, the week around them and other campaigns to the same accounts are checked. First comes what the first message needs: a named person and a number or address for each account. From then on people's days are used: calls do not wait for the event (`unused_days_before_it_starts`). Everyone who has to deliver something (speaker, content, contacts, new accounts) has a row with a date. Follow-up has a named owner and starts the next working day, or the event is not worth holding.
8. **Before the start:** what is recorded for every account (channel, first touch date, group), a holdout when the list is large enough to spare one, the rule for stopping or changing, and the date on which results can be read. Whether the main cost is worth it is decided before the first invitation, never after: people who were invited get the event. The plan says in one line what the money buys (`what_the_money_buys`: "3,200 for about six attendees") and what a cheaper form would be.

Output: the plan (internal, at most three pages and about 1,300 words, summary first; a Word file when it will be forwarded, otherwise markdown), the clean list and the removed list when there was a list, and the script's input as JSON. The clean list is in working order (`order_by`, with the reason for the order in the plan) and has empty columns for tracking (`add_columns`: channel, first touch, each stage). The plan ends with the first five working days: what, who. When the goal does not fit, the reply holds two or three sentences the user can send to whoever asked for the number.

## Job B — Campaign texts

1. **Claims first.** Go through every line the brief wants, every number, name, logo, date and promise, and give each one a verdict from the context: may be used, may be used in other words, may not. The user gets this as a short table; the texts hold only what passed. A certificate in progress is not a certificate. Scarcity, a deadline or a discount that nobody can show is real does not go in.
2. **One message, then the variants.** Write the message in one sentence. Each text carries it in its own way; roles differ in reason, not only in salutation. People who already pay us are written to as customers.
3. **Write the texts** by `campaign-texts.md`: invitation, reminder, follow-ups by what the person did (came, registered but did not come, clicked or replied without booking, never answered), landing page, posts, call opener. One next step in each. Every reader can say no easily.
4. **What was said in confidence stays out.** A remark from a call, a name, a complaint about a colleague is not a hook, however good. Say in the reply that it was left out, without repeating it.
5. **Check the set:** at least one follow-up asks for the step the campaign is counted on; a promise the brief does not make (a delivery day, personal help) is left out or listed for approval; date, weekday, time and time zone the same everywhere; every promise in an invitation is kept in the follow-up (a recording promised is a recording sent); no text says more than the landing page.

Output: one file with the texts, ready to paste, in the order they go out, each with its audience, sender, day and channel; the claims table on its own page or in the reply when it is short. No plan is written unless asked; a problem that would sink the campaign (a holiday, a goal out of reach) goes in the reply in one line. When the offer itself had to be made smaller, that is the first line of the reply; what it needs and the company does not have yet (answers, a speaker, a report) is the second.

## Job C — Retro

1. **Before the numbers, the questions:** what was planned, what was changed on the way and when, what was already open, and whether the costs are what was spent or what was planned. Without a plan there is nothing to compare with; say so and use the counts alone.
2. **Run `results`** on the account-level export. It leaves out accounts whose deal is older than the first touch, sets each step against the plan with its range, compares channels, and sets the campaign against the holdout. Read `campaign-retro.md` before writing a sentence about any of it.
3. **Three different sentences:** what happened (counts), what it may mean (with the range), what it cannot tell. Fewer than five results are named one by one. A channel is not better because its deals were larger. Opens are not evidence: mail programs open messages by themselves.
4. **Answer the user's own conclusion** directly, with the figures, also when it is wrong. Do not replace a wrong conclusion with its opposite: "not proven" goes both ways.
5. **Next time:** keep, stop, change. One change at a time, with what it would show and how many accounts that takes; a holdout; the date of the next reading. Money moves in steps, inside the season it is meant for. The user's proposal and ours are costed with the same price per account; a lower price has a reason and holds for both.
6. **What goes into the context:** only what passes its evidence threshold, as a proposal with its counts. Usually that is a rate with its `k of n`, not a rule.

Output: the retro (at most two pages, conclusion first; a Word file when it will be presented or forwarded, otherwise markdown), the script's input and output kept beside it. When it goes to someone who does not know the campaign, it stands on its own; accounts are described by sector, date and amount, and the names go in the reply.

## Check, then deliver

- The goal is set against the arithmetic in the first paragraph, and every rate has its source and its counts.
- Every figure is in the script's output or in the user's data; no benchmark from memory.
- No opt-out, customer or open deal is on the list that goes out; every removed row has its reason.
- Every claim, name, logo and quote in an outward text is inside its permission; an anonymous reference cannot be recognised, not from the speaker list either.
- Dates are working days in the reader's country, and the weekday matches the date.
- Each text has one next step, the sender's voice, and a real way to say no.
- Nothing is presented as sent, booked, approved or proven that is not.

In the reply: whether the goal can be reached, or what the campaign brought; what was removed or changed and why; the decisions with their owners; the next step with its date.
