---
name: outreach-analytics
description: Reads what a BDR or a small team did in outreach and says what to do next. Jobs - the week: touches by channel, new people, answers by kind, meetings, who is waiting for an answer from us, what is overdue, and at most three things for next week, on one page; what works: answered, positive and meeting per person by persona, channel, message or segment, with base, range and a check whether the groups can be compared at all; and a short update for a manager. Never divides this week's answers by this week's mails, compares groups at the same age, leaves opens and automatic replies out and says when the numbers are too small. Works on the cadence tracker or an export; every figure comes from a script. Use it for "bu hafta nasıl geçti", "haftalık rapor", "cevap oranımız", "hangi mesaj işe yarıyor", "outreach report". Not for one cadence's steps (cadence-designer), call texts (cold-call-kit), closed deals or campaigns (gtm-analytics).
---

# Outreach Analytics

A weekly outreach report is usually a list of how busy somebody was, with one percentage under it. The percentage divides this week's answers by this week's mails, although the answers came from people written to three weeks ago. A good week for a message turns out to be a good week for the list. Automatic replies count as answers, opens as interest. And the two people who said yes on Tuesday are still waiting on Friday, which the report does not say. This skill puts those two people first, shows what came back on the right base, says what cannot be known yet, and ends with a few things to do.

**Authority level: 1 (analyse and recommend).** It changes no tracker, no CRM and no cadence. What it proposes is decided by the user.

Read `references/reading-the-numbers.md` before any figure is written down, and `references/weekly-page.md` for the form of the page and the update.

## What comes from company-context

| Section | Used for |
| --- | --- |
| ICP ve personalar | Which roles make one persona; which accounts should not be on the list at all |
| Satış süreci ve CRM kuralları | What counts as a meeting, when it is ours and when it is accepted |
| Eşikler | Smallest group for a rate (default 30 people), evidence before a message is changed (default 3), sending limits |
| Messaging, Kanıt noktaları | Whether a message that "works" says something we may say |
| Gönderim altyapısı | Daily limits, how a request to stop is recorded |
| Araçlar, Veri politikası | Where the export comes from; what may be analysed about people |

Goals and benchmarks come from the context or the user, with their source. Without them there is no "good" or "bad", only better or worse than our own earlier weeks. A figure somebody heard somewhere is not used as a yardstick.

**People.** The page is about messages and lists, not about who is the better colleague. When somebody asks for that comparison, they get it in a form that cannot be misread: first the sentence that the lists differ and how, right under it one small table with the totals they quote, the same inside each like group, and meetings held and accepted. No order, no verdict, and what a fair comparison would need. What a buyer said is quoted without the name unless the user needs it to answer.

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

- **The week** for "bu hafta nasıl geçti", a weekly report, a look on Friday or Monday.
- **What works** for a question about persona, channel, message, segment, or a decision ("shall we drop X?"). Usually once a month; the first time after about six weeks.
- **The update** when somebody else needs five lines: a manager, a founder. Written from one of the two, never instead of the check.

A question about one step inside one cadence is cadence-designer's review; the text of calls is cold-call-kit.

## Before every job

1. **Get the rows, not a summary.** The tracker with its stop list, or an export with one row per touch. A table of totals can be commented on, not analysed: say which columns are missing.
2. **Run `check`.** Then, in this order: somebody written to after they said stop is reported first, by name and date, with what to do today; outcomes nobody can read are read by hand or left out, with their number; repeated rows and dates that cannot be right are named. More than a tenth unreadable: say that the figures are provisional.
3. **Say what was taken as what:** the day of an answer (from the text, from the last change), the roles in a persona. What counts as positive stands next to the first number that uses it ("three good ones: a meeting, a question, a referral"), not in a footnote. When referrals in or out change the picture, give both.
4. **The record is not the world.** "No answer from us in the tracker", not "nobody answered": it may have been done by phone. The user checks that first.

## Job A — The week

1. **Run `week`** and, when there are three weeks or more, `groups`.
2. **Who is waiting for us** comes first on the page, after somebody written to in spite of a stop: everybody with a yes, a question or a referral and nothing from us since, with the days. In the reply, a draft of two or three sentences for each of them, up to three people; what the context does not answer (a price) becomes a time to talk. More than three: reply-handler. After a stop that was missed: also the one step that keeps it from happening again.
3. **What came back,** by kind, and from which weeks' people. Then what was done, by channel. No percentage from the two together.
4. **Is it going better or worse?** Only by `groups`: people of different weeks on the same day of their life, with the day named. Run it for day 7 and day 14: "the same on day 7; day 14 can be compared on 3 March". That is one statement, the same on the page, in the reply and in the message. A group that is too young has no rate.
5. **What stood in the way:** overdue touches, days off, calls that reached nobody, a channel that was not used, bounces. Against the plan of the days worked, not kinder than it was. A plan that is missed for three weeks is the wrong plan, not the wrong person.
6. **At most three things for next week,** each with who and when, each following from something on the page. Usually: answer those waiting; put the overdue ones in order or drop them; one change, or none. "More mails" is not one of them unless the numbers say that people are missing.
7. **Can next week be done?** `next_week` gives what is due day by day, what is overdue on top, and the busiest day so far. Spread it so that no day goes over that, and put the count per day on the page ("Monday 14, Tuesday 15 ..."); what does not fit is dropped or starts a week later, by name of the group, not by hand for fifty rows. Somebody asks for a number of answers: `size --wanted` says how many new people that takes at our own rate, and what can be expected instead. A goal for a quarter or a year, or a hire, is capacity-math.

Output: one page (a Word file unless the user works otherwise, under about 450 words) by `weekly-page.md`. The reply has the same first lines and does not repeat the page.

## Job B — What works

1. **Write the question as a decision:** what would we do differently if the answer is A, and if it is B? If nothing, say so and stop.
2. **Run `by`** for the field in question; people who are too young are left out by the script.
3. **Are the groups alike?** The script lists where they differ. If one message went mostly to one persona, run it `--within` the other field. When the difference goes away or turns round inside, the message was not the reason; show both tables, small.
4. **Is it more than chance?** Use the corrected figure: with ten groups one looks good by accident. Say the base each time, in people: "4 of 38 people", and the range in words. The difference on which the explanation rests is said to be more than chance, or not, just like the one that is refuted.
5. **Read what they wrote.** Ten answers say more than the table: why no, what they asked, which sentence they picked up. Quote two or three without names.
6. **Decide by strength:** clear and alike: do it. Not clear: a clean test (one thing different, people assigned by turns inside each group) or a judgement by the answers, called that. For a test run `size`: the rate it starts from, the people and weeks it takes, and the rule for the end, written before the start ("if the other has fewer than 21 of 100, we keep both"). A test that will probably not show anything is said to be one.
7. **Against a claim:** when a wish or a manager's conclusion rests on a number that does not carry it, write the message to them, up to about 100 words: each of their points in turn, with the two or three figures that carry the answer and their base. An assertion without a figure only brings the question back. It goes to a colleague or a boss: a no stands in the same sentence as its reason and what we do instead, not as a row of "No."; greeting and closing as in the context. The page, when that person will see it, answers the same claim by name.

Output: a page and a half at most that can be passed on as it is: written to the person who decides, their points in their order, no words about files, the context or this skill. The decision first, the table that carries it, the one that could mislead and why, what is not known, the test or the next look. People found waiting for an answer are named in the reply as today's work, each with role, whose contact it is and since when, and on the page in one line. Whoever asked us to stop stays out of any list that is proposed.

## Job C — The update

For somebody who has a minute: what came out (meetings, people talking to us), what we learned, what we do next week, what we need from them. 60 to 120 words, no table. **The first sentence is what they can repeat** in their next meeting: people written to, people who answered, how many of them are interested, meetings held or booked. That is one line and replaces every percentage from a tool; no adjective is needed. A question they asked gets a plain answer after it: yes, no, or "can't be said before [date]", with the reason in one sentence. A figure from a tool that they quote is explained once (what it divides by what, what it counts as an answer), with ours right behind it, in people. How many people were only started this week is a number or a share, not "some". Somebody they do not know is described ("a food company"), not "they"; "open" is said plainly: they wait for our answer. Nothing is stated as done or promised that the user has not said: "I answer both today" goes to the user as a task, and into the message only as what is open. A request to the reader is in it only when the user has one; otherwise it is offered beside the message. No opens, no "activity is up", no comparison with a number that has no source. Names of prospects stay out when the text may be passed on, or the user is told.

The message comes first in the reply, then at most four short notes: what must happen today, what to check before sending, how it was counted. No drafts to buyers unless asked; whoever waits is named.

## Check, then deliver

- Somebody written to after a stop is at the top, and so are those who wait for us.
- No rate mixes the answers of some with the touches of others; every rate has its base in people.
- Groups are compared at the same age and only when they are alike, or it says that they are not.
- Automatic answers, bounces and opens are not answers.
- Small numbers are called small, and nothing is decided on them without saying that it is a judgement.
- No benchmark without a source; no ranking of colleagues.
- What to do next week follows from the page, is at most three things, and fits into the days.
- Page, reply and message say the same about the same number and the same date.
- The reply says the same as the file and stays inside the length rule.
