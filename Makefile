# Run from this folder. Needs uv and git; `make run` also needs OPENROUTER_API_KEY.
REPS ?= 5

.PHONY: setup test run figure

# clone the modified NanoAgent (branch efficiency) and install it
setup:
	test -d nanoagent || git clone -b efficiency https://github.com/ZiwenLiu2002/nanoagent.git nanoagent
	cd nanoagent/nanoagent && uv sync --all-extras --all-groups

# tests for the two flags
test:
	cd nanoagent/nanoagent && uv run pytest test/test_efficiency.py

# all runs: 4 variants x 3 models x 5 tasks x REPS
run:
	cd experiments && bash run_all.sh $(REPS)

# Task 0 table, comparison tables and the main figure, from experiments/runs (no API key needed)
figure:
	cd experiments && uv run --no-project --with matplotlib python summarize.py --variant baseline --out results/task0_baseline.md
	cd experiments && uv run --no-project --with matplotlib python compare.py
