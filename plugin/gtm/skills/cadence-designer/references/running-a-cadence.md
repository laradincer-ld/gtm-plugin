# Running a cadence without a sequencing tool

For a rep who has no sequencing tool. The cadence lives in a tracker the rep can open; each working day the skill prepares that day's work; the rep sends, calls and connects. Nothing is sent by the skill.

## Contents
1. What the run needs
2. The tracker
3. The daily run
4. Logging what happened
5. Catching up after missed days
6. A scheduled morning run
7. An import CSV for a sequencing tool

## 1. What the run needs

| Need | Best | Without it |
| --- | --- | --- |
| Tracker | A connected spreadsheet (Google Sheets, an online Excel) the rep can open | An .xlsx or CSV file delivered to the rep; the rep sends it back or says what changed |
| Drafts | A connected mail client (Gmail, Outlook) that can save drafts | The day's messages in the reply, ready to paste |
| Replies, bounces, out-of-office | Read-only search of the connected mailbox | The rep reports them; the run asks "did anyone reply?" first |
| Calendar | Optional: a connected calendar for the call block | The call list in the morning summary |

Say at the start which of these are connected and what that means for the run. Connectors are read and draft only: no message is sent, no recipient is added, no calendar invitation goes to a buyer.

## 2. The tracker

Built once from the cadence (Job A or B). Written in code from the same plan so the two cannot disagree. Three sheets:

**Adımlar / Steps**: one row per contact and step.

| Column | Content |
| --- | --- |
| Kadans | Cadence name and start date |
| Hesap | Account |
| Kişi (rol) | Name if the research gave one, otherwise the role |
| Adım | Step number |
| Tarih | Planned date (business days, holidays skipped) |
| Kanal | E-posta · LinkedIn · Telefon |
| Görev | Automatic e-mail does not exist here: "e-posta taslağı", "LinkedIn (manuel)", "arama (manuel)" |
| Konu, Metin | The step's subject and text, filled for this contact |
| Durum | bekliyor · taslak hazır · gönderildi · yapıldı · atlandı · durdu |
| Sonuç | For a call or a reply: the outcome class from `exits-and-metrics.md` |
| Not | Task notes for the rep only; nothing internal that should not travel |
| Güncelleme | Date of the last change and who made it (rep or run) |

**Kişiler / Contacts**: account, person (role), language, time zone, state (aktif, or durdu with reason and date), revisit date, the thread or subject of the first e-mail (to find replies).

**Ret listesi / Suppression**: everyone who refused, with date and channel. Read before every run.

No e-mail addresses or phone numbers go into the tracker unless the rep adds them in a column of their own; the run never fills them.

## 3. The daily run

Triggered by "bugünkü kadans işleri", "kadansı çalıştır", "today's cadence", or a scheduled morning run.

1. **Read** the tracker and the suppression list. Due today: status "bekliyor", date today or earlier, contact active.
2. **Exits first.** Before preparing anything, look for what happened since the last run: search the mailbox, read-only, for messages from each active contact's company since their first touch (by the first e-mail's subject or thread, and by the company domain the rep uses). Classify each find with `exits-and-metrics.md`: positive, referral, not now, negative, refusal, out-of-office, bounce. For every contact with a find, prepare nothing today and list the proposed change; the tracker changes only after the rep confirms. A refusal is the exception: list it first and write it to the tracker in this run, without waiting (the contact's remaining steps "durdu", a row on the suppression list with date and channel, the reason in Kişiler). A refusal needs no judgement, and when the mailbox is not connected the rep's paste may be its only record; a later run in a new session reads only the tracker. A find that needs an answer (a yes, a question, a referral, "not now") goes to reply-handler: the summary names it with "answer today" and does not draft it here.
3. **Other exits:** a product signal that faded, a trigger past its freshness, an opportunity opened by someone else (when the CRM is connected). Same handling.
4. **Prepare today's work**, in the sender's voice (`writing-voice.md`):
   - E-mails: one draft per due e-mail step in the connected mail client, with subject and body, no recipient. The rep adds the recipient; for a follow-up meant for the same thread, the note says so and the rep pastes the text as a reply there. Set the row to "taslak hazır".
   - Calls: today's calls in call order with why now, the opener, one question and the voicemail line; for more than a few calls, hand the list to call-block-sheet.
   - LinkedIn: a checklist with the person and company to look up and the text to paste. Profile links only when the research gave them.
5. **Morning summary**, at most about 200 words not counting the day's drafts and call list (a re-dated plan goes into the tracker; the summary names only what moved and to when), in this order (a readiness note about the sending setup belongs to the day the tracker is built, not to every morning; repeat it only if something in it changed): proposed exits (refusals first), what was held, today's work by channel with counts, drafts created (with their subjects), the call list, the LinkedIn checklist, and anything that moved because of a holiday or the daily load.

## 4. Logging what happened

The rep tells the run what they did, in any form ("3 maili gönderdim", "Gediz'i aradım, açmadı, sesli mesaj bıraktım", "Menemen toplantı kabul etti"). Update the rows and say what changed:
- e-mails sent → "gönderildi"; calls and LinkedIn done → "yapıldı" with the outcome;
- a call outcome follows call-block-sheet's after-the-block rules;
- a booked meeting stops the contact and goes to meeting-handoff;
- a refusal stops every channel, goes on the suppression list and is recorded as the policy says;
- a step the rep skipped → "atlandı", and the next step keeps its planned gap from today.

## 5. Catching up after missed days

When due rows pile up (holiday, sick day, a busy week), do not put all of them on today. Re-plan inside the daily capacity: keep each contact's order and minimum gap, move the rest to the next business days, and say what moved. A step whose reason has expired (a dated event now too old) is rewritten or dropped, not sent late as written.

## 6. A scheduled morning run

If the environment can create scheduled tasks, offer once to set up a weekday run before the rep's day starts. The run starts in a fresh session, so its instruction must stand alone: the tracker's location, "prepare today's cadence work with cadence-designer Job D; never send, never add recipients; list proposed exits for my confirmation", and where to put the summary. Say how the rep can pause or stop it. Do not create one without the rep's yes.

## 7. An import CSV for a sequencing tool

Only when the context's Araçlar names a sequencing tool or the user asks for one; otherwise the tracker above. Written in code from the same plan so the two cannot disagree: one row per step (or per contact and step for a filled batch) with step, business day, date, channel, task type, subject, body, notes. Map to the context's sequencing tool only where its fields are known; otherwise a generic CSV with that note. LinkedIn and call rows are tasks, not automatic sends. The CSV identifies people by account and role (or a placeholder such as `{alıcı}` / `{recipient}`) and has no recipient address filled in: the user maps addresses in their own tool. An address from product data, a CRM export or a research note is not put in as a recipient, even when it is in the inputs. Internal notes (decisions, warnings, what not to say) stay in the cadence file; in upload rows the notes column carries only task instructions for the rep, since a tool may map it to a field the buyer sees.
