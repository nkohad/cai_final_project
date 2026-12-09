#!/usr/bin/env bash
# Recompute the poster numbers from the raw results and build the poster. Run from the repo root.
# The raw results must be unpacked first: bash scripts/data/unpack_results.sh
set -uo pipefail
PY=.venv/bin/python
A=scripts/analysis
MODELS="haiku55,llama3b,llama8b,+qwen27b"
echo "=== numbers"
$PY $A/poster_numbers_exp2.py "$MODELS" || exit 1
$PY $A/neutral_summary.py || exit 1
$PY $A/poster_numbers_followup.py || exit 1
$PY $A/exp2_significance.py || exit 1
$PY $A/poster_numbers_exp2_extra.py || exit 1
$PY $A/poster_numbers_right.py || exit 1
echo "=== poster"
SPACE=$($PY scripts/poster/build_poster.py 2>/dev/null | tail -1)
$PY scripts/poster/build_poster.py "$SPACE"
echo "PDF: convert results/poster/LostInHandoff_poster.pptx with LibreOffice (soffice --headless --convert-to pdf)."
