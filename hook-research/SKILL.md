---
name: hook-research
description: Researches a BDR's target accounts before first contact. For each account it finds a dated person hook, a dated company trigger and a pain hypothesis tied to the company's own messaging, each with its source, then decides - send, verify first, or don't send. Skips accounts outside the ICP, already customers, in an open deal or touched recently; never invents a hook and keeps people's private lives out. Reads ICP, messaging, proof and thresholds from company-context; uses web search and any connected CRM or data provider. Use it when someone asks to research accounts before outreach, find hooks or a reason to reach out now ("bu hesaplara yazmadan önce araştır", "kanca bul", "neden şimdi"), or prepares a call block. Not for building lists (apollo:prospect), contact details, writing the message (sales:draft-outreach) or pre-meeting research (sales:account-research). If a company-specific skill for the same job is installed, use that one instead.
---

# Hook Research

A first message works when it shows, in one sentence, that the sender knows why this account might care now. It fails in three ways: a generic line that could go to anyone ("büyüyen şirketinizi tebrik ederim"), a "hook" that is old, wrong or made up, and a personal detail that should never have been used. A wasted first touch also burns the account for months. So this skill does a short, fixed amount of research per account and ends with a decision; "don't send yet" is a good result when nothing passes the bar.

**Authority level: 1-2 (research and recommend).** The skill never sends, never adds anyone to a sequence and never changes the CRM. It proposes an angle in one line; the message itself is written later (sales:draft-outreach, biz-writing-kit) and sent by a person.

The method is plain markdown. `references/hook-types.md` lists the hook types, where to find them (including Turkish sources such as KAP and EKAP) and what makes each one usable; read it before Step 3.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Fit check and disqualifiers; which roles to look for |
| Messaging, Kanıt noktaları | The pain a hook can connect to, and the proof that may go with it (with its permission status) |
| Ürün ve teklif, Partner ekosistemi, Rakipler | Which events matter for this offer: a migration, an end-of-support, a partner's platform, a competitor's contract |
| Satış süreci ve CRM kuralları (optional) | Who owns an account, when a BDR may touch it |
| Eşikler | Hook freshness, the recent-touch window and the batch size. Defaults, if the context sets none: company event 90 days, person activity 60 days, recent touch 90 days, 10 accounts per run |
| Araçlar, Veri sağlayıcılar (optional) | Which CRM and data sources to use |
| Veri politikası, Yazışma ve ton | What may be used about people; the language of the angle line |

Without a context, ask in one round for what the offer solves, who buys it and two or three pains it addresses, or run with the pain slot left empty and say so.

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

## Step 1 — The list and what is known about it

Take the accounts the user gives (a list, a CRM view, a file), with the person or role to contact if known. More than the batch size: ask which come first, or take them in the order given and say where you stopped.

## Step 2 — Filter before researching

Cheap checks first, so no research is spent on accounts that should not be contacted:

- **Already ours:** an existing customer (the context's customers and proof points, the CRM) goes to its owner, not to cold outreach.
- **Someone else is on it:** an open opportunity, an active sequence or an owner other than the user. Not researched for the user, and not dropped either: it goes under "Sahibine devret / Pass to the owner" with the owner, what is open, and anything the list or CRM already shows that the owner should act on (a promised date, a stalled step), so a teammate's live account is passed on, not lost.
- **Touched recently:** a touch inside the recent-touch window.
- **Asked not to be contacted:** an opt-out or a refusal recorded anywhere.
- **Outside the ICP:** size, sector or region outside what the context describes, or a listed disqualifier.
- **Your own open opportunity:** not cold outreach and not a "recent touch" either; it is meeting preparation. Leave it out of the batch and point to pre-meeting research.
- **Part of a group we already serve:** the parent, a sister or a subsidiary is a customer or a named reference. Ask the account owner before any contact; the account is "Önce doğrula / Verify first" until they answer.
- **Disqualified or parked before:** a lead or account marked Unqualified, Nurture or similar. Show the earlier reason and its date; the account is "Önce doğrula / Verify first" unless a new trigger answers that reason.

Check every place the context names for this: the CRM, and any tracking files listed under Araçlar (a partner sheet, an exclusion list). List each filtered account with its reason in one line. If a source could not be checked, say which checks were not done.

## Step 3 — Research each account, three slots

Spend a fixed effort per account (about ten minutes of a person's work: the company's own news and careers pages, a news search, the sources in `hook-types.md` that fit, the connected tools) and stop when the slots are filled or the sources run out.

1. **Person hook:** something the person did publicly in their professional role: a post, talk, article, interview, award, new role. Never their private life: family, health, religion, politics, anything from closed groups or about them as a private individual, even if they posted it publicly. A private-life post is not recorded in the output, is not hinted at ("no work post within the threshold" is enough; do not name what kind of post was left out) and does not decide anything, timing included: the decision rests on professional and company evidence. If the user named only a role, this slot may stay empty.
2. **Company hook:** a dated event that makes now relevant to the offer: a new leader in the buying role, investment, expansion, a tender, a regulation deadline, hiring for roles tied to the pain, a technology change or end-of-support, a public incident, an announcement on KAP.
3. **Pain hypothesis:** one sentence connecting a hook to a pain row in the context's messaging, and the proof point that could go with it. Always labelled as a hypothesis.

For every hook record: what happened (one factual sentence), the source (URL or document), the date of the event, and its age against the freshness threshold. State nothing beyond the source's date: "the posting was live on 20 September", not "they are still hiring". Do not infer facts from contact data (a team or role from an e-mail address). Quote at most one sentence. A hook must be specific (an event, a date, a number), verifiable (a source a colleague can open), recent (inside the threshold) and relevant (it touches a pain the company solves). "Dijital dönüşüme önem veriyorlar" is not a hook.

Do not fill an empty slot with something plausible. If the evidence is thin, the slot stays empty and the decision shows it.

## Step 4 — Decide

- **Gönder / Send:** at least one fresh company or person hook that passes the bar, and a pain hypothesis.
- **Önce doğrula / Verify first:** the best hook rests on one weak source, is just past the threshold, or depends on something only a person can check (for example a LinkedIn profile you could not see).
- **Gönderme / Don't send:** nothing passes the bar, or contact now would hurt (they signed with a competitor last month, they are dealing with a public incident). Give a revisit date or the trigger to watch for.

For Send and Verify first, add one line of angle: which hook to open with and which pain to connect it to, in the context's tone. The angle is what the user will say to the prospect: one or two sentences, about 25 words, with no internal notes inside it (permission status and caveats go next to it). Lead with the business question, not with the prospect's misfortune or a personal detail from their post. Every fact in the angle comes from a source or the context; a proof point is described only with the facts the context gives (no added process details). Not a full message, no price, discount or promise. A low-fit account that was filtered gets no angle and no call slot.

Use internal signals (product usage, CRM history) to prioritise and to choose the angle, never as something to quote back to the person ("I saw you opened the SSO page six times" reads as surveillance).

## Step 5 — Check, then deliver

Before delivering:

- Every hook has a source and a date; nothing is in the output that the sources or the context do not hold.
- No private-life detail, no contact details (phone numbers, personal e-mails) even if the sources show them; people appear by name only as the user or a professional source gives them.
- Proof is used only within its permission, and the permission status stands next to the proof wherever it is recommended ("izin teyit bekliyor"), not only in a question list. Do not suggest sharing material whose wording conflicts with the context (a headline figure the context corrects). An anonymous reference stays anonymous, and you never suggest the prospect is, or knows, that customer.
- The reply says the same as the file: same decisions, same reasons, nothing in one that the other contradicts.
- Filtered accounts and their reasons are listed.

Deliver, as a file when there are more than three accounts (markdown, or a sheet if the environment has one):

1. **Summary table:** account · decision · strongest hook and its age · pain hypothesis.
2. **One card per researched account:** person hook, company hook, pain hypothesis, proof that may be used, decision, angle line, sources.
3. **Filtered accounts** with reasons, and **Pass to the owner** (owner, what is open, what to tell them) as its own short list.
4. **Signals to watch** for the "don't send" accounts, with dates.

In the reply, two or three lines: how many to send, verify and hold, and the single best opening. Offer the next step: messages for the "send" accounts (sales:draft-outreach or biz-writing-kit), or a call block. Research notes are working material; they do not go into the CRM unless the user asks, and then as a short note without personal details.
