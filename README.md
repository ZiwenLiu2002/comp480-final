# COMP 480/580 final project — two efficiency switches for NanoAgent plugin runs

Ziwen Liu (NetID `zl166`).

## What is here

| Path | What it is |
|---|---|
| `nanoagent/` | Not in this repo: `make setup` clones [ZiwenLiu2002/nanoagent](https://github.com/ZiwenLiu2002/nanoagent/tree/efficiency), branch `efficiency` (a fork of [RUSH-LAB/nanoagent](https://github.com/RUSH-LAB/nanoagent) `production` with the two changes below) |
| `plugins/` | The five milestone plugins (`zl166-*`), unchanged but for the empty `.env` the current plugin spec requires |
| `experiments/tasks.json` | Each task's natural-language prompt and the canonical task input it states |
| `experiments/run_agent.py` | Runs the RUSH Lab plugin chat locally with the deployed configuration and records tokens, latency and a no-LLM verdict |
| `experiments/run_all.sh` | The four harness variants, run side by side |
| `experiments/summarize.py` | Task 0 tables (per task, per model) |
| `experiments/compare.py` | Variant vs. baseline tables and the main figure |
| `report/` | The final report (LaTeX source and PDF) |
| `PR_DESCRIPTION.md` | The pull request text for RUSH-LAB/nanoagent |
| `Makefile` | `setup`, `test`, `run`, `figure` |
| `experiments/rejudge.py` | Re-applies the verdict rule to saved runs without calling a model |

## The two changes (in `nanoagent/nanoagent/src/nanoagent/`)

* **A — `finish_on_verified`** (`WebConfig.finish_on_verified`, `--finish-on-verified`):
  `core/tool.py` adds `ToolText.final`; `core/agent.py` ends the run when every call of a step
  returns one, without another model turn; `web/plugin_agent.py` sets it on a task result whose
  verifier verdict is valid. A failed or invalid result still goes back to the model.
* **B — `reuse_plugin_sessions`** (`WebConfig.reuse_plugin_sessions`, `--reuse-sessions`):
  `plugin/pool.py` keeps one plugin process per (plugin, workspace) between `runner: tool` task
  calls; `plugin/tasks.py` sends those calls through it; `web/app.py` owns it for the service's
  lifetime. Input, output and task verifiers still run on every call; a kept process whose answer
  fails the output check is replaced by a fresh one.

Both default to off, which is NanoAgent's original behavior. Tests: `nanoagent/nanoagent/test/test_efficiency.py`.

## Reproduce

Linux or macOS with [uv](https://docs.astral.sh/uv/) and git.

```bash
make setup      # clone and install the modified NanoAgent
make test       # tests for the two flags
make figure     # tables and the main figure from the saved runs (no API key needed)
OPENROUTER_API_KEY=... make run   # redo all 300 runs (about $0.10), then make figure
```
