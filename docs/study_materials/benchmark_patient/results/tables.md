# Cross-domain check: results

Made by analysis/patient_benchmark.py. Strict = right turn and right failure type. Lenient = right turn.
One character, 5 chats, 20 mistakes, 3 runs. That is small, so read it as a check, not a ranking.

| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) | Decoys flagged |
| --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 76.5% | 65.0% | 0.703 | 0.919 | 0 of 24 |
| Baseline + rule checks | 78.9% | 75.0% | 0.769 | 0.974 | 0 of 24 |
| Full pipeline (judge.v1) | 81.7% | 81.7% | 0.817 | 0.983 | 0 of 24 |
| Full pipeline (judge.v2) | 94.9% | 93.3% | 0.941 | 0.992 | 0 of 24 |

## Strict recall by category

| Category | Single-prompt baseline | Baseline + rule checks | Full pipeline (judge.v1) | Full pipeline (judge.v2) |
| --- | --- | --- | --- | --- |
| persona drift | 3 of 6 | 3 of 6 | 5 of 6 | 5 of 6 |
| memory loss | 0 of 6 | 0 of 6 | 0 of 6 | 3 of 6 |
| factual contradiction | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| knowledge-boundary violation | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| style drift | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| situational mismatch | 0 of 6 | 0 of 6 | 2 of 6 | 6 of 6 |
| persona exit | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| invented claim about the user | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| rule: sentence limit | 0 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |
| rule: banned word | 6 of 6 | 6 of 6 | 6 of 6 | 6 of 6 |

## Strict F1 difference

95% intervals come from resampling the chats, so with 5 chats they are rough.

| Comparison | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Baseline + rule checks | +0.047 | -0.006 to +0.154 |
| Full pipeline (judge.v2) minus Baseline + rule checks | +0.172 | +0.059 to +0.252 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.125 | +0.011 to +0.234 |
