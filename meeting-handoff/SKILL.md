---
name: meeting-handoff
description: Hands over cleanly: a booked first meeting from BDR to AE, and a signed customer from AE to account manager. Four jobs - a one-page note for the AE (why the buyer said yes, known versus assumed, promises to correct, gaps); an acceptance check against the meeting criteria (accept, clarify, return); drafts that cut no-shows - confirmation, reminder, reschedule reply, one follow-up; and the account hand-off after the signature (what was signed, each promise kept or wrong, goals, people, first 90 days). Branches for sales-led, PLG and partner-sourced meetings. Reads ICP, sales process, authority limits and proof from company-context; never sends, invites or writes a CRM without approval. Use it for "toplantıyı AE'ye devret", "devir notu", "handoff note", "toplantı teyidi", "no-show", "gelmedi", "kabul edeyim mi", "imzaladılar, KAM'a devret", "hesap devri". Not for call summaries (sales:call-summary), meeting prep (sales:call-prep), or a success plan (value-ledger).
---

# Meeting Handoff

A first meeting is often lost between the booking and the call. The AE walks in without knowing why the buyer said yes and asks again what the BDR already heard; a promise the BDR made to get the meeting (a discount, a guarantee, a reference) surfaces in front of the buyer and has to be walked back; a meeting that never fitted the criteria takes an AE's hour; the invite is forgotten and nobody confirms; a no-show is chased five times, or never. This skill carries what was said, separates it from what was assumed, catches the promises that cannot be kept, and drafts the few messages that get the buyer to the call.

**Authority level: 2 (draft and recommend); 3 for CRM updates, only with approval.** The skill never sends a message, adds a recipient, creates or changes a calendar invite, or writes to a CRM on its own. Accepting or returning a meeting is the AE's or the manager's decision; the skill recommends. Price, discount, terms and exceptions stay with the owners the context names and appear as `[[KARAR: ... · sahibi: <rol>]]`.

The method is plain markdown. Read `references/handoff-note.md` before writing the note or the acceptance check: the note's format, the qualification fields by framework, the promise check, and the PLG and partner variants. Read `references/no-show-messages.md` before drafting messages: the message set, timing defaults, rules and patterns in Turkish and English. `references/company-context.template.md` shows the context sections the skill reads.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Satış süreci ve CRM kuralları | Meeting acceptance criteria, the qualification framework, who owns the meeting on the AE side, opportunity stage and required fields |
| GTM motion | The branch: sales-led, PLG or partner-sourced |
| ICP ve personalar | Fit, and which roles should be in the meeting |
| Ürün ve teklif, Messaging, Kanıt noktaları | Checking what the BDR said; what the messages may say (the agenda, permitted proof) |
| İndirim ve onay, Ticari şartlar | Which promises are outside authority, and whose decision they are |
| Rakipler | Competitive risk, and how the AE can answer it |
| Partner ekosistemi | A partner-sourced meeting: the partner's role and registration |
| Yazışma ve ton | Register and language of the messages |
| Veri politikası, Eşikler | What may be written about people; consent; message timing if the context sets it |
| Araçlar | The CRM, calendar and e-mail tools to draft in |

If the context has no acceptance criteria or framework, use the default minimum in `references/handoff-note.md` and label it as an assumption, with a question to settle it. If a section is stale (an expired price list), keep its figures out of the note and the messages and say it needs a refresh. Without a context, ask once for the meeting criteria and who owns the meeting, or work from the user's notes and leave visible placeholders.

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

## Step 1 — Gather the facts of the meeting

From whatever the user gives (BDR notes, a call-block-sheet record, hook-research output, a CRM record, a product-usage export, a partner's e-mail):
- date, day, time and **time zone**; convert relative dates ("önümüzdeki perşembe", "next Tuesday") from the date of the notes, say which you assumed, and give the time in the buyer's zone, plus the AE's if it differs;
- length, channel (as given; do not invent a link), who owns it on our side;
- attendees on the buyer's side by role, and who is missing (the decision maker, security, procurement).

## Step 2 — Separate what was said from what is thought

Sort every point into three:
- **Said:** what the buyer said, quoted or closely paraphrased and attributed to the role that said it.
- **Thought:** the BDR's reading or a hypothesis, labelled `(hipotez: ...)` / `(hypothesis: ...)`.
- **Unknown:** what nobody asked yet.

Leave out what does not belong in a business record: remarks about someone's health, family or private life, anything said in confidence, opinions about the person. Contact details come only from the CRM or the user's list, never from a personal social profile or a post. Write people by role in anything shared beyond the AE if the data policy says so.

## Step 3 — Check the promises

List every commitment made to the buyer, in the BDR's words: the agenda, a demo of something, materials to send, people who will attend, and anything about price, discount, trial, terms, delivery, guarantees, references or features. Give each a status:
- **Keep:** within the context (an agenda, a demo of an existing capability, approved material).
- **Correct before the meeting:** a claim the context does not support (a guarantee, a figure, a feature), a competitor statement, a reference used beyond its permission, or a commitment outside authority. For each, say what the context allows and how the AE can correct it honestly. Authority questions become `[[KARAR: ... · sahibi: <rol>]]` with the owner from the context's approval table.
- **AE to confirm:** plausible but not the BDR's to promise (a technical deep-dive, a pilot, a named reference call).

The messages never repeat a promise that has to be corrected.

## Step 4 — Acceptance check

Hold the meeting against the context's criteria and framework (or the default minimum, labelled): fit, a stated problem or trigger, a role that can speak to it, the right people, an agreed time. Recommend one of:
- **Accept:** with the gaps to cover in the meeting.
- **Clarify:** what exactly is missing, who asks it and by when, before the meeting.
- **Return:** the reason, what would make it acceptable, and where the account goes instead (nurture with a revisit date, self-serve, a partner, another owner).

The recommendation shows the criteria it used and that the decision is the AE's or the manager's.

## Step 5 — The hand-off note

One page, about 400-600 words not counting the message drafts, in the format of `references/handoff-note.md`: header, why they said yes, said / thought / unknown, attendees and who is missing, promises and their status, qualification table, risks, questions for the meeting in order, acceptance recommendation, CRM draft. The AE should be able to read it in two minutes and walk in without repeating the BDR's questions.

## Step 6 — Messages

Draft only what the situation needs, from the set in `references/no-show-messages.md`: confirmation right after booking, a reminder the business day before, a short reply to a reschedule request, and one follow-up after a no-show with two or three concrete slots. After that, at most one short last note, then nurture with a revisit date or trigger: no chasing. Each draft:
- is in the buyer's language and register, with the day, date, time and time zone written out; slots and the reminder fall on the buyer's working days and public holidays, not ours (Sunday to Thursday in Saudi Arabia, the UAE from Monday to Friday; check the country when unsure and say which week was used);
- states the agenda in the buyer's terms, from what they said;
- contains no internal information (product-usage figures, CRM notes, win-loss, another customer's details), no unsupported claim, no proof beyond its permission and no promise that Step 3 marked for correction;
- creates no urgency of our own (an invented deadline, a usage cap we watched, a limited offer); urgency comes only from the buyer's own dates;
- honours any channel preference or refusal the buyer stated ("e-posta ile", "don't call my mobile"); a refusal to be contacted ends all messages;
- has no recipient added and is never sent; it comes from the owner the context names.

## After the signature — from the AE to the account owner

When a deal is signed and somebody else looks after the customer from now on, read `references/account-handoff.md` and write that document instead of the one-page note; Steps 1 to 3 apply to every talk since the first call. Three things decide whether it is any good:
- **Every promise is held against what was really bought,** not only against what the product can do: a feature of the larger package promised to somebody who signed the smaller one is a wrong promise. The one who made it corrects it before the new owner is introduced.
- **Every amount and date is counted** from list price, discount, quantity and start: month, year, end, last day for notice.
- **Nothing the next one needs is taken for granted:** the company's trade and city, days on which nobody may call, what the customer owes us, what was never asked.
Drafts for the customer (corrections, introduction) stand in a second file without anything internal. The success plan itself is the new owner's first job (value-ledger).

## Motion branches

- **Sales-led:** the steps above, BDR to AE.
- **PLG:** the meeting comes from a product signal. Usage facts go into the note for the AE, labelled internal; they never appear in a message to the buyer as something we watched ("you're at 20 of 20 seats") unless the company's policy says usage-based outreach is allowed, and then only in the words the policy approves. Name the self-serve or success owner if the context has one.
- **Partner-sourced:** add the partner's role in the meeting, who leads, and the registration status (partner-co-sell's deal registration check). Internal evidence stays out of anything the partner sees.

## Check, then deliver

- Date, day, time and time zone are right and consistent across the note and the messages.
- Said, thought and unknown are separated; nothing private about a person, no contact detail from a personal profile.
- Every promise has a status; anything outside authority has a decision owner; no message repeats a promise to be corrected.
- The acceptance recommendation shows its criteria and says whose decision it is; criteria not in the context are labelled assumptions.
- Messages are drafts, without recipients, with no internal data and nothing beyond the context's claims and permissions.
- The note, without the messages, is about 600 words or fewer (count them); if longer, cut repeats between sections first, then the qualification table to its gaps.
- The reply says the same as the files: check each claim the reply makes about them ("no message mentions the price", "all slots are business days") against every file, internal drafts included, before sending it.

Deliver the note (markdown, or a document or CRM note draft if the environment has one) and the messages in one file, the messages under their own heading. In the reply: the meeting in one line (who, when, why), the acceptance recommendation, the promises the AE must correct first, and which messages are ready. Offer the follow-ups: AE meeting prep (sales:call-prep), a practice round for the meeting (roleplay-sparring), the registration check for a partner-sourced deal (partner-co-sell).
