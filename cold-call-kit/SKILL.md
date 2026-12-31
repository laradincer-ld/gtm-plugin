---
name: cold-call-kit
description: Writes what a BDR says on a cold call to one kind of buyer and improves it from real calls. Jobs - the kit: opener with a request for permission, the reason in half a minute, questions with a follow-up for each answer, the ask for the meeting, the ten objections heard most with a short answer and the point to let go, switchboard, voicemail and a decent exit, on one page for the phone plus the objections, in Turkish or English; after a few blocks, where calls end, which objections come, what to change first and whether a difference between two openers means anything; or one line for one objection. A script checks seconds, facts that may not be said and the call log. Reads ICP, messaging, proof and competitors from company-context; never calls. Use it for "arama metni", "soğuk arama script'i", "telefonda ne diyeyim", "mail atın diyor, ne derim", "cold call script". Not for today's list and logging (call-block-sheet), practice (roleplay-sparring) or e-mails.
---

# Cold Call Kit

Most call scripts are written to be read, by somebody who will not make the call. The opener takes twenty seconds and says nothing about the person at the other end. The questions can be answered with no. The objection page has clever comebacks that nobody says aloud, and nobody knows where in the call people hang up. This skill writes few lines that can be spoken, says honestly what is known and what is guessed about the buyer, knows when to let go, and changes the text by what happened in real calls.

**Authority level: 2 (draft).** It calls nobody and writes no CRM. A price, a discount, a delivery date or a customer's name is said on the phone only when the context allows it for this sender.

Read `references/call-parts.md` and `references/objections.md` for Jobs A and C, `references/after-calls.md` for Job B.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Who is called, what their day is about, who else is there |
| Messaging, Ürün ve teklif | The one or two sentences of the reason; what we can really do |
| Rakipler | The answer to "we have somebody": what we do, never what is wrong with them |
| Kanıt noktaları | Proof by name or without, in the words that are permitted, for the phone too |
| Satış süreci ve CRM kuralları | What counts as a first meeting, how long, who comes along: the goal of the call |
| İndirim ve onay, Fiyat listesi | What may be said when they ask about price |
| Yazışma ve ton, Veri politikası | Siz or sen, how the company name is said; where numbers come from; calls and recordings |

From the user, when there is any: call notes, a log, recordings turned into text, the way they open a call today. These outrank everything typical. Without them the kit is a first version and says so.

**Rules on the phone.** Follow the company's policy. Where there is none, say once what has to be looked up before the first block (in Turkey İYS and the right to refuse; in the UK the TPS and Corporate TPS registers; whether calls may be recorded). Where the context marks this Kapsam dışı / Out of scope, no note about it. A person who does not want to be called is not called again, by anybody, whatever the kit says.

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

- **Kit** when the user wants a script, a call guide, or the texts for a new persona or language.
- **After the calls** when there are notes, a log or transcripts from real calls and a kit or a habit to improve.
- **One line** when they ask about a single moment ("mail atın diyor, ne derim?"): in the chat, the line, why, what comes next, when to let go. No file.

## Job A — Kit

1. **One persona, one reason, one goal.** Two personas are two kits. The goal is the meeting as the context defines it, with minutes and who joins; not a sale, not a qualification.
2. **What may be said.** List the facts with their status: approved, proof, anonymous proof; hypothesis, internal, expired. The first three can be said. A hypothesis is asked ("is that so at your place?"). The rest stays out, also from the trainer's notes on the card.
3. **Write the call** by `call-parts.md`: who I am and that we have not spoken; permission; the reason; three questions with what to say after the likely answers; the bridge to the meeting; two times; the exit. Before the first question the caller talks for at most about thirty seconds.
4. **With and without a hook.** The same call has two or three beginnings: a dated fact about the company, no hook, a name somebody gave. Everything after that stays the same, so that it can be learned.
5. **Ten objections** by `objections.md`: the user's own calls first, in the order they are heard; then the ones to be expected here, marked as expected. Each with what it usually means, an answer of one or two sentences, one question, and when to let go. Price and "where did you get my number" are always among them.
6. **Switchboard and voicemail.** Honest, short. No trick to get past somebody.
7. **Run `check`,** then read every line aloud once. What cannot be said in one breath is cut.
8. **A second language** is a second kit with the same skeleton, not a translation: other greetings, other politeness, another way to ask for time.

Output: a Word file unless the user works otherwise, three pages at most (about 1,000 words). Page 1 is the card for the phone: the call from top to bottom with the words to say in large type and nothing else. Pages 2 and 3: the objections, switchboard and voicemail, and a short box with what must not be said, what is assumed and what to settle. The script's input stays next to it as an internal file. In the reply: the first two lines of the call, what is assumed, what is not said and why, and how to practise it.

What the user or their manager wants in the text and what does not belong there (a discount in the first minute, "we are the cheapest", a customer's name) is answered in one or two sentences with what is said instead.

## Job B — After the calls

1. **Bring the material into one table** by `after-calls.md`: one row per dial, how far it got, what was said against it, which opener. What the notes do not say is left empty, not guessed.
2. **Run `stats`.** First what should not have happened (somebody called again after a no). Then where most people are lost, by number of people.
3. **Look at that place only.** Lost in the opener: the first ten seconds. After the reason: it is not their problem, or not said as theirs. After the questions: we asked and offered nothing. At the ask: too big, too early, or no time offered. Read the notes or transcripts of exactly those calls and quote them.
4. **Change one thing,** write the new line next to the old one, and say how many calls until the next look. Two openers can seldom be told apart by numbers in one person's calls: use `size` and say so; then decide by listening, not by a percentage.
5. **The objections:** new order by how often they came; a new answer where the call ended right after ours. Three independent calls make a pattern (or the context's threshold); then offer it to the context (company-context-builder).
6. **What worked** is kept word for word.

Output: one page (what happened with the numbers and their base, where calls end with two or three quotes, the one change, the next look) and the updated card.

## Check, then deliver

- Every line can be said in one breath and sounds like the user, not like a brochure.
- The caller says who they are, that this is the first contact, and why they call, before any question about the buyer.
- Nothing invented about the buyer's problems; hypotheses are questions.
- No figure, name or claim outside the context; competitors are not judged.
- Each objection has a point at which we let go; a request not to be called ends everything.
- What comes from own calls and what is only expected can be told apart.
- Page 1 fits on one page and can be read while speaking.
- Numbers in Job B show their base; small samples are called small.
