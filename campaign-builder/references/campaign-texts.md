# Campaign texts

## 1. The claims table

Before writing, one row for each line the brief wants and each fact the texts need:

| Line | Verdict | Source | Used as |
| --- | --- | --- | --- |
| as in the brief | may be used / in other words / may not | context section and date | the wording in the texts, or "left out" |

- A permission has a scope: a case study on the website may be linked; it is not automatically an advertisement or an e-mail subject.
- A number keeps its conditions: "tripled after fixing one form", not "3x".
- In progress, planned and expected are said as such or not at all.
- "Always", "never", "all", "the only" need a source that says exactly that.
- Scarcity ("ten seats"), urgency ("this week only") and prices are facts too: who set them, are they true?

## 2. By channel

Word limits are for the body: subject, signature and footer do not count.

**Invitation e-mail** (60-120 words). Subject: what it is about in the reader's words, no trick, at most about seven words. First sentence: why this reader, now. Then what they will have afterwards, when and how long, one question or link. No introduction of the company to people who know it; one line to people who do not. A second version for another role has another first sentence, another gain and another worry.

**Confirmation** after registering: that it worked, when, how to join. Two lines; often the tool sends it, then give the lines for the tool.

**Reminder** (under 60 words). To those who registered: when, the link, one thing worth coming for. No new argument. "Two days before" on a weekend or holiday moves to the working day before it (`plan_check.py next-workday DATE --country GB` gives both sides). People who have not answered are reminded at most once, in another channel or with another reason.

**Follow-ups, by what happened:**

| What happened | What it says | Next step |
| --- | --- | --- |
| Came | One thing from the session that fits their question, what was promised | The step the campaign is counted on (an evaluation, a meeting), asked for plainly; an easy no is a line, not the last word of the text |
| Registered, did not come | No reproach; the recording or notes, the one part worth two minutes | Watch, or a question back |
| Clicked or replied, did not book | Answers what they asked | Two concrete times |
| Never answered | Once, short, new information or a different question; closing the topic is fine | A reply or nothing |

The first three are written to be sent the next working day, the last one within ten working days. Days for a talk are offered as days, and listed for the user to check against the calendar. What the sender cannot know ("you seemed interested in…") is not written; mark the place where the sender adds what they saw, and list it for the user.

**Landing page.** Headline: what the visitor has afterwards. Three things they will get, who it is for and who it is not for, when, how long, who runs it, what happens to the recording (other participants hear the questions asked) and to the data they leave, one form with as few fields as the follow-up needs, one button that says what happens. Proof only if it is allowed on the web.

**Posts.** The company page says what and when. When the event is for a closed group (customers on one plan), the post says so, and who else may join is a question to the user. A person's post says why they care, in the first person and in their own voice; it is a draft for that person, who changes it. No tagging of customers, no engagement bait.

**In-app or short message.** What, when, one link. Count the words.

**Call opener.** Who, why now, one question, stop. The same reason as the invitation, so the call can refer to it.

## 3. Writing

Follow `writing-voice.md`. One idea per text. Verbs over adjectives. The reader's words for the problem. If a sentence would survive with another company's name in it, cut it. Weekday, date, time and time zone in full in every text sent before the event; afterwards the day is enough. Placeholders only for what the user has to supply (link, name), in one form (`[[LINK]]`), listed once at the end of the texts file. When one person sends and another signs, say how the reader sees that, and ask.

E-mails to people who did not ask for them have a way to stop, in the wording or footer the context gives; without one, a plain line ("reply 'no' and I won't write about this again") and a question about who records it. Where the context marks the topic out of scope, add nothing about it.

## 4. The file

In the order of sending. Above each text one line: channel · to whom · from whom · day. Nothing internal between the texts: the user should be able to copy from top to bottom. The claims table and open points go in the reply or on a separate page called internal.
