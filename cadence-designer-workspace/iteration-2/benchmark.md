# Skill Benchmark: cadence-designer

**Model**: <model-name>
**Date**: 2026-12-19T11:20:29Z
**Evals**: 1, 2, 3 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 97% ± 5% | 66% ± 6% | +0.32 |
| Time | 727.6s ± 131.1s | 747.0s ± 164.7s | -19.4s |
| Tokens | 242688 ± 15752 | 224317 ± 25196 | +18371 |
## Notes

- Fixes: exits without a reply (signal fades, trigger stale, someone else took it, account-level stop); a length budget for the cadence file; thread 'Re:' clarified.
- Expectations: a length check (at most 3,500 words, one-screen summary) added to evals 1 and 2; eval 3's test-plan check now requires deciding on positive replies or meetings. Baselines re-graded on the same expectations.
- With skill 36/37 (eval 2 file 3,887 words). Without skill 24/37.
