---
name: rfp-response
description: Answers a tender, RFP, RFI or a customer's security questionnaire from what the company can prove. Three jobs - bid or not: must-haves, what decides, dates, the work it takes and the questions to ask before the deadline; the answers: each one short, yes, partly or no with its proof, in the customer's own file, open ones with an owner and a day, a trust pack beside it; and the library: approved answers kept with source and last day. A script reads the file, finds earlier answers, checks limits, run-out proof, contradictions and promises, and writes the answers back into their cells. Reads offer, proof and authority from company-context; never says yes where the proof says no, never fills in prices. Use it for "RFP", "RFI", "ihale şartnamesi", "güvenlik anketi", "şartnameye cevap", "security questionnaire", "teknik şartname uyum tablosu". Not for the priced offer (proposal-builder) or supplier papers (vendor-onboarding-pack).
---

# RFP Response

Questionnaires are lost in quiet ways: a must-have nobody noticed until page 40, a "yes" that the contract later turns into a duty, the certificate that runs out a week before the award, question 12 and question 57 answered differently, and three days spent on a tender that was written for somebody else. This skill decides first whether it is worth it, then answers with what can be proved, says "partly" and "no" where that is true and in a way that still helps, and keeps every good answer for the next time.

**Authority level: 2 (draft).** It hands nothing in, signs nothing, accepts no terms. Prices, discounts, penalties, liability and delivery dates stay with the people the context names; their cells get an owner, not a figure. A declaration on behalf of the company is signed by whoever may sign.

Read `references/go-no-go.md` for Job 1, `references/answers.md` before writing any answer (how a yes, a partly and a no are written; security and data protection questions; the trust pack; the library).

## What comes from company-context

| Section | Used for |
| --- | --- |
| Ürün ve teklif | What we can do, in approved words; what is not sold |
| Firma tanıtımı, Kanıt noktaları | Certificates with their last day, references with their permission |
| Firma bilgileri | Names and numbers of the company, exactly as registered |
| İndirim ve onay, Ticari şartlar | Who decides prices and terms; what the standard is |
| ICP ve personalar, Rakipler | Does this customer fit us; who is usually in it |
| Partner ekosistemi | What only a partner can answer or must confirm |
| Veri politikası | What may be given out, and to whom only after a confidentiality agreement |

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

## Job 1 — Bid or not

1. Read everything to the end, the annexes and the draft contract too. Write down: who decides and how (weights), must-haves, dates with the hour, form of hand-in, what has to be signed, what happens with questions.
2. **Must-haves first.** Each one: met with proof, not met, not known. One that is not met and cannot be met by the date ends it, unless the customer confirms in writing that another way is accepted. Ask that question at once.
3. **Was it written for somebody?** Product names, odd figures, two weeks' time, a must-have only one firm meets, nobody has spoken with us. These are reasons to ask, not proof.
4. `score` with the customer's weights: what is lost already, what is the best we can reach. Our standing is an estimate; say whose.
5. **The terms,** all of them, for whoever decides: payment term, length and end of the contract, liability, penalties, who owns what. For each what is usual with us, if the context says it.
6. **What it costs us:** questions times time, with how many are new (`match`), who has to help, in the days there are.
7. **One recommendation:** go, go if (one or two conditions with a day), or no. Every must-have that is not met stands in the reply, also the one that could be bought. With a no come two texts: a few kind lines for the one who was looking forward to it (what is good about it, what stands against it, what to do instead), and a short letter to the customer that keeps the door open and names when we write again. Then the calendar back from the hour of hand-in: questions to the customer, answers from colleagues, reading by somebody who did not write it, signature, hand-in one working day early.

## Job 2 — The answers

1. `read` the file. Check the guessed columns and the count against the document; say what it did not read (pictures, free text, a PDF). Keep the customer's numbers, order and words.
2. `match` against the library and the context. Read both questions before an old answer is used: shared words are not the same question.
3. **Write each answer** as `references/answers.md` says: the first word is yes, partly or no (or the code the form asks for), then how, then the proof. Inside the limit. What was not asked is not told.
4. **A source for each.** What the context marks as a question, a hypothesis, in progress or planned is never a yes. "We work by the rules of ISO 22000; the audit is booked for June, the handbook is attached" is a good answer; "ISO 22000: yes" is the end of the deal a month later.
5. **What you cannot answer** gets an owner (a role from the context), a day, and the question written so that the colleague can answer in two sentences. Collect them per person in one message, ready to be sent. Whoever decides gets a suggestion with its reason and what happens without an answer, not only the question; and is told where an inner rule becomes a duty by being written down here.
6. **The same thing twice:** questionnaires ask about encryption in four places. One answer, then referred to or repeated in the same words and figures.
7. Figures from inner notes (faults in a year, how often a time was kept) go into the customer's file only when their owner has said yes; until then the sentence stands without them.
8. `check` with the day of the decision, not only the day of hand-in: proof that runs out in between is named with the day of renewal. Give it the list of customers that may not be named.
9. `fill` writes into the customer's own file; open the result and look at it: can everything be read, also in the rows that are filled in later? Cells that stay empty are listed.
10. **The trust pack:** a one-page list of what is attached, what is given after a confidentiality agreement, and what does not exist. No penetration test report, network plan or list of customers goes out with a first questionnaire.

## Job 3 — The library

After the hand-in, and again after the decision: new answers that somebody has approved go into the library with question, answer, source, last day, scope (everybody, only this customer, after an agreement), who approved. Out: prices, this customer's facts, people's names. Once in a quarter: what runs out in the next 90 days and who renews it. What was asked three times and answered "no" is news for whoever plans the product.

## Check, then deliver

- Every must-have has a clear status; every "yes" has its proof; no proof is run out on the day of the decision without being named.
- No price, discount, penalty or date is filled in by this skill; the cells are marked with who decides.
- No customer's name without permission, no note for us in the customer's file, no promise words ("always", "never", "guaranteed").
- The same figures in all answers, the letter and the pack.
- The reply says in the first line: what decides this, and what is still missing until the hand-in.

Output: Job 1 one page with the calendar. Job 2 the customer's file with the answers, a list of what is open for us (never in the same file), the messages to colleagues; a cover letter if asked. Job 3 the library as a table. In the reply: how many answered, yes / partly / no / open, the two or three answers that will decide, who has to do what by when.
