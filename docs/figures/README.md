# Figures

This folder holds the figures for the final report and the slides: charts, diagrams, and screenshots.

The CP4 package asks for scripts that reproduce the results, so each figure is listed here with the script that makes it and the data that script needs. The package also needs charts of latency, ablations, and cost.

Add a row when you add a figure. For a screenshot, write "screenshot" as the script, and say which screen and which chat it shows.

To make every chart again, run `analysis/score.py`, then `analysis/figures.py`, then `analysis/both_domains.py` (see [analysis/README.md](../../analysis/README.md)).

| Figure | What it shows | Script that makes it | Data it needs |
| --- | --- | --- | --- |
| [fig0_architecture.png](fig0_architecture.png) | The system architecture and the four steps of one check (Figure 1 in the report) | `analysis/architecture_diagram.py` | none |
| [fig1_f1_by_configuration.png](fig1_f1_by_configuration.png) | Strict F1 for every configuration (the full pipeline, the baseline, and each ablation), with 95% bootstrap intervals | `analysis/figures.py` | `docs/study_materials/benchmark/results/summary.json` |
| [fig2_recall_by_category.png](fig2_recall_by_category.png) | Recall on each of the 10 failure categories, full pipeline vs single-prompt baseline | `analysis/figures.py` | same |
| [fig3_latency.png](fig3_latency.png) | Seconds per chat check, for each configuration that calls a model | `analysis/figures.py` | same |
| [fig4_cost.png](fig4_cost.png) | Estimated cost per 1,000 checks at paid list prices | `analysis/figures.py` | same |
| [fig5_consistency.png](fig5_consistency.png) | Run-to-run consistency: mean pairwise Jaccard similarity of flag sets over 3 runs | `analysis/figures.py` | same |
| [fig6_confusion_full.png](fig6_confusion_full.png) | For each planted category, the type the full pipeline gave on that turn (or no flag) | `analysis/figures.py` | same |
| [fig7_confusion_baseline.png](fig7_confusion_baseline.png) | The same, for the single-prompt baseline | `analysis/figures.py` | same |
| [fig8_followup_by_category.png](fig8_followup_by_category.png) | Follow-up: recall by category for the original pipeline, the judge.v2 prompt, and the GPT-5.4 judge | `analysis/figures.py` | same |
| [fig9_f1_by_domain.png](fig9_f1_by_domain.png) | Strict F1 in both domains, novels and patients, for the baseline, the baseline with rule checks, judge.v1, and judge.v2 (Figure 2 in the report) | `analysis/both_domains.py` | The keys and results in `docs/study_materials/benchmark/` and `benchmark_patient/` |
| [fig10_recall_by_domain.png](fig10_recall_by_domain.png) | Recall on each of the 10 failure categories, in both domains (Figure 3 in the report) | `analysis/both_domains.py` | same as fig9 |

fig0 draws the same structure as the Mermaid chart in [docs/architecture.md](../architecture.md#diagram), as an image the report can include.
