#!/usr/bin/env bash
# The four harness variants, run at the same time so network and host load fall on all alike.
# usage: bash run_all.sh [reps]
set -u
cd "$(dirname "$0")"
REPS=${1:-5}
PY=../nanoagent/nanoagent/.venv/bin/python
MODELS="deepseek/deepseek-v4-flash-0731 anthropic/claude-haiku-5.5 google/gemini-3.5-flash-lite"
mkdir -p logs
$PY run_agent.py --models $MODELS --reps $REPS --variant baseline                                   > logs/baseline.log 2>&1 &
$PY run_agent.py --models $MODELS --reps $REPS --variant A_finish  --finish-on-verified             > logs/A_finish.log 2>&1 &
$PY run_agent.py --models $MODELS --reps $REPS --variant B_reuse   --reuse-sessions                 > logs/B_reuse.log 2>&1 &
$PY run_agent.py --models $MODELS --reps $REPS --variant AB        --finish-on-verified --reuse-sessions > logs/AB.log 2>&1 &
wait
