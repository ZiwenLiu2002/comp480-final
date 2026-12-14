"""Summarize runs/<variant>/ into the Task 0 table: one block per task, one row per model.

usage: python summarize.py [--variant baseline] [--out results/task0_baseline.md]
"""

from __future__ import annotations

import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mean_sd(values: list[float], digits: int = 0) -> str:
    if not values:
        return "-"
    m = statistics.mean(values)
    if len(values) == 1:
        return f"{m:.{digits}f}"
    return f"{m:.{digits}f} ± {statistics.stdev(values):.{digits}f}"


def load(variant: str) -> list[dict]:
    rows = []
    for f in sorted((HERE / "runs" / variant).glob("*/*/rep*.json")):
        r = json.loads(f.read_text())
        r.pop("messages", None)
        rows.append(r)
    return rows


def table(rows: list[dict]) -> str:
    by_task: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by_task[r["task"]][r["model"]].append(r)
    order = [t["name"] for t in json.loads((HERE / "tasks.json").read_text())]
    out = []
    for task in [t for t in order if t in by_task]:
        out.append(f"### {task}\n")
        out.append("| Model | Runs | Success | Cached tokens | Input tokens | Output tokens | Latency (s) | Model calls | Wasted task calls | Failures (stage: reason) |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        for model, runs in sorted(by_task[task].items()):
            ok = sum(r["success"] for r in runs)
            fails = defaultdict(int)
            for r in runs:
                if not r["success"]:
                    fails[f"{r['failure_stage']}: {r['failure_reason']}"] += 1
            fail_text = "; ".join(f"{n}× {k}" for k, n in fails.items()) or "-"
            out.append(
                f"| {model} | {len(runs)} | {ok}/{len(runs)} "
                f"| {mean_sd([r['cached_tokens'] for r in runs])} "
                f"| {mean_sd([r['input_tokens'] for r in runs])} "
                f"| {mean_sd([r['output_tokens'] for r in runs])} "
                f"| {mean_sd([r['latency_s'] for r in runs], 1)} "
                f"| {mean_sd([r.get('model_calls', 0) for r in runs], 1)} "
                f"| {sum(r.get('wasted_task_calls', 0) for r in runs)} "
                f"| {fail_text.replace('|', '/')} |"
            )
        out.append("")
    return "\n".join(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", default="baseline")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    rows = load(args.variant)
    text = f"## Task 0 — variant `{args.variant}` (mean ± sd over repetitions)\n\n" + table(rows)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
