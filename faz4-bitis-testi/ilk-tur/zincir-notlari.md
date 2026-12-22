# Chain notes: discovery-kit → business-case-roi → joint-business-plan

Fictional customer: Meltem Kozmetik. Seller: Karayel Bulut. Step dates: 13 January, 27 January and 2 March 2027.
Earlier steps' files were not changed after their step closed (checked by hash). "–" means the item does not appear in that step.

**Overall:** the chain works. Facts, quotes, sources and most statuses survived all three steps. It is weakest in three places: things that need closing (open questions, a promise to correct), the meaning of a status, and the period (36-month case, 12-month contract).

## 1. What passed from step to step

### Figures and status

| Item | Step 1 | Step 2 | Step 3 | Change explained? |
| --- | --- | --- | --- | --- |
| Hosting fee | 210.000 TL/ay, "alıcının beyanı… faturayı görmedik" | 210.000, doğrulanmış | 210.000 TL, doğrulanmış (G2 baseline) | Yes: December 2026 invoice, shared 26 Jan |
| Hosting target | – | stops from month 5 (July 2027) | 0 TL, July 2027 | Yes: Mali İşler Direktörü's words |
| Database consultant | 45.000 TL/ay, beyan | 45.000, müşterinin beyanı; stopping in July is our assumption | – (one agenda question) | **Dropped**, see problem 5 |
| Cost of today's set-up | 255.000 TL/ay, 3.060.000 TL/yıl | 3.060.000/yıl; 9.180.000 over 36 months | – | Yes |
| November 2026 outage | 3 saat, beyan | 3 saat, doğrulanmış | 3 saat, doğrulanmış (G1 baseline; 180 min in JSON) | Yes: hosting firm's incident report |
| Campaign revenue | 1,2 milyon TL/saat, "alıcının tahmini" | 1.200.000, tahmin | – | Kept by hand; the step 2 input only says "söyledi", see problem 2 |
| Revenue in the outage | 3,6 milyon TL, "kayıp olarak yazılmamalı" | about 3,6 milyon revenue, about 1,4 milyon gross profit, "hesap bizim" | – | Yes |
| Gross margin | question | %38, beyan | – | Answered 26 Jan |
| Budget rate | question | 48 TL/USD, beyan; break-even 48,34 (39,81 if the consultant stays) | – | Answered 26 Jan |
| Avoided outage, expected value | – | 114.000 TL/ay, tahmin | – (G1 target is 0 minutes) | See problem 9 |
| Report effort | 2 people × 3 days = 6 adam/gün, tahmin | 6 adam/gün, tahmin, "hesapta yok" | only as a gap | Daily cost never obtained |
| Report delay | quote in the scorecard only | reply only ("ikinci derdi") | "Ertesi gün öğleden sonra", beyan (G3 baseline) | Step 3 had to go back to step 1, see problem 6 |
| Capacity notice, 2 weeks | figure 6 | – | – | Dropped, no harm |
| Google Cloud consumption | – | 3.400 USD/ay, tahmin | internal page only: 40.800 USD/yıl | Signed amount unknown |
| Managed GKE | – | 900 USD/ay, tahmin, author not named in the input | in the contract, no amount | Signed amount unknown |
| Migration | – | 14.000 USD one-off, tahmin | "taşıma projesi dahil", no amount | Signed amount unknown |
| Conservative / expected / optimistic net, 36 months | – | -662.400 / 1.881.600 / 3.705.600 TL | – | – |
| Same, first year | – | -1.288.800 / -652.800 / -196.800 TL | internal page, same figures | Yes |
| Payback | – | none / month 19 / month 14 | internal page: "en erken 14. ayda" | See problem 1 |
| SPIN score | 60/100, gate 60 | – | – | Never read again, see problem 10 |

### Dates

| Item | Step 1 | Step 2 | Step 3 |
| --- | --- | --- | --- |
| Hosting contract end | 30 June 2027 | 30 June 2027 | 30 June 2027 (end of I1) |
| Hosting notice deadline | question | question 7 | still unknown; ask now (1 April if the notice is 90 days) |
| Site freeze | "Eylül'den sonra", start unclear; planned to 31 August | question 8 | 1 September – 30 November, confirmed |
| Critical date | November 2027 campaign, scored 2 | implied by the freeze only | G1 target date (30 November in JSON) |
| Migration | – | months 1-3, March-May | 17 March – 17 June |
| Slack before hosting ends | – | about one month | nine working days |
| Period | – | 36 months, March 2027 – February 2030 | 12 months, 1 March 2027 – 29 February 2028 |
| Guarantee corrected | due 15 January | asked in the reply | asked again; no sign it was done |
| BT team leave | – | – | 1-14 July (new) |

### Numbered items

| Step 1 | Step 2 | Step 3 |
| --- | --- | --- |
| Figures 1-6 | same facts, numbers gone | numbers gone |
| 10 questions, unnumbered | questions 1-12 | four topics return in the agenda, unnumbered (notice deadline, consultant, BT people, budget line) |
| Hypotheses 1-4 | not used | not used |
| – | assumptions 1-3 | not referenced |
| – | – | G1-G3 and I1-I3, new |

Of step 1's ten questions, two were answered by step 2 (margin, rate) and one by step 3 (freeze). Seven are still open on 2 March, after signature.

## 2. Hand-over problems, most serious first

**1. The business case covers 36 months, the contract 12, and no rule compares them.**
business-case-roi: "the term of the proposal (or three years)". joint-business-plan reads the business case and the contract end, but its "runs past the end date" rule covers initiatives, not payback. Here no case pays back inside the signed term. I put it on the internal page on my own judgement.
*Fix:* step 3 compares payback month with contract end and reports it internally. business-case-roi also shows the result for the likely first term.

**2. One status word decides the headline, and the definitions overlap.**
discovery-kit records "measured or the buyer's estimate". business-case-roi has customer-stated ("the buyer said it") and estimated ("our or the buyer's estimate"). "Aşağı yukarı 1,2 milyon" fits both. No rule covers a benefit built from mixed parts: verified hours × buyer's estimate × stated margin × our assumption that it happens yearly and is fully avoided.
I used "tahmin". In a side run with "customer-stated", the conservative case moved from *no payback, -662.400 TL* to *month 23, +1.161.600 TL*.
*Fix:* use one three-word scale in discovery-kit too, and give a composite the weakest status among its parts, frequency and improvement included.

**3. The promise to correct disappears between skills.**
Step 1 found "Size de garanti ederiz". discovery-kit keeps it out of the follow-up, "since the correction is the rep's to make in person". The next two skills have no step asking whether it was made. The business case rests on avoiding that same outage, and the customer then set the goal at "bir dakika bile". joint-business-plan lists promises beyond authority only from its own session (Job B).
*Fix:* a short "open promises" list that every later skill reads and either closes or carries.

**4. Open questions are not carried.**
The step 2 input says of the report "Günlük maliyeti sorulmadı", although it was on step 1's list. The hosting notice deadline was asked in January and is unanswered in March, when it can cost an extra contract term.
*Fix:* fixed question numbers with "asked on / answered on", and a rule that the next skill starts from that list.

**5. A saving that carries the case has no owner in the plan.**
Step 2 counts 1.440.000 TL from the consultant stopping, and the conservative result turns on it. In step 3 the customer never named it, so by the skill's rules it cannot be a goal. "What the business case promised" is a source of initiatives, but nothing says what to do with a promised saving nobody mentions. It survives as one agenda question.
*Fix:* step 3 lists each business-case assumption as goal, initiative, question or dropped.

**6. Baselines that are not costs fall out.**
The plan needs measure, baseline, date and source for each goal. The report delay sat in the step 1 scorecard as a quote, not in the figures table, and never reached the model. Part of this is my execution: scorecard.md does ask for "the number the buyer would watch… and its value today".
*Fix:* make that line a required row in the figures table, even when it is not money.

**7. Rules on the size of a plan contradict each other.**
SKILL.md says "Two to four" goals. The light version says "two goals, up to three initiatives". This account is scaled (40.800 USD against 250.000), but the customer named three results. I wrote three goals on one page and said so. The user's notes also bring a TAM, whom the context assigns to QBRs under the KAM model. No earlier step flags the management model.
*Fix:* "up to three goals when the customer named them", and business-case-roi states the yearly consumption against the KAM threshold.

**8. Our own estimates get full weight, the buyer's get none.**
business-case-roi says "Every input carries its source and status", but the script skips investment (`if sec != "investment" and …`). The pre-sizing and the migration estimate count at 100% in every case. In step 3 the signed amounts are missing, so nobody can check them.
*Fix:* a status on investment lines, and a prompt to re-run the model with the signed amounts.

**9. A yearly event cannot be placed in its month.**
The script spreads a benefit evenly from `from_month` and has no end month for benefits. Three campaigns are worth 4.104.000 TL; the model holds 3.648.000 TL over 32 months. The payback month looks more precise than it is.
*Fix:* a yearly benefit with a month.

**10. The score sits exactly on the gate and is never read again.**
"1 = half" gives 12,5 + 7,5 and a total of exactly 60. business-case-roi needs the stage to decide on "sizing, not a quote", but step 1 can only suggest it, and nothing records whether the user moved it. The 26 January facts would raise the score; no skill asks for a re-score. I wrote "ön boyutlama, teklif değildir" to be safe.

**11. TCO and the conservative case seem to disagree.**
TCO counts the consultant in full (57.600 TL cheaper). The conservative case counts half (-662.400 TL). Both are right, but a finance reader sees two answers. The summary table now shows what each case counts; the skill does not ask for that.

**12. Smaller frictions in joint-business-plan**
- The growth filter says "3 and 4 pass or are written as a decision for the session", and also "Two or more unknowns: not in the plan yet". The load test had two unknowns, yet the BT Müdürü asked for it. I kept it and noted the exception.
- The filter has an "internal only" outcome; the JSON has only `later` and `dropped`, and the script comment says dropped "is only in the change log". The three-year commitment is stored as dropped, so a later change log could show it to the customer.
- An initiative serves one goal in the JSON. The migration serves two: the plan shows "G2, G1", the data only G2.
- The load check counts named owners. The same three-person BT team works on I2 and I3 in July-August, and the script does not see it.
- 2028 moving holidays are not built in. A web search gave no 2028 dates, so nothing was scheduled then and the warning stays.

## 3. Terms that changed

| Meaning | Step 1 | Step 2 | Step 3 |
| --- | --- | --- | --- |
| The other side | alıcı | müşteri in the model sheet, siz in the summary | müşteri, siz |
| Said, no document | alıcının beyanı | müşterinin beyanı | beyan |
| Buyer's own guess | alıcının tahmini | tahmin, same word as our estimates | – |
| Goal | kritik tarih, Fayda | fayda, varsayım | hedef |
| Our people named | KAM | çözüm mimarı | KAM, TAM |

## 4. What worked

- The cautious reading of the freeze (31 August) held when the customer confirmed 1 September.
- Status upgrades carried their reason: invoice and incident report.
- The empty "Fayda" row was filled by the customer's own sentence on signing day, which became G1 and G3.
- No business-case figure had to be re-derived in step 3; the year-by-year sheet already held the first-year result.
- The three-year commitment, Vertex AI and Looker stayed out of both customer files.
