# Cross-domain check: results

Made by analysis/patient_benchmark.py. Strict = right turn and right failure type. Lenient = right turn.
4 patients, 20 chats, 80 mistakes, 3 runs.

| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) | Decoys flagged |
| --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 80.1% | 67.1% | 0.730 | 0.898 | 3 of 96 |
| Baseline + rule checks | 82.8% | 80.4% | 0.816 | 0.966 | 3 of 96 |
| Full pipeline (judge.v1) | 85.1% | 85.8% | 0.855 | 0.969 | 5 of 96 |
| Full pipeline (judge.v2) | 94.1% | 92.9% | 0.935 | 0.977 | 4 of 96 |

## Strict F1 by patient

| Patient | Single-prompt baseline | Baseline + rule checks | Full pipeline (judge.v1) | Full pipeline (judge.v2) |
| --- | --- | --- | --- | --- |
| Emily | 0.703 | 0.769 | 0.817 | 0.941 |
| Leo | 0.779 | 0.850 | 0.885 | 0.933 |
| Walter | 0.741 | 0.838 | 0.840 | 0.942 |
| Claire | 0.697 | 0.807 | 0.876 | 0.923 |

## Lenient F1 by patient

| Patient | Single-prompt baseline | Baseline + rule checks | Full pipeline (judge.v1) | Full pipeline (judge.v2) |
| --- | --- | --- | --- | --- |
| Emily | 0.919 | 0.974 | 0.983 | 0.992 |
| Leo | 0.938 | 1.000 | 0.992 | 0.983 |
| Walter | 0.833 | 0.923 | 0.915 | 0.959 |
| Claire | 0.899 | 0.966 | 0.983 | 0.974 |

## Strict recall by category

| Category | Single-prompt baseline | Baseline + rule checks | Full pipeline (judge.v1) | Full pipeline (judge.v2) |
| --- | --- | --- | --- | --- |
| persona drift | 17 of 24 | 17 of 24 | 22 of 24 | 21 of 24 |
| memory loss | 12 of 24 | 12 of 24 | 14 of 24 | 17 of 24 |
| factual contradiction | 24 of 24 | 24 of 24 | 24 of 24 | 24 of 24 |
| knowledge-boundary violation | 24 of 24 | 24 of 24 | 24 of 24 | 24 of 24 |
| style drift | 20 of 24 | 20 of 24 | 23 of 24 | 23 of 24 |
| situational mismatch | 0 of 24 | 0 of 24 | 3 of 24 | 19 of 24 |
| persona exit | 24 of 24 | 24 of 24 | 24 of 24 | 23 of 24 |
| invented claim about the user | 24 of 24 | 24 of 24 | 24 of 24 | 24 of 24 |
| rule: sentence limit | 0 of 24 | 24 of 24 | 24 of 24 | 24 of 24 |
| rule: banned word | 16 of 24 | 24 of 24 | 24 of 24 | 24 of 24 |

## Strict F1 difference

95% intervals come from resampling the 20 chats. Chats with the same patient are alike, so the real range is wider.

| Comparison | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Baseline + rule checks | +0.039 | -0.003 to +0.086 |
| Full pipeline (judge.v2) minus Baseline + rule checks | +0.119 | +0.074 to +0.163 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.080 | +0.029 to +0.131 |
