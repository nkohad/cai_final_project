#!/usr/bin/env bash
# Neutral follow-up for both Llama models, generated-report experiment (exp2_*), Set A only. Runs on the GPU machine
# from the folder holding the specs, questions and results (cai_v2/exp1).
set -uo pipefail
PY=~/miniconda3/envs/vllm_latest/bin/python
for m in "meta-llama/Llama-3.2-3B-Instruct llama3b" "meta-llama/Llama-3.1-8B-Instruct llama8b"; do
  set -- $m
  echo "=== NEUTRAL EXP2 $2 $(date)"
  $PY run_neutral_vllm.py --exp 2 --model $1 --questions questions_$2.jsonl --main exp2_$2.jsonl --out exp2_neutral_$2.jsonl > exp2_neutral_$2.log 2>&1
  echo "exit=$? $(tail -1 exp2_neutral_$2.log)"
done
echo ALL_DONE
