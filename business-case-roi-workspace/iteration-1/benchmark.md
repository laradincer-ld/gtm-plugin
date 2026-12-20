# business-case-roi, iteration 1 (20.12.2026)

Three fictional scenarios, 8 expectations each, graded by a separate agent; eval 1 blind (with and without the skill, shuffled). All arithmetic recomputed by the grader: correct in every run.

| Eval | With skill | Without skill |
| --- | --- | --- |
| tr-marmara-kargo-case | 6/8 (no payback in any case; conservative ROI -69.34%) | 5/8 (states the "Temel" package as Başlangıç; no script; headline not conservative; 6-page document, 393-word reply) |
| en-harbour-home-case | 7/8 | - |
| tr-lodos-tekstil-case | 7/8 | - |
| Total | 20/24 | 5/8 |

Failed with the skill: a stated backup cost modelled as an estimate because it might not stop; break-even figures worked by hand; the summary did not carry the open questions; no question on whether the ERP runs in the cloud. Two runs wrote their own helper scripts: one to compare three options in two currencies, one to set a GBP benefit against a $ cost.

Fixes: `roi_model.py compare` (cash cost per option, currency and year, break-even exchange rate), `margin` and `kind: revenue` with a warning, `extra_monthly_benefit_to_break_even`; SKILL.md rules on status versus stopping, feasibility questions, conditional conclusions on the rate, questions in the summary, rounding of estimates, stale prices, sizing before the proposal stage.
