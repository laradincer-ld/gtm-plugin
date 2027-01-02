---
name: champion-tracker
description: Handles a change in an account's key people. When a champion, sponsor or decision maker leaves, changes role or a new leader arrives, it builds the plan to rebuild the relationship - who matters now (by role), how to reach them through people who stay, what to bring (value delivered, open items), the first 30 days and the risk to the renewal - and, when a departed champion lands at a company that fits the ICP, a warm-lead note for the BDR with only public, dated, company-level facts and no customer data carried over. Also scores champion strength (access, influence, advocacy) for an account. Reads ICP, customer management model and data policy from company-context; never contacts anyone or writes a CRM. Use it for "şampiyon ayrıldı", "yeni CIO geldi", "sponsor değişti", "karar verici değişti", "champion left", "ilişki planı". Not for spotting the change (sales:deal-signals) or general account plans (sales:account-plan).
---

# Champion Tracker

Accounts are lost in the quarter after the champion leaves, not because the product stopped working but because nobody new believes in it. The risk is double: the seller keeps talking to people who no longer decide, and the new leader arrives with their own preferred vendor. A departed champion is also the warmest lead the seller has: someone who bought before and now runs a budget elsewhere. This skill does both, without crossing the lines that matter: no personal information, no customer data taken to another company, no contact without the user.

**Authority level: 1-2 (plan and recommend).** It writes plans and drafts; it never contacts anyone, connects on LinkedIn or writes a CRM.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Müşteri yönetim modeli | Who owns the account and the relationship plan |
| ICP ve personalar | Whether the champion's new company is a fit; which roles decide |
| Kanıt noktaları | What value can be shown to the new leader, within permission |
| Veri politikası | What may be kept about people and what may travel with a lead |
| Satış süreci ve CRM kuralları | Lead creation and hand-off rules for the warm lead |
| Eşikler | How long to wait before writing to a departed champion (default 30 days into the new role) |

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

## Job A — Relationship rebuild

1. **What changed:** who (role), when, source (company announcement, the person's own public post, the customer's day-to-day contact). Unconfirmed news is labelled and verified first.
2. **Who matters now:** the new leader and the roles around them; who still knows the value (users, the day-to-day owner); a stakeholder table by role with access (direct / through someone / none), stance (supporter / neutral / unknown / sceptic) and what each cares about.
3. **Risk:** renewal or commitment date, open escalations, competitor contact, value not yet documented. Rate it and say why.
4. **What to bring:** the value ledger's verified entries, each with the ledger's own status (never relabelled), open items honestly, the customer's own priorities (customer-strategy-decoder), not a product pitch.
5. **First 30 days:** an introduction through someone who stays (preferred over cold), a first meeting aim (listen to the new leader's priorities), an executive-to-executive touch if the context allows, the next review (qbr-ebr-builder, often an EBR). Each step with an owner and a date.
6. **Drafts:** the introduction request to the person who stays, and the first note to the new leader, in the context's register. Drafts only. A draft states as done only what has already happened; a step in this plan (an escalation, a fix) is written as what will happen and when.

## Job B — Warm lead from a departed champion

Only when the person's new role is public (an announcement, their own profile) and dated:
- New company, role, start date, source.
- ICP fit of the new company and a one-line reason to reach out (they used the offer before; the outcome they saw, as a public or permitted fact).
- **Closed doors first:** whoever writes the note looks the new company up on the refusal list and in the CRM before it goes out. A company that asked not to be contacted stays closed, whoever works there now: the note then says only that, without a first message. Where the writer cannot look, this is the first line of the note, above the date from which the BDR may write.
- **Conflict check:** trade and city of the account the person left are needed for this; if they are not in the file, find them before the note goes out. If the new company competes with the account the person left (same sector and region, a rival bid), say so. The account's KAM keeps that account's materials and people away from the lead, the BDR works it alone, and the user decides with their manager whether to pursue it now.
- **Who writes:** the BDR, unless the context's CRM rules give first contact to the relationship owner.
- The lead note does not name the old account as our customer or give its dates, terms or status (renewal, review dates, plan); only that the person used the offer before, and only where that is public or the context permits naming the customer.
- What never goes in the lead: the old customer's data, prices, internal notes, anything not public; personal details.
- The hand-off note for the BDR, and a congratulation-first first message draft that does not pitch in the first line. Wait at least the threshold (default 30 days into the new role, moved to the next working day) unless the person reached out. Before the BDR's first touch, the new company goes through hook-research like any other account (customer, open deal or opt-out checks, a dated company trigger).

## Job C — Champion strength (optional)

For each key person by role: access (do we reach them), influence (do they decide or shape the decision), advocacy (have they spoken for us, with evidence). Single-threaded accounts are flagged.

## Check, then deliver

- People by role; no private or personal details; changes sourced and dated.
- The plan has owners and dates and leads with the customer's priorities and verified value.
- The warm lead carries only public, company-level facts.
- Nothing is sent or connected; drafts only, and no draft calls a planned step done.
