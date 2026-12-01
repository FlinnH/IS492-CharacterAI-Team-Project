"""Draws the CP4 figures from results/summary.json into docs/figures/.

Static PNGs for the report and the slides. Colors come from the validated
reference palette (categorical slots 1 and 2, a single-hue blue ramp for the
heatmap, and gray for context), checked with the dataviz skill's validator.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
DATASET = json.loads((HERE / "dataset_config.json").read_text(encoding="utf-8"))
# Optional arguments: a summary.json and an output folder, for trying the charts on other results.
SUMMARY_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / DATASET["out_dir"] / "results" / "summary.json"
SUMMARY = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "docs" / "figures"
CATEGORIES = list(DATASET["categories"])
TYPES = [
    "persona drift", "memory loss", "factual contradiction", "knowledge-boundary violation",
    "style drift", "situational mismatch", "persona exit", "invented claim about the user",
]

BLUE = "#2a78d6"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
GRAY = "#a9a8a2"
INK = "#0b0b0b"
INK_2 = "#52514e"
GRID = "#e4e3de"
SURFACE = "#fcfcfb"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.edgecolor": GRID,
        "axes.labelcolor": INK_2,
        "axes.titlecolor": INK,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "xtick.color": INK_2,
        "ytick.color": INK_2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "savefig.dpi": 200,
        "legend.frameon": False,
    }
)

CONFIGS = SUMMARY["configurations"]
# Scored from another experiment's calls, so they repeat its time, cost, and run-to-run numbers.
DERIVED = {name for name, c in CONFIGS.items() if c["view"] in ("no_evidence", "judge_only")}


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {OUT / name}")


def grid_x(ax) -> None:
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def f1_chart() -> None:
    names = sorted(CONFIGS, key=lambda n: CONFIGS[n]["strict"]["f1"])
    fig, ax = plt.subplots(figsize=(7.2, 0.48 * len(names) + 1.2))
    for i, name in enumerate(names):
        s = CONFIGS[name]["strict"]
        low, high = s["f1_ci95"]
        color = BLUE if name == "full" else ORANGE if name == "baseline" else GRAY
        ax.barh(i, s["f1"], height=0.6, color=color, zorder=2)
        ax.plot([low, high], [i, i], color=INK, linewidth=1.2, zorder=3)
        ax.text(max(high, s["f1"]) + 0.012, i, f"{s['f1']:.2f}", va="center", color=INK, fontsize=9)
    ax.set_yticks(range(len(names)), [CONFIGS[n]["label"] for n in names])
    ax.set_xlim(0, 1.05)
    ax.set_xlabel("Strict F1 (right turn and right failure type). Lines show the 95% bootstrap interval.")
    ax.set_title("Detection F1 by configuration")
    grid_x(ax)
    save(fig, "fig1_f1_by_configuration.png")


def category_chart() -> None:
    present = [c for c in CATEGORIES if c in CONFIGS["full"]["per_category"]]
    series = [("full", BLUE), ("baseline", ORANGE)]
    series = [(n, c) for n, c in series if n in CONFIGS]
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    height = 0.8 / len(series)
    for k, (name, color) in enumerate(series):
        values = [CONFIGS[name]["per_category"].get(c, {}).get("recall_strict", 0) for c in present]
        ys = [i + (k - (len(series) - 1) / 2) * (height + 0.03) for i in range(len(present))]
        ax.barh(ys, values, height=height, color=color, label=CONFIGS[name]["label"], zorder=2)
        for y, v in zip(ys, values):
            ax.text(v + 0.01, y, f"{100 * v:.0f}%", va="center", fontsize=8, color=INK_2)
    ax.set_yticks(range(len(present)), present)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.12)
    ax.set_xlabel("Recall of planted mistakes, strict (all runs pooled)")
    ax.set_title("Which failure types each system catches")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=len(series), borderaxespad=0.2)
    ax.set_title("Which failure types each system catches", pad=26)
    grid_x(ax)
    save(fig, "fig2_recall_by_category.png")


def latency_chart() -> None:
    names = [n for n in CONFIGS if n not in DERIVED and CONFIGS[n].get("calls", {}).get("latency_all_s")]
    data = [CONFIGS[n]["calls"]["latency_all_s"] for n in names]
    fig, ax = plt.subplots(figsize=(7.2, 0.55 * len(names) + 1.2))
    box = ax.boxplot(data, vert=False, widths=0.5, patch_artist=True, showfliers=True,
                     medianprops={"color": INK, "linewidth": 1.5},
                     flierprops={"marker": "o", "markersize": 3, "markerfacecolor": GRAY, "markeredgecolor": GRAY})
    for patch, name in zip(box["boxes"], names):
        patch.set_facecolor(BLUE if name == "full" else ORANGE if name == "baseline" else "#c7d9f1")
        patch.set_edgecolor(INK_2)
    ax.set_yticks(range(1, len(names) + 1), [CONFIGS[n]["label"] for n in names])
    ax.set_xscale("log")
    ax.set_xticks([1, 2, 5, 10, 20, 50, 100, 200], ["1", "2", "5", "10", "20", "50", "100", "200"])
    ax.set_xlabel("Seconds per chat check, log scale (all attempts, including retries after 503 errors)")
    ax.set_title("Latency per check")
    grid_x(ax)
    save(fig, "fig3_latency.png")


def cost_chart() -> None:
    names = [n for n in CONFIGS if n not in DERIVED and CONFIGS[n].get("calls", {}).get("cost_per_check_usd") is not None]
    names.sort(key=lambda n: CONFIGS[n]["calls"]["cost_per_check_usd"])
    fig, ax = plt.subplots(figsize=(7.2, 0.48 * len(names) + 1.2))
    for i, name in enumerate(names):
        cost = CONFIGS[name]["calls"]["cost_per_check_usd"] * 1000
        ax.barh(i, cost, height=0.6, color=BLUE if name == "full" else ORANGE if name == "baseline" else GRAY, zorder=2)
        ax.text(cost * 1.01 + 0.02, i, f"${cost:.2f}", va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(names)), [CONFIGS[n]["label"] for n in names])
    ax.set_xlabel("Estimated cost per 1,000 chat checks (USD, at paid list prices)")
    ax.set_title("Cost per 1,000 checks")
    grid_x(ax)
    save(fig, "fig4_cost.png")


def consistency_chart() -> None:
    names = [n for n in CONFIGS if n not in DERIVED and CONFIGS[n].get("consistency")]
    names.sort(key=lambda n: CONFIGS[n]["consistency"]["jaccard_strict_mean"])
    fig, ax = plt.subplots(figsize=(7.2, 0.48 * len(names) + 1.2))
    for i, name in enumerate(names):
        c = CONFIGS[name]["consistency"]
        ax.barh(i, c["jaccard_strict_mean"], height=0.6, color=BLUE if name == "full" else ORANGE if name == "baseline" else GRAY, zorder=2)
        ax.text(c["jaccard_strict_mean"] + 0.012, i, f"{c['jaccard_strict_mean']:.2f}", va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(names)), [CONFIGS[n]["label"] for n in names])
    ax.set_xlim(0, 1.08)
    ax.set_xlabel("Mean pairwise Jaccard similarity of flag sets across repeated runs (1 = identical)")
    ax.set_title("Run-to-run consistency of flags")
    grid_x(ax)
    save(fig, "fig5_consistency.png")


def confusion_chart(name: str, filename: str) -> None:
    rows = SUMMARY.get("confusion", {}).get(name)
    if not rows:
        return
    columns = TYPES + ["no flag"]
    counts = {(c, t): n for c, t, n in rows}
    present = [c for c in CATEGORIES if any((c, t) in counts for t in columns)]
    matrix = [[counts.get((c, t), 0) for t in columns] for c in present]
    totals = [sum(1 for c2, t, n in rows if c2 == c) for c in present]
    fig, ax = plt.subplots(figsize=(8.6, 5.6))
    cmap = LinearSegmentedColormap.from_list("blue", ["#f1f6fd", "#9fc2ec", BLUE, "#123f78"])
    ax.pcolormesh(matrix, cmap=cmap, edgecolors=SURFACE, linewidth=2)
    ax.set_xlim(0, len(columns))
    ax.set_ylim(len(present), 0)
    top = max(max(row) for row in matrix) or 1
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if value:
                ax.text(j + 0.5, i + 0.5, str(value), ha="center", va="center", fontsize=8, color="white" if value > 0.55 * top else INK)
    short = ["persona\ndrift", "memory\nloss", "factual\ncontra.", "knowledge\nboundary", "style\ndrift", "situational\nmismatch", "persona\nexit", "invented\nclaim", "no flag"]
    ax.set_xticks([j + 0.5 for j in range(len(columns))], short, fontsize=8)
    ax.set_yticks([i + 0.5 for i in range(len(present))], present, fontsize=9)
    ax.tick_params(length=0)
    ax.set_xlabel("Type the system gave on the planted turn")
    ax.set_title(f"What the {CONFIGS[name]['label'].lower()} called each planted mistake")
    ax.spines[:].set_visible(False)
    del totals
    save(fig, filename)


def followup_chart() -> None:
    """Recall by category for the two follow-up fixes against the original pipeline."""
    series = [("full", BLUE), ("judge_v2", AQUA), ("strong_gpt", ORANGE)]
    series = [(n, c) for n, c in series if n in CONFIGS]
    if len(series) < 2:
        return
    present = [c for c in CATEGORIES if c in CONFIGS["full"]["per_category"]]
    fig, ax = plt.subplots(figsize=(7.2, 6.0))
    height = 0.8 / len(series)
    for k, (name, color) in enumerate(series):
        values = [CONFIGS[name]["per_category"].get(c, {}).get("recall_strict", 0) for c in present]
        ys = [i + (k - (len(series) - 1) / 2) * (height + 0.02) for i in range(len(present))]
        label = f"{CONFIGS[name]['label']} (F1 {CONFIGS[name]['strict']['f1']:.2f}, precision {100 * CONFIGS[name]['strict']['precision']:.0f}%)"
        ax.barh(ys, values, height=height, color=color, label=label, zorder=2)
        for y, v in zip(ys, values):
            ax.text(v + 0.01, y, f"{100 * v:.0f}%", va="center", fontsize=7, color=INK_2)
    ax.set_yticks(range(len(present)), present)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.12)
    ax.set_xlabel("Recall of planted mistakes, strict (all runs pooled)")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=1, borderaxespad=0.2, fontsize=8)
    ax.set_title("Follow-up: a revised prompt vs a frontier judge", pad=58)
    grid_x(ax)
    save(fig, "fig8_followup_by_category.png")


def main() -> None:
    f1_chart()
    category_chart()
    latency_chart()
    cost_chart()
    consistency_chart()
    confusion_chart("full", "fig6_confusion_full.png")
    confusion_chart("baseline", "fig7_confusion_baseline.png")
    followup_chart()


if __name__ == "__main__":
    main()
