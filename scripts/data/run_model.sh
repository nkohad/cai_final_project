#!/bin/bash
# Usage: bash run_model.sh <hf_model> <short_name>
cd ~/cai_v2
PY=~/miniconda3/envs/vllm_latest/bin/python
for ds in mmlupro supergpqa; do
  echo "=== START $1 $ds $(date)"
  $PY filter_vllm.py --model "$1" --pool pool_$ds.jsonl --out filter_${2}_$ds.jsonl > filter_${2}_$ds.log 2>&1
  echo "=== END $1 $ds exit=$? $(date) lines=$(wc -l < filter_${2}_$ds.jsonl)"
done
echo ALL_DONE
