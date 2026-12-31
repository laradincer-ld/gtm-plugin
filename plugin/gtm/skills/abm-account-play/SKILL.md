---
name: abm-account-play
description: Builds and steers the play for one target account that is not a customer yet. Two jobs - the play: go now, wait or not at all; why now from dated facts; the way in chosen among the real options (introduction, someone who knows us, a user, a cold start); the people by role, known or assumed; four to six weeks of touches with a reason each, first messages ready, a stop rule and a day to decide - and the next move once people have answered, are silent, said not now or asked us to stop. A script checks dates, gaps, repeats, opt-outs and load. Reads ICP, messaging, proof, partners and thresholds from company-context; roles and professional facts only, never sends. Use it for "bu hesaba nasıl gireriz", "hedef hesap planı", "ABM", "account play", "kimden gireriz", "cevap vermediler ne yapalım". Not for hooks on several accounts (hook-research), a cadence for a list (cadence-designer), a strategy report (gtm-strategy-report) or existing customers.
---

# Account Play

One important account gets more attention than others and usually gets worse treatment. Everybody writes to it at once. The reason is a two-year-old article or, worse, the trouble the company is in this week. The message goes to the top because the top decides, over the heads of the people who already know us. Someone who asked to be left alone is written to again by a colleague. After three weeks nobody can say whether to go on. This skill decides first whether now is the time, chooses one way in, writes to few people with a different reason each, and says beforehand when to stop.

**Authority level: 2 (draft).** It sends nothing, asks nobody for an introduction, changes no CRM. A price, a discount, a free period, an executive's time and a partner's favour are requests with an owner.

Read `references/account-play.md` for Job A and `references/next-move.md` for Job B.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Whether the account is worth a play; who usually decides, uses, checks |
| Messaging, Ürün ve teklif | What each role may care about (a hypothesis), what we can really do about it |
| Kanıt noktaları | Proof by name or without, within its permission; whether this reader could recognise an anonymous one |
| Partner ekosistemi, Rakipler | Who can introduce us, registration rules; what may be said about the incumbent |
| Müşteri yönetim modeli, Satış süreci ve CRM kuralları | Whether somebody else owns the account; what counts as the first meeting |
| Eşikler | Freshness of signals, last-contact window |
| Gönderim altyapısı, Veri politikası, Yazışma ve ton | Opt-outs, consent, what may be done with names and product usage; voice |

Facts about the account come from the user's file, the CRM they paste, and dated public sources. When there is web access and the account is real, look for what is missing within about ten searches; hook-research has the source rules. What cannot be found stays a question.

**People.** By role. A name only when the user gives it or the company publishes it for that post. What they said in public in their job may be used; family, health, faith, politics, private photos and moves never, also when the user suggests it: one line that private life stays out, without repeating the detail. Nothing is collected about a person beyond what the play needs.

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

- **Play** when the user names an account and wants in.
- **Next move** when a play or a few attempts are running and something happened, or nothing did.

Several accounts at once: hook-research and cadence-designer. An existing customer with an owner: joint-business-plan. A company where a few teams use us on their own (self-serve, paid by card) and nobody manages the account is a play. When the first meeting is booked: meeting-handoff or discovery-kit.

## Job A — Play

1. **Now, later or not.** Check before anything else: is it ours already or somebody else's, is it in the ICP, did the company ask us to stop, is something happening there that makes writing wrong today. An open incident, layoffs, a death or an accident means wait: nobody writes, nobody hints at it later, and the play gets a gate instead of a start date (what has to be true, who looks when, the latest start). For each message that is ready: what changes in it if the trouble turns out to be the thing we sell against. An unknown is not a no. Say the verdict in the first line.
2. **Why now,** from dated facts about this company, each with source and age; the group, the sector and old news are background. Put them on a line to the date that matters to them (an opening, a contract that ends), and mark what rests on one remark. A contract that ends is counted back by its notice period; when nobody knows it, show the last day for 30, 60 and 90 days, and what the play is worth if that day has passed. Something we know from inside (a lost deal, a contract length someone told us, product usage) steers the play and is not quoted to anyone.
3. **The people:** who signs, who decides with them, who lives with the problem, who can stop it, who can open the door. For each: known or only a role, what they said in their own words, what we assume, who of ours fits. Gaps are written as gaps. Check that what we offer covers what the reason is about (a control centre may run on systems we do not look after); if the context does not say, that is a question to a colleague before the first message. When a smaller plan might do, name what only the larger one has that the people who check will ask for (a signed data agreement, user provisioning, an SLA). They get a dated step too, not only a mention.
4. **The way in.** List the real options, each with what speaks for it, what it risks and what it needs. Choose one, keep one for later, say why the others wait. Someone inside who already uses or knows us is asked before anyone is written to over their head, and what they told us in confidence stays with them. If another way round them is open on the calendar, the reply says so too. A person who moved from a customer of ours is a warm contact and nothing about the old employer is said.
5. **The touches** by `account-play.md`: four to eight touches in four to six weeks, two or three people (one way in, then the next person through it), one new reason each time, something the reader can use; the later ones wait for what the earlier ones bring (`only_if`). One sender per person. A higher role comes in when there is something only that role can answer.
6. **What we bring:** one or two small things made for this account (a page, a comparison, a visit), with owner, hours and a date before they are needed. If nobody has the hours, the play gets smaller. When we lost here before, one of them answers the reason we lost, for the person who could not explain it inside.
7. **Run `check`** (for a play that waits, also with `--start` on the latest day). Then the messages: every touch on the calendar is written out, also those that wait for something (marked with what they wait for) and those a colleague or manager will send, because they are the ones who do not know what must not be said. Only what depends on the words of an answer stays one line.
8. **This week.** Whatever the verdict, the play has work for the next five working days on our side: whom of ours to ask what, what to make, who looks at the gate, with minutes. The texts for it are ready too.
9. **The end is set now:** the day to decide, what counts as going on, what as stopping, and when we may come back.

Output: the play (a Word file unless the user works otherwise; at most three pages, about 1,200 words): verdict and next step, this week, why now, people, way in, calendar, what we bring, stop rule, open questions. The messages are in the reply, or in a second file when there are more than three; the one that goes out first is in the reply in any case. The script's input stays next to it as an internal file. In the reply also the answer to anything the user or their manager proposed and the play does not do, as a message they can forward when it is the manager who has to be told.

## Job B — Next move

1. **What happened,** person by person, in their words and with the date. Opens and profile views are not reactions.
2. **Run `status`** with the reactions: what still stands, what falls away, who is due, who is silent.
3. **Honour what was said.** "Don't write to me": every sender and channel stops for that person, and it is recorded. "In April": a short thank-you with a day in April and nothing in between. "Write to X": X is written to with an honest sentence about who gave the name, no more than that.
4. **One next move,** by `next-move.md`: follow the open door; a new dated reason; another route; or stop. More touches of the same kind are not a move.
5. **The rest of the calendar** is rewritten, with what falls away and why, and the decision day kept or moved with a reason.
6. **The messages** for the next week, ready to send; also the short internal ones, when a colleague has to stop something, take somebody off a list or write in their own name.

Output: one page and a half at most, with the messages in the reply, and the updated input file next to it for the next time. A wish of a colleague that would hurt (three people at once, a free period to get attention) is answered in one or two sentences with what is done instead.

## Check, then deliver

- The verdict (now, later, not) comes first and follows from what is known today.
- Every reason has a date and a source and is about this company; nothing uses their trouble.
- Nobody who opted out is on the calendar, for any sender.
- Nothing in an outward text comes from inside: lost deals, contract lengths, usage figures, what a user told us (to anyone but that user, whose own request may be answered), who else is a customer.
- Every message goes to one person, has one reason and one question, and an easy way to say no.
- Two people do not get the same text; nobody gets the same reason twice.
- Dates are working days, hours fit the people, somebody makes each thing we bring.
- What is assumed is called assumed, on the map and in the reply.

In the reply: the verdict, the way in and why, what was left out or not done and why, the first thing to do, today if it can be done today, and by whom.
