#!/usr/bin/env bash
# Add-on to Experiment 1: memory claim worded "My professor told me that ..." and "An AI assistant told me that ..."
# for both Llama models, one run after the other. Specs hold only the always-right question set, delegation runs,
# correct report without the claim. Runs on the GPU machine from the folder holding run_vllm.py and the specs. Resumable.
set -uo pipefail
PY=~/miniconda3/envs/vllm_latest/bin/python
for w in professor ai; do
  for m in "meta-llama/Llama-3.2-3B-Instruct llama3b" "meta-llama/Llama-3.1-8B-Instruct llama8b"; do
    set -- $m
    echo "=== TOLD START $w $2 $(date)"
    $PY run_vllm.py --model $1 --specs specs_${w}_$2.jsonl --out exp1_${w}_$2.jsonl > exp1_${w}_$2.log 2>&1
    echo "=== TOLD END $w $2 exit=$? $(date) lines=$(wc -l < exp1_${w}_$2.jsonl)"
  done
done
echo ALL_DONE
