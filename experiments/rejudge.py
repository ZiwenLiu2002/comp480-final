"""Re-apply run_agent.judge to saved runs (no model calls), after the judging rule changes."""
import json, sys
from pathlib import Path
from types import SimpleNamespace
from run_agent import judge, HERE

specs = {s["name"]: s for s in json.loads((HERE / "tasks.json").read_text())}
variant = sys.argv[1] if len(sys.argv) > 1 else "baseline"
for f in sorted((HERE / "runs" / variant).glob("*/*/rep*.json")):
    r = json.loads(f.read_text())
    calls = []
    # tool outputs live in the transcript: pair each assistant tool call with its tool message
    outputs = {m.get("tool_call_id"): m.get("content") for m in r["messages"] or [] if m.get("role") == "tool"}
    for m in r["messages"] or []:
        for tc in m.get("tool_calls") or []:
            fn = tc.get("function", tc)
            args = fn.get("arguments")
            if isinstance(args, str):
                try: args = json.loads(args)
                except json.JSONDecodeError: args = {}
            calls.append({"name": fn.get("name"), "arguments": args, "output": outputs.get(tc.get("id"))})
    fake = SimpleNamespace(tool_calls=calls, stop_reason=SimpleNamespace(value=r["stop_reason"]), error=None)
    for k in ("success", "failure_stage", "failure_reason", "task_calls", "wasted_task_calls", "wasted_reasons"):
        r.pop(k, None)
    r.update(judge(specs[r["task"]], fake, None))
    f.write_text(json.dumps(r, indent=2, default=str))
    print(f.relative_to(HERE), r["success"], r["failure_stage"], r["wasted_task_calls"])
