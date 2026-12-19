# Skill Benchmark: gtm-analytics

**Model**: <model-name>
**Date**: 2026-12-19T16:13:33Z
**Evals**: 1, 2, 3 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 50% ± 9% | +0.50 |
| Time | — | — | — |
| Tokens | — | — | — |

## Notes

- Time recorded for 0 of 3 with_skill runs, 0 of 3 without_skill runs, so there is no time delta.
- Token count recorded for 0 of 3 with_skill runs, 0 of 3 without_skill runs, so there is no token count delta.
- Rounds: eval 1 with the skill was run three times. Round 1 scored 9/10 (rates in the reply had no n; the model's groupings were chosen on all rows). Round 2 scored 9/10 (rates in the reply had k/n but no reading against the base rate). Round 3, after both fixes, scored 10/10. Evals 2 and 3 (with and without the skill) and eval 1 without the skill are the round-1 runs; the changes after round 1 touch only how rates and model figures are reported.
- With the skill: 30/30 (eval 1: 10/10, eval 2: 11/11, eval 3: 9/9). Without: 15/30 (6/10, 5/11, 4/9).
- Without the skill: EUR converted at an invented 1.15 rate and USD converted into TL; firm "cut LinkedIn" verdicts with no holdout; unsourced benchmarks used as targets (12-month payback, magic number under 1); a forecast given as "1,5 milyon TL" with no decision left to the user; replies of 700 to 1,100 words.
- Graders' notes on gaps in the evals: eval 1 does not check the ranking of open deals the user asked for, and has no reference figure for the score model's test AUC.
