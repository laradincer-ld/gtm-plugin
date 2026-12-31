---
name: call-block-sheet
description: Prepares a BDR's calling block and records how it went. Before the block, one page in call order - for each contact the reason to call now with its date, a one-sentence opener, one discovery question, the likely objection and its answer, a voicemail line and what not to say - built from hook-research output, a CRM view or a list. After the block, turns quick notes into an outcome table, dated next steps, short CRM note drafts and opt-outs to record, plus the block's numbers. Reads ICP, messaging, competitors and tone from company-context; never calls, never writes the CRM without approval. Use it for "arama bloğu hazırla", "bugün kimi arayacağım", "aramalarımı kaydet", call sheets, call lists or logging a calling session. Not for preparing one meeting (sales:call-prep), deep objection work (sales:handle-objection), writing e-mails (sales:draft-outreach) or researching accounts (hook-research).
---

# Call Block Sheet

A calling block works when the BDR does not stop between dials: the reason to call, the first sentence and the answer to the usual objection are in front of them, in the order they will call. It goes wrong when the sheet is long, when an opener promises something the company has not decided, when a contact who asked not to be called is dialled again, and when nothing is written down afterwards, so the next touch starts from zero.

**Authority level: 2 before the block (draft), 3 after it (act with approval).** The skill never dials, never sends and never changes the CRM on its own. After the block it prepares the updates and writes them only when the user approves and a CRM tool is connected.

The method is plain markdown; `references/company-context.template.md` shows the context sections this skill reads.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Who to call first, which role to ask for |
| Messaging, Kanıt noktaları | Openers, discovery questions, the proof that may be mentioned (with its permission status) |
| Rakipler | The likely objections ("we already work with X", "X is cheaper") and their answers |
| Satış süreci ve CRM kuralları (optional) | Outcome categories, required CRM fields, when a lead becomes an opportunity, the hand-off to an AE |
| Yazışma ve ton | Register of the opener and the voicemail |
| Veri politikası, Eşikler | What may be written down about people; the recent-touch window |

Without a context, use the hooks and notes the user gives and keep openers to the facts in them.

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

## Mode 1 — Before the block: the sheet

**Input:** hook-research output, a CRM view, or a list with names, roles, companies and numbers. Phone numbers come only from the user's list or the company's CRM, never from public posts or other sources.

**Who goes on the sheet:** accounts with a send or call decision. Leave off accounts that research put on hold, filtered out, or that the CRM shows as opted out, owned by someone else or touched inside the recent-touch window; list them under the sheet with one-word reasons. If there is no research, call order follows the user's priority, then the freshest dated reason.

**Nobody left to call:** when research gave no send or call decision (or every row was filtered), do not hand back an empty sheet. Say "bugün bu listeden blok yok / no block from this list today" with the counts by reason, and offer one of two things: ICP-fit accounts without a hook as a clearly labelled "persona-level" block, or a new list for hook-research.

**Each row, short enough to read mid-dial:**

| Field | Rule |
| --- | --- |
| Order, person (role), company, number | Number exactly as given |
| Why now | The hook in about ten words, with its date. No hook: "no hook, ICP fit only" |
| Opener | From the persona's card when there is one (cold-call-kit), with this account's hook in it; otherwise one sentence, about 25 words: who you are, the reason, a question. Facts only from the hook or the context; no price, discount or promise; no internal notes inside it. Internal evidence (anything the context marks internal: win-loss counts, a competitor's price gap) never goes into an opener, answer or voicemail |
| Discovery question | One open question tied to the pain hypothesis |
| Likely objection → answer | From the context's competitors and messaging; one line each. A competitor is answered with what we do, never by running it down. A competitor or messaging row marked as a hypothesis turns into a question to the buyer, not a statement |
| Voicemail | About 20 words: name, company, the reason, a callback line. No proof figures |
| Don't say | Anything the research or context says to avoid (a sensitive event, an unapproved claim) |

Keep the whole sheet to one or two printed pages. Put the call order first and the details under it if the list is long.

## Mode 2 — After the block: record

**Input:** the user's notes in any form ("Gediz: ulaştım, Mert Bey kasım başı ara dedi; Menemen meşgul; ...").

1. **Outcome table:** contact · outcome · next step · date · owner. Use the context's outcome categories if it has them; otherwise: meeting booked, call back (with date), interested (send information), not now (with revisit date), not interested, wrong person (with the right role if given), no answer, voicemail left, asked not to be contacted.
2. **Dates:** turn relative dates into calendar dates from the block's date ("kasım başı" from 13 October = the first working day of November) and say which you assumed.
3. **Opt-outs:** anyone who asked not to be contacted gets no next step; list them separately as "record the opt-out" (in the CRM and, where the company uses it, the consent or İYS records). This goes first in the reply. Record the scope the person stated (this person only or the whole company; calls only or every channel). Where they did not say, the default is the widest reading they could have meant: that person, on every channel. Add one question for the user to confirm the scope, and say whether colleagues at the same company stay on the list.
4. **CRM note drafts:** one or two factual lines per contact about the business conversation. Attribute what was said only to the person or role the notes name; if they do not say who, write "görüşülen kişi" / "the person reached". Leave out remarks about the person (mood, health, private life) and anything they said in confidence.
5. **Hand-offs:** a booked meeting gets the date and time, attendees by role and the one thing the AE should know; it goes to the owner the context names. If the context leaves the owner open (an open question, no routing rule), ask the user who takes it and leave `[[SAHİP: ...]]` in the hand-off until they answer; a meeting is never left without an owner silently.
6. **Numbers:** dials, conversations, meetings, opt-outs, and the objections heard with their counts. One block is a signal, not a pattern: note an objection that keeps coming up, and suggest a context update only once it reaches the context's evidence threshold. If the context already records it, point to that entry instead of proposing it again.
7. **Follow-ups:** list the messages to write (information to send, a callback confirmation) and offer them as drafts (biz-writing-kit, sales:draft-outreach). Nothing is sent.

If a CRM tool is connected and the user asks, show the list of changes (records, fields, values) and write them only after approval.

## Rules for both modes

- Calling rules: follow the company's policy. Where there is none, say once that commercial calls have rules to check before the block (in Turkey İYS and the opt-out right; in the UK the TPS and Corporate TPS registers), and honour any refusal at once. Where the context marks this topic Kapsam dışı / Out of scope, follow that decision and add no note about it.
- No contact details beyond what the user's list or CRM gives; nothing personal about the people called.
- The reply says the same as the sheet or the table.

## Deliver

Mode 1: the sheet as a file (markdown, or a sheet or document if the environment has one) and, in the reply, how many calls, who to start with and one line on the people left off. Mode 2: the outcome table and drafts as a file, and in the reply the opt-outs first, then meetings, then the next calling day's list.
