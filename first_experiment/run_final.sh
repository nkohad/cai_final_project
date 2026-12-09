#!/usr/bin/env bash
# Final Experiment 1 for one model: filter the shared pool for this model, then run every kept question.
#   bash run_final.sh haiku55  anthropic claude-haiku-5-5 8
#   bash run_final.sh llama3b  ollama    llama3.2:3b      1
#   bash run_final.sh llama8b  ollama    llama3.1:8b      1
# Anthropic runs need ANTHROPIC_API_KEY. Both steps resume if rerun.
set -euo pipefail
TAG=$1; BACKEND=$2; MODEL=$3; WORKERS=${4:-1}
PY=${PY:-$HOME/.venvs/lost-in-handoff/bin/python}
cd "$(dirname "$0")"
mkdir -p results/final/logs
$PY code/build_final_data.py filter --pool data/final/pool300.jsonl --backend "$BACKEND" --model "$MODEL" \
    --workers "$WORKERS" --out "data/final/items_$TAG.jsonl"
$PY code/run_final.py --data "data/final/items_$TAG.jsonl" --backend "$BACKEND" --model "$MODEL" \
    --workers "$WORKERS" --out "results/final/exp1_$TAG.jsonl"
