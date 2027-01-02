---
name: value-ledger
description: Keeps a running record of the value an existing customer has actually received, so reviews, renewals, references and case studies rest on evidence. Two jobs - a success plan at onboarding (target outcome, baseline, how and when it is measured, first-value date, 30/60/90 adoption checks) and ledger entries afterwards, each with outcome, baseline, measured value, period, data source, who verified it and its status (verified, customer-stated, estimated). Runs a watermelon check - usage green while value or relationship is weak - and records what each entry may be used for. Reads offer, proof rules and data policy from company-context; never invents a figure or turns an estimate into a result. Use it for "başarı planı", "değer kaydı", "value ledger", "müşteriye ne kazandırdık", "ROI kanıtı", "case study adayı". Not for usage reports alone or health scoring (sales:customer-health) or the review deck (qbr-ebr-builder).
---

# Value Ledger

At renewal everyone remembers the value differently. The seller remembers a 40% saving from a slide; the customer's new CFO has never seen it measured. A value ledger is a plain record, kept as the work happens, of what changed for the customer, measured how, from what data, and confirmed by whom. It fails when an estimate quietly becomes a result, when a baseline is made up after the fact, and when a customer's success is published without their permission. This skill keeps those apart.

**Script:** `scripts/qbr_metrics.py` (the same script qbr-ebr-builder uses): `usage` for monthly spend or usage by service (`--group servis`, or one service with `--filter servis=BigQuery`), which leaves the current, partial month out by default. Every figure in an entry comes from its output or from the customer's own report.

**Authority level: 1-2 (record and recommend).** It writes the ledger and the success plan where the user keeps them; it never sends anything to the customer or publishes a result.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Ürün ve teklif | What outcomes the offer can be tied to |
| Kanıt noktaları | How proof is recorded and what permission levels exist; a ledger entry becomes proof only through this section |
| Veri politikası | What customer data may be kept and shared |
| Müşteri yönetim modeli | Who owns the ledger (KAM, CSM) and the review rhythm |
| Eşikler | When a success plan is stale, when a value entry is too old to use. Without a KAM line there: a plan not updated for 90 days is stale, an entry older than 12 months is re-verified before it is used as a result |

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

## Job A — Success plan (at onboarding or a reset)

For each target outcome (two to four), numbered G1… and tied to the strategy map's priority (P1…) where there is one:
- **Outcome** in the customer's words, tied to their goal (customer-strategy-decoder's map, if there is one).
- **Baseline:** the value before, with its date and source. No baseline, no claim later: if it cannot be measured now, say so and record how it will be estimated, labelled as an estimate.
- **Measure:** the metric, the data source, who measures it, how often.
- **Target and date;** first-value date (when the customer should first feel it).
- **30/60/90 adoption checks:** what usage or behaviour should be visible by each date.
- **Agreed with:** the customer role that agreed it and when. A plan not agreed with the customer is a draft; so is one agreed by someone who has since left, until whoever owns the goal now agrees it again (champion-tracker).

## Job B — Ledger entries

Each entry, one row, numbered V-01…: date · goal (G…) · outcome · baseline (value, date) · measured value · period · data source · verified by (role, ours or theirs) · status · attribution · allowed use.

- **Status:** *verified* (measured from data both sides can see, or a figure the customer confirms in writing that was measured the same way as its baseline; a number the customer writes without a known method stays *customer-stated (written)*), *customer-stated* (the customer said it; not measured), *estimated* (our calculation; method written). Only verified entries become figures in a QBR as results; the other two are labelled as what they are.
- **Attribution:** what caused the change: *shown* (the customer or the data ties it to our work), *our reading*, or *shared* with other causes. A verified change with an unproven cause is written that way: "verified (spend change); attribution: our reading".
- **Deliveries** with no measured outcome yet (a training, a review, a workshop) are rows of type "delivery", with the outcome to check and when; they are never counted as value.
- **Allowed use:** internal / with this customer (QBR, renewal) / anonymous outside use (no name, logo or detail that identifies the customer), as the context's proof rules allow (for example "customers without a logo are told anonymously") / named public use (case study, logo, reference) only with written permission recorded in Kanıt noktaları. A permission covers what the customer's message says and no more: a figure from before, a cause, a detail that is not in it ("we also changed the supplier") waits for a second yes to the whole text, and until then nothing of it goes outside. With the permission goes its limit: not to companies of the same trade in the same city, and not to the one a former employee has moved to.
- **What goes back to GTM** with a result: also what this customer taught us that is no result, one line each with its date: which pains they named themselves and which they said they do not have, limits of the product that hurt, how long the start really took. For the context each is one company towards the evidence threshold.
- Negative or flat outcomes are entries too: a ledger with only wins is not believed.
- An entry never changes; a correction is a new entry that points to the old one.
- **Contradicted by the data:** when a verified entry disagrees with the data (the ledger says −18%, the billing export shows something else), its status is suspended ("verified, suspended: contradicts <source>") until it is re-measured, and its figure goes into no customer-facing text.

## Watermelon check

Each review of the ledger: usage trend against value entries and relationship. Flag: usage up but no verified value in two quarters; goals with no baseline; sponsor gone; only customer-stated entries. Say what to do about each.

## Output

A document, not a one-page output: it opens with a summary of at most about 250 words (what changed since last time, what is unverified and how to verify it, the watermelon result, which entries are ready for the QBR or a case-study request), then the success plan and the ledger as tables (in a sheet if the user keeps one, otherwise markdown). The ledger comes in two views: a **QBR view** of five columns (goal · outcome · value · status · allowed use) for the review and the renewal, and the **full record** with every column, kept as the source. The tables carry the detail; prose outside them does not repeat it.

## Check, then deliver

- Every result has a baseline with a date and source; estimates are labelled with their method.
- No entry's status is raised without new evidence; no public use without recorded permission.
- Flat and negative outcomes are kept.
- Figures come from the customer's data or a script over it, not from memory.
- Checkpoint dates fall on working days (a weekend or public holiday moves to the next working day); periods are named by their months, not rounded to "a year".
