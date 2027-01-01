---
name: event-playbook
description: Runs a fair, an own evening, a webinar or a stand at a conference from six weeks before until the last contact has an owner. Three jobs - before: the goal in conversations, whom we want to meet, a calendar back from the day, whether the people on the stand can hold that many talks; the day: a capture card of five fields, three questions, who does what, the last ten minutes; after: each contact once, sorted by what they said, refusals out, customers to their owner, a day and a person for each, first messages ready. A script counts people, days and contacts. Reads ICP, offer, proof and sending rules from company-context; never sends or imports. Use it for "fuara gidiyoruz", "etkinlik planı", "webinar hazırlığı", "fuardan döndük, liste bu", "standda ne soralım", "event playbook", "fuar sonrası takip". Not for whether and how to run a whole campaign, or what it brought (campaign-builder), or a list against the CRM (data-hygiene).
---

# Event Playbook

Money for an event is spent before it begins and lost in the week after. The stand was full, 140 cards lie in a box, and on the following Thursday somebody starts at the letter A. The man who said "we have to decide by March" gets the same newsletter as the student who wanted a pen. This skill starts from how many good conversations are wanted and who can hold them, makes the note of a talk so short that it is really written, and has the sorting, the owner and the first message ready the morning after.

**Authority level: 2 (draft).** It sends and imports nothing, books nothing, spends nothing. Whether somebody may be written to is the company's rule; who asked to be left alone is not written to.

Read `references/before.md` for Job 1, `references/the-day.md` for Job 2, `references/after.md` for Job 3.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Whom we want to meet; who is friendly but no buyer |
| Ürün ve teklif, Messaging, Kanıt noktaları | What is shown and said; what may be said there |
| Satış süreci ve CRM kuralları | Who gets which contact, in which time, which fields |
| Gönderim altyapısı, Veri politikası | Who may be written to, where refusals are kept, what has to be said when a card is taken |
| Yazışma ve ton | The first messages |
| Partner ekosistemi | A shared stand: whose contact is it? |
| Eşikler | Answering times, how many a person can look after in a day |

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

## Job 1 — Before

1. **The goal is a number of conversations of a certain kind,** not of cards: "25 talks with IT managers of firms over 200 people, 8 of them agreed before". If more is hoped for than an event can give, say in a sentence what it can bring (talks, next meetings) and what it cannot (signatures).
2. **Whom do we want there?** With a list of accounts each one gets a decision: invite first, second, in another way (with the reason), not. Customers, open deals, the list of wanted accounts, people who said "later". Who of them is likely to come? Times are agreed before; what happens by chance is extra.
3. **Calendar:** `calendar` back from the day; each line with who does it and how long it takes, checked against the hours and days they have. What is late already is said first, with what can still be done.
4. **People:** `staff`. Can these people hold that many talks? If not: more times agreed before, another person for the full hours, a smaller goal. Who talks, who brings people over, who looks after customers.
5. **What one does at our stand** in two minutes: one thing to see or try, which begins a talk. Nothing that has to be explained first.
6. **The half hour with the team** a week before: three questions, capture card, what is not said, who takes whom over.
7. **The first texts are part of the plan:** invitation (one for those who know us, one for the others), reminder, and the card ready to print. What is not known yet (address, title of the talk) is a marked gap in the text, not a reason to come back later.

## Job 2 — The day

1. **Capture card** with five fields at most: who (card or badge), what they said (their words), what they want from us, by when, what we promised. One tick for how hot. Under a minute, works without network. Said who holds it: the one who talks, not the guest.
2. **Three questions** that separate a buyer from a visitor in two minutes, from the ICP; what to do after each answer; a friendly end for everybody else.
3. Who is where when, breaks, one person who looks at the cards at noon.
4. **Ten minutes at the end of each day:** every card read aloud, what is missing added while it is still known, the three that cannot wait get a message the same evening from the one who spoke with them.

## Job 3 — After

1. **Clean first:** each person once (notes of both lines kept), colleagues, students, competitors, suppliers out, refusals out. An own customer goes to its owner with the note, not into the follow-up.
2. **Sort by what was said and done,** not by title or by who was kind: wants to talk (asked for price, date, a visit, named a deadline), compares (asked how, has the problem, saw the demo), wants to know (took something, listened). `sort` with rules made from this event's notes; then read all of the first group and ten of the last by eye. Put right what a rule cannot see ("we have just signed with somebody" is no buyer, however long the talk).
3. **Owner and day for each.** `sort` shares them out by what each person can do in a day. If somebody has room left on the first day, the next group moves up. If it cannot be done in the time promised, say it in the first line, with the choice: more people, or the last group gets one general message.
4. **First messages:** for each of the first group one of their own, with what they said and what was promised; times that are offered do not clash with each other. For the second group too the text stands complete for each person in the list, so that nobody has to put it together from two files. One text for the second group with a place for the one sentence that is theirs. One short one for the rest. The sender is the person they spoke with, if that person looks after them; otherwise the first sentence says who hands over to whom.
5. **Promises made at the stand** in one list: what, to whom, who, by when. Something nobody may promise goes to the one who decides, before the message goes out.
6. **For the next time:** talks held against the goal, what was asked most, what did not work at the stand, in five lines while it is fresh. Conversations after 30 days and opportunities after 60: two days in the diary with a name. What it brought in money is worked out by campaign-builder.

## Check, then deliver

- The groups together make the number of lines: contacts, twice, left out, customers.
- Nobody who refused, no colleague, no competitor in the list; every customer has its own owner.
- Each one in the first group has a reason in their own words, a person, a working day and a text.
- No day on a holiday or when the person is away.
- Nothing is promised in a text that the offer or the authority does not cover.
- The first thing to do stands in the first line: who has to call whom today.

Output: Job 1 one page with goal, calendar, people, open points; the list with a decision for each account; invitation and card. Job 2 the card and a page for the stand (prints on one sheet each). Job 3 the list (one table, ready to work down), the messages to the first group, the two general texts, the list of promises. What is only for the one who leads is a file of its own. The reply: how many are in which group, who cannot wait, what does not fit into the time, what has to be decided.
