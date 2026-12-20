---
name: customer-strategy-decoder
description: Reads an existing or target customer's own public material - annual report, investor presentation, KAP disclosures, sustainability report, press releases, executive interviews, job posts - and turns it into a one-page strategy map - the customer's 3-5 priorities in their words, the KPIs they report, the budget cycle, who owns each priority by role, and how each priority maps to the seller's offer. Keeps fact (quoted, dated, sourced) apart from inference, names what could not be found, and ends with questions to validate in the next meeting. Reads offer, proof and ICP from company-context; company-level only, never personal details. Use it for "müşterinin stratejisini çıkar", "faaliyet raporunu oku", "öncelikleri neler", "KAP'tan ne çıkıyor", "EBR öncesi müşteriyi tanı", "account strategy". Not for prospect hooks before outreach (hook-research), a plan to win a segment or account (gtm-strategy-report) or a review deck (qbr-ebr-builder).
---

# Customer Strategy Decoder

Account plans fail when they start from what we sell. The customer already wrote down what matters to them: in the annual report, the investor deck, the CEO letter, the disclosures a listed company must make. This skill reads those, in the customer's words, and only then asks where the seller fits. It goes wrong in three ways it guards against: priorities invented from a headline, a seller's product dressed up as the customer's goal, and old material read as current.

**Authority level: 1 (research and recommend).** Public, company-level sources and what the user provides. It contacts nobody and writes no CRM.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Ürün ve teklif | What can be mapped to each priority, in approved descriptions |
| Kanıt noktaları | Proof relevant to a priority, within its permission |
| ICP ve personalar | Which roles usually own which priority |
| Müşteri yönetim modeli | Who will use the map (KAM, CSM) and for what meeting |
| Veri politikası | What may be kept about a customer |
| Eşikler | How old a source may be before it is background only (default 18 months) |

Without a context, build the map without the "how we help" column and say so.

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

## Step 1 — Sources

Look for, newest first, and record each with its date and link: annual report (faaliyet raporu) and its CEO or chair letter; investor presentation or earnings call; KAP disclosures for a company listed on Borsa İstanbul (material events, investments, capacity, mergers); sustainability report; press releases; interviews with executives; job posts that show what is being built; the user's own notes and meeting minutes. For a group company, read the parent's material too and say which entity each line is about. When KAP cannot be reached, use in this order: the company's investor relations page (yatırımcı ilişkileri: it republishes disclosures, reports and presentations), its Borsa İstanbul company page, the annual report PDF on its website, then dated financial press that quotes the disclosure; say which one was used.

A source older than the threshold (default 18 months) is background only. With no annual report or disclosures (a private company), say the map rests on a thin public base and which kinds of source it has. A context section the table above lists but the file lacks is named in the reply. A missing report is a finding ("faaliyet raporu bulunamadı; halka açık değil").

## Step 2 — Priorities

Three to five, numbered P1… (the same letters in any language) so later skills can point to them, each with:
- **In their words:** the quote, with source and date.
- **What it means operationally:** one line, marked as our reading.
- **KPI they report or name** (with the last value they published), or "not stated".
- **Owner by role** (CFO, CDO, plant operations), never a private detail about a person.
- **Time frame** and money attached, if they gave one.

A priority needs at least one direct statement from the company; a theme seen only in press coverage is a hypothesis. Something a customer contact said privately (a call, our account notes) is not a company priority: it goes into the questions to validate or the context, never onto the priority table or the EBR slide.

## Step 3 — Budget and decision cycle

Fiscal year, when budgets are set (from reports or the user), capex or opex signals, recent big commitments (a new plant, an ERP, a merger) that will absorb budget or create need. Mark each as stated or inferred.

## Step 4 — Map to the offer

For each priority: where the offer helps (approved description), the evidence (permitted proof), and where it does not help. A priority we cannot serve stays on the map: it is still what the customer cares about. Never stretch a product to fit.

## Step 5 — Questions to validate

Four to six questions for the next meeting that would confirm or correct the map, each tied to a priority.

## Output

A one-page map (under about 600 words): summary line, priority table, budget and decision cycle, how we help, questions to validate, sources with dates. End it with a five-line block, "EBR açılış slaytı / EBR opening slide": the priorities in the customer's words with their numbers, which qbr-ebr-builder uses as the customer's-priorities slide.

## Check, then deliver

- Every priority quotes the company itself, with source and date; inferences are marked.
- Every KPI, target and stated positioning in the sources is on the map, or named as left out and why.
- Nothing older than the threshold is presented as current.
- The mapping uses only approved descriptions and permitted proof; unservable priorities are kept.
- No personal details about anyone; roles only.
- Sources not found are listed.
