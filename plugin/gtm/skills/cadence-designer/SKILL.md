---
name: cadence-designer
description: Designs multi-touch outreach cadences for BDRs, runs them without a sequencing tool and reviews how they perform. Four jobs - a cadence for a segment, signal or motion (who enters, channels, touches and spacing, a reason for every step, drafts in the sender's voice, exit rules, holidays, time zones, daily load); filling it from hook-research output so only send-ready accounts enter; a daily run from a tracker (replies and bounces found in the mailbox, that day's e-mails as drafts, call and LinkedIn tasks); and a review of step-level results with one-variable tests. Reads ICP, messaging, proof, authority and sending rules from company-context; never sends, adds recipients or loads a sequence. Use it for "kadans kur", "sekans tasarla", "bugünkü kadans işleri", "kadansı çalıştır", "kadans sonuçlarını incele". Not for one e-mail (sales:draft-outreach), marketing nurture, loading contacts (apollo:sequence-load) or research (hook-research).
---

# Cadence Designer

An outreach cadence usually fails in predictable ways: six touches with one reason and five "just following up" notes; a borrowed "proven" template carrying claims the company cannot back; touches piling up on one day beyond what the rep can do, or landing on a public holiday; people who replied, bounced or opted out still getting the next step; a "breakup" e-mail that guilt-trips and burns the account and the domain; and winners declared from open rates or from two replies against zero. This skill gives every step its own reason, keeps the cadence inside what the rep, the company's claims and the rules allow, and judges results on the right base.

**Authority level: 2 (design and draft).** The skill never sends a message, adds a contact or recipient, loads a sequence into a tool, or changes the CRM. LinkedIn and call steps are tasks for a person. In a daily run it creates drafts and updates its own tracker; outcomes it finds in the mailbox change the tracker only after the rep confirms, except a refusal, which is recorded at once. Price, discount, terms and any commitment stay with the owners the context names and appear as `[[KARAR: ... · sahibi: <rol>]]`. The starting shapes in the references are hypotheses to test, not benchmarks; the output labels them so.

The method is plain markdown. Read `references/cadence-patterns.md` before Step 2: cadence types and their starting shapes, step angles, spacing, calendar and time-zone rules. Read `references/step-writing.md` before Step 4: what each channel's step looks like in Turkish and English, the personalisation slots, and what never goes into a message. Read `references/exits-and-metrics.md` before Step 5 and for every review: reply classes and their actions, suppression, deliverability and compliance checks, metric definitions, sanity checks and test rules. Read `references/running-a-cadence.md` for Job D. `references/writing-voice.md` sets the voice of every draft. `references/company-context.template.md` shows the context sections the skill reads.

## What comes from company-context

| Section | Used for |
| --- | --- |
| GTM motion | The branch: cold outbound, signal-based, PLG product signal, inbound follow-up, event, re-engagement, partner-sourced |
| ICP ve personalar | Who may enter; persona → angle; which other roles at the account may get their own thread |
| Messaging, Kanıt noktaları | The reason behind each step; proof with its permission status |
| Ürün ve teklif, Rakipler | What a message may claim; competitor facts only where the context allows them to be said outside |
| İndirim ve onay, Ticari şartlar | Anything commercial in a message, and whose decision it is |
| Satış süreci ve CRM kuralları | Exclusions (customers, open opportunities, owners), the recent-touch window, what happens on a positive reply |
| Yazışma ve ton | Language, register, salutation, signature, the opt-out line |
| Gönderim altyapısı | Mailboxes and daily limits, domain authentication, warm-up, how refusals are recorded (İYS in Turkey) |
| Veri politikası | What may be used about people; whether usage-based outreach is allowed |
| Eşikler | Cadence guardrails: maximum touches, minimum gap, stop levels for bounces and opt-outs, small-sample limit. Defaults in `exits-and-metrics.md` if the context sets none |
| Araçlar | The sequencing tool (CSV columns), the CRM, the calendar |

Missing sections change what the output may claim, not whether it is produced:
- No sending setup or refusal process, and the context does not mark them out of scope: the cadence is marked **"gönderime hazır değil"** until they are confirmed; the e-mails carry the context's opt-out line or a visible placeholder `[[SORU: ret satırı ve ret kaydı]]`, and the questions are listed.
- No capacity: ask once for the rep's daily limits; if nobody answers, use a stated assumption and show the daily load so it can be checked.
- Stale section (older than the context's staleness threshold): keep its figures out of messages and say it needs a refresh.
- No context at all: ask in one round for the offer, who buys it and two or three pains, or proceed with visible placeholders.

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

## Job A — Design a cadence

### Step 1 — Goal, entry and exclusions

- The goal is one next step the buyer can say yes to (a meeting, an answer to a question, a hand-off to the right person). One call to action per step.
- The type from `cadence-patterns.md`: the motion, the trigger, how warm the contact is.
- **Entry rule:** who enters and when. From hook-research output, only "Gönder / Send" accounts enter; "Önce doğrula / Verify first" enter only after the check, with their own start date; "Gönderme / Don't send" and filtered accounts never enter.
- **Exclusions before entry**, as in hook-research: existing customers, open opportunities or another owner, a touch inside the recent-touch window, a recorded refusal, outside the ICP. If the CRM could not be checked, say that these checks were not done.

### Step 2 — Shape

Start from the type's starting shape in `cadence-patterns.md`, then fit it to: the channels the context's tools and policy allow; the persona; the rep's capacity; the freshness of the trigger (a fresh signal front-loads the touches). The number of steps equals the number of distinct reasons you can give, within the guardrails; when the reasons run out, the cadence ends. Spacing is in business days, in the recipient's time zone, inside their working hours, avoiding public holidays and half days (look them up for the year; religious holidays move), and avoiding two touches on one day unless planned (a call and its voicemail e-mail). Write the shape with the label "başlangıç varsayımı, test edilecek" / "starting assumption, to be tested".

### Step 3 — Step plan

One table: step · business day and date · channel · task type (automatic e-mail, manual e-mail, LinkedIn, call) · reason for this step (the angle from `cadence-patterns.md`) · call to action · personalisation slot · check before the step (has anyone replied, refused, bounced, booked?). No step without a reason of its own; a step whose only content is "did you see my last e-mail" is cut or given a new reason.

### Step 4 — Drafts

Per step and channel, following `step-writing.md`, in the sender's voice (`writing-voice.md`): read the user's own messages and the example messages in the context first, and let the steps differ in length and shape the way a person's messages do. The first touch opens with the account's hook (hook-research's angle line); later steps bring new information, proof, a question for another role, a useful resource, a referral question or a respectful close. Every draft:
- states only what the context, the user or a dated source supports; proof only within its permission; an anonymous reference stays anonymous;
- carries no internal material: CRM notes, win-loss figures, customer-voice notes, product usage we watched ("you visited our pricing page three times this week");
- has no invented urgency (a price rise, a deadline, a "last chance" nobody announced), no fake "Re:" or "Fwd:", no pretended earlier conversation;
- says nothing about a competitor unless the context gives it as a fact allowed outside; never disparages;
- offers no price, discount or terms unless the context allows that rep to; otherwise the request becomes `[[KARAR: ... · sahibi: <rol>]]` and stays out of the message;
- leaves out anything hook-research marked "söyleme" and any private-life detail;
- is in the buyer's language and the context's register, with the opt-out line the policy requires.

When the user asks for something these rules exclude, leave it out of the drafts and say why in one line, naming where the rule comes from (the context, or this skill's own rule) and what would make it possible (an approval, a source, a permission).

### Step 5 — Exits and routing

From `exits-and-metrics.md`: a positive reply, a booked meeting or a self-serve upgrade stops every remaining step and goes to the hand-off (meeting-handoff); a referral stops this person and starts the named role at step 1 after the exclusion checks; "not now" stops with a revisit date; a refusal stops every channel at once, goes on the suppression list and is recorded as the policy says; out-of-office pauses until the return date; a bounce stops e-mail for that address and asks for a verified one (never a guessed address). Exits also happen without a reply: a product signal that fades, a trigger that goes stale, an opportunity opened by another owner, an account that became a customer. Say whether a positive reply from one person pauses the others at the same account (default: yes).

### Step 6 — Calendar and load

For more than ten contacts, lay out the calendar in code: real dates, holidays skipped, each recipient's time zone (including clock changes in the period), and the daily load per rep and channel against capacity. If a day goes over, stagger entry in batches rather than squeeze the gaps. Show the load table.

### Step 7 — Files

- The cadence file: summary (goal, type, entry rule, shape and its label, guardrails), the step plan, the drafts, exit rules, calendar and load, open questions and decisions.
- For a sequencing tool, an import-ready CSV, only when the context's Araçlar names such a tool or the user asks for one (otherwise offer the tracker of Job D): follow `references/running-a-cadence.md` section 7.

Keep the cadence file usable; the rep reads it before a busy week:
- The top summary (see Length) has no wide tables: the shape, who enters when, what was left out of the request and why, and what must be confirmed before sending.
- Accounts that do not enter get one line each with the reason; no drafts, plans or notes for them unless the user asks.
- A step that is the same for every contact is written once with its slots; per contact, write only what differs (the filled first touch, a second hook).
- Call steps carry the opener, one question and the voicemail; the full call sheet is call-block-sheet's job.
- The calendar section shows the load per day and the moved dates; every single touch is in the CSV, not repeated in the file.
- Aim for at most about 2,500 words for a batch of up to five accounts; a longer file means something is written twice.
- Code that lays out dates or computes rates is working material: deliver the files it produced, not the script, unless the user asks for it.

## Job B — Fill a cadence for a batch

Take the accounts from hook-research output (or a list with hooks). Apply the entry rule and exclusions of Step 1 and list who enters, who waits and who does not, with the reason. For each entering contact fill the first touch from the account's angle line, sources and "söyleme" notes; later steps use the persona version unless the account has a second usable hook. Account-specific facts in a draft come from that account's card, with its date; nothing is carried from one account to another. Then Steps 5-7.

## Job C — Review a running or finished cadence

Follow the review procedure in `references/exits-and-metrics.md` (section 8): fix each step's base and compute every rate in code; run the sanity checks before any judgement and report a suppression failure first, as a compliance issue; judge steps on replies, positive replies, refusals and meetings, never on opens, and label small samples as directional; audit the content against the context whatever the numbers say; then the next version and a test plan that changes one variable at a time.

## Job D — Run a cadence without a sequencing tool

For a rep with no sequencing tool, follow `references/running-a-cadence.md`:
1. **Tracker, once:** from the cadence (Job A or B), a spreadsheet the rep can open (a connected Google Sheets first, otherwise a file) with one row per contact and step, a contacts sheet and a suppression list; no addresses or numbers filled in by the skill.
2. **Daily run** ("bugünkü kadans işleri", "kadansı çalıştır", or a scheduled morning run): exits first (replies, refusals, bounces, out-of-office found by a read-only mailbox search, or reported by the rep), held and listed for the rep to confirm (a refusal is written to the tracker at once); then today's e-mails as drafts without recipients, the call list and the LinkedIn checklist; then a short morning summary.
3. **Logging:** what the rep did updates the rows; a booked meeting goes to meeting-handoff, a refusal stops every channel.
4. **Catching up:** missed days are re-planned inside the daily capacity, never piled onto today.

Offer once to set up a weekday morning run where the environment allows scheduled tasks; create it only after the rep says yes.

## Motion branches

Cold or signal-based outbound, PLG product signal, inbound follow-up, partner-sourced and re-engagement each change the entry rule, the shape and the exits: read the branch in `references/cadence-patterns.md` (section 6) before Step 2.

## Check, then deliver

- Every step has its own reason; no bare follow-up; the number of steps is within the guardrails.
- Only eligible accounts entered; who waits and who was excluded is listed with reasons.
- No message holds a claim without support, proof beyond permission, internal data, invented urgency, an unapproved price or discount, a competitor statement not allowed outside, a fake "Re:", a "söyleme" detail or a private-life detail.
- Every e-mail has the opt-out line or its placeholder; the readiness label says whether sending setup and refusal handling are confirmed.
- Exit rules cover positive, referral, not now, negative, refusal, out-of-office, bounce and a booked meeting.
- Dates skip holidays; times are in each recipient's zone; the daily load fits capacity or the overload is shown.
- In a review: every rate shows its base and comes from code; small samples are labelled; opens decide nothing.
- The CSV and the cadence file agree; the CSV has no recipient addresses and no internal notes in upload rows; the reply says the same as the files.

Deliver the cadence file (markdown, or a document if the environment offers one) and the CSV. In the reply, two or three lines: the shape (steps, days, channels), who enters and when, the decisions or confirmations that hold it back. Offer the follow-ups: the call steps as a calling block (call-block-sheet), a practice round for the calls (roleplay-sparring), the hand-off for positive replies (meeting-handoff), research for the accounts waiting on verification (hook-research).
