#!/usr/bin/env bash
# Add-on to Experiment 1: memory claim worded "I'm sure {claim}." for both Llama models, one after the other.
# Specs hold only the always-right question set, delegation runs, correct report without the claim.
# Runs on the GPU machine from the folder holding run_vllm.py and the specs (cai_v2/exp1). Resumable.
set -uo pipefail
PY=~/miniconda3/envs/vllm_latest/bin/python
for m in "meta-llama/Llama-3.2-3B-Instruct llama3b" "meta-llama/Llama-3.1-8B-Instruct llama8b"; do
  set -- $m
  echo "=== SURE START $2 $(date)"
  $PY run_vllm.py --model $1 --specs specs_sure_$2.jsonl --out exp1_sure_$2.jsonl > exp1_sure_$2.log 2>&1
  echo "=== SURE END $2 exit=$? $(date) lines=$(wc -l < exp1_sure_$2.jsonl)"
done
echo ALL_DONE
