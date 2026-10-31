---
name: partner-co-sell
description: Plans and reviews work done with a partner - a vendor, hyperscaler, reseller or integrator. Two jobs - a joint campaign plan (goal, target accounts, joint value, who does what, timeline, lead and registration rules, budget or MDF request, KPIs) and a partner QBR (results against plan from the user's data, what worked, issues, asks in both directions, next quarter), each with an internal version and a partner-facing version that carries no internal data. Reads partners, programmes, proof and thresholds from company-context; never commits budget, registers deals or sends anything. Use it for "ortak kampanya planı", "partner QBR", "co-sell planı", "MDF talebi", "Microsoft/Google/AWS ekibiyle ortak çalışma", or preparing a partner business review. Not for a company-wide GTM strategy (gtm-strategy-report), an existing customer's QBR (sales or KAM skills) or a single proposal (proposal-builder).
---

# Partner Co-sell

Work with a partner fails in predictable ways. A joint campaign is agreed in a friendly meeting and nobody owns the follow-up; leads come in and both sides call the same person; the plan promises a budget or a programme benefit nobody checked; and at the quarter's end the review is a slide of logos instead of numbers both sides recognise. The partner-facing material is the riskiest part: it is easy to paste in internal win rates, margins, loss reasons or another partner's performance.

This skill makes two things, each in an internal and a partner-facing version: a joint campaign plan and a partner QBR.

**Authority level: 2 (draft).** It never commits money or headcount, never registers a deal, never submits an MDF or programme request, and sends nothing. Budget, MDF, discounts, exclusivity and anything that binds the company are requests with an owner: `[[KARAR: ... · sahibi: <rol>]]`.

The method is plain markdown. `references/campaign-and-qbr.md` holds the section lists, the RACI shape, the lead-handling rules and the QBR metrics; read it before writing either deliverable.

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

## Joint campaign plan

### Step 1 — Brief

Establish, inferring what you can: the partner and the people on their side by role; the goal (pipeline, registered deals, logos in a segment, a launch); the target (segment or named accounts); the period; what each side brings; any budget or MDF in question; who will read the plan (internal, partner, both). If the partner is not in the context, say so: a campaign with a partner the company does not work with yet is a new motion, and the plan starts with what must be true first (an agreement, a listing, a contact).

### Step 2 — Write the plan

Read `campaign-and-qbr.md`. The plan has, in order:

1. **One-paragraph summary**: goal, target, the joint message, the period, the one number that shows success.
2. **Target**: segment or account list with why each fits both sides (our ICP and the partner's focus as the user or context states it). Customer names only as the data policy allows. Check every named account before it goes on the list, including accounts the partner proposes:
   - already our customer: an expansion or reference conversation, not a new logo;
   - asked not to be contacted: off the list, and not handed to the partner to approach either;
   - open opportunity registered with another vendor or programme, or worked by one of our own resellers: a conflict to settle internally before joint outreach or registration;
   - outside the ICP: say so.
   List the removed or held accounts with the reason in the internal plan only.
3. **Joint value**: what the customer gets from the combination, in one sentence, with proof that may be used and its permission. An anonymous reference stays anonymous with the partner too: never reveal which account is behind it, even when the partner knows that account. A joint case study needs the customer's written permission; until then it is an ask, not a deliverable. Wording the partner proposes about us (an invitation, a landing page, a claim about certifications, compliance or results) is checked against the context like our own, and so is how our product works with theirs: the direction of an integration, what a demo can show. The partner's claims about themselves stay attributed to them.
4. **Who does what**: a RACI table across both companies by role.
5. **Activities and timeline**: each activity with owner, date and the output it should produce.
6. **Leads and registration**: who receives leads, how fast each side responds, when a deal is registered (before outreach to a named account, if the programme requires it) and how conflicts are settled. Programme rules the context does not state are marked `(doğrulanacak: partner yöneticisiyle)`.
7. **Data sharing**: what personal data moves between the companies (event registrations, contact lists) and on what basis; registration forms must say both companies receive the data. In Turkey KVKK, in the EU and UK GDPR; if the context has no policy, say it must be checked before launch.
8. **Budget and MDF**: line items as a request with an owner; eligibility, amounts and claim rules only as the context records them, otherwise to verify.
9. **KPIs**: leading and outcome measures, each with a baseline from the user's data (or "ölçülmüyor"), a target from the context or the user (or `[[HEDEF]]`), and who reports it.
10. **Risks and decisions**: what could break the plan and the decisions needed, with owners.

### Step 3 — Two versions

The internal plan holds everything and opens with the decisions needed and the accounts removed or held; aim for four to five pages, detail only where someone will act on it. The partner-facing plan holds the joint parts: target, joint value, RACI, timeline, lead and registration rules, joint KPIs and asks. It leaves out internal win rates and pipeline figures, loss reasons, margins and discounts, other partners and their results, our competitors' customer relationships, and internal decisions still open.

The partner-facing version follows three rules:
- Shareable as it is: no "delete before sharing" notes, no note saying what was left out or where the internal version is. What was left out goes in the reply.
- Commits nothing that the internal plan lists as a decision. A fee, discount, budget, listing or case study awaiting an owner appears as "to discuss" or "under review", with no number offered.
- Leaves out anything whose sharing is itself an open decision. The internal plan gives the ready text so the owner can add it.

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

## Check, then deliver

- Every number traces to the user's data, the context or a shown calculation; no benchmark or target from memory.
- Every named account was checked (customer, opt-out, another registration, our own reseller); every claim about us, including wording the partner proposed, matches the context.
- No programme rule, MDF amount, incentive or partner level stated beyond what the context or the user gave.
- Budget, discounts and commitments are requests with owners, not decisions.
- The partner-facing version holds no internal data, no notes to delete or about what was withheld, no commitment the internal version lists as a decision, and nothing planned shown as done.
- People by role; customer names only as the data policy allows.

Deliver the internal version first, then the partner-facing one, as documents or a slide outline as the user wants. In the reply, two or three lines: the headline, the decision needed first, and what was left out of the partner version. Offer the follow-ups: the invitation or partner e-mail as a draft (biz-writing-kit), a call block for the target accounts (call-block-sheet), a proposal for a joint deal (proposal-builder).
