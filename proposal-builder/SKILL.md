---
name: proposal-builder
description: Builds a priced B2B commercial proposal (teklif, fiyat teklifi, ticari teklif, proposal, quote) as a PDF and Word file - a quick quote from a one-line brief ("Ege Tekstil, Standart 120 kişi, 1 yıl, %10 indirim, 3 gün taşıma") or a full solution proposal from discovery notes, a call transcript, an email or an RFP. Uses the company's price list, discount rules, clause library and Word template from company-context; shows a price summary for approval before writing; compares commitment options; handles person-day services, Turkish or English, revisions with a change summary, SOW drafts and follow-up or email drafts (never sends). Use it whenever someone asks to prepare, price, compare, revise or follow up a teklif/proposal/quote, even from a pasted note or one sentence. Not for pitch decks or one-pagers, discount approval memos, or RFP questionnaires. If a company-specific skill for the same job is installed, use that one instead.
---

# Proposal Builder

A proposal is the first document in a deal that carries a price and a commitment. It gets forwarded to the CFO, attached to a purchase request and quoted back months later. So every number comes from the price list and is computed by the engine below, every claim has a source, and anything beyond the company's standard terms is either decided by the user or clearly flagged.

**Authority level: 2 (draft).** The skill drafts; a person approves and sends. It never sends email, never adds recipients, and never makes a level-5 decision (price, discount, payment terms, contract change) on its own. A discount the user states is the user's decision: apply it, check it against the approval rules, and say who else must approve if it exceeds the user's authority. A discount or non-standard term the customer asks for is a request, not a decision.

The method is plain markdown so it can be given to any assistant. The arithmetic and the Word work are done by the scripts in `scripts/`, next to this file; run them from there (`python3 <this skill's folder>/scripts/price_engine.py ...`) and write your working files (configs, specs, drafts) to the working directory.

| Script | Does |
| --- | --- |
| `price_engine.py config.json > prices.json` | Every figure: line totals, a column per contract year, option totals, the approver a discount needs, budget gap, change against a previous version. Config format in the script header |
| `docx_fill.py template.docx fill.json out.docx` | Fills a company template without restyling it and reports leftover markers. `--fix-toc out.docx out.pdf` writes TOC page numbers; `--genitive "Name"` gives the Turkish possessive |
| `build_proposal.js spec.json out.docx` | Default layout when the company has no template: cover, table of contents, sections 1-6, optional brand colour and logo. Spec format in the script header |
| `template_onboard.py --inspect / --mark` | One-time conversion of a company's existing Word template to the marker contract (see `references/template-onboarding.md`) |

They need python-docx, LibreOffice (`soffice`), poppler (`pdfinfo`, `pdftotext`, `pdftoppm`) and, for the default layout, Node with the `docx` package. Install what is missing (`pip install python-docx`, `npm install -g docx`); if that is not possible, say which tool is missing rather than working around it by hand.

## Two paths, one engine

- **Quick quote.** The product is priced per unit (per user per month, per licence, per person-day) and the user gives a short brief. Most of the work is getting the inputs right, computing exactly, and filling the company template.
- **Solution proposal.** The input is discovery notes, a transcript, an email or an RFP. Needs have to be extracted and mapped to the offer before pricing, and the document explains scope, assumptions and exclusions.

Both paths use the same price engine, the same approval gate, the same template filling and the same checks.

## What you need from company context

Look in the project instructions or the `company-context.md` the user points to.

| Section | Used for |
| --- | --- |
| Product and offer | Packages, units, tier rules, units the company does *not* sell, required quote fields, and short approved descriptions of each product and service (the Solution section is written from these) |
| Price list | List prices per term (e.g. Flex vs Commit), currency, minimums, service day rates, source and date |
| Discounts and approvals | Approval thresholds; standard commitment discounts |
| Commercial terms and clause library | Payment, validity, VAT, currency; which clause is added for which option (price lock for a commitment, list-price changes for no commitment, service invoicing). The Payment Terms section is built only from these |
| Legal entity | Registered name, tax office and number, address, signatory (printed on the cover) |
| Company introduction | Approved intro text, partnerships, certifications, permitted references. The About Us section is written only from this; nothing else about the company is claimed |
| Template and delivery | Template file and its markers, conditional blocks, file naming, output formats, email draft settings (CC, subject, body), save folder, numbering scheme if any; brand colour, font and logo for the default layout |

A section marked **Kapsam dışı / Out of scope** is a company decision: take the information from where that line says it lives (the template's fixed text, a legal document) and never write it yourself; if the line does not say, ask. Restricted side files the context names (margins, costs, commission) are not opened unless their header names this skill.

If something is missing, ask once for exactly what is missing. If the user wants to go ahead, use visible placeholders in the document's language (`[[FİYAT: ...]]` in a Turkish proposal, `[[PRICE: ...]]` in an English one), list them in the approval summary and put "TASLAK / DRAFT" in the document header. A placeholder names only the missing value. Internal status (an approval pending, who approves, a discount limit, the budget gap) never goes into the document, not even inside a placeholder: it lives in the approval summary. Never fill a gap with a plausible number. If the price list is older than the context says it should be, or has no date, say so before pricing.

If there is no company context at all, offer to start one from `references/company-context.template.md` and fill only the sections this proposal needs; the rest can wait. Company facts go into that file, never into this skill.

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
- Count before delivering. Over the limit, cut what is said twice, then tables down to what differs, then detail nobody asked for. A tighter limit in this skill wins.
- No file the user did not ask for and this skill does not deliver.

## Step 1 - Intake

**Quick quote.** Parse whatever the user wrote, then ask only for what is missing from the required fields in the context (default: customer name as it should appear, items and quantities, term or commitment, list or discounted price per line - as a percentage or a target unit price, add-ons, services and effort). Ask in one round, at most four questions, with choices where the answers are a known set. Always ask about add-ons if the context lists any; people forget them.

**Solution proposal.** Build a working list of needs, quantities, timeline, decision makers, budget, constraints and language, each with its source ("notes, line 12"). Mark inferences as **assumptions**. When numbers conflict ("1,500 EPS, maybe 2,500 later"), price what was stated for now and carry the other as an assumption and open question. Note the lead source: if a partner referred the customer, ask whether the deal is registered with the partner program before sending. Do not quote candid remarks from a contact ("nobody watches the alerts at 3am") in a document their management will read; describe the situation instead.

## Step 2 - Map to the offer

- **Price basis by term.** Pick the price column the context's rule gives (e.g. no commitment → Flex, 1 or 3 years → Commit). If the user asks for a comparison, or the choice clearly matters to the customer, build one option per term side by side.
- **Tier rules.** If a quantity decides the package, say which rule chose it.
- **Unit mismatch.** If the customer counts in a unit the company does not sell ("300 endpoints" vs EPS), do not convert silently. Show the candidate tiers side by side with the rule that decides between them, and make confirming the unit an open question.
- **Custom work.** A need with no price-list item gets a placeholder with an owner (`[[FİYAT: delivery ekibinden efor tahmini]]`).
- **Services.** Effort × day rate from the context.
- **Options and the budget.** When the customer's budget is known, the options in the customer document fit it, or the document says why one does not (a need the customer stated that the budget cannot cover). An option above the budget that nobody asked for is a suggestion in the internal summary, not a page in the proposal.
- **Foreign customers.** Check the context's rule for customers abroad. Do not apply domestic VAT or exchange-rate clauses by default; if the context says a person must decide the tax treatment, leave a placeholder.

## Step 3 - Price with the engine

Write a config and run `scripts/price_engine.py` on it. Use its output for every number in the approval summary and the document. Do not compute anything by hand: a single wrong digit in a proposal costs more trust than the document earns, and totals written from memory are where those digits come from.

Decide first which figures you will mention, then run them all in one config, then write. That includes optional items shown with a price (as their own option), every scenario (24- vs 36-month, fewer users, discount only on one option), the budget gap (`"budget"` in the config gives `vs_budget`), and the difference between versions (put the previous version as the first option; `delta_vs_first_option` gives the change). Writing a figure first and checking it afterwards is how the wrong ones slip through.

- Line frequency: `once` (setup, services), `monthly`, `annual` (yearly licences, retainers, annual tests). Multi-year terms produce a column per contract year.
- Discount per line as `discount_pct` or `unit_price`, never both; the engine derives the other and, given `approval_rules` from the context (a rule with `"max_pct": null` has no upper limit), names the approver needed.
- The engine refuses a config with impossible input (both a discount and a unit price, a unit price above list without `"above_list": true`, an unknown frequency, a quantity that is not a number) and lists every problem. Fix the config from the user's request or ask; never work around it by hand.
- Options of different lengths (1 year against 3 years) are compared on the contract total as well as the first year: `contract_delta_vs_first_option`, and `"budget_basis": "contract"` when the customer's budget covers the whole term.
- Without a code tool, write out each multiplication so a person can check it.

## Step 4 - Approval gate (before any document)

Show a short summary and wait for the user's OK before producing files. Fixing a quantity here takes seconds; fixing it in a finished PDF means redoing it.

- Per option: item, quantity, list price, discount, net unit price, monthly and yearly totals (a column per year for multi-year terms), plus services.
- **Above every limit** (first line, when the engine's `warnings` has one): the discount, the highest limit in the context and that the context names no approver for it. Nothing is written until the user lowers the discount or names who approves it.
- **Needs approval:** each discount or term beyond the user's authority, with the approver from the context.
- **Placeholders**, **assumptions** (with sources), **open questions** worth asking the customer before sending.
- **Budget:** if the customer shared one and the total exceeds it, give two or three honest options, computed by the engine. This stays internal.
- If you had to interpret something (e.g. whether a discount applies to both options), say how you read it.

For a quick quote this is one table and one line; for a solution proposal it is a short internal note. If the user already approved the details in the same message, show the summary and continue.

## Step 5 - Write the document

**Language and tone.** The customer's language. Turkish: formal "siz", no superlatives, short paragraphs; company names take the correct possessive suffix (`docx_fill.py --genitive "<name>"`; abbreviations like THY need a human check); numbers as 1.234,56 and dates as GG.AA.YYYY. English: the same restraint.

**Clauses.** Assemble the terms from the context's clause library according to the chosen options: validity, VAT, currency, price lock for a commitment period, list-price changes for a no-commitment option, service invoicing. Do not write clauses the library does not contain.

**Proposal number** only if the context defines a numbering scheme.

**Structure.** Every proposal uses the same order, so a customer who has read one knows where to find the price in the next:

| # | Section (TR / EN) | Content |
| --- | --- | --- |
| - | **Kapak / Cover** | Title, customer, date, version, validity date; at the bottom the legal entity block (name, tax office and number, address, sales contact) |
| - | **İçindekiler / Table of Contents** | Sections 1-6 with page numbers |
| 1 | **Özet / Executive Summary** | One or two paragraphs: the customer's goal in their words, what is proposed, the headline figures from the engine (first-year total, or per option), validity. For a revision, add a short table of what changed |
| 2 | **Firmamızın Tanıtımı / About Us** | Only the context's approved intro text, partnerships, certifications and permitted references. If the context has no introduction, ask for one or leave a placeholder; do not write one. Fixed company text in the template does not overrule the approved intro: where the two differ and the context has not recorded which one the company keeps, show the differences in the approval summary and ask |
| 3 | **Kapsam / Scope** | Our understanding of the need; in scope (each item tied to a need); out of scope; assumptions and customer responsibilities |
| 4 | **Çözüm / Solution** | How each scope item is delivered, from the context's approved product and service descriptions; why a tier or package was chosen; timeline or milestones when there is delivery work |
| 5 | **Fiyatlandırma / Pricing** | The engine tables (one per option), services, optional items, then VAT and currency wording |
| 6 | **Ödeme Koşulları / Payment Terms** | Payment term, invoicing, validity, minimum term and the conditional clauses for the chosen options, all from the clause library |

Number sections 1-6 as headings (Heading 1 style, so Word users can also build their own TOC). A quick quote uses the same order; Scope and Solution are simply shorter. **Next steps do not go in the document:** they belong in the cover email (step 7), where the customer acts on them and where they can change without reissuing the proposal.

**Table of contents.** Write each TOC line as the heading text, a right-aligned tab with dot leader, and `{{PAGE}}` in its own text run. After converting to PDF, run `docx_fill.py --fix-toc file.docx file.pdf` (it reads the page of each heading from the PDF), then convert again. LibreOffice does not refresh Word TOC fields, which is why the numbers are written this way.

**With a company template (preferred).** Companies send their own branded proposal; fill it, never restyle it, and keep its structure even if it differs from the table above (the table is the recommended structure when a template is being built). Use `scripts/docx_fill.py`:
0. A template that has so far been filled by hand (literal words like "Müşteri Adı", a sample table, typed page numbers) is onboarded once before its first use: follow `references/template-onboarding.md` with the user, save the marked copy next to the original and record its markers in the context. Do not onboard silently in the middle of a proposal.
1. Check that the template contains every marker the context lists before filling; if one is missing, stop and say which.
2. Fill markers, remove or keep conditional blocks (e.g. the services block when there are no services), and build one price table per option by cloning the template's sample table. Label a single option "Lisans: <term>" and several "Opsiyon 1: ...", "Opsiyon 2: ..." unless the context says otherwise.
3. The script reports leftover markers; apart from `{{PAGE}}` before the TOC fix, the list must be empty before the file can go out.
4. Convert to PDF (`soffice --headless --convert-to pdf`), fix the TOC, convert again.

**Without a template.** Write a spec and run `node scripts/build_proposal.js spec.json out.docx`: cover on its own page, TOC on its own page, then sections 1-6 on A4. Take brand colour, font and logo from the context's template section when given; otherwise the neutral default is fine. Then convert, fix the TOC and convert again as above.

**Files.** Customer-facing PDF plus the docx for edits, named as the context says (default `Teklif_<Customer>_<YYYYMMDD>_v<N>` / `Proposal_...`). Keep each price table on one page.

## Step 6 - Check before handing over

- Render the pricing pages (`pdftoppm -r 70 -png`) and look at them: overflowing tables, blank pages, a table split across pages.
- Every money figure in the approval summary and the document appears in the engine output (search the output for each one); no leftover markers or unexplained placeholders.
- Search the docx text for `[[` before making the PDF and list every placeholder left, with what fills it and who supplies it. Each is in the document's language and names only a missing value; one that carries an approval, a limit or a decision is moved to the approval summary. Any placeholder left makes the document a draft, with "TASLAK / DRAFT" in its header.
- The TOC page numbers match the PDF, and sections appear in the standard order (or the template's).
- Nothing internal in the customer document: budget gap, approval chain, margin, the contact's candid remarks.

## Step 7 - Deliver

Send the files to the user, with a **cover email** in the customer's language: two or three sentences on what the proposal covers, then the **next steps** as a short list - what the customer decides, by when, and the concrete next meeting or document (call to confirm scope, signature or purchase order, kick-off date they mentioned). For a revision, the email also carries the change summary. Keep figures out of the email except the headline the customer already expects.

If a folder is connected and the context names one, save the PDF there. If an email tool is connected and the context has email settings, create a **draft** with this email and the PDF attached: no recipients unless the user gave them, CC and subject from the context. Never send it. If attaching fails, leave the draft without it and say where the PDF is.

Finish in one or two sentences - what is ready and where - without repeating the totals the user already approved.

## Revisions (v2, v3 ...)

Start from the previous version and the change request. Produce the next version and a **change summary table** (item, previous, new, reason): a short version goes in the Executive Summary and the full table in the cover email. The same rules hold: a customer asking for 60-day payment or a lower price is a request. Keep the standard term with a visible `[[ONAY BEKLİYOR: 60 gün vade talebi]]` marker (keep marker text neutral; the approver's name goes in the approval summary), and show any discount the customer asked about only as an engine-computed scenario in the approval summary until someone approves it.

## SOW after acceptance

Turn the accepted proposal into a statement of work draft: deliverables, acceptance criteria, responsibilities on both sides, schedule, payment milestones, change control, carried-over assumptions. Mark it "Hukuki inceleme gerekir / Requires legal review".

## Follow-up

Suggest a follow-up plan and draft the messages, never send them: a check-in after about three business days, a note a week later that answers an open question or adds a relevant proof point, and a reminder before the validity date.
