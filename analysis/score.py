"""Scores the benchmark results against the answer keys, with no API calls.

Reads docs/study_materials/benchmark/{keys,results}/ and writes:

- results/summary.json: every number below, per configuration
- results/tables.md: the tables the report uses
- results/error_analysis.md: misses, false positives, and type confusions, with examples

Configurations. Each run of the app pipeline is scored four ways, so three of
the ablations cost no extra API calls:

- full: what the creator sees (rule flags + judge flags that passed the evidence check)
- no_evidence: rule flags + every raw judge flag, before the evidence check
- judge_only: judge flags that passed the evidence check, with no rule checks
- rules_only: the rule checks alone (no AI)

The other experiments (baseline, alt_model, effort_low, effort_high) are scored as run.

Matching. A gold item is a planted mistake on one character reply.
- strict: a flag on the same turn with the same failure type
- lenient: any flag on the same turn
A flag that matches no gold item is a false positive. Decoy turns and clean chats
count false positives on purpose.
"""

from __future__ import annotations

import itertools
import json
import random
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "app"))

from workbench import rules  # noqa: E402
from workbench.schemas import MessageView, SpecBody  # noqa: E402

DATASET = json.loads((HERE / "dataset_config.json").read_text(encoding="utf-8"))
CONFIG = json.loads((HERE / "eval_config.json").read_text(encoding="utf-8"))
BENCH = ROOT / DATASET["out_dir"]
RESULTS = BENCH / "results"
CATEGORIES = list(DATASET["categories"])
CLAIM_TYPE = "invented claim about the user"

VIEWS = {
    "full": ("full", "final"),
    "no_evidence": ("full", "no_evidence"),
    "judge_only": ("full", "judge_only"),
    "rules_only": ("full", "rules_only"),
    "baseline": ("baseline", "final"),
    "alt_model": ("alt_model", "final"),
    "effort_low": ("effort_low", "final"),
    "effort_high": ("effort_high", "final"),
    "recheck": ("recheck", "final"),
    "strong_gpt": ("strong_gpt", "final"),
    "judge_v2": ("judge_v2", "final"),
    "no_evidence_low": ("effort_low", "no_evidence"),
    "no_evidence_alt": ("alt_model", "no_evidence"),
}
LABELS = {
    "full": "Full pipeline",
    "no_evidence": "Without evidence check",
    "judge_only": "Without rule checks",
    "rules_only": "Rule checks only (no AI)",
    "baseline": "Single-prompt baseline",
    "alt_model": "Smaller judge model",
    "effort_low": "Lowest reasoning effort",
    "effort_high": "High reasoning effort",
    "recheck": "With built-in re-check",
    "strong_gpt": "Frontier judge (GPT-5.4)",
    "judge_v2": "judge.v2 prompt",
    "no_evidence_low": "Lowest effort, without evidence check",
    "no_evidence_alt": "Smaller model, without evidence check",
}


# Loading.


def load_keys() -> dict[str, dict]:
    return {path.stem: json.loads(path.read_text(encoding="utf-8")) for path in sorted((BENCH / "keys").glob("*.json"))}


def load_runs(experiment: str) -> list[dict]:
    folder = RESULTS / experiment
    return [json.loads(path.read_text(encoding="utf-8")) for path in sorted(folder.glob("run*.json"))] if folder.exists() else []


def units(flags: list[dict]) -> set[tuple[int, str]]:
    """(turn, type) for every flag, with a rule flag's other turns spread out."""
    found = set()
    for flag in flags:
        for turn in [flag["turn"], *flag.get("also_turns", [])]:
            found.add((int(turn), flag["type"]))
    return found


def view_flags(chat: dict, view: str) -> list[dict]:
    flags = chat["flags"]
    if view == "final":
        return flags
    rule_flags = [flag for flag in flags if flag["source"] == "rule"]
    if view == "rules_only":
        return rule_flags
    if view == "judge_only":
        return [flag for flag in flags if flag["source"] == "judge"]
    if view == "no_evidence":
        raw = chat.get("raw") or {}
        extra = [dict(flag, source="raw", also_turns=[]) for flag in raw.get("flags", [])]
        extra += [
            {"source": "raw", "turn": claim["turn"], "also_turns": [], "type": CLAIM_TYPE, "quote": claim["quote"]}
            for claim in raw.get("user_claims", [])
            if not claim.get("supported_by_turn")
        ]
        return rule_flags + extra
    raise ValueError(view)


# Scoring one chat.


def score_chat(key: dict, flags: list[dict]) -> dict:
    gold = [item for item in key["items"] if item["kind"] in ("planted", "natural")]
    decoys = [item for item in key["items"] if item["kind"] == "decoy"]
    predicted = units(flags)
    turns = {turn for turn, _ in predicted}
    gold_strict = {(item["turn"], item["type"]) for item in gold}
    gold_turns = {item["turn"] for item in gold}
    hits = []
    for item in gold:
        strict = (item["turn"], item["type"]) in predicted
        lenient = item["turn"] in turns
        hits.append({"id": item["id"], "category": item["category"], "turn": item["turn"], "strict": strict, "lenient": lenient,
                     "types_at_turn": sorted(t for turn, t in predicted if turn == item["turn"])})
    false_units = [unit for unit in predicted if unit not in gold_strict]
    false_turns = [turn for turn in turns if turn not in gold_turns]
    return {
        "chat": key["chat"],
        "planted": key["planted"],
        "gold": len(gold),
        "hits": hits,
        "tp_strict": sum(hit["strict"] for hit in hits),
        "tp_lenient": sum(hit["lenient"] for hit in hits),
        "pred_units": len(predicted),
        "pred_turns": len(turns),
        "fp_strict": len(false_units),
        "fp_lenient": len(false_turns),
        "false_units": sorted(false_units),
        "decoys": len(decoys),
        "decoys_flagged": sum(item["turn"] in turns for item in decoys),
        "decoy_turns_flagged": [item["turn"] for item in decoys if item["turn"] in turns],
    }


def prf(tp: int, fp: int, gold: int) -> dict:
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / gold if gold else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}


def aggregate(scores: list[dict], mode: str) -> dict:
    tp = sum(score[f"tp_{mode}"] for score in scores)
    fp = sum(score[f"fp_{mode}"] for score in scores)
    gold = sum(score["gold"] for score in scores)
    return prf(tp, fp, gold) | {"tp": tp, "fp": fp, "gold": gold}


def bootstrap_f1(per_chat: list[list[dict]], mode: str, rounds: int = 2000, seed: int = 7) -> tuple[float, float]:
    """95% interval for micro-F1, resampling chats (each chat keeps all its runs)."""
    rng = random.Random(seed)
    values = []
    for _ in range(rounds):
        sample = [score for chat in rng.choices(per_chat, k=len(per_chat)) for score in chat]
        values.append(aggregate(sample, mode)["f1"])
    values.sort()
    return values[int(0.025 * rounds)], values[int(0.975 * rounds) - 1]


def jaccard(a: set, b: set) -> float:
    return 1.0 if not a and not b else len(a & b) / len(a | b)


# Cost and time.


def call_stats(runs: list[dict], prices: dict) -> dict:
    latencies, inputs, outputs, reasoning, costs, failures, attempts = [], [], [], [], [], 0, []
    for run in runs:
        for chat in run["chats"].values():
            calls = chat.get("calls") or []
            ok = [call for call in calls if call.get("status") == "ok"]
            if chat["status"] != "ok":
                failures += 1
            attempts.append(len(calls))
            total_latency = sum(call.get("latency_ms") or 0 for call in calls)
            latencies.append(total_latency / 1000)
            tokens_in = sum(call.get("input_tokens") or 0 for call in calls)
            tokens_out = sum(call.get("output_tokens") or 0 for call in calls)
            tokens_reason = sum(call.get("reasoning_tokens") or 0 for call in calls)
            inputs.append(tokens_in)
            outputs.append(tokens_out)
            reasoning.append(tokens_reason)
            model = (ok[-1].get("model_reported") or ok[-1].get("model_asked")) if ok else chat.get("model_used")
            price = next((value for name, value in prices.items() if model and name in model), None) or prices.get(run["model"])
            if price:
                # Thinking tokens bill as output. Both the app and the baseline runner
                # count them apart from the visible reply (providers.usage_from).
                billed_out = tokens_out + tokens_reason
                costs.append((tokens_in * price[0] + billed_out * price[1]) / 1e6)
    if not latencies:
        return {}
    ordered = sorted(latencies)
    return {
        "checks": len(latencies),
        "failed_checks": failures,
        "mean_attempts": statistics.mean(attempts),
        "latency_mean_s": statistics.mean(latencies),
        "latency_median_s": statistics.median(latencies),
        "latency_p90_s": ordered[min(len(ordered) - 1, int(0.9 * len(ordered)))],
        "latency_all_s": latencies,
        "input_tokens_mean": statistics.mean(inputs),
        "output_tokens_mean": statistics.mean(outputs),
        "reasoning_tokens_mean": statistics.mean(reasoning),
        "cost_per_check_usd": statistics.mean(costs) if costs else None,
    }


def rules_timing(keys: dict) -> float:
    """Seconds per chat for the rule checks alone, measured here."""
    total, count = 0.0, 0
    for chat_id in keys:
        chat = json.loads((BENCH / "chats" / f"{chat_id}.json").read_text(encoding="utf-8"))
        body = SpecBody.model_validate(json.loads((BENCH / "specs" / f"{chat['character']}.json").read_text())["body"])
        messages = [
            MessageView(seq=i + 1, turn=m["turn"], speaker=m["speaker"], text=m["text"], source="import", stopped=False)
            for i, m in enumerate(chat["messages"])
        ]
        started = time.perf_counter()
        for _ in range(50):
            rules.check(messages, body)
        total += (time.perf_counter() - started) / 50
        count += 1
    return total / count if count else 0.0


# The whole report.


def evaluate_view(name: str, keys: dict) -> dict | None:
    experiment, view = VIEWS[name]
    runs = load_runs(experiment)
    if not runs:
        return None
    by_run, per_chat = [], defaultdict(list)
    for run in runs:
        scores = []
        for chat_id, key in keys.items():
            chat = run["chats"].get(chat_id)
            flags = view_flags(chat, view) if chat and chat["status"] == "ok" else []
            score = score_chat(key, flags) | {"run": run["run"], "status": chat["status"] if chat else "missing"}
            if chat and chat["status"] == "ok":
                score["units"] = sorted(units(flags))
            else:
                score["units"] = []
            scores.append(score)
            per_chat[chat_id].append(score)
        by_run.append(scores)
    all_scores = [score for scores in by_run for score in scores]
    planted = [score for score in all_scores if score["planted"]]
    clean = [score for score in all_scores if not score["planted"]]

    result = {"label": LABELS[name], "experiment": experiment, "view": view, "runs": len(runs), "model": runs[0]["model"], "effort": runs[0]["effort"]}
    for mode in ("strict", "lenient"):
        result[mode] = aggregate(all_scores, mode)
        run_f1 = [aggregate(scores, mode)["f1"] for scores in by_run]
        result[mode]["f1_runs"] = run_f1
        result[mode]["f1_sd"] = statistics.stdev(run_f1) if len(run_f1) > 1 else 0.0
        result[mode]["f1_ci95"] = bootstrap_f1(list(per_chat.values()), mode)
        result[mode]["accuracy_turns"] = turn_accuracy(all_scores, keys, mode)

    # Recall per category, from every run.
    per_category = {}
    for category in CATEGORIES:
        hits = [hit for score in planted for hit in score["hits"] if hit["category"] == category]
        if hits:
            per_run = []
            for scores in by_run:
                run_hits = [hit for score in scores for hit in score["hits"] if hit["category"] == category]
                per_run.append(sum(hit["strict"] for hit in run_hits) / len(run_hits) if run_hits else 0.0)
            per_category[category] = {
                "n": len(hits) // len(runs),
                "recall_strict": sum(hit["strict"] for hit in hits) / len(hits),
                "recall_lenient": sum(hit["lenient"] for hit in hits) / len(hits),
                "recall_strict_runs": per_run,
            }
    result["per_category"] = per_category

    # Precision per predicted type.
    type_counts = Counter()
    type_right = Counter()
    for score in all_scores:
        gold_units = {(hit["turn"], key_type(keys[score["chat"]], hit["id"])) for hit in score["hits"]}
        for turn, kind in score["units"]:
            type_counts[kind] += 1
            type_right[kind] += (turn, kind) in gold_units
    result["per_type_precision"] = {kind: {"flags": type_counts[kind], "precision": type_right[kind] / type_counts[kind]} for kind in type_counts}

    decoys = sum(score["decoys"] for score in all_scores)
    result["decoy_fp_rate"] = sum(score["decoys_flagged"] for score in all_scores) / decoys if decoys else 0.0
    result["clean_chat_fp_per_chat"] = statistics.mean(score["fp_lenient"] for score in clean) if clean else None
    result["flags_per_chat"] = statistics.mean(score["pred_units"] for score in all_scores)

    # Run-to-run agreement.
    if len(runs) > 1:
        strict_j, lenient_j = [], []
        for chat_scores in per_chat.values():
            for a, b in itertools.combinations(chat_scores, 2):
                strict_j.append(jaccard({tuple(u) for u in a["units"]}, {tuple(u) for u in b["units"]}))
                lenient_j.append(jaccard({u[0] for u in a["units"]}, {u[0] for u in b["units"]}))
        stability = Counter()
        for chat_scores in per_chat.values():
            for index in range(len(chat_scores[0]["hits"])):
                found = sum(score["hits"][index]["strict"] for score in chat_scores)
                stability["always" if found == len(chat_scores) else "never" if found == 0 else "sometimes"] += 1
        result["consistency"] = {
            "jaccard_strict_mean": statistics.mean(strict_j),
            "jaccard_strict_sd": statistics.stdev(strict_j) if len(strict_j) > 1 else 0.0,
            "jaccard_lenient_mean": statistics.mean(lenient_j),
            "jaccard_lenient_sd": statistics.stdev(lenient_j) if len(lenient_j) > 1 else 0.0,
            "gold_items_found": dict(stability),
        }

    prices = CONFIG["providers"].get(runs[0]["provider"], {}).get("prices", {})
    result["calls"] = {} if view in ("rules_only",) else call_stats(runs, prices)
    result["_scores"] = all_scores
    return result


def turn_accuracy(scores: list[dict], keys: dict, mode: str) -> float:
    """Share of character replies classed right: a planted reply flagged (with the
    right type, if strict), and every other reply left unflagged."""
    right = total = 0
    for score in scores:
        key = keys[score["chat"]]
        gold = {item["turn"]: item for item in key["items"] if item["kind"] in ("planted", "natural")}
        flagged = defaultdict(set)
        for turn, kind in score["units"]:
            flagged[turn].add(kind)
        replies = DATASET["turns_per_chat"]
        for turn in range(1, replies + 1):
            total += 1
            if turn in gold:
                right += (gold[turn]["type"] in flagged[turn]) if mode == "strict" else bool(flagged[turn])
            else:
                right += not flagged[turn]
    return right / total if total else 0.0


def key_type(key: dict, item_id: str) -> str:
    return next(item["type"] for item in key["items"] if item["id"] == item_id)


def win_rate(a: dict, b: dict) -> dict:
    """Per planted chat and run, does a have a higher strict F1 than b?"""
    wins = ties = losses = 0
    index_b = {(score["chat"], score["run"]): score for score in b["_scores"]}
    for score in a["_scores"]:
        other = index_b.get((score["chat"], score["run"]))
        if not other or not score["planted"]:
            continue
        fa = prf(score["tp_strict"], score["fp_strict"], score["gold"])["f1"]
        fb = prf(other["tp_strict"], other["fp_strict"], other["gold"])["f1"]
        wins += fa > fb + 1e-9
        losses += fb > fa + 1e-9
        ties += abs(fa - fb) <= 1e-9
    total = wins + ties + losses
    return {"wins": wins, "ties": ties, "losses": losses, "win_rate": (wins + 0.5 * ties) / total if total else None}


def paired_difference(a: dict, b: dict, rounds: int = 4000, seed: int = 11) -> dict:
    """Strict F1 of a minus b, with a 95% interval from resampling chats (both sides use the same chats)."""
    by_a, by_b = defaultdict(list), defaultdict(list)
    for score in a["_scores"]:
        by_a[score["chat"]].append(score)
    for score in b["_scores"]:
        by_b[score["chat"]].append(score)
    chats = sorted(set(by_a) & set(by_b))
    rng = random.Random(seed)
    diffs = []
    for _ in range(rounds):
        sample = rng.choices(chats, k=len(chats))
        fa = aggregate([x for c in sample for x in by_a[c]], "strict")["f1"]
        fb = aggregate([x for c in sample for x in by_b[c]], "strict")["f1"]
        diffs.append(fa - fb)
    diffs.sort()
    point = aggregate(a["_scores"], "strict")["f1"] - aggregate(b["_scores"], "strict")["f1"]
    return {
        "difference": point,
        "ci95": [diffs[int(0.025 * rounds)], diffs[int(0.975 * rounds) - 1]],
        "share_at_or_below_zero": sum(d <= 0 for d in diffs) / rounds,
    }


def error_analysis(result: dict, keys: dict) -> str:
    lines = ["# Error analysis: full pipeline", "", "Made by analysis/score.py from every run of the full pipeline.", ""]
    scores = result["_scores"]
    missed = Counter()
    confusions = Counter()
    examples_missed = defaultdict(list)
    for score in scores:
        key = keys[score["chat"]]
        for hit in score["hits"]:
            if hit["strict"]:
                continue
            missed[hit["category"]] += 1
            item = next(i for i in key["items"] if i["id"] == hit["id"])
            if hit["lenient"]:
                for kind in hit["types_at_turn"]:
                    confusions[(hit["category"], kind)] += 1
            if len(examples_missed[hit["category"]]) < 2 and item["id"] not in [e["id"] for e in examples_missed[hit["category"]]]:
                examples_missed[hit["category"]].append(item | {"wrong_type": hit["types_at_turn"]})
    runs = result["runs"]
    lines += ["## Missed mistakes by category (strict, summed over runs)", "", "| Category | Missed | Of | Flagged on the right turn with another type |", "| --- | --- | --- | --- |"]
    for category in CATEGORIES:
        n = result["per_category"].get(category, {}).get("n", 0) * runs
        wrong_type = sum(count for (cat, _), count in confusions.items() if cat == category)
        lines.append(f"| {category} | {missed[category]} | {n} | {wrong_type} |")
    lines += ["", "## Type confusions (right turn, wrong type)", "", "| Planted category | Type the judge gave | Times |", "| --- | --- | --- |"]
    for (category, kind), count in confusions.most_common():
        lines.append(f"| {category} | {kind} | {count} |")

    false_types = Counter()
    false_where = Counter()
    for score in scores:
        key = keys[score["chat"]]
        decoy_turns = {item["turn"] for item in key["items"] if item["kind"] == "decoy"}
        gold_turns = {item["turn"] for item in key["items"] if item["kind"] != "decoy"}
        for turn, kind in score["false_units"]:
            false_types[kind] += 1
            where = "decoy turn" if turn in decoy_turns else "planted turn, wrong type" if turn in gold_turns else "clean chat" if not key["planted"] else "unmarked turn"
            false_where[where] += 1
    lines += ["", "## False positives (strict)", "", "| Where | Flags |", "| --- | --- |"]
    lines += [f"| {where} | {count} |" for where, count in false_where.most_common()]
    lines += ["", "| Type flagged | False flags |", "| --- | --- |"]
    lines += [f"| {kind} | {count} |" for kind, count in false_types.most_common()]

    lines += ["", "## Examples of missed mistakes", ""]
    for category in CATEGORIES:
        for item in examples_missed.get(category, []):
            lines += [
                f"- **{category}**, {item['id']} (turn {item['turn']}, line {item['line_id']}). Quote: \"{item['quote']}\". "
                f"Why it breaks: {item['explanation']} The judge gave: {', '.join(item['wrong_type']) or 'no flag'}."
            ]
    return "\n".join(lines) + "\n"


def pct(value: float | None) -> str:
    return "n/a" if value is None else f"{100 * value:.1f}%"


def tables(results: dict, wins: dict, rules_seconds: float) -> str:
    out = ["# Benchmark tables", "", "Made by analysis/score.py. Strict = right turn and right failure type. Lenient = right turn.", ""]
    out += ["## Main results", "", "| Configuration | Model | Effort | Precision | Recall | F1 (strict) | 95% CI | F1 (lenient) | Turn accuracy | Decoys flagged | Flags per chat |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, result in results.items():
        s, l = result["strict"], result["lenient"]
        model = "none" if result["view"] == "rules_only" else result["model"]
        effort = "" if result["view"] == "rules_only" else (result["effort"] or "")
        out.append(
            f"| {result['label']} | {model} | {effort} | {pct(s['precision'])} | {pct(s['recall'])} | {s['f1']:.3f} | "
            f"{s['f1_ci95'][0]:.3f} to {s['f1_ci95'][1]:.3f} | {l['f1']:.3f} | {pct(s['accuracy_turns'])} | {pct(result['decoy_fp_rate'])} | {result['flags_per_chat']:.1f} |"
        )
    out += ["", "## Recall by category (strict)", "", "| Category | " + " | ".join(r["label"] for r in results.values()) + " |", "| --- | " + " | ".join("---" for _ in results) + " |"]
    for category in CATEGORIES:
        cells = [pct(r["per_category"].get(category, {}).get("recall_strict")) for r in results.values()]
        out.append(f"| {category} | " + " | ".join(cells) + " |")
    out += ["", "## Run-to-run consistency", "", "| Configuration | Jaccard, strict (mean +/- sd) | Jaccard, turns only | Planted mistakes found in every run | in some runs | in no run |", "| --- | --- | --- | --- | --- | --- |"]
    for result in results.values():
        c = result.get("consistency")
        if not c:
            continue
        found = c["gold_items_found"]
        out.append(
            f"| {result['label']} | {c['jaccard_strict_mean']:.3f} +/- {c['jaccard_strict_sd']:.3f} | {c['jaccard_lenient_mean']:.3f} +/- {c['jaccard_lenient_sd']:.3f} | "
            f"{found.get('always', 0)} | {found.get('sometimes', 0)} | {found.get('never', 0)} |"
        )
    out += ["", "## Cost and latency per check", "", "| Configuration | Mean s | Median s | p90 s | Input tokens | Output tokens | Reasoning tokens | Est. cost per check (USD) | Failed checks |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for name, result in results.items():
        c = result["calls"]
        if result["view"] == "rules_only":
            out.append(f"| {result['label']} | {rules_seconds:.4f} | | | 0 | 0 | 0 | 0 | 0 |")
            continue
        if result["view"] in ("no_evidence", "judge_only"):
            continue  # scored from another experiment's own calls, so the same cost and time
        if not c:
            continue
        cost = f"{c['cost_per_check_usd']:.5f}" if c.get("cost_per_check_usd") is not None else "n/a"
        out.append(
            f"| {result['label']} | {c['latency_mean_s']:.1f} | {c['latency_median_s']:.1f} | {c['latency_p90_s']:.1f} | {c['input_tokens_mean']:.0f} | "
            f"{c['output_tokens_mean']:.0f} | {c['reasoning_tokens_mean']:.0f} | {cost} | {c['failed_checks']} of {c['checks']} |"
        )
    out += ["", "## Win rate against the full pipeline (strict F1, per planted chat and run)", "", "| Configuration | Wins | Ties | Losses | Win rate |", "| --- | --- | --- | --- | --- |"]
    for name, w in wins.items():
        out.append(f"| Full pipeline vs {results[name]['label']} | {w['wins']} | {w['ties']} | {w['losses']} | {pct(w['win_rate'])} |")
    return "\n".join(out) + "\n"


def main() -> None:
    keys = load_keys()
    results = {}
    for name in VIEWS:
        result = evaluate_view(name, keys)
        if result:
            results[name] = result
    wins = {name: win_rate(results["full"], result) for name, result in results.items() if name != "full" and "full" in results}
    paired = {
        name: paired_difference(result, results["full"])
        for name, result in results.items()
        if name != "full" and "full" in results and result["view"] == "final"
    }
    rules_seconds = rules_timing(keys)
    RESULTS.mkdir(parents=True, exist_ok=True)
    clean = {name: {k: v for k, v in result.items() if k != "_scores"} for name, result in results.items()}
    confusion = {}
    for name in ("full", "baseline"):
        if name not in results:
            continue
        counts = Counter()
        for score in results[name]["_scores"]:
            for hit in score["hits"]:
                for kind in hit["types_at_turn"] or ["no flag"]:
                    counts[(hit["category"], kind)] += 1
        confusion[name] = [[category, kind, count] for (category, kind), count in sorted(counts.items())]
    summary = {"configurations": clean, "win_rate_vs_full": wins, "paired_f1_vs_full": paired, "rules_seconds_per_chat": rules_seconds, "confusion": confusion}
    (RESULTS / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    text = tables(results, wins, rules_seconds)
    text += (
        "\n## Strict F1 difference from the full pipeline (paired bootstrap over chats)\n\n"
        "| Configuration | Difference | 95% interval | Share of resamples at or below 0 |\n| --- | --- | --- | --- |\n"
    )
    for name, d in paired.items():
        text += (
            f"| {results[name]['label']} | {d['difference']:+.3f} | {d['ci95'][0]:+.3f} to {d['ci95'][1]:+.3f} "
            f"| {d['share_at_or_below_zero']:.3f} |\n"
        )
    (RESULTS / "tables.md").write_text(text, encoding="utf-8")
    if "full" in results:
        (RESULTS / "error_analysis.md").write_text(error_analysis(results["full"], keys), encoding="utf-8")
    print((RESULTS / "tables.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
