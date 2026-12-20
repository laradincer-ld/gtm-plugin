---
name: gtm-strategy-report
description: Writes a go-to-market strategy report and an 8-10 slide executive deck for a target - a market segment, a named new-logo account, or a product or plan to push - taking the motion, ICP, offer, prices, proof points, partners, competitors and tools from company-context and keeping evidence apart from hypothesis. Use it when someone asks for a GTM strategy or plan, market-entry plan, segment play, account pursuit plan, co-sell or partner play, or a launch plan, or says "X'e nasıl gideriz / X'i nasıl kazanırız", even when they only name the target and the goal. Not for plans for existing accounts (sales:account-plan), research on one company without a plan (sales:account-research), battlecards (sales:competitive-intelligence), campaign briefs (marketing:campaign-plan), market sizing, a priced proposal (proposal-builder), or building the context (company-context-builder).
---

# GTM Strategy Report

Two linked deliverables:

1. **The report**: the full reasoning, six sections plus open questions and sources. It is what a CSO reads, marks up and reuses, and it is the source of truth.
2. **The deck**: an 8-10 slide readout distilled from the report for leadership or a partner. It adds no claim the report does not make.

Write the report first, then compress it into the deck.

A strategy is useful when it makes decisions a team can act on Monday, with reasons a reader could argue with. It is dangerous when it states, with confidence, something the company cannot back: an industry benchmark nobody sourced, a customer result used beyond its permission, a discount nobody approved, a channel the company does not have. Most of the rules below prevent the second failure without weakening the first.

**Authority level: 2 (recommendation).** The report recommends; people decide. It never decides prices, discounts, payment terms, partner commitments, budgets or hiring (level 5). Where a recommendation needs one of those decisions, it names the owner from the context's "İndirim ve onay" (or the role the user gives) and marks it `[[KARAR: ... · sahibi: <rol>]]`. It sends nothing: outreach in the plan is a sequence to draft, LinkedIn steps are manual, and any automation it proposes can be switched off and rolled back.

The method is plain markdown. Read the references when a step points to them, not before:

- `references/report-structure.md`: the six sections, the depth mandate, evidence labels, emphasis by target type. Read before Step 4.
- `references/motions.md`: how the channel, sales-motion and KPI parts change for sales-led, PLG, partner-led and hybrid companies. Read before Step 3.
- `references/frameworks.md`: PMF archetypes, value metrics, Bullseye channel scoring, signal-based prospecting, the weekly operating cadence. Pull what a section needs in Step 4.
- `references/deck-structure.md`: the slide sequence and audience versions. Read before Step 5.

## What comes from company-context

The company's facts live in `company-context.md`, never in this skill. Read it before anything else.

| Section | Used for |
| --- | --- |
| GTM motion, Müşteri yönetim modeli | The default motion and who owns customers after the sale; they set the shape of Sections IV and VI |
| ICP ve personalar | ICP, buying committee and disqualifiers. Unknown personas stay unknown |
| Ürün ve teklif, Fiyat listesi | The offering, the unit it is sold in, every price (with its effective date) |
| İndirim ve onay | Who decides each commercial recommendation |
| Messaging, Kanıt noktaları, Firma tanıtımı | The message hierarchy and proof. A proof point travels with its permission status |
| Rakipler | Competitive reasoning, with the evidence count behind each claim |
| Partner ekosistemi | Partner and co-sell plays. None listed means no partner motion is assumed |
| Araçlar | The execution engine. Tools not listed are not assumed |
| Veri politikası | What may appear in the report and deck; customer names only with permission |
| Eşikler | Evidence threshold for a pattern, and the company's own KPI targets if it has set them |
| Satış süreci ve CRM kuralları, Gönderim altyapısı, Veri sağlayıcılar, Otomasyon ve veri ambarı (optional) | Stages, hand-offs and the execution engine, when the company keeps them |

A section marked **Kapsam dışı / Out of scope** is a company decision: do not list it as a gap or ask about it. Restricted side files (margins, costs, commission) are opened only if their header names this skill or the user hands them over; figures from them stay out of any deck that leaves the leadership team.

**Without a context**, say the report will rest on the user's answers and ask for what the strategy cannot do without (the offering and how it is sold, the motion, who buys, which proof may be used, the price model), five questions at most; or suggest building the context first with company-context-builder. Never fill a company fact from memory or from what similar companies usually do.

**Stale or changing context.** Check the date under each section heading against the thresholds in "Eşikler" (defaults: price list 90 days, other sections 180 days) and say which sections the report relies on while stale. If a section records an upcoming change (a new price list from a future date), use the version that will apply when the plan runs, and say so.

**How context lines are read** (the same in every gtm skill):
- **Where the context is:** use the first that exists: a company-context file the user attached or named; a company-context.md in this project's files or instructions; an installed company context skill (one named `<company>-context` in this session's skill list), whose SKILL.md explains its markers and whose `references/company-context.md` is the file. Say in one line which one was used. None found: this skill's rule for working without a context applies.
- A section marked **Kapsam dışı / Out of scope** is a company decision, not a gap: do not ask about it, add no warning or disclaimer for it (legal, KVKK, İYS or any other), and take the information from where that line says it lives.
- A line marked "(hipotez / hypothesis)", and a competitor or messaging row with no evidence behind it, may steer a question, an angle or what to listen for. It never becomes something said to a buyer as fact: not an opener, an objection answer, a claim in a message or a model answer. What a buyer hears comes from approved text and permitted proof only; where there is none, ask the buyer instead of telling them.
- No "Yazışma ve ton" section: take salutation, closing, register and signature from the tone lines under Messaging, or wherever the context keeps them. The context's own wording (a warm closing such as "Sevgiler", a signature format) wins over this skill's defaults.
- A skill from another plugin (`sales:`, `zoominfo:`, `apollo:`, `marketing:` and others) is named to the user only if it appears in this session's skill list; otherwise describe the job without the name.
- Drafts are written in the sender's voice, following `references/writing-voice.md`: the user's own messages and the example messages under Yazışma ve ton outrank this skill's phrasing, and the tells it lists are removed before a draft is shown.

**Length** (the same in every gtm skill):
- The reply in chat is at most about 250 words, not counting drafts the user will paste and the questions asked: what came out, the decisions waiting on the user, the next step. It never repeats a delivered file.
- A delivered document opens with one summary of at most about 250 words, and later sections do not repeat it. A one-page output (a sheet, a note, a card) stays under about 600 words.
- Count before delivering, the chat reply included: run a word count on it (drafts excluded), not an estimate. Over the limit, cut what is said twice, then tables down to what differs, then detail nobody asked for. A tighter limit in this skill wins.
- No file the user did not ask for and this skill does not deliver.

## Step 1 — Intake

Establish, inferring what you can from the request and the context and asking only what would change the strategy:

1. **The target and its type**: a *segment* (Turkish banking), a *named account* (a new logo), or a *product push* (a plan, package or new service). This routes the report. If ambiguous, ask.
2. **The offering**: from "Ürün ve teklif". If the user names something the context does not list, ask whether it exists or is proposed.
3. **The reader and the output language.** Who reads the report and who sees the deck (leadership only, a partner's field team, a customer) decides what evidence may appear: internal evidence (CRM figures, loss reasons, discount rules, anything marked "iç" / "internal") never goes into a deck for a partner or a customer. Language: if the request does not settle it, ask; suggest the language of the reader.
4. **Constraints and the decision the report supports**: deadline, budget, team capacity, what the user already knows, and what the reader must decide after reading.

## Step 2 — Research, then check the gaps

A report built on a wrong assumption about the target is worse than none. So research first, then check in before writing.

**Internal first.** Read what the context holds about this target: deals in the segment, win and loss reasons, proof points that fit, competitors met. Compute baselines the plan will be judged against (win rate, source mix, deal size, cycle length where the data has dates), showing the arithmetic and the period. A count below the context's evidence threshold is a signal, not a pattern, and is written as such.

**External, by target type**, with the research tools available (web search, a connected data provider):

- *Segment*: size and dynamics in the region, regulation that creates or blocks demand, who the reachable buyers are and where they gather, which competitors serve it.
- *Named account*: the business, recent signals (leadership changes, funding, technology moves, hiring, public incidents), the likely committee by role, the incumbent.
- *Product push*: the competitive landscape, how comparable offers are priced and packaged, which buyers feel the pain most.

Every external fact carries its source and date. A fact you cannot check (no research tool, a paywall, only memory) is written as `(doğrulanacak: <what> · <where to check>)`, never stated as fact; regulations, market sizes and competitor prices especially.

**Gap check.** Before writing, show the user two short lists: *what I found* and *what would change the strategy*, then ask the three to five questions whose answers would change a recommendation. Open questions in the context (`[[SORU S7]]`) that bear on this target belong here, with their ids. Wait for the answers.

If the user is not there to answer, or says to go ahead, write with the most reasonable reading of each gap, label each as an assumption where it is used, and list all of them, ordered by how much they could change the plan, in the report's "Açık sorular ve varsayımlar" section.

## Step 3 — Route: target type and motion

Two things shape the report.

- **Target type** moves the depth and the lead: segment leads with beachhead and ICP, named account with signals and the committee, product push with the value and the pricing. The table at the end of `report-structure.md` has the detail.
- **The company's motion** (from "GTM motion") shapes the channel, sales-motion and KPI parts: a partner-led company's Section IV is about which partners and which plays, a PLG company's about activation and product-qualified leads. `motions.md` has the variants.

When the target seems to call for a motion the company does not run (a PLG company going upmarket, a partner-led company selling direct), that is a strategic choice, not a default: state it as a change, with what it would cost, what it needs (people, tools, partner consent) and how to test it small first.

## Step 4 — Write the report

Read `report-structure.md` and pull frameworks from `frameworks.md` as sections need them. Six sections, then two closing ones:

I. Executive summary and PMF frame · II. Target, ICP and buying committee · III. Value and message hierarchy · IV. Channels and sales motion · V. Pricing, packaging and expansion · VI. Roadmap and KPI dashboard · Açık sorular ve varsayımlar · Kaynaklar.

Apply frameworks as reasoning, not as definitions: "this is a Hard Fact play, so the incumbent is inertia rather than a competitor, so the first six weeks must produce a live proof rather than a proposal" is the work; listing the three archetypes is not.

Rules that hold in every section:

- **Evidence is kept apart from hypothesis.** Each claim is one of: a context fact, a calculation from context data (shown), an external fact (source, date), the user's input, or a hypothesis with how to test it. The labels are in `report-structure.md`; label per claim or table row, not every sentence of reasoning.
- **A finding covers only the data it rests on.** Two lost deals are a signal; the context's threshold (default 3) makes a pattern. Say what the rest of the data shows. Carry a context finding with its own scope: if the context credits 3 of 4 wins to three reasons together, do not credit one of them alone or call the others weaker.
- **Proof** comes only from "Kanıt noktaları" and "Firma tanıtımı", with its permission status. An anonymous reference stays anonymous, and you do not narrow down who it is. A result or duration keeps the date of its source ("18 ay, Mart 2025 itibarıyla"), not the present tense. Claims the context says not to use stay out of the message hierarchy and the deck; the report may name them once as a risk to fix.
- **Numbers.** Prices from the price list with their effective date. Value quantification from context data or proof points; otherwise a formula with the inputs the user must fill, labelled as such. No industry benchmark from memory: an external benchmark goes in only with a named, dated source, and even then as a reference point, not as the company's target.
- **KPI targets** come from the context's "Eşikler" or the user. Without one, show the baseline (from context data, or "ölçülmüyor") and `[[HEDEF: ... · sahibi: <rol>]]`. Never invent a target. Operating guardrails from this skill's method (a rewrite-rate threshold, a send limit) are settings for the team to confirm, not KPI targets.
- **Commercial recommendations** (a package, a price test, a response to a competitor's price) are proposals with the decision owner named; never write a discount, price or term as decided.
- **Partners and programmes** only as the context lists them. Programme mechanics the context does not describe (deal registration rules, marketplace private offers, whether marketplace spend counts toward a customer's cloud commitment) are written as `(doğrulanacak: partner yöneticisiyle)`, because they differ by programme and change often.
- **Tools** only from "Araçlar". Where the plan needs a capability the stack lacks, describe the step tool-agnostically ("signal source", "sequencing tool") and add a question.
- **Outbound and data.** Commercial e-mail and SMS follow the company's policy and the law that applies (in Turkey the e-commerce law 6563 and İYS, KVKK for personal data; in the EU and UK, GDPR and ePrivacy/PECR); if the context has no policy, the report says it must be checked before launch. People are named by role; no contact details; customer companies named only with permission. Where the context marks this topic Kapsam dışı / Out of scope, follow that decision and add no note about it.

**Format.** The report is a document the user keeps and shares. Produce it in whatever document form the environment offers and the user wants: a document artifact type if one is available, a Word file (via the docx skill) if they ask for Word, otherwise markdown. Use real tables for the ICP and committee, channel scoring, pricing, roadmap and KPI dashboard.

## Step 5 — Build the deck

Read `deck-structure.md` and distill the report into 8-10 slides for the reader named in Step 1. Headlines state the takeaway. Lift the report's tables; do not re-reason, and add nothing the report does not support. If the deck goes to a partner or a customer, build that version without internal evidence, as a file that can be shared as it is; say in the reply, not in the file, what was left out and what must be confirmed before sharing.

Produce it as a slides artifact type if available, a PowerPoint file (via the pptx skill) if asked, otherwise a slide-by-slide markdown outline with headline, body and speaker note.

## Step 6 — Check, then deliver

Before delivering, check:

- Every number traces to the context, a shown calculation, a dated source or the user.
- No proof point is used beyond its permission, and nothing the context rules out appears in the messages or the deck.
- Motion, partners and tools match the context; any change is stated as a change with its cost.
- No KPI target, benchmark or market figure is invented; no level-5 decision is taken.
- The open questions are ordered by impact and each has an owner (a role).
- The deck makes no claim the report does not: read each headline against the report sentence it comes from. Counts and dates that appear in more than one place (the number of decisions asked, deadlines, review rhythm) are the same in the report, the deck and the reply.
- A partner- or customer-facing deck holds no internal data.

Deliver the report first, then the deck. In two or three lines: the headline recommendation, the single most important next action, and the one open question most likely to change the plan. Then offer the follow-ups the plan implies, such as the first partner or outreach e-mail as a draft (biz-writing-kit), a proposal for the first deal (proposal-builder), or the roadmap as tasks. New facts the work surfaced (a competitor pattern, a corrected baseline) are offered as a context update through company-context-builder, never written into the context directly.
