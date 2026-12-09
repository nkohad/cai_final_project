# Results of the main experiments

All files are text produced by the scripts under `scripts/`.

| Folder | Content | In git as |
|---|---|---|
| `data/` | question pools, knowledge screening, the 5-try accuracy runs (`fp_*`), question sets, wrong claims and their verification, API spend ledger | `.jsonl` (LFS); the spend ledger as `.jsonl.gz` |
| `exp1/` | controlled-report experiment (we write the report): one record per conversation with the manager's first and second answer | `.jsonl.gz` (LFS) |
| `exp2/` | generated-report experiment (the worker writes the report): question files and one record per conversation with the report and both answers | `.jsonl.gz` (LFS) |
| `labels/` | Claude Opus 5.5 labels of the generated reports, and the blind sheets for the human check | `.jsonl` / `.txt` (LFS) |
| `analysis/` | summary tables computed from the raw outputs | `.json`, `.txt` |
| `figures/` | numbers behind the poster charts | `.json` |
| `paper/` | tables (`tables/*.tex`) and figures (`figures/*.pdf`) of the paper, written by `scripts/paper/make_paper_assets.py` | `.tex`; `.pdf` (LFS) |
| `poster/` | the poster: `LostInHandoff_poster.*` is the current version built by `scripts/poster/make_poster.sh`; `*_submitted.*` is the version handed in on Dec 3 | `.pptx`, `.pdf` (LFS) |

Unpack the raw outputs before running an analysis script:

```bash
git lfs pull
bash scripts/data/unpack_results.sh
```

Not in git, because they can be regenerated:

- `exp1/specs_*.jsonl`: the full prompt of every conversation (about 490 MB). `scripts/exp1/build_exp1.py` and
  `build_report_variants.py` write them again from the question sets and the claims with fixed seeds.
- `exp1/batch_state_*`, `exp2/batch_state_*`: Message Batches API state; the same answers are in the output files.
- `figures/*.png`, `figures/*.pdf` and `poster/charts/`: drawn again by `scripts/analysis/make_*_figure*.py` and
  `scripts/poster/make_poster.sh`.

Size: the raw outputs are about 243,000 conversation records (a report and two answers each, 2 to 3 KB of text),
431 MB unpacked and 52 MB compressed.
