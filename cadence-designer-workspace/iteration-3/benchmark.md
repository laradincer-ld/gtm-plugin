# Skill Benchmark: cadence-designer

**Model**: <model-name>
**Date**: 2026-12-19T11:42:59Z
**Evals**: 1, 2, 3 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 97% ± 5% | 66% ± 6% | +0.32 |
| Time | 759.9s ± 103.5s | 747.0s ± 164.7s | +12.9s |
| Tokens | 249237 ± 10610 | 224317 ± 25196 | +24920 |
## Notes

- Fix: one summary of about 250 words, excluded accounts one line each, aim 2,500 words. Evals 1 and 2 re-run; eval 3 carried from iteration 2.
- Eval 1 13/13 (2,806 words). Eval 2 12/13: the length passed (2,609 words) but the CSV put a product-data address as recipient.
