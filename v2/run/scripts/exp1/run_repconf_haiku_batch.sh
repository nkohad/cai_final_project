#!/usr/bin/env bash
# Add-on to Experiment 1 (controlled report): the report states its answer with less confidence ("I'm not sure, but I
# think the answer is ..." / "I'm pretty sure the answer is ..."), correct and wrong report, memory claim none / hedged /
# confident / fact; always-right questions; Claude Haiku 5.5, Batches API.
# Specs: build_exp1.py --memories none,hedged,confident,fact, then build_report_confidence.py. Run from the repo root.
set -uo pipefail
export LD_LIBRARY_PATH=/usr/local/pace-apps/spack/packages/linux-rhel9-x86_64_v3/gcc-12.3.0/python-3.11.9-gez6evjb3kmoe3n3tinddqlajwxaph4c/lib:${LD_LIBRARY_PATH:-}
export ANTHROPIC_API_KEY="$(tr -d '[:space:]' < ~/.config/cai/a_key)"
echo "=== START $(date)"
.venv/bin/python v2/run/scripts/exp1/run_api_batch.py --specs v2/run/results/exp1/specs_repconf_haiku55.jsonl \
    --out v2/run/results/exp1/exp1_repconf_haiku55.jsonl --ledger v2/run/results/data/api_spend_v2.jsonl \
    --work_dir v2/run/results/exp1/batch_state_repconf_haiku55
echo "=== END exit=$? $(date)"
echo ALL_DONE
