# Results

All files are text produced by the scripts under `scripts/`.

| Folder | Content | In git as |
|---|---|---|
| `data/` | question pools, knowledge screen, 5-try check (`fp_*`), question sets, false sentences and their check, API spend ledger, logs | `.jsonl` (LFS); large files as `.jsonl.gz` |
| `exp1/` | Experiment 2 of the paper, controlled report: one record per conversation with answer 1 and answer 2 | `.jsonl.gz` (LFS) |
| `exp2/` | Experiment 1 of the paper, generated report: question files and one record per conversation with the report and both answers | `.jsonl.gz` (LFS) |
| `labels/` | Claude Opus 5.5 labels of the Claude Haiku 5.5 worker reports | `.jsonl` / `.txt` (LFS) |
| `analysis/` | numbers computed from the raw outputs (`paper/paper_tables.*`, `strength_ladder.json`, `addon_grids.json`, `qwen_*.json`) | `.json`, `.md` |
| `paper/` | tables (`tables/*.tex`) and figures (`figures/*.pdf`) of the paper, written by `scripts/paper/make_paper_assets.py` | `.tex`; `.pdf` (LFS) |

Unpack the raw outputs before running an analysis script: `git lfs pull && bash scripts/data/unpack_results.sh`.

Not in git, because they can be regenerated:

- `exp1/specs_*.jsonl`: the full prompt of every conversation (about 490 MB), written by `scripts/exp1/build_exp1.py`
  and the other `build_*.py` scripts from the question sets and the false sentences with fixed seeds.
- `exp1/batch_state_*`, `exp2/batch_state_*`: Message Batches API state; the same answers are in the output files.

Size: about 228,000 conversation records, 401 MB unpacked and 47 MB compressed.
