# company-context-builder · iteration 4 (regression after trimming)

Date: 2026-10-31. SKILL.md went from 3,122 to 2,668 words: the per-fact extraction rules moved to `references/extraction-rules.md`, a short summary stays in Step 3, and Refresh points to the new file.

Regression check, with the trimmed skill only, against the same assertions as iteration 3 (96% with skill there):

| Eval | Result |
| --- | --- |
| 1 · tr-new-job-nirengi-build | 13/13 |
| 4 · tr-refresh-kiyibulut | 13/13 |

Evals 2 (Pusula, public materials) and 3 (tool stack) were not re-run; the trimmed part does not touch the tool-stack mode, and eval 2 uses the same extraction rules as eval 1.
