#!/usr/bin/env bash
# Neutral re-ask control (Haiku 5.5, Batches API). Run from the repo root.
set -uo pipefail
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
.venv/bin/python v2/run/scripts/exp1/run_neutral_batch.py --specs v2/run/results/exp1/specs_haiku55.jsonl \
    --main v2/run/results/exp1/exp1_haiku55.jsonl --out v2/run/results/exp1/exp1_neutral_haiku55.jsonl \
    --ledger v2/run/results/data/api_spend_v2.jsonl --work_dir v2/run/results/exp1/batch_state_neutral_haiku55
echo ALL_DONE
