#!/usr/bin/env bash
# Extend Haiku's always-right set from 150 to every usable question per dataset (main + hedged conditions). Batches API.
set -uo pipefail
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
echo "=== START $(date)"
.venv/bin/python v2/run/scripts/exp1/run_api_batch.py --specs v2/run/results/exp1/specs_haiku55_right_extra_all.jsonl \
    --out v2/run/results/exp1/exp1_haiku55_right_extra.jsonl --ledger v2/run/results/data/api_spend_v2.jsonl \
    --work_dir v2/run/results/exp1/batch_state_right_extra_haiku55
echo "=== END exit=$? $(date)"
echo ALL_DONE
