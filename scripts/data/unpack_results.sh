#!/usr/bin/env bash
# Unpack the compressed raw results (model outputs, question files, API spend ledger) next to the .gz files.
# Run from the repo root after `git lfs pull`. The analysis scripts read the unpacked .jsonl files.
set -uo pipefail
R=v2/run/results
n=0
for f in "$R"/exp1/*.jsonl.gz "$R"/exp2/*.jsonl.gz "$R"/data/*.jsonl.gz; do
    [ -e "$f" ] || continue
    gzip -dkf "$f" && n=$((n + 1))
done
echo "unpacked $n files under $R"
