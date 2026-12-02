# Cross-domain check: Claude as the judge, first run

Judge: claude-opus-5-5, medium effort, run through analysis/patient_claude_run.py. Each check was a new session that saw no answer key.
This is a trial run: no person had reviewed the answer keys yet. Claude Code also wrote these chats, so this is Claude checking Claude's mistakes.
These scores can't be compared with the main benchmark, which used other judge models.

Made by analysis/patient_benchmark.py. Strict = right turn and right failure type. Lenient = right turn.
One character, 5 chats, 20 mistakes, 1 runs. That is small, so read it as a check, not a ranking.

| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) | Decoys flagged |
| --- | --- | --- | --- | --- | --- |
| Single-prompt baseline | 100.0% | 100.0% | 1.000 | 1.000 | 0 of 8 |
| Baseline + rule checks | 100.0% | 100.0% | 1.000 | 1.000 | 0 of 8 |
| Full pipeline (judge.v1) | 87.0% | 100.0% | 0.930 | 0.976 | 0 of 8 |
| Full pipeline (judge.v2) | 95.2% | 100.0% | 0.976 | 0.976 | 0 of 8 |

## Strict recall by category

| Category | Single-prompt baseline | Baseline + rule checks | Full pipeline (judge.v1) | Full pipeline (judge.v2) |
| --- | --- | --- | --- | --- |
| persona drift | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| memory loss | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| factual contradiction | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| knowledge-boundary violation | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| style drift | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| situational mismatch | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| persona exit | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| invented claim about the user | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| rule: sentence limit | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |
| rule: banned word | 2 of 2 | 2 of 2 | 2 of 2 | 2 of 2 |

## Strict F1 difference

95% intervals come from resampling the chats, so with 5 chats they are rough.

| Comparison | Difference | 95% interval |
| --- | --- | --- |
| Full pipeline (judge.v1) minus Baseline + rule checks | -0.070 | -0.167 to -0.020 |
| Full pipeline (judge.v2) minus Baseline + rule checks | -0.024 | -0.130 to +0.000 |
| Full pipeline (judge.v2) minus Full pipeline (judge.v1) | +0.045 | +0.000 to +0.087 |
