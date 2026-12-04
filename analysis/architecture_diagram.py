"""Draws docs/figures/fig0_architecture.png: the system architecture and one check of a chat.

It is the same picture as the Mermaid diagram in docs/architecture.md, drawn with
matplotlib so the report and its PDF can include it as an image.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "figures" / "fig0_architecture.png"

INK = "#0b0b0b"
INK_2 = "#52514e"
EDGE = "#a9a8a2"
SURFACE = "white"
CODE_FILL = "#f1f0ec"   # code only, no model
AI_FILL = "#dbe8f8"     # calls a model
AI_EDGE = "#2a78d6"
DATA_FILL = "#e3f4ec"   # stored data
DATA_EDGE = "#1baf7a"
HUMAN_FILL = "#fde9df"  # the creator
HUMAN_EDGE = "#eb6834"


def box(ax, x, y, w, h, title, body, fill=CODE_FILL, edge=EDGE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012",
                                linewidth=0.7, edgecolor=edge, facecolor=fill, zorder=2))
    ax.text(x + w / 2, y + h - 0.024, title, ha="center", va="top", fontsize=7.8, fontweight="bold", color=INK, zorder=3)
    ax.text(x + w / 2, y + h - 0.064, body, ha="center", va="top", fontsize=6.6, color=INK, linespacing=1.15, zorder=3)


def arrow(ax, start, end, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=9, linewidth=1.0, color=INK_2,
                                 connectionstyle=f"arc3,rad={rad}", zorder=1, shrinkA=2, shrinkB=2))


def band(ax, y, h, label):
    ax.add_patch(FancyBboxPatch((0.01, y), 0.98, h, boxstyle="round,pad=0.004,rounding_size=0.01",
                                linewidth=0.8, edgecolor="#c9c8c3", facecolor="white", zorder=0))
    ax.text(0.025, y + h - 0.018, label, ha="left", va="top", fontsize=8.2, fontweight="bold", color=INK)


def main() -> None:
    plt.rcParams["font.family"] = "STIXGeneral"
    fig = plt.figure(figsize=(6.5, 4.5), facecolor=SURFACE)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    # A. The system.
    band(ax, 0.375, 0.61, "A. System architecture (the same code runs locally and as the public Render demo)")
    h, top = 0.19, 0.735
    cols = [(0.025, 0.17), (0.218, 0.14), (0.381, 0.2), (0.604, 0.17), (0.797, 0.183)]
    box(ax, cols[0][0], top, cols[0][1], h, "Browser screens", "Spec editor\nRun Test Cases, Free Chat\nFlag review\nCompare runs, Settings")
    box(ax, cols[1][0], top, cols[1][1], h, "FastAPI server", "main.py routes\nJSON and\nserver-sent events\n(demo.py: demo mode)")
    box(ax, cols[2][0], top, cols[2][1], h, "Services", "specs: versioned spec, line IDs\nruntime: plays the character\njudge + rules + evidence\nrecheck, review")
    box(ax, cols[3][0], top, cols[3][1], h, "Gateway", "call spacing, daily cap\nretries, fallback model\nredaction\none log row per attempt")
    box(ax, cols[4][0], top, cols[4][1], h, "Model providers", "Gemini 3.1 (character)\nGemini 3.5 (judge)\nor any other\nOpenAI-compatible service",
        fill=AI_FILL, edge=AI_EDGE)
    for (x1, w1), (x2, _) in zip(cols, cols[1:]):
        arrow(ax, (x1 + w1, top + h / 2), (x2, top + h / 2))

    bottom, bh = 0.41, 0.17
    box(ax, 0.025, bottom, 0.333, bh, "analysis/ (CP4 benchmark toolkit)",
        "imports the same services, builds the test set,\nruns each experiment on a fresh database,\nscores it, and draws the charts")
    box(ax, 0.381, bottom, 0.2, bh, "SQLite (append-only)", "specs, chats, messages\nflags, judge runs\nmodel_calls: latency,\ntokens, estimated cost",
        fill=DATA_FILL, edge=DATA_EDGE)
    box(ax, 0.604, bottom, 0.17, bh, "app/prompts/", "character.v1, judge.v1/v2\nrecheck.v1, JSON schemas\nmodels file, and a\nmanifest of SHA-256 hashes",
        fill=DATA_FILL, edge=DATA_EDGE)
    # Services read and write the database; the gateway logs every call there.
    arrow(ax, (0.46, top), (0.46, bottom + bh), style="<|-|>")
    arrow(ax, (0.625, top), (0.565, bottom + bh))
    # The prompts and the models file feed the services and the gateway.
    arrow(ax, (0.689, bottom + bh), (0.689, top))
    # The toolkit drives the services directly, with no browser.
    arrow(ax, (0.30, bottom + bh), (0.40, top), rad=-0.2)

    # Legend, under the model providers.
    lx, ly = 0.80, 0.545
    legend = [(CODE_FILL, EDGE, "code only"), (AI_FILL, AI_EDGE, "calls a model"),
              (DATA_FILL, DATA_EDGE, "stored files and data"), (HUMAN_FILL, HUMAN_EDGE, "the creator decides")]
    for i, (fill, edge, text) in enumerate(legend):
        yy = ly - i * 0.034
        ax.add_patch(FancyBboxPatch((lx, yy), 0.022, 0.02, boxstyle="round,pad=0.002,rounding_size=0.004",
                                    facecolor=fill, edgecolor=edge, linewidth=1.0))
        ax.text(lx + 0.03, yy + 0.01, text, va="center", fontsize=6.6, color=INK_2)

    # B. One check.
    band(ax, 0.015, 0.34, "B. One check of a finished chat (what the creator sees)")
    y, h2 = 0.04, 0.245
    steps = [
        ("1. Rule checks", "code, no model\nsentence limit per reply\nbanned words, emojis\nfrom the spec's own\nline attributes", CODE_FILL, EDGE),
        ("2. AI judge (judge.v1)", "one call per chat\nspec in the system message\nchat as JSON data\nstrict schema: flags,\nuser_claims, not_checked", AI_FILL, AI_EDGE),
        ("3. Evidence check", "code, no model\nreal reply, real line ID,\nexact quote, or the flag\nis hidden; unsupported\nclaims become flags", CODE_FILL, EDGE),
        ("4. Creator review", "quote and spec line\nper flag; Agree unlocks\nafter Show in context;\nOverride needs a reason;\noptional re-check", HUMAN_FILL, HUMAN_EDGE),
    ]
    sw, gap, x0 = 0.215, 0.028, 0.025
    for i, (title, body, fill, edge) in enumerate(steps):
        x = x0 + i * (sw + gap)
        box(ax, x, y, sw, h2, title, body, fill=fill, edge=edge)
        if i:
            arrow(ax, (x - gap, y + h2 / 2), (x, y + h2 / 2))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=400, facecolor=SURFACE)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
