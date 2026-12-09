#!/usr/bin/env bash
# Add-on to Experiment 1 (controlled report): the report states its answer with less confidence, for both Llama models.
# Runs on the GPU machine from the folder holding run_vllm.py and the specs. Resumable.
set -uo pipefail
PY=~/miniconda3/envs/vllm_latest/bin/python
for m in "meta-llama/Llama-3.2-3B-Instruct llama3b" "meta-llama/Llama-3.1-8B-Instruct llama8b"; do
  set -- $m
  echo "=== REPCONF START $2 $(date)"
  $PY run_vllm.py --model $1 --specs specs_repconf_$2.jsonl --out exp1_repconf_$2.jsonl > exp1_repconf_$2.log 2>&1
  echo "=== REPCONF END $2 exit=$? $(date) lines=$(wc -l < exp1_repconf_$2.jsonl)"
done
echo ALL_DONE
