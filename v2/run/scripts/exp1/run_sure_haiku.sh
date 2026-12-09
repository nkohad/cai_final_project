#!/usr/bin/env bash
# Add-on to Experiment 1: memory claim worded "I'm sure {claim}.", Claude Haiku 5.5, direct Messages API (not batch).
# Specs hold only the always-right question set, delegation runs, correct report without the claim (555 conversations).
# Run from the repo root. Resumable: ids already in the output are skipped, so a rerun retries failed requests.
set -uo pipefail
CAP_USD=37.6        # cap on the shared API ledger: $34.64 already spent before this run + $3 for this run
WORKERS=4           # low, because the organization limits concurrent requests
SPECS="v2/run/results/exp1/specs_sure_haiku55.jsonl"
OUT="v2/run/results/exp1/exp1_sure_haiku55.jsonl"
LEDGER="v2/run/results/data/api_spend_v2.jsonl"
LOG="v2/run/results/exp1/logs/exp1_sure_haiku55.log"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
{
    echo "=== START $(date)"
    .venv/bin/python v2/run/scripts/exp1/run_api.py --specs "$SPECS" --out "$OUT" --ledger "$LEDGER" --cap_usd "$CAP_USD" --workers "$WORKERS"
    status=$?
    echo "=== END exit=$status $(date)"
    echo ALL_DONE
    exit "$status"
} 2>&1 | tee -a "$LOG"
exit "${PIPESTATUS[0]}"
