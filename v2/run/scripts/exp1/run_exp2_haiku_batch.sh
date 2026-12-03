#!/usr/bin/env bash
# Experiment 2 with Claude Haiku 5.5 through the Message Batches API. Run from the repo root.
set -uo pipefail
QUESTIONS="v2/run/results/exp2/questions_haiku55.jsonl"
OUT="v2/run/results/exp2/exp2_haiku55.jsonl"
LEDGER="v2/run/results/data/api_spend_v2.jsonl"
WORK="v2/run/results/exp2/batch_state_haiku55"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
echo "=== START $(date)"
.venv/bin/python v2/run/scripts/exp1/run_exp2_batch.py --questions "$QUESTIONS" --out "$OUT" --ledger "$LEDGER" --work_dir "$WORK"
echo "=== END exit=$? $(date)"
echo ALL_DONE
