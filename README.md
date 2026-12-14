# COMP 480/580 final project

Ziwen Liu (NetID zl166). Two efficiency flags for NanoAgent plugin chats.

## Files

| Path | Description |
|---|---|
| `report/` | Final report (LaTeX and PDF) |
| `experiments/run_agent.py` | Runs the plugin chat locally with the deployed NanoAgent settings and saves tokens, latency and success for each run |
| `experiments/run_all.sh` | Runs the 4 variants (baseline, A, B, A+B) at the same time |
| `experiments/tasks.json` | Prompt and expected input for each task |
| `experiments/summarize.py` | Task 0 table |
| `experiments/compare.py` | Comparison tables and the main figure |
| `experiments/rejudge.py` | Recomputes success for saved runs (no model calls) |
| `experiments/runs/` | Saved results of all 300 runs |
| `experiments/results/` | Tables and the main figure |
| `plugins/` | The five milestone plugins (`zl166-*`), unchanged except for an empty `.env` |
| `PR_DESCRIPTION.md` | Pull request text for RUSH-LAB/nanoagent |
| `Makefile` | `setup`, `test`, `run`, `figure` |

The NanoAgent code is not in this repo. `make setup` clones it from
[ZiwenLiu2002/nanoagent](https://github.com/ZiwenLiu2002/nanoagent/tree/efficiency), branch `efficiency`,
which is [RUSH-LAB/nanoagent](https://github.com/RUSH-LAB/nanoagent) (`production`) plus my changes.

## Changes to NanoAgent

Both flags are in `WebConfig` and are off by default.

- **A, `finish_on_verified`**: if a task result passes its verifier, the chat ends without another model call. Failed results still go back to the model. Files: `core/tool.py`, `core/agent.py`, `web/plugin_agent.py`.
- **B, `reuse_plugin_sessions`**: keeps one plugin process per (plugin, workspace) for tool tasks instead of starting it on every call. Verifiers still run on every call. Files: `plugin/pool.py` (new), `plugin/tasks.py`, `web/app.py`.

Tests: `nanoagent/nanoagent/test/test_efficiency.py`.

## How to run

Needs Linux or macOS, [uv](https://docs.astral.sh/uv/) and git.

```bash
make setup      # clone and install the modified NanoAgent
make test       # run the tests for the two flags
make figure     # make the tables and main figure from the saved runs (no API key needed)
OPENROUTER_API_KEY=... make run   # redo all 300 runs (about $0.08), then run make figure
```
