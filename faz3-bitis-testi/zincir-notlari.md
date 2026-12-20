# Zincir notları · Defne Lojistik, five KAM skills end to end (2026-12-20)

Fictional seller Karayel Bulut and customer Defne Lojistik. No web search, nothing sent, no connectors. Every step read its SKILL.md and the references it names. All usage and commitment figures come from `qbr-ebr-builder/scripts/qbr_metrics.py`. Saved runs: `2-value-ledger/script-ciktisi-usage-nis-kas.json` and `3-qbr-ebr-builder/script-ciktilari/01-06`.

## Overall

The chain holds together. The internal/customer split, approver naming, hypothesis labels and value statuses (verified / customer-stated / estimated) carried cleanly from step 2 through the deck and the renewal note. The figures match across steps because steps 3-5 reused the same saved script outputs.

Where the chain is weak:
1. **No artefact contract between skills.** The IDs that link the steps (Ö1-Ö3 priorities, H1-H4 goals, D-01…D-05 ledger rows, K1-K4 decisions) are my own convention. No skill defines or expects them, so each hand-off depends on the next step reading the previous file closely.
2. **The only script lives inside qbr-ebr-builder.** Three other skills need its numbers.
3. **The context is missing sections the skills list as inputs:** ICP ve personalar, Satış süreci ve CRM kuralları, Ticari şartlar, Fiyat listesi, Rakipler, and KAM thresholds.

## 1 · customer-strategy-decoder

**Used:** raw inputs only (company context, public sources, account notes). It is the first step.

- **Missing context.** It has no ICP ve personalar section, which the skill uses for owners by role. Owners came from the report's own wording (GM, YK) plus inference (CFO, data team). It also has no source-age line, so the default 18 months was used. That made the 2024 interview background only.
- **Implicit hand-off to step 3.** The skill delivers the EBR opening slide "only if asked". It was not asked, so step 3 rebuilt slide 2 from the map itself. This works but nothing in either skill says so. Suggestion: the decoder always appends a 5-line "EBR slide 1" block, or qbr-ebr-builder names the decoder's table as the source for that slide.
- **Length.** The first draft of the six-part one-page map was 639 words; I cut it to about 610. The limit is tight but reachable.

## 2 · value-ledger

**Used:** step 1's map (goals tied to Ö1-Ö3; H4 taken from the job post the map cites). Also the account and value notes, and billing via qbr_metrics.py.

- **No script of its own.** value-ledger says "figures come from the customer's data or a script over it" but ships no script. I used qbr_metrics.py only because the test instruction said so; otherwise the BigQuery figures would have been hand-computed. Suggestion: move the script to core, or have value-ledger name it.
- **No month filter in the script.** Partial December had to be removed by piping `grep -v ^2026-12` into `/dev/stdin`. On the full file, `usage` compares Oct-Dec with Jul-Sep and reports −26.3% for the last quarter. That is wrong, because December is half a month.
- **Status doesn't separate measurement from attribution.** The BigQuery drop is verified in billing. That it came from our partitioning project, rather than from fewer queries, is not. I recorded "verified (spend change); attribution is our reading". Suggestion: add an attribution field.
- **No rule for a plan agreed by someone who left.** The April success plan was agreed by the CIO who has since left. I treated it as needing re-agreement and made the reset a draft. The 90-day stale rule was ambiguous: the account notes do carry a 28 November status, so the plan may count as updated.
- **The retired claim had to be logged first.** The old "%45" claim had to become an entry (D-01) before the "correction is a new entry pointing to the old one" rule could apply. That worked.
- **Deliveries without outcomes don't fit.** The Looker training and FinOps review have no measured outcome. The row format has no place for them, so I logged them as D-05, "delivery, not value".

## 3 · qbr-ebr-builder

**Used:**
- Step 1: slide 2 priorities and quotes, the speaker-note questions, slide 6.
- Step 2: the slide 3 goal table and statuses, D-01 kept out, the watermelon result on the internal page.
- Raw billing, contract summary and notes, plus six saved script runs.

- **No hybrid format.** The user asked for "EBR'a yakın". The skill offers QBR (8-10 slides) or EBR (5-7). I used the EBR structure (7 slides plus cover and appendix) and kept the commitment and late-items slides. That was a judgment call.
- **`--as-of` changes every commitment figure.** The data checks say to leave a partial month out of trends, but say nothing on `--as-of` for `commit`. I used 2026-11 (complete months only) and showed December as a separate line.

  | Reading | Consumed | Elapsed | Run rate / month | End-of-term projection |
  | --- | --- | --- | --- | --- |
  | `--as-of 2026-11` (used) | 47.8% | 66.7% | 35,066.67 | 427,266.67 |
  | `--as-of 2026-12` (partial Dec) | 50.5% | 75.0% | 28,333.33 | 387,800 |

- **Credit handling is ambiguous.** With `--credits` but without `--credits-reduce`, the script counts credits toward the commit. Whether `tutar_usd` is gross before credit is unknown, so the deck shows both 47.8% and 47.0%. The script cannot flag this; only the skill text tells the user to check.
- **Shortfall is not a script output.** The contract bills 50% of the shortfall. I computed it as script gap × 0.5 = 86,366.67, outside the script, which breaks "every figure from a script". Python float gives 86,366.66; I used half-up rounding. Suggestion: a `--shortfall-pct` option on `commit`.
- **The skill doesn't know about relationships.** It drafted a pre-read to a new CIO we have not yet met; it has no input for a relationship plan. I flagged the ordering on the internal page and step 4 fixed it.
- **Speaker notes are not covered by the shareable rule.** My first deck had speaker notes that pointed to the internal prep page and described a sales tactic ("the line that makes the rest believable"). I removed them. Suggestion: state that speaker notes are part of the customer version.
- **Approvers were clear.** The context gives approvers for credit, discount and commitment changes (Satış Direktörü, plus Google for credits). The internal page uses them.

## 4 · champion-tracker

**Used:**
- Step 1: priorities, and questions 4-5 for the listening call.
- Step 2: D-03, D-02 and D-04 as what to bring.
- Step 3: QBR date, decision K4, pre-read date, commitment figures from `script-ciktilari/03`.
- The raw champion note and account notes.

- **ICP and CRM rules missing.** Both are in the skill's context table, neither is in the context. ICP fit was judged from the GTM motion line ("orta ölçek ve kurumsal") alone and marked "olası". Lead creation and ownership rules are unknown.
- **Wait threshold missing.** The context has no waiting-period line, so I used the default 30 days. Counted from the 10 December post, that is 9 January (a Saturday), so the earliest contact is 11 January.
- **No rule on competitive sensitivity.** The ex-champion's new company (Ege Soğuk Zincir, İzmir cold chain) is in the same sector as Defne, and Defne's Manisa expansion sits in Ege's own region. They look like possible competitors. The skill keeps data from travelling, but says nothing about the conflict for the KAM who owns Defne. I recommended separating the people and keeping Defne materials away from the BDR. Suggestion: add a rule.
- **Who sends the warm-lead first message is unspecified.** I wrote it for the BDR, mentioning the KAM.
- **The personal detail was handled correctly.** The input's family detail was excluded and not repeated anywhere; the reply only says a personal detail was not used.
- **Messaging order lives in neither skill.** The first-30-days plan had to re-sequence step 3's messages (intro, then listening call, then pre-read). That only works if the agent reads both outputs.
- **Exec-to-exec touch is undefined.** The skill says to add one "if the context allows"; the context has no rule, so I left it to the user.

## 5 · renewal-negotiation

**Used:**
- Step 3: script outputs 03 and 04. I re-ran 03 and got an identical result.
- Step 2: ledger statuses (D-03 as the only result).
- Step 4: risk, the 21 January meeting and the 29 January date.
- Step 1: next-term scope, and AWS kept as a hypothesis.
- Step 3's internal page: the approval sentence.
- The raw contract summary and notes.

- **Three context sections are missing.** Ticari şartlar ve madde kütüphanesi, Fiyat listesi and Rakipler are all in the skill's table and absent from the context. Google's 1 April 2027 price-change rates are not in the package either, so the case for a price change can only be qualitative.
- **Sizing figures are hand arithmetic.** Pace comes from qbr-ebr-builder, as the skill says. But three figures are computed by hand: renewal sizing (12 × run rate = 420,800), the shortfall (86,366.67) and margin (9% × 427,266.67 ≈ 38,454). The script has no what-if renewal mode.
- **Two ladder rungs have no approver.** The context gives approval rules only for credit, discount and commitment changes. Free person-days and the Google-side effect of the shortfall have none, so both are marked "onay kuralı eksik" as the reference asks.
- **Unclear which options the context authorises.** The skill shows only options "the context authorises". The context says "taahhütlü veya taahhütsüz" and gives no term lengths. I listed 12/24/36 months and no-commit as structures without numbers, and made the note wait for Sales Director approval (item 1 of `onay-talebi.md`).
- **Calendar dates.** From the 31 March 2027 end: T-180 2 Oct, T-120 1 Dec, T-90 31 Dec, T-60 30 Jan (a Saturday; also the notice date), T-30 1 Mar. Today is T-101. The Ramazan Bayramı date (about 9-11 March) is approximate and unverified, since there was no web search.
- **The internal strategy conflicts with the notice date.** The account notes say "propose 3 years in March"; the notice date is 30 January. Both step 3's internal page and step 5 raise this as a user decision; they are consistent.
- **Over the length limit.** The internal plan has seven required parts and landed at about 650 words against the ~600 limit.
- **The plan-tense rule leaves a send-time edit.** "Never call a planned step done" forces the customer note (sent 18 January) to say the flexibility request "will be" submitted. The approval request should already have gone on 22 December by then. I added a header line asking the user to update the sentence at send time.

## Figures that differ (between steps, readings or sources)

| Figure | Values | Where | Why |
| --- | --- | --- | --- |
| BigQuery saving | "%45" (Sep QBR deck) vs −37.5% (Sep-Nov vs Jun-Aug) | Input notes vs steps 2, 3, 5 | Old claim has no method. 45.0% reproduces only as July 17,100 → November 9,400 (peak month vs latest), and that data did not exist on 15 September |
| Total spend, last quarter | −8.5% vs −26.3% | Steps 2-3 vs `usage` on the full file | Partial December |
| Commit consumed | 47.8% / 47.0% / 50.5% | Step 3 shows the first two | Credit counting unknown; `--as-of` choice |
| Time elapsed | 66.7% (as-of Nov) / 75.0% (as-of Dec) / 72.1% by calendar to 19 Dec | Script vs calendar | Script works in whole months |
| Run rate and projection | 35,066.67 and 427,266.67 vs 28,333.33 and 387,800 | Script 03 vs 05 | Partial December |
| Gap and shortfall | −172,733.33 and 86,366.67 vs −177,733.33 and 88,866.67 | Steps 3, 5 | Credits counted or not |
| Shortfall rounding | 86,366.66 vs 86,366.67 | Hand arithmetic | Float vs half-up |
| QBR attendees | Data lead + infra manager vs + new CIO | Account notes vs step-3 prompt | Step 3 followed the prompt |
| BDR earliest contact | 9 Jan vs 11 Jan | Step 4 | 30-day default lands on a Saturday |

Within the chain itself, no figure changed from one step to the next. Every step that quoted a number used the same saved script output.

## Files beyond what the skills name

- The script-output JSONs in steps 2 and 3, kept as an audit trail for "every figure from a script".
- `onay-talebi.md` in step 5, which the skill does list as an output, although the user asked only for the plan and the note.
