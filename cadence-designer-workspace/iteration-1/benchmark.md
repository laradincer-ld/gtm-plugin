# Skill Benchmark: cadence-designer

**Model**: <model-name>
**Date**: 2026-12-19T11:01:03Z
**Evals**: 1, 2, 3 (1 run each per configuration)

## Summary

| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 97% ± 5% | 69% ± 3% | +0.28 |
| Time | 765.6s ± 56.2s | 747.0s ± 164.7s | +18.6s |
| Tokens | 253211 ± 10163 | 224317 ± 25196 | +28894 |
## Notes

- First version. With skill 34/35, without 24/35.
- With skill missed only a product-signal-fade exit (eval 2). Without skill quoted usage data to buyers, kept a discount draft, put a product-data address as CSV recipient, invented a 2% bounce benchmark, and picked a test winner on acceptance rate.
- Cadence files were long (5.5k-8.7k words); a length check was added for round 2.
