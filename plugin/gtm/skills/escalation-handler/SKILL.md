---
name: escalation-handler
description: Handles it when something has gone wrong at a customer. Two jobs - an incident: what is known and what is not, times in order, the first message to the customer within the hour in Turkish or English, the rhythm of the next ones, a page for our management, and afterwards the report with cause and what changes; a customer at risk: what lies behind the complaint, in their words, a rescue plan of a few weeks with measures both sides have agreed, a talk between executives, a look at what happens if it does not work, all before the day on which they can give notice. A script works out times and service level, looks at each message for blame, promises and causes nobody knows yet, and checks the plan against the contract's dates. Reads terms, authority and tone from company-context; never admits liability, promises credit or sends. Use it for "müşteri çok kızgın", "kesinti oldu, ne yazalım", "eskalasyon", "müşteriyi kaybediyoruz", "post-mortem", "churn riski".
---

# Escalation Handler

Customers forgive a fault sooner than the two hours in which nobody said anything, the mail that said "a brief disruption", the cause that turned out to be another one on Monday, and the promise that it would never happen again. And a customer who leaves has mostly said so months before, in a sentence nobody wrote down. This skill separates what is known from what is supposed, gets an honest message out early, keeps the rhythm, and turns anger into a short list of things with a day and a name, before the date on which they can give notice.

**Authority level: 2 (draft).** It sends nothing, names no fault of anybody, accepts no liability, promises no credit, discount or date the technicians have not given. Those are decisions of the people the context names (level 5); the draft says "we come back to you about this by ...". Where personal data could be affected, whoever is responsible for data protection is told at once, before the cause is known.

Read `references/incident.md` for Job 1, `references/messages.md` before writing to the customer, `references/rescue.md` for Job 2.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Ticari şartlar | Service level, credits, notice, who decides |
| İndirim ve onay | What may be offered and by whom |
| Müşteri yönetim modeli | Who speaks with the customer, who is told here |
| Yazışma ve ton | Language, form of address, how formal |
| Ürün ve teklif | What was promised in the contract and what was not |
| Veri politikası | Who is responsible when data are affected |
| Eşikler | Rhythm of messages, when management is told |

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

## Which job?

It is not working now, or has just been repaired: Job 1. It works, but they are angry, silent or looking around: Job 2. Both: Job 1 first; nobody can talk about the future while the mail is down.

## Job 1 — The incident

1. **The first five minutes:** what is affected, for whom, since when, what does the customer notice, who is working on it, who speaks with the customer (one person), could data of people be affected? Two lists: **known** (with source and time) and **not known**. What somebody thinks is in the second.
2. **The first message** goes out before the cause is known, within the time the context gives, otherwise within an hour of noticing it: what they notice, since when, what we do, when they hear from us again. See `references/messages.md`. Run `message` over it. To the person who has to answer for it on their side, and by phone to the most important ones. In it or beside it stands **a sentence they can pass on** to their own boss, without our part in it. What they have to do meanwhile, and what not (enter things twice), is in the first one.
3. **Each thing not known has somebody** who is there now; the one who is only asked for does not count. The steps have one order in the whole answer.
4. **The rhythm:** at the time that was named, also if there is nothing new. Same form, newest first. If the next time cannot be kept, say so before.
5. **Inside:** one page for management, after the first message and not before: what is affected, which customers, money and dates that hang on it, what is decided by whom (credit, press, more people), what we promised after the last time and whether it was done, the day on which the report is due and who writes it, next time.
6. **Until it works:** who does what by when; a way round for the customer that they can use today; who says "it works" (the customer, not our screen).
7. **Afterwards,** within the days that were named: `times` from the events, then the report: what happened, what the customer felt, how long, why it could happen (the chain, not a person), why it was not noticed sooner, what we have done, what changes with owner and day, how we see that it works. Cause only if proved; otherwise "what we know so far" and the day of the next version. `sla` with the contract's own rule for counting; the result goes to the one who decides about credits, not into the message.
8. Look after two and after six weeks whether the changes were made. Without that the report was paper.

## Job 2 — The customer at risk

1. **What lies behind it?** Put all there is in order of time: tickets, mails, reviews, invoices, use. Their sentences as they said them. Then: one fault, or the last of many? the product, the help, the price, a person, or has their own business changed? Our reading is marked, with what would prove it wrong.
2. **The answer to their mail, today:** what they said more than once is taken up as such ("you wrote twice about the keys"); each of their points has an answer, or a day; what is not repaired yet is said as not repaired, also if something smaller comes sooner. A check or a call that is promised can be kept on that very day, also by a stand-in.
3. **Ask them before planning.** One talk, half an hour, no defence and no offer: what happened from your side, what would have to be different by when so that you stay, who else decides. Prepare it: who speaks (not the one they are angry with, if it is about the person), questions, what is not said.
4. **Dates:** the last day to give notice, the renewal, their budget. The plan has to show something before that day, not by the end of the year.
5. **The plan:** three to five things, each with owner here and there, a day, and **a measure they have said counts**, with today's value. First something they notice within a week. `rescue` checks it.
6. **Not with money first.** A discount for somebody who cannot work with it buys three months. What may be offered, and for what, decides the one the context names; prepare the choice, not the promise.
7. **The talk between executives** if it has gone up there: the page for it comes from exec-sponsor-program.
8. **Each week** a look: what was done, what did they notice, still on the way? Agree before which sign means it does not work, and what then: a smaller contract, an orderly end, help with the move. A good end keeps the way back open.

## Check, then deliver

- Nothing stands as known that somebody supposes; times have a source and one time zone.
- `message` finds nothing; no name of a colleague, no supplier blamed, no "never again", no "brief".
- What the customer notices comes first, in their words, not the name of a server.
- Every "by ..." is a time somebody here has agreed to; if not, it stands as a question to them. The same date in message, plan and page.
- Credits, liability and money are only in the page for us.
- The plan shows something within a week and is decided before the day to give notice.

Output: Job 1 now: the message ready to send, the next one prepared, the two lists, who has to be told. Afterwards: the report for the customer and a page for us. Job 2: one page for us (what lies behind it, dates, risk, choice), the plan as the customer gets it, the questions for the talk. In a running incident the reply begins with the message, and everything else can wait.
