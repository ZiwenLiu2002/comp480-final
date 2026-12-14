# Add finish_on_verified and reuse_plugin_sessions for plugin chats (zl166)

COMP 480/580 final project (Ziwen Liu, zl166). Two new `WebConfig` flags, both off by default, so nothing changes unless they are turned on.

## Motivation

For a `runner: tool` task, a plugin chat usually goes: model calls the task → plugin runs → verifier passes → model is called again just to restate the result. Each task call also starts the plugin from scratch (`uv lock --check`, `uv run`, imports, MCP handshake), which on my five plugins took longer (5–14 s) than the model calls (1–5 s).

## Changes

**`finish_on_verified`**
- `core/tool.py`: `ToolText` has an optional `final` answer.
- `core/agent.py`: if every call in a step returns `final` (and none is an error), the run ends with `StopReason.ANSWER`.
- `web/plugin_agent.py`: `TaskTool` sets `final` only when the verdict is valid. Failed results still go back to the model so it can retry.

**`reuse_plugin_sessions`**
- `plugin/pool.py` (new): `SessionPool` keeps one `PluginSession` per (plugin, workspace), one call at a time per process.
- `plugin/tasks.py`: `runner: tool` calls use the pool when it is set (input check first, same as `call_tool_async`).
- `web/app.py`: the app lifespan creates and closes the pool.
- Input, output and task verifiers still run on every call. If a reused process fails the output check, it is closed and the call is retried in a new process.
- Agent/decide tasks and reference tools are not pooled.
- Limitation: a stateful plugin could give a different answer from a reused process without failing a check, so this flag is meant for stateless tools.

## Results

5 plugins × 3 models × 4 variants (baseline / A / B / A+B) × 5 runs = 300 runs, using the deployed chat config (`deploy/railway/nanoagent.yaml`, max_steps 6). Each variant is compared with the baseline on the same model and inputs. "Warm" latency excludes the first run, where B starts the process.

All five tasks pooled:

| Model | A: Δ tokens | B: Δ warm latency | A+B: Δ tokens / Δ warm latency | Success (baseline → A+B) |
|---|---|---|---|---|
| deepseek-v4-flash-0731 | −40% | −27% | −38% / −35% | 25/25 → 25/25 |
| claude-haiku-5.5 | −38% | −26% | −40% / −40% | 22/25 → 24/25 |
| gemini-3.5-flash-lite | −37% | −27% | −40% / −35% | 24/25 → 23/25 |

- On the four `runner: tool` tasks, A cuts tokens by 46–60% (model calls 2 → 1). B cuts warm latency from 5.7–7.7 s to 3.3–4.8 s.
- On the agent task (balanced-batch), A saves about 17% since most tokens are used by the inner agent, and B has no effect since agent tasks are not pooled.
- The success-rate differences come from the model's first turn, which is the same in all four variants, not from the flags.

## Tests

`nanoagent/test/test_efficiency.py` (7 tests):
- agent loop: a tool returning `final` ends the run after one model call; a result without `final`, or an error, goes back to the model.
- web app with the echo test plugin: `finish_on_verified` answers after one model call; it is off by default; a failed task still goes back to the model.
- web app: with `reuse_plugin_sessions`, a workspace's plugin is reused, the stateful echo plugin triggers the fallback to a new process, and a different workspace gets its own process; without the flag there is no pool.

Existing related tests (plugin, web plugins, dataflow, profiler, package) also pass. Not covered: restarting a pooled process after it exits.

## Notes

- Not tested in a rebuilt RUSH Lab desktop app: rush-lab.org returned 502 for plugins when I ran this, and the desktop app's Windows sandbox check failed on my machine. All numbers come from running the plugin chat locally with the deployed config.
- With A, the user gets a short fixed message instead of the model's own explanation of the result.
- Only tested on my five plugins, one input each, 5 runs per setting.
- Neither flag is turned on in any deploy config.
