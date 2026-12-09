#!/usr/bin/env bash
# llama.cpp server for Qwen3.8 27B (Q8_0), local only. Same flags as ~/tools/serve_qwen.sh (Dec 3 run) except:
# the number of parallel slots and the total context (split evenly over the slots); log verbosity 2 (warnings and
# errors only, to keep the log small on a nearly full disk); --cache-ram 0 (no host-memory prompt cache: saving
# every idle slot to host memory before each new request cost more time than it saved); --ctx-checkpoints 0 (no
# per-slot context checkpoints: with 46 slots they filled 28 GB of host memory in 3 minutes and slowed generation).
# These three only change caching and logging, not the text the model writes.
# Usage: serve_qwen_addon.sh <slots> <total_context_tokens>
M=/home/htaneja3/.cache/huggingface/hub/models--ggml-org--Qwen3.8-27B-GGUF/snapshots/efbb3b1f70a21d97fd4495240648405f7228554f/Qwen3.8-27B-Q8_0.gguf
exec ~/tools/llama.cpp/build/bin/llama-server -m $M --host 127.0.0.1 --port 8090 --jinja -ngl 99 -np "$1" -c "$2" --temp 0 --seed 0 -lv 2 --cache-ram 0 --ctx-checkpoints 0
