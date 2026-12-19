# Skill Benchmark: cadence-designer

**Model**: <model-name>
**Date**: 2026-12-19T11:42:59Z
**Evals**: 1, 2, 3 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 100% ± 0% | 66% ± 6% | +0.34 |
| Time | 716.5s ± 145.2s | 747.0s ± 164.7s | -30.5s |
| Tokens | 242682 ± 20684 | 224317 ± 25196 | +18364 |
## Notes

- Fix: the CSV identifies people by account and role with a recipient placeholder; no address from inputs goes in as recipient. Eval 2 re-run; evals 1 and 3 carried from iterations 3 and 2.
- Final: with skill 37/37, without skill 24/37.
- Two later wording changes, not re-run: the reason for leaving out a request names whether the rule is the context's or the skill's; internal notes stay out of the CSV's upload rows.
