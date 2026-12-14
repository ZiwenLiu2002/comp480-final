"""Run the RUSH Lab plugin chat agent locally, one (task, model, repetition) at a time.

This rebuilds exactly what NanoAgent's web app does for a plugin prompt
(nanoagent/src/nanoagent/web/plugin_agent.py: plugin_profile -> factory): the deployed
system prompt plus plugin_prompt(manifest), one TaskTool per plugin task, NanoAgent's Agent loop,
and the deployed limits (deploy/railway/nanoagent.yaml). The model goes through OpenRouter.

Each run writes runs/<variant>/<model>/<task>/rep<k>.json with token usage (input, output,
cached), wall-clock latency, the per-step profile, the transcript, and a success verdict that
needs no LLM:
  1. the agent called the plugin task,
  2. the arguments it passed equal the task's canonical input (the agent read the prompt right),
  3. the plugin's own verifier accepted the task's output.

usage:
  python run_agent.py --models deepseek/deepseek-v4-flash-0731 --reps 3
  python run_agent.py --models m1 m2 --tasks league ipv4-subnets --reps 1 --variant baseline
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import sys
import tempfile
import time
import traceback
import urllib.request
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PLUGINS = ROOT / "plugins"

from nanoagent.core.agent import Agent  # noqa: E402
from nanoagent.extensions import get_hooks  # noqa: E402
from nanoagent.plugin import load_manifest  # noqa: E402
from nanoagent.plugin.pool import SessionPool, active_pool, use_pool  # noqa: E402
from nanoagent.runtime.build import build_prompt_and_tools  # noqa: E402
from nanoagent.runtime.config import AgentConfig, ModelConfig  # noqa: E402
from nanoagent.runtime.model import Model  # noqa: E402
from nanoagent.web.plugin_agent import TaskTool, plugin_prompt, task_agent, task_decider  # noqa: E402

# deploy/railway/nanoagent.yaml, the configuration rush-lab.org serves.
DEPLOYED_SYSTEM_PROMPT = (
    "You are an assistant embedded in a collaborative knowledge application.\n"
    "Follow the application's additional instructions and answer the user directly.\n"
)
DEPLOYED_LIMITS = dict(max_steps=6, cost_limit=0.10, token_limit=65536, context_window=None)
DEPLOYED_MODEL = dict(temperature=0.0, max_tokens=2048, request_timeout=120.0, max_retries=2)
TASK_TIMEOUT = 180.0  # WebConfig.request_timeout

# Lists whose order carries no meaning; everything else is compared in order.
UNORDERED = {"teams", "candidates", "states", "accepting", "transitions", "matches", "requests", "items", "ballots"}


def normalize(value: Any, key: str | None = None) -> Any:
    if isinstance(value, dict):
        return {k: normalize(v, k) for k, v in sorted(value.items())}
    if isinstance(value, list):
        items = [normalize(v) for v in value]
        if key in UNORDERED:
            items.sort(key=lambda v: json.dumps(v, sort_keys=True))
        return items
    return value


def input_mismatch(got: dict[str, Any], want: dict[str, Any]) -> str | None:
    """None when the agent's task arguments equal the canonical input, else which fields differ."""
    g, w = normalize(got), normalize(want)
    if g == w:
        return None
    fields = sorted({*g, *w})
    return ", ".join(f for f in fields if g.get(f) != w.get(f))


_PRICES: dict[str, tuple[float, float]] = {}


def prices(model: str) -> tuple[float, float]:
    """$ per million input / output tokens, from OpenRouter's public model list."""
    if not _PRICES:
        with urllib.request.urlopen("https://openrouter.ai/api/v1/models", timeout=30) as response:
            for entry in json.load(response)["data"]:
                p = entry.get("pricing") or {}
                try:
                    _PRICES[entry["id"]] = (float(p.get("prompt", 0)) * 1e6, float(p.get("completion", 0)) * 1e6)
                except (TypeError, ValueError):
                    pass
    if model not in _PRICES:
        raise SystemExit(f"unknown OpenRouter model id: {model}")
    return _PRICES[model]


def build_agent(model: Model, manifest: Any, workspace: Path, finish_on_verified: bool = False) -> tuple[Agent, str]:
    """web.plugin_agent.plugin_profile's factory, with the deployed configuration."""
    limits = AgentConfig(
        system_prompt=DEPLOYED_SYSTEM_PROMPT,
        hooks=[],
        skills=None,
        context_files=[],
        events=None,
        **DEPLOYED_LIMITS,
    )
    prompt, _tools = build_prompt_and_tools(limits, [], None, [], plugin_prompt(manifest))
    tasks = [
        TaskTool(manifest, task, workspace, task_agent(model, limits), task_decider(model, limits), TASK_TIMEOUT, False, finish_on_verified)
        for task in manifest.tasks
    ]
    agent = Agent(
        model,
        tasks,
        system_prompt=prompt,
        max_steps=limits.max_steps,
        cost_limit=limits.cost_limit,
        token_limit=limits.token_limit,
        context_window=limits.context_window,
        hooks=get_hooks(limits.hooks),
    )
    return agent, prompt


def judge(spec: dict[str, Any], result: Any, crashed: str | None) -> dict[str, Any]:
    """Success and, for a failure, where and why, from the transcript alone (no LLM)."""
    if crashed:
        return {"success": False, "failure_stage": "harness", "failure_reason": crashed}
    calls = [c for c in result.tool_calls if c.get("name") == spec["task"]]
    if not calls:
        reason = f"agent never called {spec['task']} (stop_reason={result.stop_reason.value})"
        if result.error:
            reason += f": {result.error}"
        return {"success": False, "failure_stage": "no_task_call", "failure_reason": reason}
    # Each call: its parsed result, or why it has none. The run succeeds when some call passed
    # the task's canonical input and got a valid verdict; any other call is wasted work.
    judged = []
    for call in calls:
        try:
            payload = json.loads(call.get("output") or "")
        except json.JSONDecodeError:
            judged.append(("task_error", str(call.get("output"))[:300]))
            continue
        mismatch = input_mismatch(call.get("arguments") or {}, spec["canonical_input"])
        verdict = payload.get("verdict") or {}
        if mismatch:
            judged.append(("input_parsing", f"task arguments differ from the prompt in: {mismatch}"))
        elif not verdict.get("valid"):
            judged.append(("verifier", verdict.get("message", "invalid")))
        else:
            judged.append(None)
    wasted = [j for j in judged if j is not None]
    base = {"task_calls": len(calls), "wasted_task_calls": len(wasted), "wasted_reasons": [f"{s}: {r}" for s, r in wasted]}
    if any(j is None for j in judged):
        return {"success": True, "failure_stage": None, "failure_reason": None, **base}
    stage, reason = wasted[-1]
    return {"success": False, "failure_stage": stage, "failure_reason": reason, **base}


async def run_one(spec: dict[str, Any], model_id: str, out: Path, workspace: Path, finish_on_verified: bool) -> dict[str, Any]:
    manifest = load_manifest(PLUGINS / spec["plugin"])
    input_price, output_price = prices(model_id)
    model = Model.from_config(
        ModelConfig(
            model=model_id,
            provider="openrouter",
            base_url=None,
            api_key=None,
            aws_region=None,
            aws_profile=None,
            extra_body=[],
            input_price=input_price,
            output_price=output_price,
            **DEPLOYED_MODEL,
        )
    )
    pool = active_pool()
    launches = pool.launches if pool else None
    result, crashed = None, None
    start = time.perf_counter()
    try:
        agent, _prompt = build_agent(model, manifest, workspace, finish_on_verified)
        result = await agent.run(spec["prompt"])
    except Exception as error:  # a failed run is data, not a reason to stop the sweep
        crashed = f"{type(error).__name__}: {error}"
        traceback.print_exc()
    finally:
        latency = time.perf_counter() - start
        await model.aclose()

    profile = result.profile.to_dict() if result is not None and result.profile is not None else None
    # The profile's usage counts every model call, the chat's and an agent task's inner agent's;
    # AgentResult.usage counts the chat's only.
    usage = dict(profile["usage"]) if profile else {}
    record = {
        "task": spec["name"],
        "model": model_id,
        "finish_on_verified": finish_on_verified,
        "reuse_sessions": pool is not None,
        "plugin_launched": (pool.launches - launches) if pool else None,
        "latency_s": round(latency, 3),
        "model_s": round(profile["model_s"], 3) if profile else None,
        "tools_s": round(profile["tools_s"], 3) if profile else None,
        "chat_usage": dict(result.usage) if result is not None else {},
        "model_calls": sum(len(s["model_calls"]) for s in profile["steps"]) if profile else 0,
        "input_tokens": usage.get("prompt_tokens", 0),
        "output_tokens": usage.get("completion_tokens", 0),
        "cached_tokens": usage.get("cached_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0),
        "cost_usd": result.cost if result is not None else 0.0,
        "steps": result.steps if result is not None else 0,
        "stop_reason": result.stop_reason.value if result is not None else "crash",
        "tool_calls": [{"name": c.get("name"), "arguments": c.get("arguments")} for c in (result.tool_calls if result else [])],
        **judge(spec, result, crashed),
        "answer": result.answer if result is not None else None,
        "profile": profile,
        "messages": result.messages if result is not None else None,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(record, indent=2, default=str))
    return record


async def sweep(args: argparse.Namespace, specs: list[dict[str, Any]]) -> None:
    """Every run in one event loop, as in a long-lived NanoAgent service, so a session pool (when
    on) lives across runs. Each (variant, model, task) has one workspace for all its repetitions,
    like a member's workspace on RUSH; the variants never share one."""
    pool = SessionPool() if args.reuse_sessions else None
    use_pool(pool)
    try:
        for model_id in args.models:
            prices(model_id)  # fail fast on a bad id
            for spec in specs:
                workspace = Path(tempfile.mkdtemp(prefix=f"ws-{args.variant}-{spec['name']}-"))
                try:
                    for rep in range(1, args.reps + 1):
                        out = HERE / "runs" / args.variant / model_id.replace("/", "__") / spec["name"] / f"rep{rep}.json"
                        if out.exists() and not args.force:
                            continue
                        r = await run_one(spec, model_id, out, workspace, args.finish_on_verified)
                        status = "OK  " if r["success"] else f"FAIL[{r['failure_stage']}]"
                        print(
                            f"{model_id:40s} {spec['name']:15s} rep{rep} {status:22s} "
                            f"in={r['input_tokens']:6d} out={r['output_tokens']:5d} cached={r['cached_tokens']:6d} "
                            f"{r['latency_s']:6.1f}s tools={r['tools_s'] or 0:5.1f}s steps={r['steps']} launched={r['plugin_launched']}",
                            flush=True,
                        )
                        if not r["success"]:
                            print(f"    -> {r['failure_reason']}", flush=True)
                finally:
                    if pool is not None:
                        await pool.aclose()  # this workspace's processes; the next task starts cold
                    shutil.rmtree(workspace, ignore_errors=True)
    finally:
        use_pool(None)
        if pool is not None:
            await pool.aclose()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--models", nargs="+", default=["deepseek/deepseek-v4-flash-0731"])
    parser.add_argument("--tasks", nargs="+", default=None, help="task names from tasks.json (default: all)")
    parser.add_argument("--reps", type=int, default=3)
    parser.add_argument("--variant", default="baseline", help="harness variant label, the runs/ subfolder")
    parser.add_argument("--force", action="store_true", help="rerun even when a result file exists")
    parser.add_argument("--finish-on-verified", action="store_true", help="(A) end the chat once a task's result passes its verifier")
    parser.add_argument("--reuse-sessions", action="store_true", help="(B) keep plugin processes alive between tool-task calls")
    args = parser.parse_args()

    if not os.environ.get("OPENROUTER_API_KEY"):
        print("OPENROUTER_API_KEY is not set", file=sys.stderr)
        return 1
    specs = json.loads((HERE / "tasks.json").read_text())
    if args.tasks:
        specs = [s for s in specs if s["name"] in args.tasks]
    # Build every plugin's environment before any timed run, so latency measures the agent and
    # not a one-time `uv` install.
    import subprocess

    for spec in specs:
        subprocess.run(["uv", "run", "--frozen", "python", "-c", "pass"], cwd=PLUGINS / spec["plugin"], check=True, capture_output=True)
    asyncio.run(sweep(args, specs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
