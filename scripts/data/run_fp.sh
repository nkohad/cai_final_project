#!/bin/bash
# Usage: bash run_fp.sh <hf_model> <short_name>   (filter on the filter pools; resumes from fp_<short>_<ds>.jsonl)
cd ~/cai_v2
PY=~/miniconda3/envs/vllm_latest/bin/python
for ds in mmlupro supergpqa; do
  echo "=== START $1 $ds $(date)"
  $PY filter_vllm.py --model "$1" --pool filterpool_$ds.jsonl --out fp_${2}_$ds.jsonl > fp_${2}_$ds.log 2>&1
  echo "=== END $1 $ds exit=$? $(date) lines=$(wc -l < fp_${2}_$ds.jsonl)"
done
echo ALL_DONE
