---
name: qbr-ebr-builder
description: Prepares a quarterly or executive business review (QBR or EBR) for an existing customer - the customer-facing deck, an internal prep page and the messages around the meeting. Built on five questions - what progressed, which goals are late, what puts the renewal or commitment at risk, which opportunities fit the customer's own goals, and which decisions are needed. Reads usage, billing or consumption exports, the success plan, support history and last review's actions; every figure, commit burn included, comes from a script. Keeps internal health, margins and renewal strategy out of the customer version. Reads customer management model, offer, proof and authority from company-context; never sends anything or commits price or terms. Use it for "QBR hazırla", "EBR", "iş değerlendirme toplantısı", "çeyreklik değerlendirme", "müşteri toplantısı sunumu". Not for partner QBRs (partner-co-sell), health scoring alone (sales:customer-health) or proposals (proposal-builder).
---

# QBR / EBR Builder

A business review goes wrong in predictable ways. It becomes a usage report the customer could print themselves; it shows only green, so the customer stops believing the slides; it leaks the seller's own view (an internal health score, the renewal plan, margins, "upsell targets") into the customer's deck; it promises an outcome nobody measured; and it ends without a decision, so the next review starts from the same place. This skill builds a review around the customer's goals, shows what is late as plainly as what went well, keeps the internal view internal, and ends every review with the decisions asked for and who owns them.

**Authority level: 1-2 (prepare and recommend).** The skill reads data and writes the deck, the internal page and message drafts. It never sends a message, books a meeting, changes a CRM or a contract, and never commits price, discount, credits or terms in the deck or the messages; those stay with the owners the context names.

**Scripts:** `scripts/qbr_metrics.py` (standard library). `usage` gives monthly totals, by service or any group, month on month, the last quarter against the one before and the top movers; `commit` gives spend against a commitment: consumed share against time elapsed, pace, the monthly spend needed, and a run-rate projection labelled as a run rate; `seats` gives licences bought against active users. Every figure in the deck comes from its output. Read `references/review-structure.md` before writing (slide sequences for QBR and EBR, the internal page, the messages) and `references/consumption.md` when the offer is billed by consumption or carries a commitment.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Müşteri yönetim modeli | Who runs the review (KAM, CSM, scaled), how often, who attends on our side |
| Ürün ve teklif | What the customer bought and what can be offered next; only approved descriptions |
| Kanıt noktaları | Proof used in the deck, within its permission |
| İndirim ve onay, Ticari şartlar | Authority: what the deck and messages may never promise (credits, discounts, renewal terms) |
| Partner ekosistemi | The vendor's programme (credits, funding, a vendor's team in the review), only as the context records it |
| Yazışma ve ton | Register and closing for the messages |
| Veri politikası | What customer data may appear and where; other customers' names only as permitted |
| Eşikler | Thresholds: what counts as behind pace, a stale success plan, a quiet sponsor. Without a KAM line there: ±5 points of pace, 90 days, 60 days without sponsor contact |

Margins, internal health scores and renewal strategy belong to the internal page only. A restricted side file (margins, costs, commission) is opened only if its header names this skill.

Without a context, ask once what was sold and how the customer is managed; build from the data the user gives and say what is missing.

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

## Step 1 — Intake

Gather what exists and say what is missing, in one round:
- **The customer's goals:** a success plan, the last review's deck or notes, a value ledger (value-ledger), or the goals the user states; the customer's own priorities from a strategy map (customer-strategy-decoder) if there is one. Keep their numbers (priorities P1…, goals G1…, entries V-01…) so the deck points to the same items. Without written goals, the review cannot score progress: ask for them, or build the deck around the goals the user names and mark each as "stated by the user, not agreed with the customer".
- **Usage or billing:** an export by month and service (consumption), licences and active users (seats), or product usage.
- **Commercial:** the commitment or contract (amount, start, end, credits), renewal date.
- **Relationship:** who attends from the customer, sponsor and day-to-day owner, changes since the last review (someone left, a new leader).
- **Support and delivery:** open issues, escalations, projects and their dates.
- **Last review's actions:** what each side promised and whether it happened.

QBR or EBR: a QBR is operational, with the day-to-day owners, every quarter; an EBR is for the customer's executives, once or twice a year, about business outcomes and the next year. Take it from the user or the context; if unclear, ask. A QBR that a new executive joins follows the EBR sequence and keeps the commitment and late-items slides.

Run the data checks in `references/consumption.md` before any figure: one currency per table (never convert without a rate the user gives), complete months (the script leaves the current month out; pass `--today` when the review is dated differently), credits and refunds kept apart (the script flags negative rows), the review period stated.

## Step 2 — Answer the five questions

Each answer rests on the data or a named source, never on a hope.

1. **What progressed:** goals met or moving, with the measure and its source; delivered projects; last review's actions done.
2. **What is late:** goals behind plan, actions not done (ours included), open issues. Say them in the deck; a review that hides them loses the room.
3. **Renewal and commitment risk:** pace against a commitment (consumption), idle seats, a sponsor who left, unresolved escalations, a competitor seen. The full reading goes on the internal page; the customer version shows the facts that affect them (pace and what it means for their commitment), not our risk rating.
4. **Opportunities tied to their goals:** each one starts from a customer goal or a usage pattern in the data, never from our quota. Include cost optimisation the data shows even if it lowers their spend: it is the line that makes the rest believable. Proof only as permitted; no price in the deck unless the context has an approved figure and the user asks for it.
5. **Decisions needed:** two to four, numbered D1…, each with an owner on the customer's side, ours, and a date.

**Watermelon check:** usage up while the relationship or value is weak (the sponsor left, goals never measured, escalations open). Say it on the internal page, with what to do in the review.

## Step 3 — Build

Read `references/review-structure.md`. Three outputs:

1. **The deck** for the customer: QBR 8-10 slides, EBR 5-7. Headlines state the takeaway; every figure comes from the script output; red and amber are shown with what is being done. Produce it as a slides artifact type if available, a PowerPoint file (pptx skill) if asked, otherwise a slide-by-slide markdown outline with headline, body and speaker note. Speaker notes are part of the customer version: they hold what the presenter says, never internal tactics or pointers to the internal page.
2. **The internal prep page:** internal health and its reasons, renewal and commitment reading, what to ask for, what not to say, who says what in the room, open questions. Under about 600 words.
3. **Messages:** a short pre-read note before the meeting (agenda and the decisions asked for), and after it a follow-up with the actions agreed, owners and dates, as drafts in the context's register. A pre-read goes only to people we already work with; a new executive gets an introduction first (champion-tracker's plan, if there is one), and the internal page says so.

## Check, then deliver

- Every figure in the deck and the messages is in a script output; the period, currency and data date are stated; a run rate is called a run rate.
- The customer deck holds nothing internal: no health score, renewal strategy, margins, upsell targets, other customers' names beyond permission, or notes about what was left out. Shareable as it is.
- Late goals and open issues appear in the deck, each with an action.
- No price, discount, credit or term is promised anywhere; anything the customer asks for that needs approval names the approver on the internal page.
- Every decision has owners on both sides and a date; the follow-up draft repeats the same decisions and dates as the deck.
- Goals not agreed with the customer are labelled as such.
- No draft calls a planned step done: a report not yet shared, a fix not yet made, is written as what will happen and when. A date for our own action that nobody has agreed is a proposal, marked "önerilen / proposed", or left for the user; it is never presented as committed.
- A value-ledger entry that the data contradicts (the ledger says one figure, the billing export another) keeps no "verified" status, and its figure stays out of the deck and the messages; the internal page names the conflict.

Deliver the deck, then the internal page and the drafts. In the reply: the review's headline, the one risk to handle in the room, the decisions to ask for, and anything from Step 1's list that was missing (goals, commitment, attendees, last review's actions, support history).
