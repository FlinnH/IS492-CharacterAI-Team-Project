"""Scores both domains of the benchmark side by side, with no API calls.

The benchmark has two domains: characters from novels (docs/study_materials/benchmark/)
and simulated patients (docs/study_materials/benchmark_patient/). score.py and
patient_benchmark.py score one each. This script scores the setups that ran on both with
the same code, and also pools them. It writes:

- docs/study_materials/both_domains.md: the tables the report uses
- docs/figures/fig9_f1_by_domain.png and fig10_recall_by_domain.png
"""

from __future__ import annotations

import itertools
import random
import statistics
from collections import Counter
from pathlib import Path

import score as scorer

ROOT = Path(__file__).resolve().parent.parent
MATERIALS = ROOT / "docs" / "study_materials"
DOMAINS = {"Novels": MATERIALS / "benchmark", "Interviews": MATERIALS / "benchmark_patient"}
RUNS = scorer.CONFIG["runs"]
ROUNDS = 4000

# Each setup: its label, the experiment whose flags it uses, and the view of those flags.
SETUPS = {
    "baseline": ("Single-prompt baseline", "baseline", "final"),
    "baseline_rules": ("Baseline + rule checks", "baseline", "final"),
    "rules_only": ("Rule checks only (no AI)", "full", "rules_only"),
    "judge_only": ("Full pipeline without rule checks", "full", "judge_only"),
    "no_evidence": ("Full pipeline without evidence check", "full", "no_evidence"),
    "full": ("Full pipeline (judge.v1)", "full", "final"),
    "judge_v2": ("Full pipeline (judge.v2)", "judge_v2", "final"),
}
PAIRS = [
    ("full", "baseline"), ("baseline_rules", "baseline"), ("full", "baseline_rules"), ("judge_v2", "baseline_rules"),
    ("judge_v2", "full"), ("full", "judge_only"),
]


def load(folder: Path) -> dict:
    scorer.BENCH, scorer.RESULTS = folder, folder / "results"
    keys = scorer.load_keys()
    runs = {name: scorer.load_runs(name) for name in ("baseline", "full", "judge_v2")}
    for name, found in runs.items():
        if len(found) != RUNS or any(run["chats"][chat]["status"] != "ok" for run in found for chat in keys):
            raise SystemExit(f"{folder.name}: {name} does not have {RUNS} full runs.")
    scores: dict = {}
    for setup, (_, experiment, view) in SETUPS.items():
        scores[setup] = {}
        for chat, key in keys.items():
            rows = []
            for i in range(RUNS):
                flags = scorer.view_flags(runs[experiment][i]["chats"][chat], view)
                if setup == "baseline_rules":
                    flags = flags + scorer.view_flags(runs["full"][i]["chats"][chat], "rules_only")
                rows.append(scorer.score_chat(key, flags) | {"units": scorer.units(flags)})
            scores[setup][chat] = rows
    return {"keys": keys, "scores": scores, "runs": runs}


def total(scores: dict, setup: str, chats: list[str], mode: str = "strict") -> dict:
    return scorer.aggregate([row for chat in chats for row in scores[setup][chat]], mode)


def resamples(groups: list[list[str]]) -> list[list[str]]:
    """Samples of chats. Each domain keeps its own number of chats."""
    rng = random.Random(11)
    return [[chat for group in groups for chat in rng.choices(group, k=len(group))] for _ in range(ROUNDS)]


def interval(values: list[float]) -> tuple[float, float]:
    ordered = sorted(values)
    return ordered[int(0.025 * ROUNDS)], ordered[int(0.975 * ROUNDS) - 1]


def recall(scores: dict, setup: str, chats: list[str], category: str) -> tuple[int, int]:
    hits = [hit["strict"] for chat in chats for row in scores[setup][chat] for hit in row["hits"] if hit["category"] == category]
    return sum(hits), len(hits)


def table(head: list[str], rows: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)] + ["| " + " | ".join(row) + " |" for row in rows] + [""]


def main() -> None:
    data = {name: load(folder) for name, folder in DOMAINS.items()}
    scores = {setup: {chat: rows for one in data.values() for chat, rows in one["scores"][setup].items()} for setup in SETUPS}
    groups = {name: list(one["keys"]) for name, one in data.items()}
    views = {"Novels": [groups["Novels"]], "Interviews": [groups["Interviews"]], "Both": list(groups.values())}

    out = ["# Both domains, scored together", "", "Made by analysis/both_domains.py, with no API calls. Strict = right turn and right failure type. Lenient = right turn.",
           f"Intervals are 95% bootstrap intervals over chats ({ROUNDS} resamples). \"Both\" pools the two domains, and each resample keeps each domain's number of chats.",
           "Chats with the same character are alike, so the real ranges are wider.", ""]
    f1 = {}
    for view, parts in views.items():
        chats = [chat for part in parts for chat in part]
        samples = resamples(parts)
        planted = sum(scores["full"][chat][0]["gold"] for chat in chats)
        decoys = sum(scores["full"][chat][0]["decoys"] for chat in chats)
        out += [f"## {view}: {len(chats)} chats, {planted} planted mistakes, {decoys} decoys", ""]
        rows = []
        for setup, (label, _, _) in SETUPS.items():
            strict, lenient = total(scores, setup, chats), total(scores, setup, chats, "lenient")
            low, high = interval([total(scores, setup, sample)["f1"] for sample in samples])
            f1[view, setup] = (strict["f1"], low, high)
            every = [row for chat in chats for row in scores[setup][chat]]
            agreement = statistics.mean(scorer.jaccard(a["units"], b["units"]) for chat in chats for a, b in itertools.combinations(scores[setup][chat], 2))
            rows.append([label, f"{strict['precision']:.1%}", f"{strict['recall']:.1%}", f"{strict['f1']:.3f} ({low:.3f} to {high:.3f})", f"{lenient['f1']:.3f}",
                         f"{sum(row['decoys_flagged'] for row in every)} of {sum(row['decoys'] for row in every)}", f"{strict['fp']}", f"{agreement:.3f}"])
        out += table(["Setup", "Precision", "Recall", "Strict F1 (95% interval)", "Lenient F1", "Decoys flagged", "False flags", "Jaccard across runs"], rows)
        rows = []
        for a, b in PAIRS:
            low, high = interval([total(scores, a, sample)["f1"] - total(scores, b, sample)["f1"] for sample in samples])
            rows.append([f"{SETUPS[a][0]} minus {SETUPS[b][0]}", f"{total(scores, a, chats)['f1'] - total(scores, b, chats)['f1']:+.3f}", f"{low:+.3f} to {high:+.3f}"])
        out += table(["Strict F1 difference", "Difference", "95% interval"], rows)
        rows = [[category] + [f"{hit} of {n}" for hit, n in (recall(scores, s, chats, category) for s in ("baseline", "baseline_rules", "full", "judge_v2"))] for category in scorer.CATEGORIES]
        out += table(["Strict recall", "Baseline", "Baseline + rules", "judge.v1", "judge.v2"], rows)
        found = Counter()
        for chat in chats:
            for i in range(scores["full"][chat][0]["gold"]):
                count = sum(row["hits"][i]["strict"] for row in scores["full"][chat])
                found["every" if count == RUNS else "none" if not count else "some"] += 1
        out += [f"judge.v1 found {found['every']} of the {planted} planted mistakes in every run, {found['some']} in some runs, and {found['none']} in none.", ""]
        wins = Counter()
        for chat in chats:
            for a, b in zip(scores["full"][chat], scores["baseline"][chat]):
                if a["gold"]:
                    x, y = (scorer.aggregate([one], "strict")["f1"] for one in (a, b))
                    wins["won" if x > y else "lost" if x < y else "tied"] += 1
        out += [f"Per planted chat and run, the full pipeline beat the baseline {wins['won']} times, tied {wins['tied']}, and lost {wins['lost']}.", ""]
        out += ["What judge.v1 called the mistakes it missed (strict):", ""]
        missed = Counter()
        for chat in chats:
            for row in scores["full"][chat]:
                for hit in row["hits"]:
                    if not hit["strict"]:
                        missed[hit["category"], " and ".join(hit["types_at_turn"]) or "no flag"] += 1
        out += table(["Planted", "Called", "Times"], [[a, b, str(n)] for (a, b), n in sorted(missed.items(), key=lambda x: -x[1])])

    out += ["## Cost and time per check", ""]
    rows = []
    for name, one in data.items():
        for setup in ("baseline", "full", "judge_v2"):
            stats = scorer.call_stats(one["runs"][setup], scorer.CONFIG["providers"][one["runs"][setup][0]["provider"]]["prices"])
            rows.append([name, SETUPS[setup][0], f"${stats['cost_per_check_usd']:.4f}", f"{stats['latency_median_s']:.1f}", f"{stats['latency_mean_s']:.1f}", f"{stats['latency_p90_s']:.1f}"])
    out += table(["Domain", "Setup", "Cost (USD, list price)", "Median s", "Mean s", "p90 s"], rows)
    (MATERIALS / "both_domains.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    charts(f1, scores, groups)


def charts(f1: dict, scores: dict, groups: dict) -> None:
    import figures as look

    plt = look.plt
    series = [("baseline", look.ORANGE, "Single-prompt baseline"), ("baseline_rules", look.GRAY, "Baseline + rule checks"),
              ("full", look.BLUE, "Full pipeline (judge.v1)"), ("judge_v2", look.AQUA, "Full pipeline (judge.v2)")]

    fig, ax = plt.subplots(figsize=(look.WIDTH, 2.1))
    for k, (setup, color, label) in enumerate(series):
        for i, domain in enumerate(groups):
            value, low, high = f1[domain, setup]
            x = i + (k - 1.5) * 0.2
            ax.bar(x, value, width=0.18, color=color, label=label if i == 0 else None, zorder=2)
            ax.plot([x, x], [low, high], color=look.INK, linewidth=0.8, zorder=3)
            ax.text(x, high + 0.015, f"{value:.2f}", ha="center", fontsize=7, color=look.INK)
    ax.set_xticks(range(len(groups)), [f"{name} ({len(chats)} chats)" for name, chats in groups.items()])
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Strict F1")
    ax.yaxis.grid(True, color=look.GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.legend(loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=2, borderaxespad=0.2, fontsize=7, columnspacing=1.0, handlelength=1.2)
    look.save(fig, "fig9_f1_by_domain.png")

    shown = [series[0], series[2], series[3]]
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 4.3), sharey=True, layout="constrained")
    for ax, (domain, chats) in zip(axes, groups.items()):
        for k, (setup, color, label) in enumerate(shown):
            for i, category in enumerate(scorer.CATEGORIES):
                hit, n = recall(scores, setup, chats, category)
                y = i + (k - 1) * 0.28
                ax.barh(y, hit / n, height=0.25, color=color, label=label if i == 0 else None, zorder=2)
                ax.text(hit / n + 0.015, y, f"{100 * hit / n:.0f}%", va="center", fontsize=6.5, color=look.INK_2)
        ax.set_xlim(0, 1.16)
        ax.set_title(domain)
        ax.set_xlabel("Strict recall, 3 runs pooled")
        look.grid_x(ax)
    axes[0].set_yticks(range(len(scorer.CATEGORIES)), scorer.CATEGORIES)
    axes[0].invert_yaxis()
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncol=3, fontsize=7.5)
    look.save(fig, "fig10_recall_by_domain.png")


if __name__ == "__main__":
    main()
