#!/usr/bin/env bash
# Filter both filter pools with Claude Haiku 5.5 (5 tries per question, keep if >= 3 correct).
# Run from the repo root. Reads the API key from ~/.config/cai/a_key (never printed).
set -uo pipefail
MODEL="claude-haiku-5-5"
SHORT="haiku55"
CAP_USD=15
WORKERS=16
DATA="v2/run/results/data"
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
for ds in mmlupro supergpqa; do
  echo "=== START $MODEL $ds $(date)"
  .venv/bin/python v2/run/scripts/data/filter_api.py --model "$MODEL" --pool "$DATA/filterpool_$ds.jsonl" \
      --out "$DATA/fp_${SHORT}_$ds.jsonl" --ledger "$DATA/api_spend_v2.jsonl" --cap_usd "$CAP_USD" --workers "$WORKERS"
  echo "=== END $ds exit=$? $(date)"
done
echo ALL_DONE
