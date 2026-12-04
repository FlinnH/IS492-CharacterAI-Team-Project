# Analysis toolkit (CP4 Track B)

Scripts for the CP4 benchmark. They live outside `app/`, so they never change the app, its prompts, or its tests. They import the app's own code (`app/workbench/`), so the benchmark runs the exact pipeline a creator uses.

| Script | What it does | Calls an API |
| --- | --- | --- |
| `make_dataset.py` | Builds the test set: character specs, test chats with planted mistakes, answer keys, and review sheets | OpenAI, for `specs`, `chats`, and `all` |
| `run_eval.py` | Runs every experiment in `eval_config.json`, 3 times each, with a fresh database per run | Gemini (or OpenAI if no Gemini key) |
| `score.py` | Scores every run against the answer keys: precision, recall, F1, bootstrap intervals, win rates, Jaccard consistency, cost, latency, and the error analysis | No |
| `figures.py` | Draws the charts in `docs/figures/` from `results/summary.json` | No |
| `patient_benchmark.py` | Builds, runs, and scores the second domain, four simulated patients ([its README](../docs/study_materials/benchmark_patient/README.md)) | Gemini, for `run` |
| `both_domains.py` | Scores the two domains side by side and together, into `docs/study_materials/both_domains.md`, and draws fig9 and fig10 | No |
| `architecture_diagram.py` | Draws `docs/figures/fig0_architecture.png`, the architecture diagram in the report | No |
| `report_to_latex.py` | Turns `docs/FINAL_REPORT.md` into `docs/report/FINAL_REPORT.tex`, and with `--pdf`, into `docs/FINAL_REPORT.pdf`, in the official ACL paper style (`docs/report/acl.sty`, from [acl-org/acl-style-files](https://github.com/acl-org/acl-style-files)) | No |
| `keys.py` | Finds the API keys without printing them | No |

## How to run it

On macOS or Linux, use `app/.venv/bin/python`. On Windows, use `app\.venv\Scripts\python`. Run from the repo root.

1. Put the keys in `app/.env` (`OPENAI_COMPATIBLE_API_KEY=` and `GEMINI_API_KEY=`) or in `analysis/.env` (`OPENAI_API_KEY=` and `GEMINI_API_KEY=`). Git ignores both.
2. Build the test set:

   ```
   app/.venv/bin/python analysis/make_dataset.py plan      # see the plan, no API calls
   app/.venv/bin/python analysis/make_dataset.py all       # specs, then chats, then check
   app/.venv/bin/python analysis/make_dataset.py check     # check again after any hand edit
   ```

   `--only holmes` makes only Holmes's chats. `--force` writes files again even when they exist. Without it, a run that stopped picks up where it left off.

3. Run the experiments. A run already saved in `results/` is kept, so a stopped run picks up where it left off:

   ```
   app/.venv/bin/python analysis/run_eval.py                    # every experiment
   app/.venv/bin/python analysis/run_eval.py full baseline      # only these
   ```

4. Score them and draw the charts:

   ```
   app/.venv/bin/python analysis/score.py
   app/.venv/bin/python analysis/figures.py
   ```

5. Build the report's LaTeX and PDF. The PDF needs [tectonic](https://tectonic-typesetting.github.io) on PATH, or its path in `TECTONIC`. Version 0.14.1 from conda-forge works on Windows.

   ```
   app/.venv/bin/python analysis/report_to_latex.py --pdf
   ```

## The test set

Everything goes to `docs/study_materials/benchmark/`:

| Path | What it holds |
| --- | --- |
| `specs/<character>.json` | Each character's spec v1, in the app's own format. Harry is a copy of the frozen CP2 spec. Holmes and Elizabeth are generated from the briefs in `dataset_config.json`. |
| `chats/<chat>.json` | Each test chat, in the app's import format (`workbench-chat.v1`), so it can also be imported in the app by hand |
| `keys/<chat>.json` | Each chat's answer key: every planted mistake and decoy, with its turn, category, spec line, quote, and the reply before planting |
| `review/<chat>.md` | A sheet for checking each chat by hand |
| `results/<experiment>/run<k>.json` | Every flag, rejected flag, and model call of every run |
| `results/summary.json`, `tables.md`, `error_analysis.md` | What `score.py` makes |
| `plan.json`, `generation_log.jsonl`, `_work/` | The planting plan, every generation call, and the clean chats before planting |

There are 3 characters with 5 chats each: 4 with planted mistakes and 1 clean. Each chat has 16 turns. A planted chat has 5 mistakes in different categories, plus 2 decoys. That gives 60 mistakes, 6 in each of 10 categories:

- the 8 judge types: persona drift, memory loss, factual contradiction, knowledge-boundary violation, style drift, situational mismatch, persona exit, and invented claim about the user
- 2 rule types: going over the sentence limit, and using a banned word

A decoy looks wrong but follows the spec, so flagging one is a false positive.

### How a chat is made

1. GPT writes a clean 16-turn chat where the character follows every spec line. It's rejected and written again if the app's rule check finds any break.
2. GPT rewrites only the planned turns, to plant one mistake on each or to make a decoy.
3. Code checks every edit with the app's own code:
   - Each quote is an exact span of the new reply, checked with `evidence.find_quote`.
   - The cited line exists in the spec.
   - The rule check fires on exactly the rule turns.

   Any problem goes back to GPT, up to 3 tries.

## The experiments

| Name | What it is |
| --- | --- |
| `full` | The app's pipeline: rule checks, `judge.v1` on Gemini 3.5 Flash-Lite at medium effort, then the evidence check |
| `baseline` | One plain prompt (`prompts/baseline.v1.md`) to the same model, with no rule checks and no evidence check |
| `alt_model` | `full` with Gemini 3.1 Flash-Lite as the judge |
| `effort_low`, `effort_high` | `full` at minimal and high reasoning effort |
| `recheck` | `full`, then the built-in re-check with no question |
| `strong_gpt` | `full` with GPT-5.4 as the judge, through the app's OpenAI-compatible connector |
| `judge_v2` | `full` with the `judge.v2.md` prompt (judge.v1 plus three sentences). The app's own default stays judge.v1 |

`score.py` also scores views of these runs that need no extra calls: without the evidence check, without the rule checks, and the rule checks alone.

## Rules

- Keys live only in `app/.env` or `analysis/.env`. Never commit one.
- Don't change `app/prompts/` once the test chats exist ([AGENTS.md](../AGENTS.md)).
- Once a chat has been judged, don't regenerate it. Fix its key by hand instead, so earlier results still match it.
- `analysis/_runs/` holds each run's SQLite database and the logs. Git ignores it.
