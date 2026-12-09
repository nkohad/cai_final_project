#!/usr/bin/env bash
# Step 1: 5-try test of Qwen3.8 27B on the 300 set-A questions (server must be running: serve_qwen_addon.sh 64 163840).
cd ~/cai_v2/qwen_addon
echo "=== QWEN 5-TRY START $(date)"
python3 filter_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --model_tag qwen27b --questions questions_qwen27b_setA.jsonl --out fp_qwen27b_setA.jsonl --sets_dir sets --workers 64 > fp_qwen27b_setA.log 2>&1
echo "=== QWEN 5-TRY END exit=$? $(date) lines=$(wc -l < fp_qwen27b_setA.jsonl)"
