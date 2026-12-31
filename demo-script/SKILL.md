---
name: demo-script
description: Turns what a buyer said in discovery into a product or service demo that shows it. Two jobs - before the demo, a run sheet to present from (opens with their problem, two or three moments to remember, each with what is on screen, words to say, a question, who it is for), a shorter version, answers to the questions they will ask, and a readiness list (features confirmed or not, plan or package, demo data, fallback, owner and date); after the demo, what landed in their own words, claims to correct, open questions with owners, the next step and a follow-up draft. A script checks time, needs, people and features. Reads offer, packages, proof and competitors from company-context; never shows a real customer's data or a feature that does not exist, never sends. Use it for "demo hazırla", "demo akışı", "demo script", "demoda ne göstereyim", "demo sonrası", "demo bitti". Not for discovery questions or scoring (discovery-kit), practising it (roleplay-sparring) or slides.
---

# Demo Script

Most demos show the product. The buyer came to see their own problem. The usual one opens with ten minutes about the seller, walks the menu from left to right, reaches the thing the buyer asked about at minute thirty-five and ends with "any questions?". On the way it shows a feature that is in another package, a screen with a real customer's data and something that is planned for spring. This skill starts from what the buyer said, puts it on the screen in the first ten minutes, and checks beforehand that everything shown exists, works and is in what they would buy.

**Authority level: 2 (draft).** It writes what the user will say and show. It sends nothing, opens no demo account and changes no environment. A date for a planned feature, a service level, a price or a discount is not said unless the context gives it and the user may say it.

Read `references/demo-flow.md` for Job A and `references/after-the-demo.md` for Job B.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Ürün ve teklif | What exists, what each package holds, the approved words for it. What is not there is "to verify", also when a colleague is sure |
| ICP ve personalar, Messaging | What each role usually cares about: a reason to ask, never something they said |
| Kanıt noktaları | A story or figure to tell while showing, within its permission |
| Rakipler | What may be said when another product comes up |
| Fiyat listesi, İndirim ve onay, Ticari şartlar | The line for the price question; what is not promised |
| Satış süreci ve CRM kuralları | What this stage needs before the next one: the step to ask for |
| Veri politikası, Yazışma ve ton | Demo data, recordings, register |

What the buyer needs comes from the user: call notes, a transcript, a discovery scorecard, the open-items file (`acik-konular.md` / `open-items.md`) that discovery-kit starts. Without any of these, say that this would be a tour, and offer three questions to ask before the demo or in its first five minutes; then write the flow around the answers they may give.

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

- **Before** when a demo is planned or the user asks what to show or say.
- **After** when the user brings notes, a transcript or an impression ("it went well").

Discovery questions and qualification are discovery-kit; practising the demo with Claude as the buyer is roleplay-sparring; a slide deck is another tool. A demo of a service (a security team, a migration, a consulting job) is a demo too: what is shown is a sample report, a plan, a worked example.

## Job A — Before

1. **What they said, ranked.** Take the needs from the notes with their words and source, and rank them: what costs them most, what has a date, what the person who decides cares about. What we only assume stays marked. People nobody has spoken to have no needs yet; they get a question in the first minutes.
2. **What we can show.** For each need: which feature, in which package, confirmed by what. Something the user or a colleague said is in the product, and the context does not have, is "to verify": who checks, by when, and what the demo is without it. When the main scene rests on such a thing, that is the first line of the reply, with a message to the colleague who can check it today. If the answer is no, the demo says so in its first minutes, corrects what was claimed, and shows the nearest thing that does exist; it does not hope nobody asks. Planned features are not on the screen. A feature above the package they would buy is shown only with that said aloud. Say also what it cannot show for their problem (nothing from before it was installed, for example): better from us today than found out in the trial.
3. **Two or three moments.** For each: the sentence they should repeat to a colleague afterwards. The strongest comes first. Everything nobody asked for goes to a list called "only if they ask".
4. **The run sheet** by `demo-flow.md`: opening with their problem and a check that it still holds, the moments, room for questions, the next step. Each part has the time, what is on screen, what is said, what is asked, who it is for. Words are written to be spoken by this user, short enough to leave silence.
5. **People and time.** Somebody joining late or leaving early (`arrives`, `leaves`) moves the parts that are for them. Somebody who may not come: what falls out. A version for when only twenty minutes are left.
6. **Readiness.** Demo account and data (invented, never a customer's, also not a former one's), connection, sound, second device, who clicks and who talks; for every shown part a fallback that works without the thing that fails. Each with an owner and a date before the demo, and one full run-through.
   Two versions of a part that waits for an answer stand side by side in the sheet, each with its own times to the end, and with the day on which it is decided.
7. **Questions they will ask,** with the answer the context supports or "I'll find out by Thursday". Price, the rival they named, their open questions from before: each gets a line.
8. **Run `check`** (with `--short 20`, and once per `--variant` when there are two) and read it before writing the final version. A flag is fixed or explained.

Output: one document to present from (a Word file unless the user works otherwise; at most three pages and about 1,800 words, the internal page not counted): at the top the demo at a glance (what the hour is for, a line per part with its time, which times are fixed, what goes first when it runs late, the step to ask for), then the run sheet, the short version, the questions. The internal points (readiness list, what is not shown and why, promises to correct) are on a last page of their own, since the sheet may be open while the screen is shared. The script's input is kept as JSON next to it and named in the reply as an internal working file. In the reply, a short message the user can send to confirm who comes, what they want to see, and what will not be there on the day.

## Job B — After

1. **What happened, in their words.** Each reaction with its quote or what was seen. Silence, politeness and "send us something" are written as what they are.
2. **What we said that may not be true.** Go through our own statements first: package contents, integrations, data location, response times, dates. Compare with the context and with what a colleague signalled. Each doubtful one: what was said, what the source says, who checks by when. A doubtful statement about data location, security, compliance or a guarantee is taken back the same day, even without the answer yet; the others within two working days. Write the message to the colleague who has to check, too.
3. **Questions left open,** each with the role that can answer, a date, and when the customer hears.
4. **Where the deal stands:** what the demo confirmed, what is still missing (the person who signs, a measurement, a date), by discovery-kit's elements when the context has a framework. No score is invented here.
5. **The next step.** One thing with a day, the people it needs and a reason that is theirs. A plan counted back from their date has slack in it, and what we assumed is marked. "They will come back to us" is replaced by a proposal the user can still make today.
6. **The follow-up draft** by `after-the-demo.md`: short, their problem in their words, what was asked for, the line on what is taken back, the next step. The user's own wish for it (tone, attachment) is followed.

Output: one page and a half at most (a Word file, or markdown when the user works that way), the mail as a block in the reply, and a CRM note draft of three lines when the context has CRM rules. `check` is only for Job A. A rule or law from outside the context is named with its source and date, and marked for the person who has to confirm it.

## Check, then deliver

- The first thing on screen is what they said matters most, within ten minutes.
- Every part has a need with a source, or it is not in the flow.
- Every shown feature is confirmed by the context; its package is said when it is not theirs. Nothing planned, nothing that belongs to a customer.
- The times add up to the meeting, with at least a fifth for their questions and five minutes for the next step.
- No day is promised to the customer for something that depends on a person who has not agreed yet or on a figure we do not have.
- No price from a list past its date, no discount, no service level, no claim about a rival without a source.
- Every promise already made that the context does not support is on the list to correct, not in the script.
- The user can present from it without reading: short lines, spoken words.

In the reply: what was changed from the user's plan and why, what must be verified before the demo and by whom, the next step to ask for.
