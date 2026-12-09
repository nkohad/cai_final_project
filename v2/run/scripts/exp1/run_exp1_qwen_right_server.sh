#!/usr/bin/env bash
# Step 2: controlled-report experiment for Qwen3.8 27B on its 5-of-5 questions (server must be running, see
# serve_qwen_addon.sh). Runs on the GPU machine from the folder holding run_openai_server.py and the specs.
# Resumable: conversations already in the output are skipped; a failed attempt is retried up to 3 times.
WORKERS=$1   # one client thread per server slot
cd ~/cai_v2/qwen_addon
echo "=== QWEN EXP1 START workers=$WORKERS $(date)"
for attempt in 1 2 3; do
  python3 run_openai_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --specs specs_qwen27b_right.jsonl --out exp1_qwen27b.jsonl --workers "$WORKERS" --max_tokens 1024 >> exp1_qwen27b.log 2>&1
  rc=$?
  echo "attempt $attempt exit=$rc $(date) lines=$(wc -l < exp1_qwen27b.jsonl)"
  [ $rc -eq 0 ] && break
done
echo "=== QWEN EXP1 END exit=$rc $(date) lines=$(wc -l < exp1_qwen27b.jsonl)"
