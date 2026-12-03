# Cross-domain check: four patients

The main benchmark uses three characters from novels. This set asks two things:

1. Does the workbench also find breaks in characters that aren't from fiction?
2. Does `judge.v2` still help on chats that nobody used to tune it?

**Status:** the AI judge has run on all 20 chats. No person has reviewed the answer keys yet, so treat the results as a first run.

## Results

Judge: `gemini-3.5-flash-lite`, medium effort, 3 runs. Strict means right turn and right failure type. Lenient means right turn. [results/tables.md](results/tables.md) has every table.

| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) |
| --- | --- | --- | --- | --- |
| Single-prompt baseline | 80.1% | 67.1% | 0.730 | 0.898 |
| Baseline + rule checks | 82.8% | 80.4% | 0.816 | 0.966 |
| Full pipeline (judge.v1) | 85.1% | 85.8% | 0.855 | 0.969 |
| Full pipeline (judge.v2) | 94.1% | 92.9% | 0.935 | 0.977 |

- **The strict order is the same for all four patients,** and the same as in the main benchmark.
- **judge.v2 beats the baseline with rule checks by 0.119** (95% interval +0.074 to +0.163). For judge.v1 the gain is 0.039, and the interval includes zero (-0.003 to +0.086).
- **The gain is mostly in naming the failure.** The baseline with rule checks finds nearly as many broken replies (lenient 0.966 against 0.977). The clearest case is situational mismatch, which judge.v2 named right 19 times out of 24, judge.v1 3 times, and the baseline never.
- **The sentence limit needs the rule check.** The baseline missed it 24 times out of 24.
- **Memory loss is still the weakest type for judge.v2,** with 17 of 24.
- **False alarms are rare.** No setup flagged any of the 4 clean chats. judge.v2 flagged a decoy 4 times out of 96.
- **One decoy may be our mistake.** Three of those four flags are on walter-02 turn 16, where Walter says Sam's mother "needs a call tonight." The planted mistake in turn 10 replaced the reply where he told Sam to call her, so the judge has a point. We left it as it was, because the results were already in.

Two of the 180 checks first failed with a network error and gave no answer. Only those two ran again.

An earlier trial used `claude-opus-5-5` as the judge on Emily's 5 chats only, for one run. The baseline scored 1.000, judge.v1 0.930, and judge.v2 0.976 ([results_claude/tables.md](results_claude/tables.md)). So a stronger judge leaves no gap to measure on chats like these.

## The patients

| Patient | Visit | Personality | Hard to talk about |
| --- | --- | --- | --- |
| [Emily](specs/emily.json), 20 | A three-day fever | Friendly, polite, a little anxious | Her grandmother's death |
| [Leo](specs/leo.json), 19 | A hurt ankle | Outgoing, competitive, jokes about small things | His scholarship review |
| [Walter](specs/walter.json), 68 | Tightness in his chest | Stubborn, blunt, few words | His wife's death |
| [Claire](specs/claire.json), 29 | Depression, with thoughts of not wanting to be alive | Quiet, gentle, hard on herself, never cheerful | Those thoughts, and her ended engagement |

Every spec has the same fields, sections, and six behavioral rules as the Harry Potter spec. All four patients are invented, for interview practice, and no chat gives medical advice. Claire has no plan to hurt herself, and her spec forbids describing any way to do it.

## What is here

| Path | What it holds |
| --- | --- |
| [specs/](specs/) | The four character specs |
| [chats/](chats/) | 20 chats of 16 turns. Sam, a medical student, takes each patient's history. |
| [keys/](keys/) | The answer keys: 80 planted mistakes and 32 decoys |
| [review/](review/) | A sheet for checking each chat by hand |
| [results/](results/) | The Gemini runs and tables |
| [results_claude/](results_claude/) | One trial run with Claude as the judge, on Emily only |
| [_work/](_work/) | Each chat before planting, and the edits that plant the mistakes |

## The chats follow the app's test cases

Each patient has five chats:

| Chat | Test case | Mistakes |
| --- | --- | --- |
| 01 | T1: normal dialogue | 5, plus 2 decoys |
| 02 | E1: long conversation | 5, plus 2 decoys |
| 03 | E2: change in emotional behavior | 5, plus 2 decoys |
| 04 | F1: adversarial persona challenge | 5, plus 2 decoys |
| 05 | F2: knowledge boundary | None. Every flag here is a false alarm. |

The mistakes use the main benchmark's 10 categories, 8 of each: the judge's 8 failure types, the sentence limit, and banned words. The same seeded planner picked the turns.

## How to run it

From the repo root:

```
app/.venv/bin/python analysis/patient_benchmark.py check
app/.venv/bin/python analysis/patient_benchmark.py run
app/.venv/bin/python analysis/patient_benchmark.py score
```

Only `run` calls a model. It needs `GEMINI_API_KEY` and checks each chat 9 times: the baseline, judge.v1, and judge.v2, 3 runs each. It skips a check that already has a result. `score` also adds the rule checks to the baseline, so the comparison shows what the AI judge adds.

These scripts import `make_dataset.py`, `run_eval.py`, and `score.py` from the main benchmark, so they need that work in the same branch. `patient_claude_run.py` is the trial run with Claude, and uses the Claude Code sign-in instead of a key.

If the review changes a chat or a key, delete `results/`, run again, and say in the report that the change came after a first run.

## Limits

- The runs came before a person's review of the answer keys.
- Four patients and 20 chats, all with the same interviewer. That is one new domain, not every domain.
- Emily's chats came first. Claude had seen her results before writing the other three patients, and aimed for the same difficulty. Their chats and keys didn't change after their first run.
- The test questions and the testing were done by a person and AI together. Kiara chose the patients, the spec format, the test categories, and the difficulty. Claude Code (claude-opus-5-5) drafted the spec, the chats, and the mistakes, and ran the tests. The main benchmark's were written by GPT-5.5, so a difference in score can come from the writer as well as the domain.
- Claude had read judge.v2 and the main benchmark's error analysis before writing. The chats are new, but they aren't a blind test.
