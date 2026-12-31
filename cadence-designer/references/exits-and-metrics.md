# Exits, compliance and metrics

What happens when someone answers, what must be true before anything is sent, and how to read a cadence's results. Thresholds marked "default" are settings for the context's "Eşikler", not benchmarks.

## Contents
1. Reply classes and actions
2. Suppression
3. Sending setup and compliance checks
4. Metric definitions
5. Sanity checks
6. Judging steps and small samples
7. Test plan
8. Review procedure (Job C)

## 1. Reply classes and actions

reply-handler writes the answers and keeps the come-back list; this table is what the cadence itself does.

| Class | Examples | Action |
| --- | --- | --- |
| Positive | Agrees to talk, asks for a meeting, asks a buying question | Stop every remaining step for this person; pause the others at the account (default); hand-off with meeting-handoff |
| Booked or converted | A meeting booked by any channel; a self-serve upgrade (PLG) | Stop all steps; hand-off or success owner |
| Referral | "Bunu X yürütüyor" / "Talk to our data lead" | Stop this person; the named role enters at step 1 after the exclusion checks, with the referral as the reason; no address guessed |
| Not now | "Yılbaşından sonra", "next quarter" | Stop; revisit date as stated, or the context's default; a new cadence needs a new reason |
| Negative | "İhtiyacımız yok", "we use another tool" | Stop; record the reason; no rebuttal e-mail unless the buyer asked a question |
| Refusal (opt-out) | "Bana yazmayın", "unsubscribe", "beni aramayın" | Stop every channel at once; suppression list; record as the policy says; acknowledge only if the policy calls for it |
| Out-of-office | Auto-reply with a return date | Pause until the return date + 1 business day, then resume; a named deputy is a referral only if the auto-reply says so for this topic |
| Bounce | Hard bounce, "user unknown" | Stop e-mail for that address; ask for a verified address; never guess one |
| Wrong person, left the company | "Artık burada çalışmıyor" | Stop; record; the role may enter again with a verified contact |

Exits without a reply, checked before every step:
- **Signal faded (PLG):** the usage that triggered entry drops back below the entry threshold, or the account downgrades; stop and return the account to self-serve or success, with the date. Set how long the signal must stay below the threshold before the exit (default: 5 business days).
- **Trigger went stale:** a signal-based cadence passes the hook's freshness threshold with no new reason; stop instead of padding.
- **Someone else took it:** an opportunity opened by another owner, the account became a customer, a partner registered it; stop and hand over.
- **Account-level stop:** a refusal or a complaint from the company (not only one person) stops every thread at the account.

## 2. Suppression

- A refusal on any channel stops every channel and every future cadence for that person, until they say otherwise in a way the policy accepts.
- Before each step, check: replied, refused, bounced, booked, converted, paused. A tool that runs steps as separate campaigns must load the suppression list each time; this is where most "we e-mailed someone who said stop" errors come from.
- Keep a dated record of the refusal and of when sending stopped.

## 3. Sending setup and compliance checks

Read these from "Gönderim altyapısı", "Veri politikası" and "Yazışma ve ton". Whatever is missing becomes a question, and the cadence is marked "gönderime hazır değil" / "not ready to send" until it is answered. This is not legal advice; the company's policy decides. Where the context marks the legal basis or the refusal process Kapsam dışı / Out of scope, that decision stands: no question, no note, and the opt-out line comes from where the context says it lives. A refusal a person gives is still honoured on every channel.

- **Turkey (6563 and the Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik):** messages to the electronic addresses of a tacir or esnaf need no prior consent (md. 6/3), but every commercial message must carry an easy, free way to refuse on the same channel, sending must stop within three business days of a refusal, and the sender registers such business addresses on İYS and checks refusals there before sending. Whether a given address counts as a business address, and how İYS is handled, is the company's call. (dış kaynak: yönetmelik, mevzuat.gov.tr / ticaret.gov.tr)
- **KVKK:** what personal data about contacts may be held and used, and on what basis.
- **EU and UK (GDPR, ePrivacy/PECR):** the lawful basis for B2B outreach and the rules for corporate addresses differ by country; follow the company's policy.
- **Gmail recipients:** Google's sender guidelines ask all senders to keep the user-reported spam rate below 0.1% and never reach 0.3%, and require bulk senders (more than 5,000 messages a day to Gmail) to authenticate with SPF, DKIM and DMARC and to offer one-click unsubscribe. (dış kaynak: Google Email sender guidelines and FAQ, support.google.com/a/answer/81126 and /14229414)
- **Checking the set-up, a new mailbox or domain, bounces and blocks:** deliverability-guard. The dated rules of the providers are in its `provider-rules.md`.
- **Setup questions:** which domain and mailboxes send cold e-mail, their daily limits, SPF/DKIM/DMARC status, warm-up, whether open and click tracking is on (it adds tracking links and pixels), how a refusal flows to the suppression list and, in Turkey, to İYS.

Default stop levels (settings): pause a cadence and check the list and the setup if a step's bounce rate passes 3%, its refusal rate passes 2% of delivered, or any spam complaint arrives.

## 4. Metric definitions

Every rate shows its numerator and base. Compute in code.

| Metric | Formula | Notes |
| --- | --- | --- |
| Delivered (e-mail) | sent − bounced | The base for e-mail rates |
| Bounce rate | bounced / sent | List quality; high values hurt the domain |
| Reply rate | all replies / delivered | Includes negatives and refusals |
| Positive reply rate | positive replies / delivered | The main step metric with meetings |
| Refusal rate | refusals / delivered | Cost of the step |
| Negative share | (negative + refusal) / all replies | High share = the step irritates |
| Acceptance rate (LinkedIn) | accepted / requests sent | Base for LinkedIn messages = accepted connections |
| Reach rate (call) | reached / dialled | Base for call outcomes = reached (or conversations) |
| Meeting rate per contact | meetings / contacts who entered | The cadence's result; also per step |
| Open rate | — | Not used to judge: privacy features and security scanners open mail on their own |

A reply to step N may answer an earlier step; report per step, and judge the cadence as a whole too (meetings per contact who entered, by first-touch variant).

## 5. Sanity checks

Run before any judgement:
- **Active count:** people messaged at step N must not exceed the people still active after step N−1 (entered − bounced − replied − refused − booked − paused). More means exits were not applied: report it first, as a compliance problem, with the number of people affected and the fix.
- Bounced addresses are not retried at later steps.
- Sums: classes add up to total replies; variants add up to the step.
- Dates: no step on a holiday or outside working hours, if the data has timestamps.

## 6. Judging steps and small samples

- Judge on positive replies, refusals, negatives and meetings, step by step and channel by channel, each on its own base. Do not compare an e-mail's reply rate to a call's reach rate.
- A step with many replies that are mostly refusals or negatives is costing goodwill and domain reputation, not working.
- A step with no new reason and no positive replies is cut or rewritten.
- **Small samples (default setting):** below 100 delivered per variant, or fewer than 5 positive replies in both variants together, a difference is "yönlendirici / directional". Where the counts allow, a Fisher exact test in code shows whether a difference could be noise; never declare a winner from a handful of replies.
- Content problems (an unverified claim, proof beyond permission or out of date, guilt in a close, internal data) are fixed whatever the numbers say.

## 7. Test plan

For each test: the one variable that changes (subject, first line, angle, call to action, channel order, a step's day), the hypothesis, the metric (positive reply rate or meetings per contact, never opens), the sample per arm and how long it takes to reach at the current volume, the stop rule (a stop level from section 3), and who owns it. Everything else stays the same during the test. One test at a time per cadence.

## 8. Review procedure (Job C)

The week across all cadences, a comparison of personas, messages or people, and an update for a manager are outreach-analytics. This review stays with one cadence and its steps.

1. **Read the data and fix the bases.** Per step: sent, bounced, delivered (e-mail); requests sent and accepted (LinkedIn); dialled, reached, conversations (calls); replies by class; meetings. Compute every rate in code on the step's own base, as defined in `exits-and-metrics.md`. Show the numbers each rate comes from.
2. **Sanity checks** before any judgement: a step sent to more people than were still active after the step before means exits were not applied (replied, bounced or refused people were contacted again); totals that do not add up; bounced addresses retried. A suppression failure is reported first, as a compliance issue, with the fix.
3. **Judge each step** on replies, positive replies, refusals and meetings, never on opens (privacy features and security scanners open mail on their own). A step with many replies that are mostly refusals or negatives is costing, not working. Below the small-sample limit a difference is "yönlendirici / directional", not a winner; never declare one from a handful of replies.
4. **Audit the content** against the context: unsupported or unverified claims, proof beyond permission or out of date, guilt-tripping closes, internal data in messages. These are fixed regardless of performance.
5. **The next version and a test plan:** keep, rewrite, move or cut each step with its reason; then tests that change one variable at a time, each with a hypothesis, the metric (positive replies or meetings), the sample per arm, the duration and who owns it.
