---
name: renewal-negotiation
description: Prepares a renewal or recommitment negotiation for an existing customer. Builds the T-180/T-90 calendar back from the renewal date, reads both sides' alternatives (BATNA) and walk-away points, writes the case for a price change from value delivered and cost drivers, and sets a concession ladder - each give tied to a get, each step with its approver from company-context. Produces an internal negotiation plan and a customer-facing renewal note or talk track that commits nothing beyond authority. Reads authority, discount rules, terms and proof from company-context; never sends anything or agrees price or terms. Use it for "yenileme pazarlığı", "yenileme hazırlığı", "fiyat artışı pazarlığı", "taahhüt yenileme", "renewal negotiation", "BATNA". Not for spotting renewals (sales:renewal-radar), a one-off renewal or price-increase notice (biz-writing-kit), a new-logo proposal (proposal-builder) or the review deck (qbr-ebr-builder).
---

# Renewal Negotiation

Renewals are lost in three ways: started too late, so the customer's alternative has time to form and ours does not; argued on price alone, because nobody gathered the value; and given away in small concessions that bought nothing. This skill starts from the calendar, puts the value and both sides' alternatives on the table internally, and turns every concession into a trade with an approver.

**Authority level: 1-2 (prepare and recommend).** It writes the plan and the drafts. It never sends anything, never states a price, discount, credit or term the context does not authorise, and names the approver for everything beyond the rep's limit.

**Script:** `scripts/qbr_metrics.py commit` (the same script qbr-ebr-builder uses) for pace, run rate, the shortfall under the contract's clause (`--shortfall-pct`) and next-term sizing (`--size-months`), which leaves the current, partial month out by default. Any other figure (a margin on a scenario) is computed in code and its formula shown in the plan, never in the head.

`references/negotiation.md` holds the calendar, BATNA worksheet, concession ladder rules and the talk-track format. Read it before Step 2.

## What comes from company-context

| Section | Used for |
| --- | --- |
| İndirim ve onay | Who approves what: every rung of the ladder names its approver |
| Ticari şartlar ve madde kütüphanesi | Term, price lock, indexation, payment, shortfall clauses |
| Fiyat listesi | List prices and any announced change, with its date |
| Ürün ve teklif | What can be added, removed or re-tiered |
| Kanıt noktaları | Value evidence for the customer note, within permission |
| Partner ekosistemi | Vendor programmes (credits, funding) only as recorded; never promised |
| Rakipler | The customer's likely alternatives, as evidence or labelled hypothesis |
| Müşteri yönetim modeli | Who leads the renewal |
| Eşikler | When preparation starts (default T-180) |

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

## Step 1 — Facts

Contract (end date, notice period, auto-renew, price lock, indexation, shortfall terms), current price and volume, usage or commitment pace (qbr-ebr-builder's figures or `qbr_metrics.py` output if available), value delivered (value-ledger, verified entries first), relationship (champion-tracker), open issues, competitor signals, the customer's stated budget or asks. Missing facts are listed; the contract is the source for terms, not memory.

## Step 2 — Calendar

From the renewal date back: T-180 internal review and value gathering; T-120 executive alignment with the customer (a review or EBR); T-90 proposal; T-60 negotiation; T-30 signature; notice dates from the contract. If the date is already inside a window, say what is lost and compress.

## Step 3 — Both sides' alternatives

Theirs: switch vendor, renew smaller, go direct to the vendor, do nothing (with its cost to them), build in-house. Ours: renew at current terms, smaller renewal, let go. For each: likelihood, evidence (or "hypothesis"), and what it costs each side. Set our walk-away and target, internally.

## Step 4 — The case and the ladder

- **Price change rationale:** from the price list's dated change, cost drivers, added scope, value delivered. A rise without a reason the customer can repeat to their CFO will not hold.
- **Concession ladder:** three to five rungs from least to most costly, each a trade ("two-year term → price lock"; "higher commitment → lower unit price"), each with its approver from the context. Never a concession without a get. When the context has no approval rule for this product, say so once above the ladder, mark the approver column "to be confirmed", and put the one question (who approves discounts on this product, up to what) in the approval request; if the context says the rep sets their own discounts, the rep is the approver.
- **Opening position, target, walk-away** for price, term and volume.

## Step 5 — Outputs

1. **Internal negotiation plan**, a document: it opens with a summary of at most about 250 words (the position, the dates that cannot move, the decision waiting on the user), then facts, calendar, alternatives, ladder with approvers, risks and who says what, the calendar and the ladder as tables, each fact stated once.
2. **Customer-facing renewal note or talk track:** value delivered (verified, permitted), what the next term covers, the options as structure (term, volume, scope) without numbers the context does not authorise, the next step and date. Shareable as it is: nothing internal. When the context names no term lengths or commitment levels, the options are shown as structures without numbers and the choice goes into the approval request. A note that will go out later than it is written marks every sentence that depends on a pending step with "[gönderirken güncelle / update before sending]". It does not reveal our preferred option, target term or the ladder: options the context authorises are shown side by side without saying which we want. Actions not yet taken (an escalation, an approval) are written as plans, never as done.
3. **Approval request** for anything beyond the rep's authority, addressed to the approver role with the reason.

## Check, then deliver

- No price, discount, credit or term in the customer note beyond the context's authority; every rung names its approver.
- Every value claim is a verified ledger entry or labelled with the ledger's own status; an entry the data contradicts is suspended and its figure stays out of the customer note, with no placeholder in brackets; nothing internal (walk-away, BATNA, margins) in the customer note.
- Every figure not from the script shows its formula in the plan; working-day counts and periods are checked against the calendar.
- A price lock or any other term appears in the customer note only where the context authorises it or after the approval it needs.
- Calendar dates come from the contract's dates.
- Competitor alternatives are evidence or labelled hypotheses.
- Drafts state as done only what has happened; planned steps read as plans.
