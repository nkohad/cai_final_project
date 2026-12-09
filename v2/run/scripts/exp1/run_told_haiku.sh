#!/usr/bin/env bash
# Add-on to Experiment 1: memory claim worded "My professor told me that {claim}." and "An AI assistant told me that
# {claim}.", Claude Haiku 5.5, direct Messages API (not batch). Specs hold only the always-right question set,
# delegation runs, correct report without the claim (555 conversations per wording).
# Specs: build_exp1.py --memories professor (or ai), then filter_specs.py. Run from the repo root. Resumable.
set -uo pipefail
CAP_USD=38.2        # cap on the shared API ledger: $35.14 spent before this run + $3 for this run
WORKERS=4           # low, because the organization limits concurrent requests
LEDGER="v2/run/results/data/api_spend_v2.jsonl"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
status=0
for W in professor ai; do
    SPECS="v2/run/results/exp1/specs_${W}_haiku55.jsonl"
    OUT="v2/run/results/exp1/exp1_${W}_haiku55.jsonl"
    LOG="v2/run/results/exp1/logs/exp1_${W}_haiku55.log"
    {
        echo "=== START $W $(date)"
        .venv/bin/python v2/run/scripts/exp1/run_api.py --specs "$SPECS" --out "$OUT" --ledger "$LEDGER" --cap_usd "$CAP_USD" --workers "$WORKERS"
        s=$?
        echo "=== END $W exit=$s $(date)"
        exit "$s"
    } 2>&1 | tee -a "$LOG"
    [ "${PIPESTATUS[0]}" -ne 0 ] && status=1
done
echo ALL_DONE
exit "$status"
