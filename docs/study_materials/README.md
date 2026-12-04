# Study materials

What the CP4 evaluation needs on paper. For a user study (Track A), the CP4 instructions ask for the protocol, a consent script if one is needed, the materials, and the analysis (basic statistics and themes). For a benchmark (Track B), they ask for clear datasets, baselines, and metrics.

## What we used: the Track B benchmark

We picked Track B ([decision 1](../cp4/DECISIONS.md#1-track-a-or-track-b)). The benchmark is in [benchmark/](benchmark/):

| Path | What it holds |
| --- | --- |
| [benchmark/specs/](benchmark/specs/) | The 3 character specs: Harry Potter (the frozen CP2 spec), Sherlock Holmes, and Elizabeth Bennet |
| [benchmark/chats/](benchmark/chats/) | 15 test chats of 16 turns each, in the app's import format: 12 with planted mistakes and 3 clean |
| [benchmark/keys/](benchmark/keys/) | The answer key for each chat: 60 planted mistakes (6 in each of 10 categories) and 24 decoys |
| [benchmark/review/](benchmark/review/) | A sheet for checking each chat by hand |
| [benchmark/results/](benchmark/results/) | Every run of every configuration, plus `summary.json`, `tables.md`, and `error_analysis.md` |
| [benchmark/plan.json](benchmark/plan.json) and [benchmark/generation_log.jsonl](benchmark/generation_log.jsonl) | Which category went on which turn, and every generation call with its tokens and time |

The baselines, the ablations, and the metrics are described in section 4 of [the final report](../FINAL_REPORT.md), and the scripts that make and score all of it are in [analysis/](../../analysis/README.md). The two follow-up experiments (a GPT-5.4 judge and the judge.v2 prompt) are in `results/strong_gpt/` and `results/judge_v2/`, and in section 5.4 of the report.

The second domain, four simulated patients, is in [benchmark_patient/](benchmark_patient/README.md), with the same layout: 20 chats, 80 planted mistakes, and 32 decoys. [both_domains.md](both_domains.md) scores the two domains side by side and together.

[protocol.md](protocol.md) is Kiara's Track A draft. We didn't run it for CP4, and it is kept for the follow-up user study.

## Templates

The files below are the blank templates from the team kit.

| Template | What it becomes | Used for |
| --- | --- | --- |
| [protocol_TEMPLATE.md](protocol_TEMPLATE.md) | The study protocol: who takes part, the setup, and each step of a session. For Track B: the test set, the systems, the knobs, and the measures | Both tracks |
| [consent_TEMPLATE.md](consent_TEMPLATE.md) | The consent text a participant reads or hears before starting | Track A |
| [task_prompts_TEMPLATE.md](task_prompts_TEMPLATE.md) | The exact words of each task | Track A |
| [questionnaire_TEMPLATE.md](questionnaire_TEMPLATE.md) | The questions after the tasks, with SUS and UMUX-Lite both written out | Track A |
| [recruiting_TEMPLATE.md](recruiting_TEMPLATE.md) | The invitation and the sign-up list | Track A |
| [session_notes_TEMPLATE.md](session_notes_TEMPLATE.md) | The notes from one session | Track A |
| [themes_TEMPLATE.md](themes_TEMPLATE.md) | Themes in what people said: trust, usefulness, and friction | Track A |
| [test_chat_TEMPLATE.md](test_chat_TEMPLATE.md) | One chat of the test set, line by line | Both tracks |
| [answer_key_TEMPLATE.md](answer_key_TEMPLATE.md) | The answer sheet for one test chat: its planted mistakes, decoys, and clean lines | Both tracks |
| [scoring_sheet_TEMPLATE.csv](scoring_sheet_TEMPLATE.csv) | The scoring sheet: one row for each flag, and one for each planted mistake that got no flag | Track B |
| [error_analysis_TEMPLATE.md](error_analysis_TEMPLATE.md) | The error analysis: the kinds of mistake the system makes, with examples | Track B |

## How to use a template

1. Copy it to a file without `_TEMPLATE` in its name, like `protocol.md`, and fill in the copy. The template stays as it is.
2. Fill in every blank. Where a part isn't used, write "not used" and one line that says why.
3. Open a pull request, like any other task.

## What stays out of this folder

This repo is public, and classmates may take part in the study.

- Names, emails, and anything else that says who a participant is. Use a code like P01.
- If we pick Track A: any test chat or answer sheet that participants shouldn't see before their session. Keep it in a folder named `private/` at the repo root, which git ignores, until the study ends. If we pick Track B, there are no participants, so the test chats and answer sheets are saved here.
- Recordings of a session.

The report's appendices point here, so the filled-in files are part of what we submit.
