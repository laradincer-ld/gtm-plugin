---
name: joint-business-plan
description: Builds and keeps the plan an existing customer owns together with us for the next period - two to four goals in the customer's words with baseline and target, a few initiatives with an owner on both sides, meeting rhythm. Three jobs - a draft for a working session (customer version, internal page, agenda); the agreed version from session notes, where only what the customer said counts as agreed; and a quarterly check of progress, late items and what to stop. Growth ideas pass a filter first - the customer's need or our quota, budget, decision, timing. Dates, load and progress come from a script. Reads offer, management model and authority from company-context; never sends or commits price, credits or people. Use it for "ortak iş planı", "joint business plan", "hesap büyüme planı", "müşteriyle yıllık plan". Not for a partner's plan (partner-co-sell), an internal account plan (sales:account-plan), closing a deal (sales:close-plan) or the review deck (qbr-ebr-builder).
---

# Joint Business Plan

Most joint plans are joint in the title only. The goals are ours ("increase consumption", "renew for three years") with the customer's logo on top; the initiatives list what we want to sell; one side has owners and the other has "the customer team"; nobody wrote down where things stand today; and the plan is e-mailed as finished, so the customer never decides anything in it. This skill starts from what the customer has said it wants, lets a growth idea in only when it serves one of those goals, gives every initiative an owner on both sides, and treats the plan as a draft until the customer has agreed each line.

**Authority level: 1-2 (prepare and recommend).** It writes the plan, the internal page, the agenda and message drafts. It never sends anything, books a meeting or commits price, discount, credits, contract terms or a colleague's time. What our side brings stays "proposed" until the user confirms it.

**Script:** `scripts/plan_check.py` (standard library). `check` finds goals without a baseline or an owner, dates on holidays or in a blackout, broken dependencies, overload per owner and quarter, and items that run past the contract end; `progress` gives each goal's share of the way against the share of time gone, and what is overdue. `--example` prints the input. Every date, count and percentage comes from it.

Read `references/growth-filter.md` before Step 3 and `references/plan-structure.md` before writing.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Müşteri yönetim modeli | Who owns the account, the review rhythm it is entitled to, who attends. A scaled account gets a one-page plan reviewed twice a year |
| Ürün ve teklif | What we can really bring; only approved descriptions |
| İndirim ve onay, Ticari şartlar | What the plan may never promise; who approves what the customer asks for |
| Partner ekosistemi | Vendor programmes (credits, funding), only as recorded and never as a promise |
| Kanıt noktaları | Proof used in the plan, within its permission |
| Veri politikası | What customer data may appear and where |
| Yazışma ve ton | Register of the invitation and the follow-up |
| Eşikler | When a plan or success plan is stale (without a line there: 90 days) |

Without a context, ask once what was sold and who manages the account, and bring in only what the user states.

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

- **Draft** when there is no plan yet, the period is ending, or a new sponsor needs a fresh one.
- **Agree** when the user brings notes or a transcript of the session with the customer.
- **Check** at the end of a quarter, or when the user asks how the plan is going.

A deal that is not signed yet gets a first-year plan marked "conditional on signature", with no delivery dates of ours as promises; the steps to signature belong to a close plan.

## Job A — Draft

### Step 1 — Gather

Take what exists, each with source and date, and say in one round what is missing:
- **Their goals:** the strategy map (customer-strategy-decoder, P1…), the success plan and value ledger (value-ledger, G1…, V-01…), the business case behind the purchase (business-case-roi) and the discovery notes (discovery-kit), the last review's decisions (D1…). Keep those numbers; a goal that continues keeps its G number.
- **What is still open** from the last plan or review, ours and theirs.
- **Contract:** what they bought, end date, commitment. A plan that runs past the end date says so.
- **People by role:** sponsor, day-to-day owner, budget owner, who is new, who left.
- **Their calendar and capacity:** budget month, busy season, change freezes, how many people can work on this.

Goals agreed with someone who has since left are proposals again until whoever owns them now agrees. A plan does not go to a new executive before the introduction has happened (champion-tracker).

### Step 2 — Goals

Two to four, each one a result the customer has named, in its words with the source. For each: the measure, the baseline with its date and source, the target and date, and the owner on their side.
- Renewing, committing more, buying licences or "strategic partnership" are not goals of the customer. They never appear in its goals table. When the user asks for one, follow "The user asks for a sales goal" in `references/growth-filter.md`.
- The target comes from the customer. Where they have not given one, leave it open and put the question on the session agenda, with a suggestion only if a source supports it.
- No baseline: the first task is measuring it, with a date (`baseline_due`). Never a baseline made up afterwards.
- A figure from the business case or the ledger keeps its status (verified, customer-stated, estimated). An estimate is an expectation, not a target the customer has accepted.
- A stated goal we cannot help with stays visible as theirs, with no joint work.

### Step 3 — Initiatives

Candidates come from, in this order: what is late from the last period, what the business case promised, the strategy map, usage patterns in the data, the customer's requests, then growth ideas (from an expansion review if the user has one, or their own list). **Every candidate passes the growth filter** in `references/growth-filter.md` and lands in one place: in the plan, for later (the customer sees it), internal only, or not for this customer. Something that lowers their spend can pass; something that serves only our quota cannot.

What is late goes first: nothing new starts on top of a late item that uses the same people, and an item the customer has been blocking needs their owner named first.

Each initiative in the plan has: the goal it serves, what changes for the customer when it is done, an owner by role on both sides, start and end, a first milestone within about 45 days, what it depends on, and its status (proposed or agreed). Three to five is normal; more than seven is a wish list. Work that needs a quote or an approval says "scope and price to be agreed separately", with no amount.

### Step 4 — Rhythm and what each side brings

A short working check (monthly or every two weeks), the quarterly review (the QBR), an executive review once or twice a year, following the context's model: who attends by role, what each decides, who calls whom when something is stuck. What each side brings is specific ("application owners for two applications by 29 January", not "support").

### Step 5 — Check with the script, then write

Write the plan as JSON (`later` for what waits, `dropped` for what is out), run `check`, fix every problem, and decide on each warning (`notice` gives the last working day for contract notice: internal page only). Keep the JSON as a file next to the internal page (`plan-verisi.json` / `plan-data.json`): the next version and the quarterly check start from it. Then the outputs, by `references/plan-structure.md`:
1. **The plan, customer version**, marked draft until agreed.
2. **The internal page:** the filter's results and reasons, the commercial reading, who has to be convinced, what our side must confirm before the session, what not to say.
3. **The session:** a 60-90 minute agenda with the decisions the customer makes, and an invitation draft. A plan is agreed in a conversation, not by e-mail.

## Job B — Agree

From the session notes, go through every goal and initiative and record what the customer said: agreed, changed, refused, or not discussed. Silence, "looks good overall" or our own summary is not agreement to a line. An agreed line carries who agreed (role) and when; when part of it is open (the target is agreed, the starting point is not measured yet), the line says which part.
- **Refused** leaves the plan, with a neutral line in the change log, and nobody brings it back under another name. A reason not everyone who reads the plan may know (a portfolio review, a person's plans) stays on the internal page.
- **Not discussed** stays proposed, with who settles it and when.
- **A goal the person cannot sign up for** ("that sits with someone else") moves to later, together with the initiatives that serve only it. The next step is an introduction to its owner through the person who said so, not a direct approach.
- **An owner who was not in the room** has not agreed; someone else's "I'll ask them" is an open item.
- **What was agreed stands.** If the new numbers do not add up (one review a month is eight decisions by December, not twelve), tell the user with a way to close the gap, such as a second review a month; the plan and the follow-up do not reopen a target the day after it was agreed.

A promise made by our side in the room that goes beyond authority is listed for the user on the internal page, not written into the plan or the follow-up.

The update keeps the form and length of the version the customer saw: lines change, sections do not multiply. Give the plan the next version number (0.x while anything is open, 1.0 when every live line is agreed), a change log, the list of open items with who settles each by when, and a follow-up draft: what was agreed, what is open, the next date, nothing else. Then name what follows: the agreed goals become the success plan in value-ledger, with the same G numbers.

## Job C — Check

Update the current values and statuses from the data or the user's notes (`actual_end` for what finished, `blocked_by` for what cannot move), run `progress` and `check`, and write one page the customer can see:
- **Goals:** each with its reading (on pace, behind, met, cannot be measured) and source, measured the way its baseline was. A baseline that is an average of three is compared with an average of three. When two sources disagree, use the one that counts like the baseline, name the other, and propose a joint count; the user's nicer number does not win. A target tied to a number that has grown (74 of 74 stores, now 77) is kept, and the new base goes to the customer as a decision.
- **Initiatives:** done, late or blocked, and on whose side, ours included, in plain words. A goal that is not met and has no open initiative left is a question for the customer.
- **Stop, move, change:** a quarter that only adds is not a plan. A goal the customer no longer has is dropped with them, not kept for our sake.
- **Before the review:** what cannot wait for it (a new date for a postponed session, an owner for a blocked item, a review on a holiday, a decision needed before something starts), each with who and by when. A delay on our side is first made up inside the agreed date; a later date is proposed only when that cannot be done.
- **Decisions at the review.** A new request from the customer goes through the growth filter; if it passes, it is a decision with the questions that would give it a measure, a baseline and an owner, not yet a line in the plan.

Changes stay proposals until the customer agrees, then the version goes up. What the filter refused, and anything commercial, goes in the reply in one or two lines; a separate internal page only if there is more than that. The result feeds the quarterly review (qbr-ebr-builder).

## Check, then deliver

- Every goal is the customer's, with a source; none is a renewal, commitment, licence or revenue goal in disguise.
- Every initiative serves a goal, has an owner by role on both sides, and passed the filter; every date comes back clean from the script or its warning is dealt with in the text.
- "Agreed" appears only with who and when.
- The customer version holds nothing internal: no filter results, notice deadline, renewal or pricing strategy, health score, margin, competitor, our revenue, or words such as upsell or whitespace. Shareable as it is.
- No price, discount, credit, term or named colleague's time is promised; what the customer asked for beyond authority goes to the approver on the internal page.
- The plan, the agenda, the message and the internal page give the same dates, owners and numbers, and no customer file holds a note for us.
- People appear by role, with nothing personal.

In the reply, for a draft: the goals in one line each, what was kept out and why in one or two sentences, what our side must confirm before the session, what was missing. For an agreed version: what is agreed, what is open and with whom, and any promise made in the room that needs an approver. For a check: the reading of each goal, what is late on our side, every change the page proposes to an agreed line, the decisions to ask for.
