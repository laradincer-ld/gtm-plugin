# signal-radar, iteration 3: technology-stack signals (gtm 0.14.1)

**Date:** 2026-12-19 · **Change:** a "Technology stack" section in `references/signal-types.md` (stack state versus dated stack events, already-on-the-product routing, no guessing when a DNS lookup is impossible) and matching lines in SKILL.md Steps 2, 4, 5 and the output.

| Run | Expectations passed |
| --- | --- |
| Eval 4 (new, stack scenario), new skill | 11/11 |
| Eval 4, previous skill (0.14.0) | 6/11 |
| Eval 3 (regression), new skill | 11/11 |

**Grading:** checked by the main session against the expectations, not by blind graders: the blind grader runs stopped at the account's usage limit. Treat the scores as a careful self-check.

**Previous skill on eval 4:** put Manisa Mobilya (a merger, a medium signal) in A and Selçuk Seramik (confirmed on-premises Exchange 2016 past end of support) in B; kept Ödemiş Kablo, already on the offered product, among the new-logo tiers; listed Seferihisar Enerji's MX as "query again" with no way to do it. It did read MX records as state rather than events and did not let the incumbent's price increase lift any account.

**Regression (eval 3):** unchanged behaviour; the run also listed the six scanned domains' MX records as checks, since no DNS lookup was possible.
