---
name: business-case-roi
description: Builds the numbers behind a B2B deal - a TCO comparison of the status quo against the proposal, an ROI model with payback month, NPV and conservative, expected and optimistic cases, a sensitivity check that names the input to verify first - and a one-page executive summary for the buyer's CFO. Every input carries its source and status (verified, customer-stated, estimated); estimates never carry the conservative case; prices come from the price list or the proposal, never invented; every figure comes from a script. Keeps margins and internal targets out of the customer version. Reads offer, prices, proof and authority from company-context; never commits price, discount or terms. Use it for "business case", "ROI hesapla", "TCO karşılaştırması", "geri ödeme süresi", "CFO için özet", "yatırımın geri dönüşü". Not for the deal narrative or mutual action plan (sales:close-plan), discount scenarios and margin (deal-desk) or the priced proposal (proposal-builder).
---

# Business Case and ROI

A business case is believed when the buyer's finance team can check every number and still agree. It fails in four ways: benefits come from a vendor's benchmark nobody in the room recognises; an estimate is multiplied until the payback looks like three months; the cost side leaves out what the buyer pays anyway (internal time, the migration, the old system's last months); and one figure that drives the whole case was never confirmed. This skill builds the model from the buyer's own figures, shows the conservative case first, and says which input to verify before the case goes to a CFO.

**Authority level: 1-2 (model and recommend).** It writes the model and the summary. It never sends anything, never states a price, discount or term the context or the proposal does not authorise, and never presents an estimate as a measured result.

**Script:** `scripts/roi_model.py` computes every figure from one JSON input (`--example` prints one): TCO of the status quo and the proposal, benefits per scenario, payback month, ROI, NPV, a year-by-year table, the break-even factor and a sensitivity check. Read `references/model.md` before Step 2: the input fields, benefit types, the scenario weights, what belongs in TCO and what does not, and the summary's layout.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Fiyat listesi | Prices with their effective date, when there is no proposal yet |
| Ürün ve teklif | What the offer replaces or changes, services and effort |
| Kanıt noktaları | Results at other customers, only as their permission allows, labelled as another customer's result |
| İndirim ve onay, Ticari şartlar ve madde kütüphanesi | What the case may not assume (a discount not yet approved, a term not offered) |
| Messaging | The value lines the benefits are named after |
| Veri politikası | What may be kept about the buyer's costs |
| Eşikler | A hurdle the company uses (a payback the buyer expects), if any |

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

## Step 1 — Inputs

Collect, each with its source and date:
- **Investment:** the proposal's lines (proposal-builder output) or the price list's prices for the quantities the buyer gave; one-off services; the buyer's own effort if they will spend people's time on the project (as a cost, from the buyer), including the work the benefit depends on (the fix that wins the drop back, not only the setup). Unknown effort is not counted, the summary says so, and its cost is one of the summary's questions. A usage-priced plan is sized from the buyer's own volumes (events, users, storage) or the volume is asked; the plan fits the features and seats the buyer named.
- **Current costs:** what the buyer pays today for what the offer replaces (licences, hardware, maintenance, a partner, staff time), and from which month each would stop. A contract that cannot end early keeps running in the model until it can.
- **Benefits:** from discovery (discovery-kit's figures) or the buyer: people, hours, volumes, incident costs, and the improvement the buyer believes. Each gets a status: *verified* (from the buyer's data or invoice), *customer-stated* (the buyer said it), *estimated* (our or the buyer's estimate, with its method). The status says who backs the amount. Whether a cost really stops is a separate assumption: it sits in `replaced_from_month` and the source, and becomes a buyer question; it does not lower a stated amount to an estimate. A figure the buyer guesses ("roughly", "I'd say") is estimated even though they said it. A benefit built from several inputs takes the weakest status among them, counting how often it happens and how much of it goes away: a verified three-hour outage times a guessed hourly revenue, assumed to repeat every year, is estimated. A revenue benefit is turned into profit with the buyer's gross margin (`margin`); without one, the case shows revenue payback, labelled as such, and the margin is a question.
- **Feasibility:** an option the case relies on that may not be possible (an application that may not run in the cloud, a contract that cannot end early, a licence that cannot move) gets a buyer question, and the summary names it as a condition.
- **From discovery:** carry on its open-items file: keep the question numbers, close what is answered, add new ones at the end (without that file, start one, internal); a promise listed there to be corrected (a guarantee, a discount) is asked about in the reply before the case is shared, since the case may rest on the same point.
- **Period and currency:** the term of the proposal (or three years; with a shorter first contract also give `first_term_months`), one currency per model. When options are in different currencies (cloud in USD, hardware in TRY), model each part in its own currency and run `roi_model.py compare`: it ranks the options per currency and gives the break-even exchange rate, so the buyer's budget rate decides; never a rate from memory. A conclusion that depends on the rate is written as a condition ("if your budget rate is above 13.90 TL per dollar, renewal costs less"), with the rate quoted the way the buyer's finance team quotes it, and the budget rate is a question. A benefit in one currency against a cost in another is two models or a rate the user gives; never compared bare.

Missing inputs become questions for the buyer, listed in the summary. Another customer's result (Kanıt noktaları) may support an improvement percentage only as a labelled reference, never as this buyer's figure.

## Step 2 — Model

Write the JSON input and run the script. Then read the output before writing anything:
- **Conservative first.** By default the conservative case counts verified benefits and half of customer-stated ones, no estimates. When it counts a cost that nobody at the customer has said will stop, the summary gives the result without it beside the table. If the conservative case does not pay back within the period, the summary says so; the case is then about risk or strategy, or it needs better inputs.
- **Sensitivity.** The benefit whose removal moves payback most is the one to verify before the case is shared.
- **Break-even.** The factor below 1 means the case survives that share of the benefits; above 1 means it does not pay back even if every benefit holds. The extra benefit needed to break even comes from the script (`extra_monthly_benefit_to_break_even`), never from a formula worked by hand.
- **Several options** (renew, colocate, move to cloud): one model per option and currency, compared with `compare` over the same months; the summary shows cash cost by year and the break-even rate, not a winner the rate could reverse.
- **TCO.** Status quo against the proposal over the same months. Time and productivity benefits are not cash and stay out of TCO; the summary keeps the two apart and says once why they differ (TCO counts every cost in full, the conservative case only what is backed).

## Step 3 — Outputs

1. **Executive summary**, one page in the buyer's language, written to be forwarded to a CFO: the problem in the buyer's words; the cost of doing nothing; the investment; the return in three cases, conservative first, with payback month; the two or three assumptions that carry the case and how to confirm them; the decision asked for, with the questions the case waits on (at most five; the rest in the questions file, named). The summary's questions come first from what the case leaves out for want of a figure (the cost of the buyer's own people, a tool on trial, current tools), since those can change the answer; refinements of figures already in go to the file. Money is shown in whole units wherever a person reads it (estimates rounded in the summary: "about £1.9m"); decimals stay in the JSON. A figure we worked out from the buyer's numbers is labelled as ours, never under the buyer's source. No blank to fill in: a line that cannot be filled is left out. Plans named in a question are the ones the price list gives the feature to. A price older than the context's staleness threshold is marked "to be confirmed" in the summary. Before the stage at which the context allows proposals, our own cost lines say "sizing, not a quote" and when a quote follows. The reply and the summary agree on whether it is ready to forward. Figures name their source ("your invoice, November 2026", "estimate from the 12.12 call"). Shareable as it is: no margin, internal target, discount strategy or competitor view.
2. **Model sheet** (commands in the appendix name the script as `scripts/roi_model.py` of this skill, with no placeholders): the inputs table (item, amount, status, source), the year-by-year table, TCO, the scenario table and the sensitivity table, as a sheet if the environment offers one, otherwise markdown tables. The JSON input goes in an appendix file so anyone can re-run it.
3. **Questions for the buyer** to turn estimates into verified figures.

## Check, then deliver

- Every figure is in the script output; verified figures are the same in the summary and the sheet, estimates only rounded.
- Every input has a source and a status; no benchmark from memory; another customer's result is labelled as such and used only within its permission.
- The conservative case is shown first and never includes an estimate; an all-estimate case says so wherever the ROI appears.
- Prices match the proposal or the dated price list; no discount, credit or term beyond what is authorised.
- The customer summary holds nothing internal.

Offer the follow-ups: the questions as the next discovery call (discovery-kit), the priced proposal that matches the model (proposal-builder), the business case inside the review deck for an existing customer (qbr-ebr-builder), the value ledger that will measure the result after signature (value-ledger).
