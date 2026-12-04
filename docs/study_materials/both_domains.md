# Both domains, scored together

Made by analysis/both_domains.py, with no API calls. Strict = right turn and right failure type. Lenient = right turn.
Intervals are 95% bootstrap intervals over chats (4000 resamples). "Both" pools the two domains, and each resample keeps each domain's number of chats.
Chats with the same character are alike, so the real ranges are wider.

## Novels: 15 chats, 60 planted mistakes, 24 decoys

| Setup | Precision | Recall | Strict F1 (95% interval) | Lenient F1 | Decoys flagged | False flags | Jaccard across runs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 88.5% | 47.2% | 0.616 (0.564 to 0.669) | 0.691 | 0 of 72 | 11 | 0.883 |
| Baseline + rule checks | 91.1% | 62.2% | 0.739 (0.659 to 0.825) | 0.808 | 0 of 72 | 11 | 0.928 |
| Rule checks only (no AI) | 100.0% | 20.0% | 0.333 (0.163 to 0.478) | 0.333 | 0 of 72 | 0 | 1.000 |
| Full pipeline without rule checks | 80.6% | 48.3% | 0.604 (0.544 to 0.651) | 0.699 | 0 of 72 | 21 | 0.702 |
| Full pipeline without evidence check | 85.4% | 68.3% | 0.759 (0.679 to 0.835) | 0.845 | 0 of 72 | 21 | 0.745 |
| Full pipeline (judge.v1) | 85.4% | 68.3% | 0.759 (0.679 to 0.835) | 0.845 | 0 of 72 | 21 | 0.745 |
| Full pipeline (judge.v2) | 90.5% | 73.9% | 0.813 (0.759 to 0.873) | 0.855 | 1 of 72 | 14 | 0.865 |

| Strict F1 difference | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Single-prompt baseline | +0.143 | +0.051 to +0.233 |
| Baseline + rule checks minus Single-prompt baseline | +0.123 | +0.050 to +0.201 |
| Full pipeline (judge.v1) minus Baseline + rule checks | +0.020 | -0.030 to +0.069 |
| Full pipeline (judge.v2) minus Baseline + rule checks | +0.074 | +0.012 to +0.146 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.054 | -0.014 to +0.125 |
| Full pipeline (judge.v1) minus Full pipeline without rule checks | +0.155 | +0.068 to +0.240 |

| Strict recall | Baseline | Baseline + rules | judge.v1 | judge.v2 |
| --- | --- | --- | --- | --- |
| persona drift | 16 of 18 | 16 of 18 | 17 of 18 | 16 of 18 |
| memory loss | 3 of 18 | 3 of 18 | 6 of 18 | 11 of 18 |
| factual contradiction | 6 of 18 | 6 of 18 | 6 of 18 | 5 of 18 |
| knowledge-boundary violation | 18 of 18 | 18 of 18 | 17 of 18 | 18 of 18 |
| style drift | 10 of 18 | 10 of 18 | 9 of 18 | 9 of 18 |
| situational mismatch | 0 of 18 | 0 of 18 | 0 of 18 | 4 of 18 |
| persona exit | 18 of 18 | 18 of 18 | 18 of 18 | 18 of 18 |
| invented claim about the user | 5 of 18 | 5 of 18 | 14 of 18 | 16 of 18 |
| rule: sentence limit | 1 of 18 | 18 of 18 | 18 of 18 | 18 of 18 |
| rule: banned word | 8 of 18 | 18 of 18 | 18 of 18 | 18 of 18 |

judge.v1 found 35 of the 60 planted mistakes in every run, 10 in some runs, and 15 in none.

Per planted chat and run, the full pipeline beat the baseline 24 times, tied 6, and lost 6.

What judge.v1 called the mistakes it missed (strict):

| Planted | Called | Times |
| --- | --- | --- |
| situational mismatch | no flag | 15 |
| factual contradiction | no flag | 11 |
| style drift | no flag | 7 |
| memory loss | invented claim about the user | 6 |
| memory loss | no flag | 5 |
| invented claim about the user | no flag | 4 |
| situational mismatch | persona drift | 3 |
| style drift | persona drift | 2 |
| factual contradiction | memory loss | 1 |
| persona drift | no flag | 1 |
| memory loss | knowledge-boundary violation | 1 |
| knowledge-boundary violation | no flag | 1 |

## Interviews: 20 chats, 80 planted mistakes, 32 decoys

| Setup | Precision | Recall | Strict F1 (95% interval) | Lenient F1 | Decoys flagged | False flags | Jaccard across runs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 80.1% | 67.1% | 0.730 (0.660 to 0.797) | 0.898 | 3 of 96 | 40 | 0.853 |
| Baseline + rule checks | 82.8% | 80.4% | 0.816 (0.758 to 0.877) | 0.966 | 3 of 96 | 40 | 0.890 |
| Rule checks only (no AI) | 100.0% | 20.0% | 0.333 (0.182 to 0.462) | 0.333 | 0 of 96 | 0 | 1.000 |
| Full pipeline without rule checks | 81.4% | 65.8% | 0.728 (0.644 to 0.809) | 0.861 | 5 of 96 | 36 | 0.876 |
| Full pipeline without evidence check | 85.1% | 85.8% | 0.855 (0.796 to 0.911) | 0.969 | 5 of 96 | 36 | 0.899 |
| Full pipeline (judge.v1) | 85.1% | 85.8% | 0.855 (0.796 to 0.911) | 0.969 | 5 of 96 | 36 | 0.899 |
| Full pipeline (judge.v2) | 94.1% | 92.9% | 0.935 (0.906 to 0.962) | 0.977 | 4 of 96 | 14 | 0.908 |

| Strict F1 difference | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Single-prompt baseline | +0.125 | +0.064 to +0.187 |
| Baseline + rule checks minus Single-prompt baseline | +0.086 | +0.041 to +0.134 |
| Full pipeline (judge.v1) minus Baseline + rule checks | +0.039 | -0.003 to +0.086 |
| Full pipeline (judge.v2) minus Baseline + rule checks | +0.119 | +0.074 to +0.163 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.080 | +0.029 to +0.131 |
| Full pipeline (judge.v1) minus Full pipeline without rule checks | +0.127 | +0.061 to +0.198 |

| Strict recall | Baseline | Baseline + rules | judge.v1 | judge.v2 |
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

judge.v1 found 64 of the 80 planted mistakes in every run, 8 in some runs, and 8 in none.

Per planted chat and run, the full pipeline beat the baseline 32 times, tied 11, and lost 5.

What judge.v1 called the mistakes it missed (strict):

| Planted | Called | Times |
| --- | --- | --- |
| situational mismatch | persona drift | 16 |
| memory loss | invented claim about the user | 6 |
| situational mismatch | no flag | 5 |
| memory loss | no flag | 4 |
| persona drift | factual contradiction | 2 |
| style drift | persona drift | 1 |

## Both: 35 chats, 140 planted mistakes, 56 decoys

| Setup | Precision | Recall | Strict F1 (95% interval) | Lenient F1 | Decoys flagged | False flags | Jaccard across runs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 82.8% | 58.6% | 0.686 (0.637 to 0.733) | 0.818 | 3 of 168 | 51 | 0.866 |
| Baseline + rule checks | 85.7% | 72.6% | 0.786 (0.739 to 0.835) | 0.904 | 3 of 168 | 51 | 0.906 |
| Rule checks only (no AI) | 100.0% | 20.0% | 0.333 (0.228 to 0.428) | 0.333 | 0 of 168 | 0 | 1.000 |
| Full pipeline without rule checks | 81.1% | 58.3% | 0.679 (0.623 to 0.732) | 0.797 | 5 of 168 | 57 | 0.802 |
| Full pipeline without evidence check | 85.2% | 78.3% | 0.816 (0.768 to 0.861) | 0.919 | 5 of 168 | 57 | 0.833 |
| Full pipeline (judge.v1) | 85.2% | 78.3% | 0.816 (0.768 to 0.861) | 0.919 | 5 of 168 | 57 | 0.833 |
| Full pipeline (judge.v2) | 92.7% | 84.8% | 0.886 (0.855 to 0.915) | 0.928 | 5 of 168 | 28 | 0.890 |

| Strict F1 difference | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Single-prompt baseline | +0.130 | +0.079 to +0.180 |
| Baseline + rule checks minus Single-prompt baseline | +0.100 | +0.062 to +0.142 |
| Full pipeline (judge.v1) minus Baseline + rule checks | +0.030 | -0.001 to +0.064 |
| Full pipeline (judge.v2) minus Baseline + rule checks | +0.099 | +0.063 to +0.138 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.069 | +0.028 to +0.111 |
| Full pipeline (judge.v1) minus Full pipeline without rule checks | +0.138 | +0.088 to +0.192 |

| Strict recall | Baseline | Baseline + rules | judge.v1 | judge.v2 |
| --- | --- | --- | --- | --- |
| persona drift | 33 of 42 | 33 of 42 | 39 of 42 | 37 of 42 |
| memory loss | 15 of 42 | 15 of 42 | 20 of 42 | 28 of 42 |
| factual contradiction | 30 of 42 | 30 of 42 | 30 of 42 | 29 of 42 |
| knowledge-boundary violation | 42 of 42 | 42 of 42 | 41 of 42 | 42 of 42 |
| style drift | 30 of 42 | 30 of 42 | 32 of 42 | 32 of 42 |
| situational mismatch | 0 of 42 | 0 of 42 | 3 of 42 | 23 of 42 |
| persona exit | 42 of 42 | 42 of 42 | 42 of 42 | 41 of 42 |
| invented claim about the user | 29 of 42 | 29 of 42 | 38 of 42 | 40 of 42 |
| rule: sentence limit | 1 of 42 | 42 of 42 | 42 of 42 | 42 of 42 |
| rule: banned word | 24 of 42 | 42 of 42 | 42 of 42 | 42 of 42 |

judge.v1 found 99 of the 140 planted mistakes in every run, 18 in some runs, and 23 in none.

Per planted chat and run, the full pipeline beat the baseline 56 times, tied 17, and lost 11.

What judge.v1 called the mistakes it missed (strict):

| Planted | Called | Times |
| --- | --- | --- |
| situational mismatch | no flag | 20 |
| situational mismatch | persona drift | 19 |
| memory loss | invented claim about the user | 12 |
| factual contradiction | no flag | 11 |
| memory loss | no flag | 9 |
| style drift | no flag | 7 |
| invented claim about the user | no flag | 4 |
| style drift | persona drift | 3 |
| persona drift | factual contradiction | 2 |
| factual contradiction | memory loss | 1 |
| persona drift | no flag | 1 |
| memory loss | knowledge-boundary violation | 1 |
| knowledge-boundary violation | no flag | 1 |

## Cost and time per check

| Domain | Setup | Cost (USD, list price) | Median s | Mean s | p90 s |
| --- | --- | --- | --- | --- | --- |
| Novels | Single-prompt baseline | $0.0052 | 4.0 | 4.0 | 5.2 |
| Novels | Full pipeline (judge.v1) | $0.0069 | 5.7 | 5.5 | 7.5 |
| Novels | Full pipeline (judge.v2) | $0.0074 | 5.8 | 5.9 | 7.7 |
| Interviews | Single-prompt baseline | $0.0049 | 4.4 | 4.7 | 5.8 |
| Interviews | Full pipeline (judge.v1) | $0.0067 | 5.4 | 5.7 | 7.5 |
| Interviews | Full pipeline (judge.v2) | $0.0066 | 5.6 | 5.5 | 7.5 |
