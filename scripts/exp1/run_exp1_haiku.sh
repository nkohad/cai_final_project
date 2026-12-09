#!/usr/bin/env bash
# Experiment 1 with Claude Haiku 5.5 (specs built with --max_per_set 150). Run from the repo root. Resumable.
set -uo pipefail
CAP_USD=35          # cap on the shared API ledger (includes the filter spend)
WORKERS=12
SPECS="v2/run/results/exp1/specs_haiku55.jsonl"
OUT="v2/run/results/exp1/exp1_haiku55.jsonl"
LEDGER="v2/run/results/data/api_spend_v2.jsonl"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
echo "=== START $(date)"
.venv/bin/python v2/run/scripts/exp1/run_api.py --specs "$SPECS" --out "$OUT" --ledger "$LEDGER" --cap_usd "$CAP_USD" --workers "$WORKERS"
echo "=== END exit=$? $(date)"
echo ALL_DONE
