---
name: vendor-onboarding-pack
description: Gets us into a customer's supplier system without three rounds of mails. Three jobs - the papers: what their purchasing asks for against what we have, each ready, too old, run out or missing, who gets it where, and what somebody has to agree to before it is given; the form: each field from the company's registered facts, tax, bank and registry numbers checked for typing mistakes, questions about quality, data protection and ethics answered only as far as they are true, declarations left for whoever may sign; and the covering message with a list, a reminder, and afterwards what runs out when. A script compares dates and conditions and checks numbers. Reads company facts and certificates from company-context; signs and sends nothing. Use it for "tedarikçi kaydı", "tedarikçi formu", "satın alma evrak istiyor", "vergi levhası, imza sirküleri istediler", "vendor registration", "supplier onboarding". Not for a tender or security questionnaire (rfp-response).
---

# Vendor Onboarding Pack

The contract is agreed, and the first invoice waits for five weeks: the activity certificate was four months old, the IBAN had a digit too many, somebody sent the managing director's identity card by mail because it stood in a list, and nobody knew who keeps the signature circular. This skill makes one round of it: everything that is asked for, in the state it has to be in, each thing that needs somebody's yes asked beforehand, and a message the buyer can tick off.

**Authority level: 2 (draft).** It signs nothing, uploads nothing, sends nothing, accepts no terms. Declarations (ethics, sanctions, data protection, general conditions of purchase) go to whoever may sign. Papers with people's data, internal figures and bank details leave only after the person named in the context has said yes.

Read `references/papers.md` for Job 1, `references/form.md` for Job 2 and 3.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Firma bilgileri | Name as registered, tax office and number, address, who may sign; or the place where it is kept |
| Firma tanıtımı, Kanıt noktaları | Certificates with their last day, references with permission |
| Ticari şartlar | Our payment terms against theirs |
| Kişiler ve iç linkler | Who keeps which paper, who decides |
| Veri politikası | What may be given to whom |
| Yazışma ve ton | The covering message |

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

## Job 1 — The papers

1. **Read the request as it is written:** paper, condition (how old, original, certified), must or on request, in which form, by when, to whom. What they wrote decides, not what is usual. "Current" without a number: ask, or take three months and say so.
2. `papers` with the day on which it is handed in, not today. Each one: ready, too old, run out, missing, ask first, not clear.
3. **Look at the papers themselves,** where you have them: the right company (the group has three), all pages, legible, the address the same everywhere, the people who sign still the same as in the register. A new manager or a move makes an old paper wrong whatever its date.
4. **Ask first:** signature circular (names, signatures, often identity numbers), identity papers, balance sheet, shareholders, list of customers. For each: is it really needed, is there something with less in it (a registry extract instead of an identity card, a letter from the bank instead of an account statement), who says yes. Offer the buyer the smaller one.
5. **The buyer hears today** what will be late and why, in a sentence that says enough and not too much; not on the last day. Our own yes comes before we offer them something instead.
6. **In order of time:** what takes longest first (notary, chamber, original by post), with who gets it where and by when. Count working days back from the day of hand-in and leave two spare.
7. What they did not ask for is not sent.

## Job 2 — The form

1. Go through field by field: answer, source, or who knows it. Company facts exactly as registered, in all places the same way.
2. `numbers` for tax number, IBAN, registry number, mail address. A right check digit does not mean the right account: bank details are compared with the bank's own paper.
3. **Bank details** go out once, in the way the buyer names, and the covering message says: if somebody ever writes to you that our account has changed, call the number you already have. Somebody who asks us for a change of account by mail gets the same answer.
4. **Yes and no questions** (certificates, number of staff, insurance, sub-contractors, data protection): only what can be shown. "No" or "not applicable, because" is an answer. A cross in the wrong place is a declaration.
5. **What has to be signed or accepted:** list with what it says in a sentence, what in it differs from our terms (payment after 90 days, penalties, audit in our offices, liability), and who decides. Nothing is ticked beforehand. Larger contracts go to whoever checks contracts.
6. Fields nobody can fill stay empty and are in the list, never guessed. In the draft one colour for "empty, somebody has to decide" and another for "answered, please look once more"; both go before it is sent. For every condition that is not accepted there is a sentence ready for the buyer.

## Job 3 — Hand-in and afterwards

1. **The covering message:** what is attached, in their order and with their names; what comes when; one question if there is one. File names so that the buyer knows what it is: `02_Faaliyet-Belgesi_2027-01-12.pdf`.
2. Who confirms that it is complete, by when; a reminder three working days later, short.
3. When it is done: supplier number, portal and who has the access (a shared address, not a person), what they want on the invoice, day of the next renewal. This goes to finance and into the CRM.
4. `soon` once a quarter: what runs out, who gets a new one. So the next request takes an hour.

## Check, then deliver

- Every line of the request has one state, the same in table, messages and reply; the numbers add up to what was asked for, and nothing counts as sent that the table calls missing.
- Ages are counted on the day of hand-in; no paper is called valid because "it usually is".
- No identity number, no private phone number in the reply or in a message; the eleven-digit number of a person is not written anywhere.
- Nothing is ticked, signed or accepted in the draft.
- Nothing sounds as if it had been sent. A mail that looks like fraud is answered by nobody and shown to whoever looks after IT, or to the management if nobody does.
- A message to a colleague has one thing in each line: what, in which state, by when.

Output: the table of the papers in the order of what has to be done (one sheet), the filled-in form or the list of fields with answers, the messages (to colleagues who have to get something, to the buyer), the list of declarations for whoever signs. The reply: can it be handed in on the day, what holds it up, who has to do what today.
