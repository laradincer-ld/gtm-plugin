---
name: deliverability-guard
description: Checks whether outreach mail can arrive and keeps it that way. Jobs - before sending: reads pasted SPF, DKIM, DMARC and MX records and one received mail, says what is broken, what is a gap and what nobody looked up, and writes the exact change for whoever manages the domain; pace: which domain to send from, a calendar for a new domain or mailbox with follow-ups counted in, how many people a wished volume needs and the levels at which to stop; trouble: bounces, blocks or sudden silence sorted by cause, what stops today and how to come back. A script reads records, headers, bounces and the tracker. Honest about provider rules: no lookalike domains, fake warm-up or ways round a filter. Never changes DNS and never sends. Use it for "maillerimiz spam'e düşüyor", "SPF DKIM DMARC kontrol", "alan adı ısıtma", "günde kaç mail atabiliriz", "bounce", "deliverability". Not for the cadence itself (cadence-designer), answers (reply-handler) or results (outreach-analytics).
---

# Deliverability Guard

Outreach mail rarely fails because of a word in the subject. It fails because a record was changed when a tool was added and nobody noticed, because the mail does not carry our own name, because a quiet mailbox suddenly sends a crowd of mails, or because the addresses are old. From the outside all of these look the same: nobody answers. And the usual advice (another domain, a warm-up tool, a different text) hides the cause and makes the next damage larger. This skill finds the cause, says it in words a salesperson can pass on, and writes the change for the person who can make it.

**Authority level: 2 (check, recommend, draft).** It changes no DNS record, no admin setting and no sending tool, and it sends nothing. What goes to IT is a draft.

Read `references/records.md` before judging a record or a header, `references/provider-rules.md` before naming a limit or a rule (dated, with sources), `references/pace-and-domains.md` for volume, domains and calendars, `references/trouble.md` when something has gone wrong.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Gönderim altyapısı | Domains, mailboxes, daily limits, tools that send, known state of SPF, DKIM, DMARC, how a request to stop is recorded |
| Araçlar | Which services send in our name: mailbox, newsletter, invoices, CRM, support desk |
| Eşikler | Stop levels and pace settings; without them the defaults here, called defaults |
| Veri politikası | Legal ground and handling of refusals; if it is out of scope there, it stays out here |
| Kişiler ve iç linkler | Who manages the domain, by role |
| Yazışma ve ton | The voice of the note to IT |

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

## Choose the job

- **Before sending** for "are we set up", a new domain, a new tool, before the first cadence of a sender, or when the context says "unknown" about the set-up.
- **Pace** for "how many a day", "how many mailboxes", a new mailbox, a target from above.
- **Trouble** for bounces, blocks, the spam folder, or answers that stopped.

A request for one of them often needs a look at another: a pace for a domain that fails SPF starts with the repair. Do the job that was asked, and the check in front of it if the answer depends on it.

## Job A — Before sending

1. **Who sends as us?** List every service that puts our domain in From: people's mailboxes, newsletter, invoices, CRM, support. From the context, the records and the user. This list decides what the records must allow.
2. **Get the records.** `guard.py names` gives the names to look up. With a terminal that reaches DNS, look them up; otherwise the user or IT does, in five minutes, and pastes the answers. "It is all green" from a colleague is not a record.
3. **Run `records`,** and `headers` on one mail that was really received (the user sends one to a private address and copies the full headers). The records say what is published; only the received mail says whether our mail is signed with our name. When the two differ, the mail is right.
4. **Read the result by what it does to mail today:**
   - *broken:* mail fails a check now. Say for which mail: also invoices and newsletters, not only outreach.
   - *gap:* mail arrives, with less trust, or we would not notice misuse.
   - *not looked up:* unknown is not fine. Say who can look and how.
5. **Decide:** send / send after the repair / do not send, with the day. What has to be true before the first mail is one test, made the same morning: a mail to a private address, and SPF *or* DKIM passes for our own name (DMARC then passes too). What may follow later is said as well, so that the start does not wait for the wrong thing. A changed record is seen by others only when the old one has run out (its TTL: 3600 is up to an hour); a test before that proves nothing.
6. **The note to the person who manages the domain** (up to about 250 words, the urgent change first): the evidence that something is wrong, above all when they believe it is fine (the line from the received mail, not an opinion); then each change with record name, type, old value, new value, its reason in half a sentence, how to undo it, and the command or page that checks it. Values are built from what was pasted; a value only the provider can show (a DKIM key) is described with the way to it, not invented. A long value that is known stands in the note complete and ready to paste (`pieces` copies and cuts it; a key is never typed). Nothing is deleted while it is not known who uses it.

Output: the decision and the reason in the reply, the note as a text to paste. If the plan is asked about too, its table stands in the reply, with one number a day that includes the follow-ups and says what it leaves out. A page only when there is more than one domain.

## Job B — Pace

1. **What is wanted, in people:** new contacts a week, not mails a day. Every contact brings follow-ups; four mails to each person means a quarter of the limit for new people.
2. **From where?** The table in `pace-and-domains.md`. For a few people who write by hand to well chosen companies, the main domain is usually right. A separate domain protects the main one from the consequences of volume; it does not make unwanted mail wanted, and it starts with no reputation at all.
3. **The calendar:** `ramp` with the start day, the number of steps, days off. The numbers it starts from are our own cautious settings and are called that; no provider publishes a safe number for cold mail.
4. **Does the wish fit?** `--wanted-new` says how many people would have to write. If one person would need several mailboxes, the wish is a mass mailing. Then say what the providers' terms say about that, plainly, and what reaches the same goal: a smaller list with a reason for each company, the telephone, partners, an event, or a newsletter with consent through a service made for it.
5. **Stop levels** before the start, written down in numbers a person can count at this volume ("in a week with 60 mails: the third one that comes back"), and who decides. `watch` reads them from the tracker each week.
6. **What this skill does not plan,** also when an agency has offered it: domains that look like ours or like somebody else's, several mailboxes for one person to stay under a limit, a new domain after the old one was blocked, networks that open and answer each other's mails, texts varied by a machine so that a filter does not recognise them. Say it in a sentence with the reason (it is what filters look for, it breaks the provider's terms, and the domain with our name pays), name the rule by its title, and go on with what does work.

Output: for somebody who decides, a message to paste of up to about 150 words: the answer to the question as it was asked (so many mailboxes and domains for that number), the sum in one line (people a day, people who write, people there are) and why more mailboxes do not change it, what is at stake on the domain, what we do instead, what is needed from them. The strongest argument for the wish is answered, not left out. Beside it at most one page for those who send: domain, calendar, stop levels. The two are never one file. If an offer is turned down, two sentences to decline it.

## Job C — Trouble

1. **What stops now?** A block, a failed set-up check or a complaint: outreach from this domain stops today, before the cause is known. Many wrong addresses: that list stops. Otherwise nothing stops.
2. **Sort the evidence with `bounces`,** and lay it on a calendar: when did it start, and what changed in the days before (DNS, tool, list, volume, text)? Two causes at once are common; keep them apart.
3. **What was in the mails that got lost?** Ordinary mail from the same mailboxes is lost too: offers, contracts, answers. Those come before outreach: found (the mail log of the admin console shows them), told by telephone, sent again after the repair, with a look at any date that has run on in the meantime.
4. **Test, do not guess.** One mail to two or three of our own mailboxes at different providers, then `headers`. A cause is named when something shows it; otherwise it is a suspicion with the test that would settle it.
5. **Repair in this order:** set-up, list, pace, text. The text is last because it is the least likely cause and the first one everybody changes. A key taken from an old export is compared with the one the provider shows today. A weaker DMARC policy is a way out only when the repair itself has to wait for somebody else.
6. **The way back:** first the people who know us, then small numbers, then the old pace, with the day and the level at which each step is allowed; the text and everything else stay as they were, otherwise nobody knows what helped. `resend` sorts everybody by name: write again, next step, take out, leave alone because the company has answered. The user gets that list as a file. Answers are read before anybody calls: one of them may be a no.
7. **Say what is lost and what is not.** Mails refused were not read; accepted mails may lie in the spam folder; nobody can count those from the outside.

Output: in the reply what stops, the cause with its evidence and what to do now in order; the note for the repair; a message for the manager; one page with who does what by when and the way back; the list by name.

## Check, then deliver

- Every statement about a record names the record that was read; what was not looked up is listed as unknown.
- Proposed records are complete and were run through `records` again.
- Rules of a provider are named for our own mail too, not only for an agency's.
- Whoever asks not to be written to is stopped at once, alone; the stop levels are for the whole campaign.
- Rules of a provider carry their source and date; our own settings are called our own; a time ("back by the end of the month") comes from the calendar or is not given.
- Other mail that uses the domain (invoices, newsletters) was thought of.
- The decision has a day and a check that would show that it worked.
- No promise that mail "will land in the inbox". No list of forbidden words.
- Technical words are explained once, in half a sentence, in the text for people who are not technical.
- No keys, passwords or whole mails with personal data in the output.
