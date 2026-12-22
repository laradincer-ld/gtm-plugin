---
name: discovery-kit
description: Prepares and scores discovery calls for B2B deals. Before the call - a one-page prep with sourced hypotheses, the gaps by the company's qualification framework (MEDDPICC, SPICED, SPIN or its own gate), a question tree from opening to next step, technical questions, what not to claim and the next step to ask for. After the call - a qualification scorecard from notes or a transcript, each element scored with the buyer's own words as evidence, red flags, the stage the context's rules allow, the next step, the figures a business case needs and a CRM note draft. Reads sales process, offer, ICP, messaging and competitors from company-context; never invents what the buyer said or writes a CRM. Use it for "discovery hazırlığı", "keşif görüşmesi", "soru listesi", "MEDDPICC", "qualification", "görüşme sonrası skor". Not for a one-page call brief (sales:call-prep), a call summary (sales:call-summary) or a priced proposal (proposal-builder).
---

# Discovery Kit

Discovery decides the deal more than the proposal does, and it goes wrong in four ways. The rep arrives with a pitch instead of hypotheses, so the call becomes a demo. The questions follow a framework's letters instead of the buyer's situation, so the buyer feels interrogated. After the call, hope fills the scorecard: "budget: yes" because nobody said no. And the numbers the business case will need (how many people, how many hours, what it costs today) are not asked, so the ROI later rests on guesses. This skill prepares the call around testable hypotheses and scores it afterwards only on what the buyer actually said.

**Authority level: 1-2 (prepare and recommend).** It writes the prep, the scorecard and a CRM note draft. It never contacts anyone, never writes to a CRM, and never moves a stage itself; the stage it suggests follows the context's rules and the owner decides.

Read `references/frameworks.md` before Step 2: the elements of MEDDPICC, SPICED and SPIN, how they map to each other, a question bank per element, and the technical discovery checklist. Read `references/scorecard.md` before scoring a call: the 0-2 scale, what counts as evidence, red flags, and the figures to collect for a business case.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Satış süreci ve CRM kuralları | The qualification framework and its gate (a point threshold, required fields), stage exit criteria |
| Ürün ve teklif | What the offer solves, the technical facts to check (integrations, data location, scale), approved descriptions |
| ICP ve personalar | Who usually owns which pain and decision; fit checks |
| Messaging | The pains and value lines hypotheses start from |
| Rakipler | Likely incumbents and how buyers describe them; what never to say about them |
| Kanıt noktaları | Proof the rep may mention, within its permission |
| İndirim ve onay, Ticari şartlar | What the rep must not promise on the call |
| Eşikler | Minimum score for the next stage, if the context sets one |

Without a qualification framework in the context, use MEDDPICC and say so in one line.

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

- **Prep** before a call: a meeting is booked, or the user asks for questions, a discovery plan or "what should I ask".
- **Score** after a call: the user gives notes, a transcript or a summary and asks how qualified the deal is, what is missing, or what to put in the CRM.
- Both, when the user gives notes from a first call and the next call is booked: score the first, then prepare the second around its gaps.

## Job A — Prep

### Step 1 — What we already know

Collect, each with its source and date: the hand-off note (meeting-handoff) or the booking reason; account research or hook-research output; the strategy map if the account has one (customer-strategy-decoder); earlier calls, CRM notes and the user's own notes. Separate what the buyer said from what we assume. A missing hand-off is a finding: say what the rep does not know about why the buyer agreed to talk.

### Step 2 — Hypotheses

Three to five hypotheses, each a sentence the call can confirm or kill: "Their 300 field staff still share mailboxes; the new stations in August make this urgent." Each with its source (a dated event, the buyer's words, the context's messaging) and the question that tests it. A hypothesis built only on the context's messaging is labelled as such; it is a reason to ask, never something to tell the buyer.

### Step 3 — Gaps by framework

For each element of the context's framework (or MEDDPICC): what we know (with source), what we must learn on this call, and what can wait. Usually the first call cannot close every element; name the two or three that decide whether there is a second call.

### Step 4 — Question tree

From `references/frameworks.md`, adapted to the hypotheses, in call order:
1. **Opening** (one minute): why we are talking, in the buyer's terms; the agenda; how long; what the buyer wants from the call.
2. **Situation** (only what research could not answer).
3. **Pain and impact**: what happens today, what it costs, who feels it, what happens if nothing changes. Each pain question has a follow-up that asks for a number ("how many people", "how many hours a week", "what did the last outage cost"); these are the business case's inputs.
4. **Critical event**: why now, the date that matters.
5. **Decision**: who else decides, how they decide, the paper process (procurement, legal, security review), budget timing.
6. **Competition and alternatives**: what else they are looking at, including doing nothing or building it themselves.
7. **Technical discovery**: the offer's checklist (current system, integrations, data location and residency, scale, security requirements, who runs it), only the parts this call needs.
8. **Next step**: the concrete next meeting or action to ask for, with who should attend.

Questions are open, one idea each, in the buyer's language and the context's register. No leading questions that sell ("wouldn't it be great if…").

### Step 5 — Guardrails

What not to say on this call: claims the context does not support, proof beyond its permission, prices, discounts or terms beyond the rep's authority, anything about a competitor the context does not allow outside, anything hook-research marked "söyleme". If a buyer is likely to ask for a price, the line to use.

### Output

One page (under about 600 words): the call's goal and the next step to ask for, hypotheses with sources, the two or three deciding gaps, the question tree, technical checklist items, guardrails. A rep should be able to read it in five minutes before the call.

## Job B — Score

### Step 1 — Read the call

From notes or a transcript, extract only what the buyer said or showed, each with a short quote or a pointer (timestamp, line). Our statements and assumptions are kept apart. A transcript of a real call is handled under the context's data policy; people appear by role.

### Step 2 — Scorecard

Each element of the framework on the 0-2 scale in `references/scorecard.md`: 0 unknown, 1 partial or indirect, 2 confirmed by the buyer. Every score of 1 or 2 carries its evidence; a score without the buyer's words is 0. The critical event (the date and why it matters) is always a scored row, even when the framework has no letter for it (MEDDPICC, SPIN); it is reported next to the framework total, not added to a gate the context defines. Then the total against the context's gate, if it has one, and the stage that the context's exit criteria allow. When the gate is not met, say which elements block it.

### Step 3 — Red flags and figures

Red flags from `references/scorecard.md` (no access to the decision maker, no critical event, "send us a proposal" before the pain is clear, a competitor already in procurement, a champion who cannot explain the decision process). The figures collected for a business case (people, volumes, hours, current costs, incident costs), each with who said it and whether it was measured or estimated by the buyer. Every figure the case will need and the buyer has not given (the cost of the people whose time is saved, what current tools cost, what a trial or a rival costs) becomes a question in the next-step plan, not only a line under "missing".

### Step 4 — Next steps and CRM note

The next-step plan: the agreed next meeting (if any), what we owe the buyer by when, what to learn next and from whom. A CRM note draft in the context's field names (stage suggested, not set; next step with a date; the scorecard total). Open questions and promises to correct go in the two lists of `references/scorecard.md`, which the business case and the joint plan read later. Promises the rep made on the call that exceed authority are listed for correction; a follow-up draft does not mention them at all (not even to say they are being checked), since the correction is the rep's to make in person. The plan, the CRM note and the draft agree: a proposal promised before the stage allows it is moved to after the step that closes the gap, or offered as a draft scope, and all three say the same date. Amounts in two currencies are not compared without a rate the user gave. Ask for counts, not lists of people ("how many mailboxes", not the mailbox list).

### Output

The scorecard (one page), the next-step plan and the CRM note draft. In the reply: the total and the stage it allows, the two gaps that matter most, red flags, and the next step.

## Check, then deliver

- Every hypothesis has a source and a question that tests it; messaging-only hypotheses are labelled.
- Every score of 1 or 2 quotes or points to the buyer's words; nothing is scored from silence or hope.
- The suggested stage follows the context's rules; the CRM note is a draft.
- No claim, price, discount or competitor statement beyond the context in the prep's suggested lines.
- Business-case figures carry who said them and whether they were measured.

Offer the follow-ups: the figures to business-case-roi, a priced proposal once the pain and scope are clear (proposal-builder), a hand-off note when the call came from a BDR (meeting-handoff), a practice round for the next call (roleplay-sparring).
