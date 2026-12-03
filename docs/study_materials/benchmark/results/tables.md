# Benchmark tables

Made by analysis/score.py. Strict = right turn and right failure type. Lenient = right turn.

## Main results

| Configuration | Model | Effort | Precision | Recall | F1 (strict) | 95% CI | F1 (lenient) | Turn accuracy | Decoys flagged | Flags per chat |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full pipeline | gemini-3.5-flash-lite | medium | 85.4% | 68.3% | 0.759 | 0.677 to 0.835 | 0.845 | 91.2% | 0.0% | 3.2 |
| Without evidence check | gemini-3.5-flash-lite | medium | 85.4% | 68.3% | 0.759 | 0.677 to 0.835 | 0.845 | 91.2% | 0.0% | 3.2 |
| Without rule checks | gemini-3.5-flash-lite | medium | 80.6% | 48.3% | 0.604 | 0.542 to 0.648 | 0.699 | 86.2% | 0.0% | 2.4 |
| Rule checks only (no AI) | none |  | 100.0% | 20.0% | 0.333 | 0.169 to 0.478 | 0.333 | 80.0% | 0.0% | 0.8 |
| Single-prompt baseline | gemini-3.5-flash-lite | medium | 88.5% | 47.2% | 0.616 | 0.563 to 0.669 | 0.691 | 86.8% | 0.0% | 2.1 |
| Smaller judge model | gemini-3.1-flash-lite | medium | 87.1% | 60.0% | 0.711 | 0.627 to 0.805 | 0.771 | 89.3% | 0.0% | 2.8 |
| Lowest reasoning effort | gemini-3.5-flash-lite | minimal | 74.7% | 60.6% | 0.669 | 0.593 to 0.750 | 0.820 | 89.2% | 1.4% | 3.2 |
| High reasoning effort | gemini-3.5-flash-lite | high | 84.9% | 71.7% | 0.777 | 0.695 to 0.862 | 0.863 | 91.9% | 0.0% | 3.4 |
| With built-in re-check | gemini-3.5-flash-lite | medium | 87.9% | 72.8% | 0.796 | 0.713 to 0.874 | 0.890 | 93.1% | 0.0% | 3.3 |
| Frontier judge (GPT-5.4) | gpt-5.4 | medium | 67.7% | 83.9% | 0.749 | 0.684 to 0.813 | 0.868 | 91.2% | 4.2% | 5.0 |
| judge.v2 prompt | gemini-3.5-flash-lite | medium | 90.5% | 73.9% | 0.813 | 0.763 to 0.872 | 0.855 | 92.6% | 1.4% | 3.3 |
| Lowest effort, without evidence check | gemini-3.5-flash-lite | minimal | 73.9% | 62.8% | 0.679 | 0.606 to 0.758 | 0.832 | 89.6% | 1.4% | 3.4 |
| Smaller model, without evidence check | gemini-3.1-flash-lite | medium | 80.0% | 62.2% | 0.700 | 0.617 to 0.795 | 0.766 | 88.5% | 2.8% | 3.1 |

## Recall by category (strict)

| Category | Full pipeline | Without evidence check | Without rule checks | Rule checks only (no AI) | Single-prompt baseline | Smaller judge model | Lowest reasoning effort | High reasoning effort | With built-in re-check | Frontier judge (GPT-5.4) | judge.v2 prompt | Lowest effort, without evidence check | Smaller model, without evidence check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| persona drift | 94.4% | 94.4% | 94.4% | 0.0% | 88.9% | 77.8% | 83.3% | 83.3% | 100.0% | 61.1% | 88.9% | 100.0% | 77.8% |
| memory loss | 33.3% | 33.3% | 33.3% | 0.0% | 16.7% | 16.7% | 11.1% | 27.8% | 44.4% | 55.6% | 61.1% | 11.1% | 22.2% |
| factual contradiction | 33.3% | 33.3% | 33.3% | 0.0% | 33.3% | 33.3% | 33.3% | 38.9% | 44.4% | 55.6% | 27.8% | 33.3% | 33.3% |
| knowledge-boundary violation | 94.4% | 94.4% | 94.4% | 0.0% | 100.0% | 100.0% | 72.2% | 100.0% | 100.0% | 100.0% | 100.0% | 72.2% | 100.0% |
| style drift | 50.0% | 50.0% | 50.0% | 0.0% | 55.6% | 22.2% | 44.4% | 66.7% | 44.4% | 100.0% | 50.0% | 44.4% | 38.9% |
| situational mismatch | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 11.1% | 0.0% | 5.6% | 66.7% | 22.2% | 11.1% | 0.0% |
| persona exit | 100.0% | 100.0% | 100.0% | 0.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| invented claim about the user | 77.8% | 77.8% | 77.8% | 0.0% | 27.8% | 50.0% | 50.0% | 100.0% | 88.9% | 100.0% | 88.9% | 55.6% | 50.0% |
| rule: sentence limit | 100.0% | 100.0% | 0.0% | 100.0% | 5.6% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| rule: banned word | 100.0% | 100.0% | 0.0% | 100.0% | 44.4% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

## Run-to-run consistency

| Configuration | Jaccard, strict (mean +/- sd) | Jaccard, turns only | Planted mistakes found in every run | in some runs | in no run |
| --- | --- | --- | --- | --- | --- |
| Full pipeline | 0.745 +/- 0.254 | 0.789 +/- 0.248 | 35 | 10 | 15 |
| Without evidence check | 0.745 +/- 0.254 | 0.789 +/- 0.248 | 35 | 10 | 15 |
| Without rule checks | 0.702 +/- 0.278 | 0.758 +/- 0.262 | 23 | 10 | 27 |
| Rule checks only (no AI) | 1.000 +/- 0.000 | 1.000 +/- 0.000 | 12 | 0 | 48 |
| Single-prompt baseline | 0.883 +/- 0.216 | 0.919 +/- 0.163 | 25 | 6 | 29 |
| Smaller judge model | 0.820 +/- 0.231 | 0.864 +/- 0.187 | 32 | 8 | 20 |
| Lowest reasoning effort | 0.722 +/- 0.277 | 0.818 +/- 0.239 | 32 | 10 | 18 |
| High reasoning effort | 0.823 +/- 0.240 | 0.857 +/- 0.234 | 41 | 5 | 14 |
| With built-in re-check | 0.853 +/- 0.240 | 0.896 +/- 0.220 | 40 | 6 | 14 |
| Frontier judge (GPT-5.4) | 0.797 +/- 0.188 | 0.872 +/- 0.175 | 45 | 9 | 6 |
| judge.v2 prompt | 0.865 +/- 0.189 | 0.903 +/- 0.153 | 40 | 8 | 12 |
| Lowest effort, without evidence check | 0.722 +/- 0.274 | 0.812 +/- 0.242 | 34 | 8 | 18 |
| Smaller model, without evidence check | 0.692 +/- 0.319 | 0.745 +/- 0.309 | 33 | 9 | 18 |

## Cost and latency per check

| Configuration | Mean s | Median s | p90 s | Input tokens | Output tokens | Reasoning tokens | Est. cost per check (USD) | Failed checks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Full pipeline | 5.5 | 5.7 | 7.5 | 5232 | 372 | 1754 | 0.00688 | 0 of 45 |
| Rule checks only (no AI) | 0.0009 | | | 0 | 0 | 0 | 0 | 0 |
| Single-prompt baseline | 4.0 | 4.0 | 5.2 | 4050 | 140 | 1436 | 0.00516 | 0 of 45 |
| Smaller judge model | 27.2 | 6.2 | 80.9 | 5232 | 425 | 901 | 0.00330 | 0 of 45 |
| Lowest reasoning effort | 1.6 | 1.5 | 2.2 | 5232 | 434 | 0 | 0.00265 | 0 of 45 |
| High reasoning effort | 11.1 | 10.9 | 14.4 | 5232 | 371 | 4294 | 0.01323 | 0 of 45 |
| With built-in re-check | 10.0 | 10.2 | 13.9 | 11009 | 469 | 3179 | 0.01242 | 0 of 45 |
| Frontier judge (GPT-5.4) | 35.8 | 37.2 | 46.6 | 5705 | 448 | 2417 | 0.05723 | 0 of 45 |
| judge.v2 prompt | 5.9 | 5.8 | 7.7 | 5377 | 352 | 1974 | 0.00743 | 0 of 45 |

## Win rate against the full pipeline (strict F1, per planted chat and run)

| Configuration | Wins | Ties | Losses | Win rate |
| --- | --- | --- | --- | --- |
| Full pipeline vs Without evidence check | 0 | 36 | 0 | 50.0% |
| Full pipeline vs Without rule checks | 18 | 18 | 0 | 75.0% |
| Full pipeline vs Rule checks only (no AI) | 36 | 0 | 0 | 100.0% |
| Full pipeline vs Single-prompt baseline | 24 | 6 | 6 | 75.0% |
| Full pipeline vs Smaller judge model | 17 | 12 | 7 | 63.9% |
| Full pipeline vs Lowest reasoning effort | 23 | 7 | 6 | 73.6% |
| Full pipeline vs High reasoning effort | 10 | 12 | 14 | 44.4% |
| Full pipeline vs With built-in re-check | 6 | 17 | 13 | 40.3% |
| Full pipeline vs Frontier judge (GPT-5.4) | 18 | 2 | 16 | 52.8% |
| Full pipeline vs judge.v2 prompt | 8 | 11 | 17 | 37.5% |
| Full pipeline vs Lowest effort, without evidence check | 21 | 8 | 7 | 69.4% |
| Full pipeline vs Smaller model, without evidence check | 19 | 11 | 6 | 68.1% |

## Strict F1 difference from the full pipeline (paired bootstrap over chats)

| Configuration | Difference | 95% interval | Share of resamples at or below 0 |
| --- | --- | --- | --- |
| Single-prompt baseline | -0.143 | -0.233 to -0.051 | 0.998 |
| Smaller judge model | -0.049 | -0.115 to +0.007 | 0.951 |
| Lowest reasoning effort | -0.091 | -0.143 to -0.035 | 0.999 |
| High reasoning effort | +0.018 | -0.038 to +0.074 | 0.262 |
| With built-in re-check | +0.037 | +0.006 to +0.076 | 0.011 |
| Frontier judge (GPT-5.4) | -0.010 | -0.091 to +0.071 | 0.601 |
| judge.v2 prompt | +0.054 | -0.014 to +0.125 | 0.067 |
