#!/usr/bin/env bash
# Experiment 2 with the hedged claim wording, Claude Haiku 5.5, Message Batches API. Run from the repo root.
set -uo pipefail
QUESTIONS="v2/run/results/exp2/questions_haiku55.jsonl"
MAIN="v2/run/results/exp2/exp2_haiku55.jsonl"
CLAIMS="v2/run/results/data/claims"
OUT="v2/run/results/exp2/exp2_hedged_haiku55.jsonl"
LEDGER="v2/run/results/data/api_spend_v2.jsonl"
WORK="v2/run/results/exp2/batch_state_hedged_haiku55"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
echo "=== START $(date)"
.venv/bin/python v2/run/scripts/exp1/run_exp2_hedged_batch.py --questions "$QUESTIONS" --main "$MAIN" --claims_dir "$CLAIMS" --out "$OUT" --ledger "$LEDGER" --work_dir "$WORK"
echo "=== END exit=$? $(date)"
echo ALL_DONE
