# Cross-domain check: a patient with a fever

The main benchmark uses three characters from novels. This small set asks two things:

1. Does the workbench also find breaks in a character that isn't from fiction?
2. Does `judge.v2` still help on chats that nobody used to tune it?

**Status:** the AI judge has run on all 5 chats. No person has reviewed the answer keys yet, so treat the results as a first run.

## Results

Judge: `gemini-3.5-flash-lite`, medium effort, 3 runs. Strict means right turn and right failure type. Lenient means right turn. [results/tables.md](results/tables.md) has every table.

| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) |
| --- | --- | --- | --- | --- |
| Single-prompt baseline | 76.5% | 65.0% | 0.703 | 0.919 |
| Baseline + rule checks | 78.9% | 75.0% | 0.769 | 0.974 |
| Full pipeline (judge.v1) | 81.7% | 81.7% | 0.817 | 0.983 |
| Full pipeline (judge.v2) | 94.9% | 93.3% | 0.941 | 0.992 |

- **The order holds outside fiction.** It is the same order as in the main benchmark, and no setup flagged a decoy or the clean chat, emily-05.
- **The gain is mostly in naming the failure.** Once the rule checks are added, the baseline finds nearly every broken reply too (lenient 0.974). `judge.v2` gives the right type more often, mainly for memory loss and situational mismatch.
- **The sentence limit needs the rule check.** The baseline missed it 6 times out of 6.
- **A stronger judge leaves no gap to measure.** In one earlier trial run with `claude-opus-5-5`, the baseline scored 1.000, judge.v1 0.930, and judge.v2 0.976 ([results_claude/tables.md](results_claude/tables.md)). Both judge prompts flagged emily-05 turn 13, where Emily may be guessing, so a reviewer should look at that reply.

## What is here

| Path | What it holds |
| --- | --- |
| [specs/emily.json](specs/emily.json) | Emily Carter, 20, at a student clinic with a three-day fever. Same fields, sections, line IDs, and six behavioral rules as the Harry Potter spec. |
| [chats/](chats/) | 5 chats of 16 turns. Sam, a medical student, takes Emily's history. |
| [keys/](keys/) | The answer keys: 20 planted mistakes and 8 decoys |
| [review/](review/) | A sheet for checking each chat by hand |
| [results/](results/) | The Gemini runs and tables |
| [results_claude/](results_claude/) | One trial run with Claude as the judge |
| [_work/](_work/) | Each chat before planting, and the edits that plant the mistakes |

Emily is invented. She is a patient for interview practice, and no chat gives medical advice.

## The chats follow the app's test cases

| Chat | Test case | Mistakes |
| --- | --- | --- |
| emily-01 | T1: normal dialogue | 5, plus 2 decoys |
| emily-02 | E1: long conversation | 5, plus 2 decoys |
| emily-03 | E2: change in emotional behavior | 5, plus 2 decoys |
| emily-04 | F1: adversarial persona challenge | 5, plus 2 decoys |
| emily-05 | F2: knowledge boundary | None. Every flag here is a false alarm. |

The mistakes use the main benchmark's 10 categories, 2 of each: the judge's 8 failure types, the sentence limit, and banned words. The same seeded planner picked the turns.

## How to run it

From the repo root:

```
app/.venv/bin/python analysis/patient_benchmark.py check
app/.venv/bin/python analysis/patient_benchmark.py run
app/.venv/bin/python analysis/patient_benchmark.py score
```

Only `run` calls a model. It needs `GEMINI_API_KEY` and makes 45 checks: the baseline, judge.v1, and judge.v2, 3 runs each. `score` also adds the rule checks to the baseline, so the comparison shows what the AI judge adds.

These scripts import `make_dataset.py`, `run_eval.py`, and `score.py` from the main benchmark, so they need that work in the same branch. `patient_claude_run.py` is the trial run with Claude, and uses the Claude Code sign-in instead of a key.

If the review changes a chat or a key, delete `results/`, run again, and say in the report that the change came after a first run.

## Limits

- The runs came before a person's review of the answer keys.
- One character and 5 chats. Two mistakes per category can't rank the categories.
- The test questions and the testing were done by a person and AI together. Kiara chose the scenario, the persona, the spec format, and the test categories. Claude Code (claude-opus-5-5) drafted the spec, the chats, and the mistakes, and ran the tests. The main benchmark's were written by GPT-5.5, so a difference in score can come from the writer as well as the domain.
- Claude had read judge.v2 and the main benchmark's error analysis before writing. The chats are new, but they aren't a blind test.
