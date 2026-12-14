"""Compare the harness variants against the baseline, within each model (never across models).

Writes results/comparison.md (per model and task: each variant's mean ± sd and its change from the
baseline) and results/main_figure.png (the report's main plot).

usage: python compare.py
"""

from __future__ import annotations

import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
VARIANTS = [("baseline", "Baseline"), ("A_finish", "A: finish on verified"), ("B_reuse", "B: reuse plugin process"), ("AB", "A + B")]
# Categorical slots 1-4 of the validated reference palette (dataviz skill), fixed order.
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600"]


def load() -> dict:
    """runs[variant][model][task] -> list of run records, in repetition order."""
    runs: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for variant, _ in VARIANTS:
        for f in sorted((HERE / "runs" / variant).glob("*/*/rep*.json"), key=lambda p: (str(p.parent), int(p.stem[3:]))):
            r = json.loads(f.read_text())
            r.pop("messages", None)
            r.pop("profile", None)
            r["tokens"] = r["input_tokens"] + r["output_tokens"]
            r["rep"] = int(f.stem[3:])
            runs[variant][r["model"]][r["task"]].append(r)
    return runs


def ms(values: list[float], digits: int = 0) -> str:
    if not values:
        return "-"
    if len(values) == 1:
        return f"{values[0]:.{digits}f}"
    return f"{statistics.mean(values):.{digits}f} ± {statistics.stdev(values):.{digits}f}"


def change(new: list[float], base: list[float]) -> str:
    if not new or not base or statistics.mean(base) == 0:
        return "-"
    return f"{100 * (statistics.mean(new) / statistics.mean(base) - 1):+.0f}%"


def report(runs: dict) -> str:
    tasks = [t["name"] for t in json.loads((HERE / "tasks.json").read_text())]
    models = sorted(runs["baseline"])
    lines = ["# Harness variants vs. baseline (same model, same inputs, same settings)\n"]
    lines.append(
        "Tokens = input + output tokens over every model call of a run (the chat's and an agent task's inner agent's). "
        "Warm latency leaves out repetition 1, which for B launches the plugin process. "
        "Change = variant mean / baseline mean - 1, within the same model.\n"
    )
    # Overall, per model: every task pooled.
    lines.append("## Per model, all five tasks pooled\n")
    lines.append("| Model | Variant | Success | Tokens / run | Δ tokens | Model calls / run | Latency (s) | Δ latency | Warm latency (s) | Δ warm | Cost / run ($) |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for model in models:
        base = [r for t in tasks for r in runs["baseline"][model][t]]
        base_warm = [r for r in base if r["rep"] > 1]
        for variant, label in VARIANTS:
            rs = [r for t in tasks for r in runs[variant][model][t]]
            warm = [r for r in rs if r["rep"] > 1]
            lines.append(
                f"| {model} | {label} | {sum(r['success'] for r in rs)}/{len(rs)} "
                f"| {ms([r['tokens'] for r in rs])} | {change([r['tokens'] for r in rs], [r['tokens'] for r in base])} "
                f"| {ms([r['model_calls'] for r in rs], 1)} "
                f"| {ms([r['latency_s'] for r in rs], 1)} | {change([r['latency_s'] for r in rs], [r['latency_s'] for r in base])} "
                f"| {ms([r['latency_s'] for r in warm], 1)} | {change([r['latency_s'] for r in warm], [r['latency_s'] for r in base_warm])} "
                f"| {statistics.mean([r['cost_usd'] for r in rs]) if rs else 0:.5f} |"
            )
    lines.append("")
    # Per task, per model.
    for task in tasks:
        lines.append(f"## {task}\n")
        lines.append("| Model | Variant | Success | Input tokens | Output tokens | Cached tokens | Δ tokens | Model calls | Latency (s) | Warm latency (s) | Δ warm |")
        lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
        for model in models:
            base = runs["baseline"][model][task]
            for variant, label in VARIANTS:
                rs = runs[variant][model][task]
                warm = [r for r in rs if r["rep"] > 1]
                lines.append(
                    f"| {model} | {label} | {sum(r['success'] for r in rs)}/{len(rs)} "
                    f"| {ms([r['input_tokens'] for r in rs])} | {ms([r['output_tokens'] for r in rs])} | {ms([r['cached_tokens'] for r in rs])} "
                    f"| {change([r['tokens'] for r in rs], [r['tokens'] for r in base])} "
                    f"| {ms([r['model_calls'] for r in rs], 1)} | {ms([r['latency_s'] for r in rs], 1)} "
                    f"| {ms([r['latency_s'] for r in warm], 1)} | {change([r['latency_s'] for r in warm], [r['latency_s'] for r in base if r['rep'] > 1])} |"
                )
        lines.append("")
    failures = [
        f"- {variant} / {model} / {task} rep{r['rep']}: {r['failure_stage']}: {r['failure_reason']}"
        for variant, _ in VARIANTS
        for model in models
        for task in tasks
        for r in runs[variant][model][task]
        if not r["success"]
    ]
    lines.append("## Failures\n")
    lines.extend(failures or ["- none"])
    lines.append("")
    return "\n".join(lines)


def figure(runs: dict, out: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    tasks = [t["name"] for t in json.loads((HERE / "tasks.json").read_text())]
    models = sorted(runs["baseline"])
    metrics = [("tokens", "Tokens per run (input + output)", lambda rs: rs), ("latency_s", "Warm latency per run (s)", lambda rs: [r for r in rs if r["rep"] > 1])]
    plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#cccccc", "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666"})
    fig, axes = plt.subplots(len(metrics), len(models), figsize=(4.2 * len(models), 3.4 * len(metrics)), squeeze=False)
    width = 0.2
    for row, (key, label, pick) in enumerate(metrics):
        for col, model in enumerate(models):
            ax = axes[row][col]
            for i, ((variant, vlabel), color) in enumerate(zip(VARIANTS, COLORS)):
                means, sds = [], []
                for task in tasks:
                    values = [r[key] for r in pick(runs[variant][model][task])]
                    means.append(statistics.mean(values) if values else 0)
                    sds.append(statistics.stdev(values) if len(values) > 1 else 0)
                xs = [t + (i - 1.5) * width for t in range(len(tasks))]
                ax.bar(xs, means, width * 0.9, yerr=sds, color=color, label=vlabel, edgecolor="white", linewidth=1,
                       error_kw={"elinewidth": 0.8, "ecolor": "#666666", "capsize": 0})
            ax.set_xticks(range(len(tasks)))
            ax.set_xticklabels(tasks, rotation=25, ha="right")
            ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
            ax.set_axisbelow(True)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
            if row == 0:
                ax.set_title(model, fontsize=10, color="#191919")
            if col == 0:
                ax.set_ylabel(label)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=len(VARIANTS), frameon=False, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200)


def main() -> None:
    runs = load()
    text = report(runs)
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "comparison.md").write_text(text)
    figure(runs, HERE / "results" / "main_figure.png")
    print(text.split("## ")[1])


if __name__ == "__main__":
    main()
