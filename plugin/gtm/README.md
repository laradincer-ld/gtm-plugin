# gtm

> 🇹🇷 Bu doküman Türkçe de mevcut: [README.tr.md](README.tr.md)

Go-to-market skills you can use at whichever company you work for. The skills hold the method; everything specific to a company (price list, discount authority, commercial terms, legal details, proposal template) lives in a separate **company-context** file and never enters this plugin. When you change jobs the plugin stays the same and only the context file is rebuilt.

## Contents

| Skill | What it does |
| --- | --- |
| company-context-builder | Builds the company-context file from the company's own materials (website, brochures, price list, internal notes, a CRM export): every line carries its source and date, inferences are marked as "hypothesis", and gaps turn into a role-based question list; for someone new in the role it produces a 30/60/90 plan. It assesses the tool stack across six layers with FRIC. It refreshes the context from win-loss, customer voice or a new price list, putting the changes up for approval first. Where the company has them, it writes optional sections for the sales process, sending infrastructure, data providers, automation and internal routing; sections the company deliberately does not keep are recorded as an "out of scope" decision. |
| gtm-strategy-report | Produces a GTM strategy report and an 8–10 slide executive deck for a segment, a named new-logo account or a product to push. The motion, ICP, prices, proof points, partners and competitors come from the context; every claim is labelled as a source, a calculation or a hypothesis. It invents no KPI targets and no unsourced market figures; it leaves pricing and discount decisions to their owner. The partner version is written to be shareable as-is, with no internal data in it. |
| partner-co-sell | Plans and reviews work done with a partner. It produces a joint campaign plan (target accounts, joint value, roles, timeline, lead and registration rules, budget or MDF request, KPIs) and a partner QBR (results against plan, issues, asks both ways, next quarter); each comes in an internal version and a partner-facing version with no internal data. The deal registration check shows which opportunities are ready to register, what is missing, any conflicts and registrations about to lapse, and drafts the portal entry. It commits no budget and submits no registration. |
| signal-radar | Scans a long account list for dated buying signals and ranks it. Each account gets a short, fixed scan; only dated, sourced company events count (funding, a launch, a job posting relevant to the offer, a new leader in the buying role, growth, a tender, a platform move). For an offer that replaces a tool the buyer already runs, such as an office suite, it also reads the buyer's current stack: the MX record sets fit and the angle, while dated events (a renewal date, end of support, a merger) count as signals; when it cannot run a DNS lookup it does not guess the provider and lists the check instead. It splits accounts into tiers by fit and signal and hands the best group to hook-research. It holds back accounts that have just signed with a competitor, are making layoffs or are dealing with an incident; it filters out customers, open opportunities and opt-out records. It works at company level: it collects no contact data and reaches out to no one. |
| hook-research | Researches a BDR's target accounts before first contact: for each account, a dated person hook, a dated company event and a pain hypothesis tied to the messaging in the context, each with its source; and at the end it decides: send, verify first, or don't send. It filters out accounts outside the ICP, existing customers, open opportunities and recently contacted accounts; it invents no hook and does not use people's private lives. It does not send and does not add anyone to a sequence. |
| cadence-designer | Designs multi-touch outreach cadences and reviews how they perform. Every step has its own reason (a hook, a question, proof, another role, a referral question, a respectful close); there is no bare "just following up". Only send-ready accounts from hook-research enter. Exit rules cover replies, referrals, opt-outs on any channel, bounces, out-of-office and a product signal that fades. Dates skip public holidays, send times follow each recipient's time zone, and the daily load stays within the rep's capacity. Drafts follow the sender's own voice: the example messages in the context set their length, greeting, closing and the way they ask. For a sequencing tool it delivers an import-ready CSV; without one, it runs the cadence day by day: a tracker in Google Sheets, that day's e-mails as drafts without recipients, call and LinkedIn tasks, and replies, bounces and out-of-office messages found in the mailbox and held for the rep to confirm; a refusal is recorded at once. In a review it computes each step's rates on the right base, never judges by open rates, labels small samples and catches people who were messaged after they left the cadence. It drafts only: it never sends and never loads a sequence. |
| call-block-sheet | Prepares one page before a calling block: for each person, in call order, a dated hook, a one-sentence opener, a discovery question, the likely objection and its answer from the context, a voicemail line and what not to say. It removes from the list any account with an opt-out record, another owner, or one the research has held back. After the block it turns the notes into an outcome table, dated next steps, CRM note drafts and opt-outs to record; it does not call, does not send, and writes nothing to the CRM without approval. |
| roleplay-sparring | Sales role-play. It prepares scenario cards for a team or a role-play tool: the rep's brief, a separate hidden buyer sheet (as a persona instruction you can paste into the tool), trainer notes and a rubric. In live practice, Claude plays the buyer: "pause" takes a break, "finish" moves to scoring. It scores a practice transcript with quoted evidence, looking first at accuracy and compliance: a false claim, a discount beyond authority, a customer name used without permission, an ignored opt-out. It plays the role, not a real person. |
| meeting-handoff | Hands a booked first meeting over to the AE cleanly. In the one-page handover note, the buyer's own words, the BDR's interpretation and the unknowns stay separate; every promise made is marked "keep / correct / AE to confirm", and for anything beyond authority the decision owner is named. It runs an acceptance check (accept, clarify or return) and drafts the messages that cut no-shows: confirmation, reminder, reschedule reply, a single no-show follow-up. It has branches for sales-led, PLG and partner-sourced meetings; it does not send, does not create invites, and writes nothing to the CRM without approval. |
| gtm-analytics | Answers win/loss and pipeline questions from a CRM export or a spreadsheet. It checks the data first (duplicates, currencies, dates, missing values, leaky fields), then computes every figure with a script: win rates by segment, source, size or competitor with their sample size and confidence interval, the ICP tested as a rule (how many won deals it would have missed and how many lost deals it would have let in), a model only when there is enough data and only scored on held-out deals. It reports velocity by segment and currency, stale open deals, attribution under four models side by side (with the caveat that only a holdout shows cause), and CAC, payback and magic number only from figures you give. It converts no currency without your rate, uses no outside benchmark as a target, turns a forecast question into a run rate with the decision left to you, and proposes context changes as a table for your approval. |
| proposal-builder | Produces a priced proposal from a one-line brief or from discovery notes: it calculates the prices, shows the approval summary, then fills the company template (or writes it in the standard layout), produces PDF and Word, and drafts the covering email. Revisions (v2, v3), a change summary, an SOW draft and follow-up messages are included. |
| biz-writing-kit | Turkish and English business correspondence: meeting requests, follow-ups when there is no reply, price-increase notices, renewal reminders, reference and introduction requests, formal letters to public institutions; and TR↔EN adaptation of emails and sales material. Tone, signature and claims come from the company-context; it drafts only and never sends. |

One plugin. It currently holds the GTM and BDR skills; the KAM skills are on the roadmap. The BDR flow: signal-radar → hook-research → cadence-designer → call-block-sheet → roleplay-sparring → meeting-handoff; gtm-analytics reads what came of it. For sharing by role, each skill also ships as its own `.skill` package.

## Install

1. Install the plugin: the `gtm.plugin` file in the Claude app, or the `gtm` plugin from the `lara-gtm` marketplace in Claude Code.
2. Prepare a `company-context.md` for your company: saying "I've just started a new job, the materials are attached, build the context" is enough — company-context-builder takes it from there. Put the completed file into the Claude project's files or instructions, or attach it to the chat. Every skill looks for it in the same order (a file you attached or named, the project, an installed company context skill) and says which one it used.
3. If your company has a ready Word proposal template, it has to be marked up once. Claude does this together with you (`references/template-onboarding.md`). With no template, the standard layout is used: cover, contents, 1 Summary, 2 About Us, 3 Scope, 4 Solution, 5 Pricing, 6 Payment Terms.

## How to use it

- "Put together a proposal for Ege Tekstil: Standard, 120 seats, 1-year commitment, 10% discount, 3 days of migration."
- "Notes from yesterday's call are attached — prepare the proposal to go to the customer."
- "The customer came back on v1; prepare v2 and produce the change summary."
- "I've just started a new job, the company's materials are attached. Build the context and produce my 30/60/90 plan."
- "Assess our tool stack: Salesforce, HubSpot, Apollo, Outreach…"
- "The win-loss summary and the new price list are attached — update the context."
- "Write the email notifying Flex customers of the price increase, and prepare the English version too."
- "Prepare a formal reply to the information request from the municipality."
- "This week's target list is attached — research every account before I write, is there a hook?"
- "I have a calling block tomorrow at 10:00, prepare my call sheet." / "The block is done, these are my notes, turn them into a record."
- "Prepare a GTM strategy and executive deck for the finance sector; I also need the partner version for the Microsoft team."
- "Prepare an account plan and an 8-slide deck for winning Ege Market — my meeting note is attached."
- "Prepare a joint campaign plan with the Google team, and the partner-facing version too." / "Which of these opportunities are ready to register?"
- "Who should we start with on this target list? Scan for signals and send the top 10 to research."
- "You play the customer — let's practise a cold call to a CISO, and be difficult." / "My practice transcript is attached, score me."
- "Prepare three scenario cards for our role-play tool."
- "I booked a meeting, my notes are attached: prepare the handover note for the AE and the confirmation message." / "The customer didn't show up, write the follow-up."
- "Build a cadence for the send-ready accounts from yesterday's research, starting Monday, with a CSV for our sequencing tool." / "Here are last quarter's step-level results: which steps work, and what should we change?"
- "Our closed opportunities for the last two years are attached: why do we win and lose, and does our ICP hold?" / "Which channel really brings pipeline? Compare the attribution models."

## Rules that never change

- Every figure comes from the price engine; no manually calculated amount goes into a proposal.
- The price summary is put up for approval before any document is produced.
- The strategy report invents no KPI target and no unsourced market figure; where there is no target, it writes "to be determined".
- The skills do not decide price, discount, payment terms or contract conditions; where approval is required they name the approver, and they leave customer requests flagged.
- Email is never sent, only drafted; no recipient is added.
- A section the company-context marks "Kapsam dışı / Out of scope" is a company decision: no question, no warning. A line marked as a hypothesis can steer a question but is never told to a buyer as fact.
- One length rule for every skill: a chat reply of at most about 250 words, not counting drafts; a document opens with one summary of at most about 250 words; a one-page output stays under about 600 words. No file you did not ask for.
- Every rate is shown with the number it comes from (k/n); a small sample is labelled, and no currency is converted without a rate you give.
- Drafts are written in the sender's voice, from the example messages in the context, and checked for the tells of machine-written text before they are shown.
- The company introduction and payment terms are written only from the approved texts in the company-context.
- Internal data (win-loss, product usage data, another customer's information, internal prices) goes into no text that reaches a customer or a partner.
- People's private lives (health, family) and contact details taken from personal profiles or posts go into no output. In role-play, a role is played, not a real person.
- Promises a rep made but cannot keep (a discount, a guarantee, a reference without permission) are flagged in the handover and are not repeated in messages to the customer.
- Personal data (customer contacts' names, emails, phone numbers) and customer names used without permission do not enter the context; employee names enter the internal-routing section only if the company decides so. Margin, cost and commission information goes not into the context but into a separate file with restricted access. Context changes are not applied without your approval.

## Requirements

python-docx, LibreOffice and poppler; Node and the `docx` package for the template-free layout. If anything is missing, Claude installs it or tells you what is missing.
