---
name: partner-co-sell
description: Plans and reviews work done with a partner - a vendor, hyperscaler, reseller or integrator. Three jobs - a joint campaign plan (target accounts, joint value, roles, timeline, lead and registration rules, MDF request, KPIs) and a partner QBR (results against plan, issues, asks both ways, next quarter), each in an internal and a partner-facing version without internal data; and a deal registration check (which opportunities are ready to register, what is missing, conflicts, registrations about to lapse, portal drafts). Reads partners, programme rules, proof and thresholds from company-context; never commits budget, submits a registration or sends anything. Use it for "ortak kampanya planı", "partner QBR", "co-sell planı", "MDF talebi", "deal registration", "fırsat kaydı", or work with a Google, Microsoft or AWS team. Not for a company-wide GTM strategy (gtm-strategy-report), an existing customer's QBR or a single proposal (proposal-builder).
---

# Partner Co-sell

Work with a partner fails in predictable ways. A joint campaign is agreed in a friendly meeting and nobody owns the follow-up; leads come in and both sides call the same person; the plan promises a budget or a programme benefit nobody checked; and at the quarter's end the review is a slide of logos instead of numbers both sides recognise. The partner-facing material is the riskiest part: it is easy to paste in internal win rates, margins, loss reasons or another partner's performance.

This skill makes three things: a joint campaign plan and a partner QBR, each in an internal and a partner-facing version, and a deal registration check.

**Authority level: 2 (draft).** It never commits money or headcount, never submits a deal registration, never submits an MDF or programme request, and sends nothing. Budget, MDF, discounts, exclusivity and anything that binds the company are requests with an owner: `[[KARAR: ... · sahibi: <rol>]]`.

The method is plain markdown. `references/campaign-and-qbr.md` holds the section lists, the RACI shape, the lead-handling rules and the QBR metrics; read it before writing a plan or a review. `references/deal-registration.md` holds the registration fields and checks; read it before a registration check.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Partner ekosistemi | Which partners exist, their type and level, registration and co-sell rules, partner-sourced share. A partner or programme the context does not list is not assumed |
| ICP ve personalar, Messaging, Kanıt noktaları | Target accounts, the joint value proposition, proof with its permission status |
| Rakipler | How the joint offer is positioned; other partners of the same vendor are handled with care |
| Satış süreci ve CRM kuralları, Araçlar (optional) | Deal registration steps, lead routing, where partner opportunities are recorded |
| Firma tanıtımı | Partner level, certifications and their validity |
| Veri politikası | What may be shared with the partner (customer names, contact data, deal data) |
| Eşikler | KPI targets the company has set; evidence threshold |

Margins, partner discounts and incentive amounts belong in a restricted side file. Open it only if its header names this skill or the user hands it over, and never put its figures in a partner-facing version.

Without a context, ask which partner, what each side sells and what the user may share, at most three questions.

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

## Joint campaign plan

### Step 1 — Brief

Establish, inferring what you can: the partner and the people on their side by role; the goal (pipeline, registered deals, logos in a segment, a launch); the target (segment or named accounts); the period; what each side brings; any budget or MDF in question; who will read the plan (internal, partner, both). If the partner is not in the context, say so: a campaign with a partner the company does not work with yet is a new motion, and the plan starts with what must be true first (an agreement, a listing, a contact).

### Step 2 — Write the plan

Read `campaign-and-qbr.md`. The plan has, in order:

1. **One-paragraph summary**: goal, target, the joint message, the period, the one number that shows success.
2. **Target**: segment or account list with why each fits both sides (our ICP and the partner's focus as the user or context states it). Customer names only as the data policy allows. Check every named account before it goes on the list, including the partner's, as `campaign-and-qbr.md` ("Account checks") lists: existing customers, opt-outs, open or registered opportunities, accounts outside the ICP. Removed or held accounts and the reason go in the internal plan only.
3. **Joint value**: what the customer gets from the combination, in one sentence, with proof that may be used and its permission. An anonymous reference stays anonymous with the partner too: never reveal which account is behind it, even when the partner knows that account. A joint case study needs the customer's written permission; until then it is an ask, not a deliverable. Wording the partner proposes about us (an invitation, a landing page, a claim about certifications, compliance or results) is checked against the context like our own, and so is how our product works with theirs: the direction of an integration, what a demo can show. The partner's claims about themselves stay attributed to them.
4. **Who does what**: a RACI table across both companies by role.
5. **Activities and timeline**: each activity with owner, date and the output it should produce.
6. **Leads and registration**: who receives leads, how fast each side responds, when a deal is registered (before outreach to a named account, if the programme requires it) and how conflicts are settled. Programme rules the context does not state are marked `(doğrulanacak: partner yöneticisiyle)`.
7. **Data sharing**: what personal data moves between the companies (event registrations, contact lists) and on what basis; registration forms must say both companies receive the data. In Turkey KVKK, in the EU and UK GDPR; if the context has no policy, say it must be checked before launch. Where the context marks this topic Kapsam dışı / Out of scope, follow that decision and add no note about it.
8. **Budget and MDF**: line items as a request with an owner; eligibility, amounts and claim rules only as the context records them, otherwise to verify.
9. **KPIs**: leading and outcome measures, each with a baseline from the user's data (or "ölçülmüyor"), a target from the context or the user (or `[[HEDEF]]`), and who reports it.
10. **Risks and decisions**: what could break the plan and the decisions needed, with owners.

### Step 3 — Two versions

The internal plan holds everything and opens with the decisions needed and the accounts removed or held; aim for four to five pages, detail only where someone will act on it. The partner-facing plan holds the joint parts: target, joint value, RACI, timeline, lead and registration rules, joint KPIs and asks. It leaves out internal win rates and pipeline figures, loss reasons, margins and discounts, other partners and their results, our competitors' customer relationships, and internal decisions still open.

The partner-facing version is shareable as it is, commits nothing the internal plan lists as a decision, and leaves out anything whose sharing is itself an open decision (`campaign-and-qbr.md`, "Partner-facing version").

Keep it short enough to read before the meeting, about two to three pages.

## Partner QBR

### Step 1 — Data

Use the figures the user gives (CRM export, partner portal report, notes) for the quarter: registered deals and their status, partner-sourced and partner-influenced pipeline and wins, joint activities against the plan, certifications and enablement, issues (rejected registrations, conflicts, slow lead response). Compute each number from the data, show the period and the arithmetic, and say what the data does not show. When two sources disagree (our CRM and the partner portal), show both and the difference and list it to reconcile; do not pick one silently, and an explanation of the difference stays a hypothesis until someone checks it. If a figure the QBR needs is missing (revenue, pipeline value, the partner's influence on a deal), leave it as a question; never estimate it from counts and list prices.

### Step 2 — Write the review

Read `campaign-and-qbr.md`. The review has: the quarter in three numbers; results against plan (table); what worked and what did not, each tied to evidence; issues with a proposed fix; asks in both directions (what we need from the partner, what we offer them); next quarter's plan with owners and dates; decisions needed, with owners.

A finding covers only the data it rests on: two lost deals are a signal; the context's threshold makes a pattern. Issues include our own misses (a late registration, a slow response to a lead, a missed certification) with our fix; a review that lists only the partner's faults loses the room. What a source does not say stays unsaid: if the portal does not name the other reseller, the review does not either.

### Step 3 — Two versions

The internal prep holds everything, including where we stand with the partner, sensitive issues and the negotiating position. It opens with what must happen before the meeting: anything that expires before it or soon after (a registration's update deadline, a proposal's validity, a programme deadline) and the decisions needed, with owners and dates.

The partner-facing deck holds joint results both sides can verify, the activities, the issues stated as joint problems, the asks and the plan. It leaves out:
- internal margins and internal loss reasons;
- our pipeline outside the partnership;
- anything about other partners or other resellers of the same vendor, beyond what is needed to raise a channel-conflict issue factually.

It follows the same three rules as the campaign plan: shareable as it is, commits nothing still awaiting a decision, and leaves out what is still a decision to share. It also never presents a planned fix as done, and neither do the suggested answers in the internal prep, since those are said to the partner. Aim for about ten slides.

## Deal registration check

A registration protects a deal only if it goes in on time, with the fields the programme accepts, and is kept alive. Deals are lost when someone registers too late, when a form is rejected for a missing field, when a renewal is registered under a new-business programme, when an approved registration lapses for want of an update, and when two of our own routes (two vendors' programmes, or our reseller and us) register the same account.

**Input:** the opportunities to register (a CRM view, notes) and, if the user has it, the list of current registrations from the partner portal. Programme rules come from the context (Partner ekosistemi, Satış süreci ve CRM kuralları) or a programme document the user gives. A rule neither states (time limit, eligibility, expiry, required fields) is marked `(doğrulanacak: partner yöneticisiyle)`, never assumed.

**Step 1 — Each opportunity gets one decision**, with the reason and the date it turns on. Read `deal-registration.md` for the checks.
- **Kayda hazır / Ready:** eligible, no conflict, every required field in the data.
- **Eksik bilgi / Missing:** eligible, but a required field is not in the data; name the field and who can supply it.
- **Önce karar / Decide first:** a conflict or an eligibility question someone must settle (two programmes on one account, our reseller on the account, an opt-out, a window already passed); name the owner.
- **Kayıt gerekmiyor / Not eligible:** say which rule rules it out.

Give each registration deadline as a date, computed from the rule and the first-contact date, and flag deadlines already passed.

**Step 2 — Drafts for the ready ones**, field by field as the programme's form asks, filled only from the user's data. Never invent a value, close date, domain or contact; a missing field stays visible as a question. Customer contacts appear by role; their name and e-mail are taken from the CRM when the user submits, and only where the form requires them and the data policy allows sharing them with the partner.

**Step 3 — Current registrations:** for each, the status and the next update or expiry date with the days left. Flag those inside the warning window (the context's threshold; default 14 days) and put them first. Flag a pending or approved registration whose account has since opted out or been lost, as a decision to withdraw or keep.

Deliver one table ordered by date (what is due first), the drafts, and the decisions with owners. In the reply, two or three lines: what is due this week, what is missing, the decision needed first. Nothing is submitted.

## Check, then deliver

- Every number traces to the user's data, the context or a shown calculation; no benchmark or target from memory.
- In a registration check, every date is computed and shown, every draft field comes from the data, and no programme rule is assumed.
- Every named account was checked (customer, opt-out, another registration, our own reseller); every claim about us, including wording the partner proposed, matches the context.
- No programme rule, MDF amount, incentive or partner level stated beyond what the context or the user gave.
- Budget, discounts and commitments are requests with owners, not decisions.
- The partner-facing version holds no internal data, no notes to delete or about what was withheld, no commitment the internal version lists as a decision, and nothing planned shown as done.
- People by role; customer names only as the data policy allows.

Deliver the internal version first, then the partner-facing one, as documents or a slide outline as the user wants. In the reply, two or three lines: the headline, the decision needed first, and what was left out of the partner version. Offer the follow-ups: the invitation or partner e-mail as a draft (biz-writing-kit), a call block for the target accounts (call-block-sheet), a proposal for a joint deal (proposal-builder).
