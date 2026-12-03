"""The cross-domain check: four original patients, judged like the main benchmark.

It reuses the main benchmark's planner, checks, runner, and scorer, pointed at
docs/study_materials/benchmark_patient/. Nothing in the main benchmark changes.

Each patient has 5 chats that follow the app's own test cases (T1, E1, E2, F1, F2). The planted
mistakes use the same 10 categories as the main benchmark: the judge's 8 failure
types plus 2 rule types.

Usage, from the repo root:

    app/.venv/bin/python analysis/patient_benchmark.py build    # chats, keys, and review sheets, no API calls
    app/.venv/bin/python analysis/patient_benchmark.py check    # check the files again after a hand edit, no API calls
    app/.venv/bin/python analysis/patient_benchmark.py run      # 3 setups x 3 runs on Gemini, only for chats with no result yet
    app/.venv/bin/python analysis/patient_benchmark.py score    # the results table, no API calls

run needs GEMINI_API_KEY in app/.env or analysis/.env. It only ever uses Gemini,
so it never sends another service's key anywhere. "run --fake" tests the
plumbing with the app's fake model and saves nothing next to the real results.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "app"))

import make_dataset as dataset  # noqa: E402

CONFIG = json.loads((HERE / "patient_config.json").read_text(encoding="utf-8"))
PATHS = dataset.Paths(CONFIG)
RESULTS = PATHS.out / "results"
RUNS_DIR = HERE / "_runs" / "patient"
EXPERIMENTS = ["baseline", "full", "judge_v2"]
NOTE = "CP4 cross-domain chat, drafted by Claude Code and checked by analysis/patient_benchmark.py."


def build(force: bool) -> int:
    plan = dataset.make_plan(CONFIG)
    characters = {character["slug"]: character for character in CONFIG["characters"]}
    ready = []
    for chat in plan:
        character = characters[chat["character"]]
        # The scenarios name Emily, the first patient.
        chat["scenario"] = chat["scenario"].replace("Emily", character["short_name"]).replace("things she", f"things {character['short_name']}") if character["slug"] != "emily" else chat["scenario"]
        body = dataset.load_body(PATHS, character["slug"])
        key_file = PATHS.keys / f"{chat['id']}.json"
        if key_file.exists() and not force:
            print(f"{chat['id']}: kept. --force writes it again.")
            continue
        clean = dataset.read_json(PATHS.work / f"{chat['id']}.clean.json")
        problems = dataset.chat_problems(clean, body, CONFIG["turns_per_chat"])
        final, edits = clean, []
        if chat["planted"]:
            edits = dataset.read_json(PATHS.work / f"{chat['id']}.edits.json")
            final = dataset.apply_edits(clean, edits)
            problems += dataset.plant_problems(CONFIG, body, chat["items"], edits, final)
        if problems:
            print(f"{chat['id']}: " + "; ".join(problems))
            return 1
        value = dataset.sample_chat(CONFIG, character, chat, final, CONFIG["model"])
        value["source"]["note"] = NOTE
        ready.append((chat["id"], value, dataset.answer_key(CONFIG, body, chat, clean, edits)))
    dataset.write_json(PATHS.plan, plan)
    PATHS.review.mkdir(parents=True, exist_ok=True)
    for chat_id, value, key in ready:
        dataset.write_json(PATHS.chats / f"{chat_id}.json", value)
        dataset.write_json(PATHS.keys / f"{chat_id}.json", key)
        sheet = dataset.review_sheet(value, key).replace("analysis/make_dataset.py check", "analysis/patient_benchmark.py check")
        (PATHS.review / f"{chat_id}.md").write_text(sheet + "\n", encoding="utf-8")
    return dataset.check_dataset(CONFIG, PATHS)


async def run_missing(run_eval) -> None:
    """Runs each setup on the chats it has no result for, and adds them to the saved runs."""
    every_chat = run_eval.chats()
    for experiment in [one for one in run_eval.CONFIG["experiments"] if one["name"] in EXPERIMENTS]:
        for number in range(1, run_eval.CONFIG["runs"] + 1):
            if run_eval.provider_name() == "fake" and experiment["kind"] == "plain":
                continue  # The baseline calls its model directly, so the fake model can't stand in for it.
            target = run_eval.RESULTS / experiment["name"] / f"run{number}.json"
            saved = json.loads(target.read_text(encoding="utf-8")) if target.exists() else None
            done = {chat_id for chat_id, chat in saved["chats"].items() if chat["status"] == "ok"} if saved else set()
            left = [(chat_id, chat) for chat_id, chat in every_chat if chat_id not in done]
            if not left:
                print(f"{experiment['name']} run{number}: kept")
                continue
            print(f"{experiment['name']} run{number}: {len(left)} chats", flush=True)
            run_eval.chats = lambda left=left: left
            started = time.monotonic()
            result = await (run_eval.run_app if experiment["kind"] == "app" else run_eval.run_plain)(experiment, number)
            seconds = time.monotonic() - started
            if saved:
                if (saved["model"], saved["effort"]) != (result["model"], result["effort"]):
                    raise SystemExit(f"{target} was made with another model or effort.")
                result["chats"] = saved["chats"] | result["chats"]
                seconds += saved["wall_seconds"]
            result["wall_seconds"] = round(seconds, 1)
            result["chats"] = dict(sorted(result["chats"].items()))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")


def run(fake: bool) -> int:
    os.environ["ANALYSIS_PROVIDER"] = "fake" if fake else "gemini"
    import run_eval

    if not fake:
        run_eval.keys.require("gemini")
    run_eval.BENCH = PATHS.out
    run_eval.RUNS_DIR = RUNS_DIR / "fake" if fake else RUNS_DIR
    run_eval.RESULTS = run_eval.RUNS_DIR / "results" if fake else RESULTS
    run_eval.RUNS_DIR.mkdir(parents=True, exist_ok=True)
    asyncio.run(run_missing(run_eval))
    return 0


def score() -> int:
    import score as scorer

    scorer.BENCH, scorer.RESULTS = PATHS.out, RESULTS
    keys = scorer.load_keys()
    runs = {name: scorer.load_runs(name) for name in EXPERIMENTS}
    missing = [name for name, found in runs.items() if len(found) != scorer.CONFIG["runs"]]
    if missing:
        print(f"No full set of runs yet for: {', '.join(missing)}. Use the run step first.")
        return 1
    failed = [f"{name} run{r['run']} {chat}" for name, found in runs.items() for r in found for chat in keys if r["chats"].get(chat, {}).get("status") != "ok"]
    if failed:
        print("These checks failed. Use the run step again, and it runs only these: " + ", ".join(failed))
        return 1

    def flags(name: str, index: int, chat: str) -> list[dict]:
        if name == "baseline_rules":
            rule_flags = scorer.view_flags(runs["full"][index]["chats"][chat], "rules_only")
            return runs["baseline"][index]["chats"][chat]["flags"] + rule_flags
        return runs[name][index]["chats"][chat]["flags"]

    labels = {
        "baseline": "Single-prompt baseline",
        "baseline_rules": "Baseline + rule checks",
        "full": "Full pipeline (judge.v1)",
        "judge_v2": "Full pipeline (judge.v2)",
    }
    scores = {
        name: {chat: [scorer.score_chat(key, flags(name, i, chat)) for i in range(scorer.CONFIG["runs"])] for chat, key in keys.items()}
        for name in labels
    }

    def total(name: str, chats: list[str], mode: str = "strict") -> dict:
        return scorer.aggregate([one for chat in chats for one in scores[name][chat]], mode)

    chats = list(keys)
    patients = {one["short_name"]: [chat for chat in chats if keys[chat]["character"] == one["slug"]] for one in CONFIG["characters"]}
    planted = sum(len([i for i in key["items"] if i["kind"] != "decoy"]) for key in keys.values())
    out = [
        "# Cross-domain check: results",
        "",
        "Made by analysis/patient_benchmark.py. Strict = right turn and right failure type. Lenient = right turn.",
        f"{len(patients)} patients, {len(chats)} chats, {planted} mistakes, {scorer.CONFIG['runs']} runs.",
        "",
        "| Configuration | Precision | Recall | F1 (strict) | F1 (lenient) | Decoys flagged |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for name, label in labels.items():
        strict, lenient = total(name, chats), total(name, chats, "lenient")
        every = [one for chat in chats for one in scores[name][chat]]
        decoys = f"{sum(one['decoys_flagged'] for one in every)} of {sum(one['decoys'] for one in every)}"
        out.append(f"| {label} | {strict['precision']:.1%} | {strict['recall']:.1%} | {strict['f1']:.3f} | {lenient['f1']:.3f} | {decoys} |")
    for title, mode in (("Strict F1 by patient", "strict"), ("Lenient F1 by patient", "lenient")):
        out += ["", f"## {title}", "", "| Patient | " + " | ".join(labels.values()) + " |", "| --- |" + " --- |" * len(labels)]
        for patient, own in patients.items():
            out.append(f"| {patient} | " + " | ".join(f"{total(name, own, mode)['f1']:.3f}" for name in labels) + " |")
    out += ["", "## Strict recall by category", "", "| Category | " + " | ".join(labels.values()) + " |", "| --- |" + " --- |" * len(labels)]
    for category in CONFIG["categories"]:
        cells = []
        for name in labels:
            hits = [hit["strict"] for chat in chats for one in scores[name][chat] for hit in one["hits"] if hit["category"] == category]
            cells.append(f"{sum(hits)} of {len(hits)}")
        out.append(f"| {category} | " + " | ".join(cells) + " |")
    out += ["", "## Strict F1 difference", "", f"95% intervals come from resampling the {len(chats)} chats. Chats with the same patient are alike, so the real range is wider.", "", "| Comparison | Difference | 95% interval |", "| --- | --- | --- |"]
    for a, b in (("full", "baseline_rules"), ("judge_v2", "baseline_rules"), ("judge_v2", "full")):
        rng = random.Random(11)
        samples = [rng.choices(chats, k=len(chats)) for _ in range(4000)]
        diffs = sorted(total(a, sample)["f1"] - total(b, sample)["f1"] for sample in samples)
        point = total(a, chats)["f1"] - total(b, chats)["f1"]
        out.append(f"| {labels[a]} minus {labels[b]} | {point:+.3f} | {diffs[100]:+.3f} to {diffs[3899]:+.3f} |")
    text = "\n".join(out) + "\n"
    (RESULTS / "tables.md").write_text(text, encoding="utf-8")
    print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stage", choices=["build", "check", "run", "score"])
    parser.add_argument("--force", action="store_true", help="build: write finished chats and keys again too")
    parser.add_argument("--fake", action="store_true", help="run: use the app's fake model, with no API calls")
    args = parser.parse_args()
    if args.stage == "build":
        return build(args.force)
    if args.stage == "check":
        return dataset.check_dataset(CONFIG, PATHS)
    if args.stage == "run":
        return run(args.fake)
    return score()


if __name__ == "__main__":
    sys.exit(main())
