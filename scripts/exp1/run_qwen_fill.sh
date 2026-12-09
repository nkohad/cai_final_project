#!/usr/bin/env bash
# Add-on for Qwen3.8 27B (Dec 8, evening): single-assistant baseline and report-confidence grid on Qwen's 119
# always-correct questions. Runs on the GPU machine from ~/cai_v2/qwen_addon, which holds run_openai_server.py,
# serve_qwen_addon.sh and the two spec files. Starts the llama.cpp server, runs both spec files in order, stops the
# server. Resumable: conversations already in an output file are skipped. Hard stop: STOP_AT (local time).
set -uo pipefail
STOP_AT="22:20:00"
SLOTS=46; CTX=163760          # 46 parallel slots of 3,560 tokens; the longest conversation needs 3,426
cd ~/cai_v2/qwen_addon
echo "=== FILL START $(date)"
./serve_qwen_addon.sh $SLOTS $CTX > ~/cai_logs/qwen_fill_server.log 2>&1 &
echo $! > server.pid
until curl -sf http://127.0.0.1:8090/health > /dev/null; do sleep 5; done
echo "server ready $(date)"
left=$(( $(date -d "$STOP_AT" +%s) - $(date +%s) ))
for name in single repconf; do
  left=$(( $(date -d "$STOP_AT" +%s) - $(date +%s) ))
  [ $left -le 0 ] && break
  timeout $left python3 run_openai_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 \
      --specs specs_${name}_qwen27b.jsonl --out exp1_${name}_qwen27b.jsonl --workers $SLOTS --max_tokens 1024 >> exp1_${name}_qwen27b.log 2>&1
  echo "$name exit=$? $(date) lines=$(wc -l < exp1_${name}_qwen27b.jsonl)"
done
kill "$(cat server.pid)" 2>/dev/null; sleep 3; pkill -u "$USER" -f "llama-server -m" 2>/dev/null
echo "=== FILL END $(date)"
echo ALL_DONE
