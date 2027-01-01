---
name: data-hygiene
description: Finds duplicate companies and people in a CRM export, checks a new list against the CRM before it is imported, and keeps the data clean month by month. Duplicates come in three degrees of certainty, each with its reason; sister companies and branches stay apart; for each group it says who stays, what has to be filled in first and what somebody must decide (owner, wish to be left alone, the same deal counted twice); decisions go into a workbook and come back as steps the CRM can do. Copes with Turkish letters (İ, ı), A.Ş. and Ltd. Şti., capitals, broken letters, tax numbers, job titles. A script compares; nothing is merged, imported or written. Use it for "mükerrer kayıt", "tekrar eden firmalar", "CRM temizliği", "bu liste bizde var mı", "listeyi yüklemeden önce kontrol et", "unvanları düzenle", "dedupe", "data hygiene". Not for stages, dates and amounts of open deals (sales:crm-hygiene-check), a campaign's audience (campaign-builder) or building lists.
---

# Data Hygiene

Cleaning data goes wrong on two sides. A search for equal names misses "IŞIK TEKS. SAN." next to "Işık Tekstil A.Ş.", and a bold one merges a holding with its energy company, after which nobody can take the two histories apart again. The merge itself loses what matters most: the record that goes carried the wish not to be called, and the one that stays did not. And a month later everything is back, because nobody looked where the duplicates come from. This skill compares with reasons instead of a score, leaves the doubtful ones to somebody who knows the customer, prepares each merge so that nothing is lost, and looks for the door through which duplicates come in.

**Authority level: 2 (propose).** It merges, imports, deletes and writes nothing. In most systems a merge cannot be taken back; a person decides and does it.

Read `references/matching.md` before running anything, `references/merging.md` for Job A, `references/keeping-clean.md` for Jobs B and C.

## What comes from company-context

| Section | Used for |
| --- | --- |
| Araçlar | Which CRM, and so how a merge works there |
| Satış süreci ve CRM kuralları | Who owns an account, when a second record is right (branches, groups), required fields |
| ICP ve personalar | Which function and level a job title has to be read into |
| Gönderim altyapısı, Veri politikası | Where a wish to be left alone is kept; what may be exported, who may see it |
| Eşikler | How long a record may lie untouched; the window in which an owner keeps an account |
| Partner ekosistemi | Accounts that belong to a partner |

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

- **Duplicates** in one export: companies, people or leads.
- **A new list** before it is imported: fair, web form, partner, a bought list.
- **Month by month:** what is new since last time, where it comes from, what to change so that it stops. Also the first look at an unknown database.

## Before every job

1. **Look at the columns:** `columns FILE`. The script guesses; check each guess, give the rest with `--map`. An export without the record's own number is of no use for merging: ask for one with it.
2. **Count first:** how many records, which fields are filled, what is missing for comparing (no tax number, no domain). Say what that means: where only names can be compared, little is certain.
3. **A tax number with eleven digits belongs to a person.** It is not copied into any file or answer; say how many there are and that they should not stand there. These records, and those with a phone number that many unrelated companies share, are a short list in the file, by record number.
4. **As few people's data as the job needs:** files carry what is needed for the decision, no private numbers, no remarks.

## Job A — Duplicates

1. Run `dupes`, with `--opps` if open opportunities are there, `--known` if somebody has decided before, and `--out` for the workbook.
2. **Read every group,** not only the count. The script knows words and numbers; you see that "Mavi Yapı" and "Mavi Yapı Denetim" are different trades. Move a doubtful one to "look at" with your reason; never the other way round without proof. Groups with three or more records: does each fit each other?
3. **Four kinds of result,** kept apart in everything that is written:
   - **certain:** can be merged today;
   - **likely:** one glance by somebody who knows the account;
   - **to be looked at:** a question for the owner, with what would answer it (tax number, website, one call);
   - **looks alike and stays apart:** sister companies, branches with their own number; link them as parent and child if the CRM can, and remember the decision.
4. **Prepare each merge** (`references/merging.md`): who stays and why; what has to be written into that record first; what somebody has to decide. A wish to be left alone on any record of the group goes to the one that stays, before the merge.
5. **What it changes elsewhere:** two open opportunities that are one deal (say how much the pipeline total falls), two owners calling the same company, a customer that is also in a cold list. This is usually the real reason for the request; it comes first in the answer.
6. **Divide the work:** certain ones first, in the order of harm (open deals, customers, two owners), with a count that fits the time there is: about two minutes for a pair with nothing to decide, five with fields to fill. Three merges first, at least one of them with activities and contacts, then look at the result, then the rest. A backup of the export before the start. Whoever loses a record hears it before, with a time until which they can object; write that message. A merge with a question still open, the owner included, waits in the file as it does in the reply: it is neither among the first three nor marked as ready.
7. **The door:** if most surplus records came in one way, one sentence in the answer says what to do before the next time (Job B, Job C).
8. When the workbook comes back with decisions, `plan` turns it into steps (`--at-once`: how many records the CRM merges at a time) and into the list of pairs to remember.

## Job B — A new list before the import

1. Run `match` against companies, people and the list of refusals. Headings above the table, capitals, mistyped addresses are normal; the script says which line it means.
2. **Each row ends in one place:** to be imported · company known, person new (under the existing company and its owner) · person known (update, no second record) · customer (to their owner, not into a cold sequence) · asked to be left alone (not imported as a contact to write to) · twice in the list · to be looked at · not usable.
3. **The file to import** has the CRM's headings, one person per line, names written as people write them, and only what is certain. What is doubtful waits in its own sheet; it does not hold up the rest.
4. **Somebody who said no at another company** and now stands on the list with a new one: the wish was theirs, not the company's. To be looked at, never silently imported. Where only the name is the same and nobody refused, the person is imported, and the two or three strongest cases (same function, same trade) are named in the reply for the new owner to ask.
5. If messages go out to the list, say who gets none (refusals), who gets a different one (customers, people their owner is talking to) and who cannot be reached (no valid address), with numbers that lead from the lines of the list to the people. Those who get the general one are a sheet of their own (`--mail-list`) with name, company and address, not "the imported ones without … and with …". Whether the list may be written to at all is the company's rule; if the context has none and does not mark it out of scope, ask once.

## Job C — Month by month

1. `dupes --known … --since …`: only what came in after the last time. Old ones that were overlooked are named apart from new ones.
2. **Where do they come from?** The surplus record of each group by source, as a share of all records of that source in the same time. The door is closed there: a form that creates companies without looking at the domain, an import without a check, a field nobody can fill in right. A surplus record from a form is also a request: those on which nothing has happened since they came in are listed first, with the owner of the older record.
3. **Causes are doors, not people.** A rule holds for everybody. A person's share is given only when the user asks, next to how many records each of them creates.
4. **Two or three changes at most,** each with who makes it, how long it takes and what should be seen next month. First what a machine can do (match on domain, a picklist instead of a text field), then what people have to remember. Write the request to the person who can make the first one: what should happen, the two or three cases in which it goes wrong, how to test it (with made-up companies, never with a customer's name in the live system). If nobody knows who that person is, the message to the user's manager asks. Until the change is live, somebody looks at the new records once a week, ten minutes. A colleague who has to do something gets two lines, too.
5. **Values written in several ways** (`profile`): one list of values with what each old one becomes. Only fields somebody uses for a decision; an empty field nobody reads is not a problem but a field too many.
6. **The routine:** day, who, how long, which three numbers are kept (new duplicates, share by source, pairs undecided). If it does not fit the time there is, less is done, not less often.

## Check, then deliver

- No merge is proposed between two different tax numbers, or only because the first word is the same.
- Every "certain" can be explained in one sentence; numbers, names and the order of work in text, workbook and message are the same.
- What the script cannot know is said: groups that hide behind different names, a company that was renamed, an old domain.
- Nothing sounds as if it had already been merged, imported or deleted.
- No person's number, no private mobile number in the reply; names of people only where somebody has to act on them.
- Nobody is blamed for a duplicate.
- In the reply and the files no word from this skill ("group 7", "surplus record"); the context file is called by a name they know ("şirket bilgi dosyası"). The user reads company names and what to do.

Output: the workbook (one line for each merge to work down and tick off; then the groups with their reasons, what to fill in first, to be looked at, stays apart; a column for the decision; hide or drop what nobody needs) or the file to import with its second file for the rest; the reply with what was found, what comes first, what has to be decided by whom. A page beside it only for somebody else who does the work: order, steps in this CRM, when to stop. Workbooks if the environment can make them, otherwise CSV that opens in Excel with Turkish letters.
