---
name: signal-radar
description: Scans a long account list for dated buying signals and ranks it, so research and outreach start where there is a reason to talk now. Each account gets a short, fixed scan of public sources and any connected data provider; only dated, sourced company events count (funding, launches, hiring tied to the offer, a new leader in the buying role, expansion, tenders, platform moves). Accounts are tiered by fit and signal and the top batch goes to hook-research; competitor contracts, layoffs and live incidents are held; customers, open deals, opt-outs and non-ICP accounts are filtered. Reads ICP, offer, competitors and thresholds from company-context; company-level only, never contacts anyone or writes to a CRM. Use it for "bu listeden kimle başlayalım", "listeyi tara", "sinyal tara", "kimde hareket var", or to prioritise a target list. Not for building a list (apollo:prospect), deep research on chosen accounts (hook-research) or news monitoring.
---

# Signal Radar

A long target list researched top to bottom spends most of its effort on accounts where nothing is happening, and a list picked by sector looks sensible but ends in "don't send" most of the time. The radar looks at every account briefly for one thing: a dated event that gives this offer a reason to talk now. It is broad and shallow; hook-research is narrow and deep, and takes the radar's top batch.

**Authority level: 1 (read and rank).** The skill never contacts anyone, never adds an account to a sequence and never writes to a CRM. It works at company level only: it does not collect people's names, profiles or contact details. People and person hooks belong to hook-research.

The method is plain markdown. `references/signal-types.md` lists the signal types, how strong each is for different kinds of offer, where to look, the signals that put an account on hold, and the source pitfalls; read it before Step 2.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Fit (high, medium, low) and disqualifiers |
| Ürün ve teklif, Messaging | The signal map: which events make this offer relevant now |
| Rakipler, Partner ekosistemi | Competitor contracts and platforms (hold), partner platform moves (signal) |
| Satış süreci ve CRM kuralları (optional) | Ownership and the recent-touch window, for the filters |
| Eşikler | Signal freshness (default: company event 90 days), batch handed to hook-research (default 10), scan budget (default: about two lookups per account) |
| Veri sağlayıcılar, Araçlar (optional) | Connected sources to use before web search |
| Veri politikası | What may be recorded; the radar records no personal data in any case |

Without a context, ask in one round what is offered and to whom, or build the signal map from the user's words and say so. Internal data the user adds (product usage, CRM history) can raise an account's priority; it is labelled internal and never becomes something to say to the prospect.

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

## Step 1 — Intake

Read the list. Normalise names and domains, then:
- merge duplicates (same domain, or same name with no domain) and say which rows were merged;
- mark rows without a domain: they are scanned by name, and a result is used only when it clearly refers to the same company (city, sector, size); two companies with the same name are a question, not a match;
- set aside entries that are not companies.

Count what is left. If the list is longer than one run can scan within the budget, scan it in chunks, in the order given or by the user's priority, and say where the run stopped. Never report a scan that was not done.

## Step 2 — Signal map

From the offer, the ICP and `signal-types.md`, choose four to six signal types that would make this offer relevant now, each marked strong or medium, plus the hold signals. Write the map at the top of the output so the user can correct it before the next run. The map changes with the offer: player or user milestones matter for infrastructure, headcount and new sites for per-seat tools, a new leader or a tender for security services. When the offer replaces a tool the buyer already runs (an office or collaboration suite, mail, a security tool), add the stack part from `signal-types.md` (Technology stack): stack state sets fit and the angle, stack events score as signals.

## Step 3 — Filter before scanning

No lookups yet:
- **Already ours:** an existing customer (context, CRM) goes to its owner.
- **Someone else is on it:** an open opportunity, an active sequence, an owner other than the user. Never in the tiers or the hand-off, and not dropped either: it goes under "Sahibine devret / Pass to the owner" with the owner and what is open. If the budget allows one lookup, add any dated signal found, so the owner hears about it.
- **Asked not to be contacted:** an opt-out recorded anywhere.
- **Touched recently:** inside the recent-touch window.
- **Outside the ICP or this motion:** sector, size or region outside the context; an account too small for the sales motion goes to self-serve, where the company has one, rather than to the BDR list.

If the CRM cannot be checked, say that the ownership, opt-out and touch checks were not done.

## Step 4 — Scan, with a fixed budget

For each account, connected providers first (news, funding, job endpoints), otherwise one news search on the name and domain, and the company's own news or careers page when it turns up. Where the map has a stack part, also record each account's stack state and how it was seen (MX record, job post, the company's own page). An account already on the offered product leaves the new-logo tiers, routed as `signal-types.md` says. A lookup the session cannot make (DNS) is listed as a check for the user, never guessed. Stop at the budget. A provider that spends credits is used only within the context's credit rule: where the context asks for approval, show the estimated cost for the list before the first lookup and wait. For each signal record:
- what happened, in one factual sentence;
- the date of the event and its age from today;
- the source and its type: the company's own page, news, or a data aggregator.

Only dated events count. An undated page, a copyright year in a footer or a general blog post is not an event. An event dated only by month ("August 2026") is aged from the first day of that month and marked "yaklaşık / approximate". State nothing beyond the source's date. A republished story keeps the date of the original event. An aggregator profile alone is a single source. Events older than the freshness window go to background and are not scored. "Nothing found within the budget" is not the same as "nothing happening"; say which it is.

## Step 5 — Tiers

| Tier | Rule |
| --- | --- |
| A | High fit, and a strong signal inside the window from a company or news source; or high fit and an internal readiness signal the context names (product usage, seat or volume limits), labelled internal |
| B | High fit and a medium signal; medium fit and a strong signal; or a strong signal that rests on one weak source (aggregator only, a name match to confirm) |
| C | High fit, nothing inside the window: watch list, with what to look for |
| Hold | A hold signal: competitor contract just signed, acquisition that moves the decision, layoffs, an incident still unfolding. Give the revisit trigger or date |
| Out | Filtered in Step 3, low fit, or the company no longer exists as an independent buyer |

Stack state alone (the MX record shows the incumbent) is fit, not a signal: with nothing dated the account is C, with the renewal date as the thing to find out. An incumbent's price change is an angle for every account on that stack and lifts none of them by itself.

Within a tier, put the newer and better-sourced signals first. No numeric scores that suggest more precision than a two-lookup scan has.

Signals seen during the scan for companies that are not on the list stay out of the tiers. If any fit the ICP and fall inside the window, list them in a short optional section, "Listede yok ama görüldü / Seen, not on the list", with date and source, so the user can decide whether to add them.

## Step 6 — Hand-off

The hand-off list is tier A, then B, in order, up to the batch size, each with the signal hook-research should start from. If fewer accounts reach A or B, hand off fewer: never pad the list with C.

- **Confirm first.** A B account that rests on one weak source or an unconfirmed name match goes on the list with the check to do first (the company's own careers page, the right legal entity). It is never presented as a confirmed signal.
- **Deadlines.** A tender or another dated deadline goes to the top and names the decision it needs, with its owner from the context (bid or not, by when); if the context names no owner, say so and ask rather than picking one. Research alone does not meet a deadline.
- **Open questions.** Where the context leaves a segment's priority open (a question on the public sector, say), the account keeps its tier with that question next to it.

Answer the user's question directly: which account to start with, and why.

## Check, then deliver

- Every signal has a date, an age computed from today, and a source; nothing is said beyond the source.
- No person's name, profile or contact detail is recorded; internal data is labelled internal.
- Every held or out account has its reason; every C account has what to watch for.
- The counts add up: rows in the list = duplicates merged + not companies + filtered + passed to the owner + scanned, and scanned = A + B + C + hold + out after scanning + not found.
- The reply says the same as the file.

Deliver as a file (markdown, or a sheet if the environment has one):
1. **Coverage:** list size, duplicates, filtered, scanned, not found, where the run stopped, which sources were used.
2. **Signal map** used.
3. **Ranked table:** tier · account · signal · date · age · source · fit note (with the stack, when the map has a stack part).
4. **Hand-off list** for hook-research.
5. **Pass to the owner** (teammates' accounts, with what to tell them); **held and out** with reasons; **watch list** with what to look for and when to scan again; **to check** (lookups the session could not make, such as MX records), with how to check them.

In the reply, two or three lines: how many reached A and B, the strongest one, what is held and why. Offer the next step: hook-research on the hand-off list, or a call block (call-block-sheet) once the research is done.
