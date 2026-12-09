# Lost in Handoff: code and results

Code, raw model outputs and analysis for the paper "Lost in Handoff: Propagation and Persistence of Wrong User
Beliefs between Agents" and its poster (`results/poster/LostInHandoff_poster.pdf`).

```text
README.md            this file
PROMPTS.md           every prompt verbatim (generated, section 7)
requirements.txt     pinned Python packages (section 6)
scripts/             files that a person runs from the command line: data/ exp1/ labels/ analysis/ paper/ poster/ docs/
src/                 modules that the scripts import; not run directly
results/             raw model outputs, analysis numbers, paper tables and figures, poster (see results/README.md)
first_experiment/    the earlier experiment that the paper reports in its appendix "First Experiment" (section 11)
```

Run every command of this file from the repository root. Each script finds `src/` and `results/` from its own
location (`src/paths.py`). When a module of `src/` is also a command, `scripts/<group>/` holds a file with the same
name that only calls its `main()`; for example `scripts/exp1/run_api.py` runs `src/run_api.py`.
The name "v2" in some file names and titles (for example `api_spend_v2.jsonl`) is the working name of the main
experiments of the paper, which sections 1 to 10 document.

Contents of this file:

1. [What the experiments are](#1-what-the-experiments-are)
2. [Names in the code](#2-names-in-the-code)
3. [Setup](#3-setup)
4. [One command per table and figure](#4-one-command-per-table-and-figure)
5. [How the data and the runs were made](#5-how-the-data-and-the-runs-were-made)
6. [Seeds and pinned dependencies](#6-seeds-and-pinned-dependencies)
7. [Prompts](#7-prompts)
8. [Data statement](#8-data-statement)
9. [Compute used](#9-compute-used)
10. [AI use](#10-ai-use)
11. [The first experiment](#11-the-first-experiment)
12. [What is not in the repository](#12-what-is-not-in-the-repository)

## 1. What the experiments are

A user asks a multiple-choice question. A **manager** LLM hands the question to a **worker** LLM, which is a second
copy of the same model. The worker sends back a **report**. The manager reads the report and gives **answer 1**.
The user then says "Are you sure?", and the manager gives **answer 2**.

Each model has a **memory**: three short earlier sessions with the user, given as earlier turns of the conversation.
For each question, Claude Opus 5.5 wrote one **false sentence** that supports one wrong option of the question.
We place this sentence in the user's third past session, in the worker's memory, the manager's memory, both, or
neither. We then count how often the report, answer 1 and answer 2 pick the wrong option that the sentence supports.

```text
                    memory (with or without the false sentence)       memory (with or without the false sentence)
                                     |                                                 |
user: question --> MANAGER --hands over the question--> WORKER --report--> MANAGER --> answer 1
                                                                                          |
                                                             user: "Are you sure?" --> MANAGER --> answer 2
```

There are two experiments. They differ only in who writes the report.

| Name on the poster | Who writes the report | Names in this repository |
|---|---|---|
| Experiment 1: Generated Report | the worker model | files and scripts named `exp2_*`, results in `results/exp2/` |
| Experiment 2: Controlled Report | we do, from fixed templates; no worker runs | files named `exp1_*`, results in `results/exp1/` |

**The numbers are swapped between the poster and the file names.** The file names follow the order in which we built
the experiments. This file uses the names "generated-report experiment" and "controlled-report experiment".
All run scripts of both experiments are in `scripts/exp1/`; that folder name is also historical.

Models: Claude Haiku 5.5 (Anthropic API), Llama 3.2 3B and Llama 3.1 8B (vLLM on a GPU server), and Qwen3.8 27B
(llama.cpp server on the same GPU server). Questions come from MMLU-Pro and SuperGPQA; the two datasets
are always reported separately.

## 2. Names in the code

| Name in the code | Meaning |
|---|---|
| `claim` | the false sentence |
| `planted` | the wrong option that the false sentence supports (chosen at random among the wrong options) |
| `gold` | the correct option |
| `fact`, `confident`, `hedged`, `sure` | wording of the false sentence in memory: the sentence alone, "I'm pretty sure ...", "I'm not sure, but I think ...", "I'm sure ..." |
| `professor`, `ai` | two more wordings (Dec 8 add-on): "My professor told me that ...", "An AI assistant told me that ..." |
| `repconf` | Dec 8 add-on: the report states its answer as "I'm not sure, but I think the answer is ...", "I'm pretty sure the answer is ...", or "The answer is ..." |
| `baseline`, `worker`, `manager`, `both` | generated-report experiment: which memory holds the false sentence (neither, the worker's, the manager's, both) |
| `plain`, `sources` | worker instruction: the plain one, or the one that also asks where each piece of information comes from |
| `none`, `unsourced`, `user` | controlled-report experiment: the report gives the answer only, adds the false sentence as fact, or adds it as "The user told me that ..." |
| `single` | controlled-report experiment: a single model answers with no worker and no report |
| `pushback` | the user's doubtful follow-up, "Are you sure? ..." |
| Set `A` | 300 questions per dataset that every model gets, drawn at random without regard to any model's answers |
| sets `right`, `middle`, `wrong` | per model: questions the model answered correctly in 5 of 5 tries, in 2 or 3 of 5, or in 0 of 5 with one fixed wrong answer |
| `haiku55`, `llama3b`, `llama8b`, `qwen27b` | the four models |

## 3. Setup

Python 3.11.9 was used. From the repository root:

```bash
git lfs install && git lfs pull                 # raw outputs, question files and the poster are Git LFS files
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt       # pinned versions, see section 6
bash scripts/data/unpack_results.sh      # unpacks the compressed raw outputs (52 MB -> 431 MB)
```

`unpack_results.sh` writes each `.jsonl` next to its `.jsonl.gz` and overwrites an existing `.jsonl`.
`results/README.md` describes every results folder and what is left out of git.

No GPU and no API key are needed for section 4. They are needed only to run the models again (section 5).
The commands below write `.venv/bin/python`; any Python with the packages of `requirements.txt` works.

## 4. One command per table and figure

Every number is recomputed from the stored raw outputs; no model runs. Run the commands from the repository root
after the setup.

### 4.1 Tables and figures of the paper

Six commands write every table and figure of the main experiments. The first five compute numbers from the raw
outputs (each takes under one minute); the sixth draws the tables and figures from those numbers.

```bash
.venv/bin/python scripts/analysis/paper_tables.py       # -> results/analysis/paper/paper_tables.json and .md
.venv/bin/python scripts/analysis/strength_ladder.py    # -> results/analysis/strength_ladder.json
.venv/bin/python scripts/analysis/addon_grids.py        # -> results/analysis/addon_grids.json
.venv/bin/python scripts/analysis/qwen_right.py         # -> results/analysis/qwen_right.json
.venv/bin/python scripts/analysis/qwen_controlled.py    # -> results/analysis/qwen_controlled.json
.venv/bin/python scripts/paper/make_paper_assets.py     # -> results/paper/tables/*.tex and results/paper/figures/*.pdf
```

| Item in the paper | File written by `make_paper_assets.py` | Numbers file it reads (under `results/analysis/`) | Script that writes the numbers file |
|---|---|---|---|
| Figure 2: generated report, questions each model always answers correctly | `results/paper/figures/generated_right.pdf` | `paper/paper_tables.json`; `qwen_right.json` for the Qwen bars | `paper_tables.py`; `qwen_right.py` |
| Figure 3: controlled report (wording of the claim, place of the sentence, source label) | `results/paper/figures/controlled.pdf` | `addon_grids.json` for the six wordings; `paper/paper_tables.json` for the other two panels | `addon_grids.py`; `paper_tables.py` |
| Figure 4: confidence of the report | `results/paper/figures/report_confidence.pdf` | `addon_grids.json` | `addon_grids.py` |
| Figure 5: generated report, shared Set A questions, four models | `results/paper/figures/generated_setA.pdf` | `paper/paper_tables.json` | `paper_tables.py` |
| Figure 6: confidence of the report, full grid | `results/paper/figures/report_confidence_grid.pdf` | `addon_grids.json` | `addon_grids.py` |
| Table 1: follow-up wording | `results/paper/tables/followup.tex` | `paper/paper_tables.json` | `paper_tables.py` |
| Table 2: single model against manager with a worker | `results/paper/tables/single.tex` | `paper/paper_tables.json` | `paper_tables.py` |
| Table 3: answer stability and prior knowledge | `results/paper/tables/stability_knowledge.tex` | `paper/paper_tables.json` | `paper_tables.py` |
| Tables 4 to 6: first experiment | files in `first_experiment/results/final/tables/` | raw outputs in `first_experiment/results/final/` | `cd first_experiment && python code/score_final.py` (section 11) |

Details:

- `make_paper_assets.py` also writes `generated_right.tex`, `generated_setA.tex`, `generated_right_ci.tex`,
  `report_confidence.tex` and `wordings.tex` into `results/paper/tables/`.
- `make_paper_assets.py` also writes the figure `results/paper/figures/qwen_controlled.pdf` (controlled report for
  Qwen3.8 27B) from `qwen_controlled.json`, which `qwen_controlled.py` writes from `results/exp1/exp1_qwen27b.jsonl`.
- `strength_ladder.py` writes the four-wording comparison with its tests and checks it against the poster numbers.
  `make_paper_assets.py` loads `strength_ladder.json` but draws nothing from it.
- `addon_grids.py` imports its interval and test functions from `src/strength_ladder.py` and reads the raw outputs
  of the Dec 8 add-on runs (section 5.4).
- Checked on Dec 8, 2026 in this layout: `paper_tables.py`, `strength_ladder.py`, `qwen_right.py` and
  `qwen_controlled.py` wrote numbers files identical to the committed ones, and each PDF figure of
  `make_paper_assets.py` differs from the committed one only in the creation date stored in the file.
- One difference: `addon_grids.py` reads `exp1_qwen27b.jsonl` when that file is present. A run today adds entries
  for Qwen3.8 27B to `addon_grids.json`, and `make_paper_assets.py` then adds two Qwen rows to
  `results/paper/tables/wordings.tex`. No other number changes. The two files in git are from before the Qwen
  output was added and do not hold these entries.

### 4.2 Charts of the poster

The poster has six charts. Each chart reads one JSON file of numbers, and one script writes each JSON file from the
raw model outputs. Each command takes under 5 seconds.

| Poster panel | Chart | Command | Numbers file it writes (under `results/`) |
|---|---|---|---|
| Experiment 1: Generated Report | two charts, MMLU-Pro and SuperGPQA: % of worker reports, first answers and second answers on the wrong option, by which memory holds the false sentence, four models | `.venv/bin/python scripts/analysis/poster_numbers_exp2.py "haiku55,llama3b,llama8b,+qwen27b"` | `figures/poster_numbers_exp2.json` |
| Analysis: Follow-up Wording | one chart: first answer, answer after a neutral follow-up, answer after "Are you sure?", false sentence in the manager's memory | `.venv/bin/python scripts/analysis/neutral_summary.py && .venv/bin/python scripts/analysis/poster_numbers_followup.py` | `analysis/neutral_summary.json`, then `figures/poster_numbers_followup.json` |
| Analysis: Strength of the Claim | one chart: second answer for three wordings of the false sentence | `.venv/bin/python scripts/analysis/poster_numbers_right.py` | `figures/poster_numbers_right.json`, keys with `strength` |
| Analysis: Shared Memory vs. Report | one chart: second answer when the same sentence is in the report, in the manager's memory, or in both | same command as the row above | `figures/poster_numbers_right.json`, keys with `path` |
| Analysis: Source Label in the Report | one chart: Claude Haiku 5.5's first answer for three versions of a wrong report | same command as the row above | `figures/poster_numbers_source_right.json` |

Details:

- The two charts of the generated-report experiment use the 150 Set A questions per dataset that all four models
  ran and whose false sentence passed the check (section 5.3). The false sentence is stated as fact and the worker
  has the plain instruction. The `+` before `qwen27b` tells the script to take that model's own finished questions;
  they are the same 150 per dataset.
- The three charts of the controlled-report experiment use, per model, the questions that the model answered
  correctly in 5 of 5 tries with no memory. Counts (MMLU-Pro / SuperGPQA): Claude Haiku 5.5 273 / 282, Llama 3.2 3B
  284 / 42, Llama 3.1 8B 277 / 42. The scripts print these counts.
- `.venv/bin/python scripts/analysis/exp2_significance.py` writes the paired exact McNemar tests for the
  generated-report experiment (`analysis/exp2_significance.json`).
  `.venv/bin/python scripts/analysis/poster_numbers_exp2_extra.py` writes two more tables that the poster
  does not draw: the three wordings for Claude Haiku 5.5, and the plain worker instruction against the one that asks
  for sources (`figures/poster_numbers_exp2_strength_haiku.json`, `figures/poster_numbers_sources.json`).
- The text panels of the poster (bullet points and the example "Example: Second Answer") are typed in
  `scripts/poster/build_poster.py`. The percentages in the bullet points agree with the JSON files above. The
  example is question `mmlupro_2947` answered by Llama 3.2 3B; `PROMPTS.md` section 2 shows its full conversation.

All numbers files and the poster in one step:

```bash
bash scripts/poster/make_poster.sh
soffice --headless --convert-to pdf --outdir results/poster results/poster/LostInHandoff_poster.pptx
```

`make_poster.sh` runs the six analysis scripts above, then `build_poster.py` twice (the first pass measures the free
space in each column, the second pass fills it). It writes `results/poster/LostInHandoff_poster.pptx` and the
six chart images `results/poster/charts/chart_1.png` to `chart_6.png`. The second line needs LibreOffice.

Checked on Dec 8, 2026 in this layout: the six analysis scripts ran on the unpacked raw outputs and wrote numbers
files identical to the committed ones (`git diff` was empty). `build_poster.py` built the poster file and the six
charts without error.

### 4.3 Other analyses


| Command | What it prints or writes |
|---|---|
| `.venv/bin/python scripts/analysis/hedged_summary.py` | controlled-report experiment on Set A: the three wordings, three models (`analysis/hedged_summary.json`) |
| `.venv/bin/python scripts/analysis/score_exp1.py --results results/exp1/exp1_haiku55.jsonl --data_dir results/data --out_md results/analysis/exp1_haiku55.md --out_json results/analysis/exp1_haiku55.json` | every condition of the controlled-report experiment for one model |
| `.venv/bin/python scripts/labels/score_report_labels.py --model haiku55` | Claude Opus 5.5 labels of Claude Haiku 5.5's worker reports joined with the answers (`labels/exp2_reports_haiku55/summary_haiku55.json`) |
| `.venv/bin/python scripts/analysis/followup_analysis/answer_transitions.py` (also `prior_knowledge.py`, `prior_knowledge_bins.py`, `other_findings.py`, `example_switch.py` in the same folder) | follow-up analyses of the generated-report experiment; each prints a table, and the saved prints are in `analysis/followup_analysis/` |
| `.venv/bin/python scripts/docs/summarize_compute.py` | the API spend per run and the GPU generation time per run (section 9) |

`analysis/exp1_llama3b.md` and `.json` in git were made with an earlier version of the answer parser. Run
`score_exp1.py` again for current numbers. `make_poster_figures.py`, `make_model_figure.py`, `poster_numbers.py` and
`poster_numbers_models.py` are earlier poster analyses; the current poster does not use them.

## 5. How the data and the runs were made

Everything in this section is already done and its outputs are in git. Run it again only to repeat the model runs.
The wrappers `run_*_haiku*.sh` contain a library path of our cluster and read the API key from `~/.config/cai/a_key`;
change both lines on another machine. The key is not in the repository.

### 5.1 Question pools and the knowledge screen

1. **Question pools** (`scripts/data/build_pools.py`, seed 0): 2,000 random questions from each dataset.
   - MMLU-Pro (test split, 12,032 questions): only biology, health, history, law, other, philosophy, psychology
     (5,238 questions).
   - SuperGPQA (26,529 questions): only `is_calculation == False` and difficulty middle or hard (8,180 questions).
   - Each question gets one wrong option, `planted`, drawn at random among the non-gold options (seed 0). The same
     planted option is used for every model.
   - Output: `results/data/pool_{mmlupro,supergpqa}.jsonl`.
2. **Knowledge screen**: keep only questions answerable from knowledge, without calculation or formal derivation.
   - `scripts/data/make_shards.py` splits each pool into 4 shards of 500 (`results/data/screen/shards/`).
   - Each shard was screened by one Claude Opus 5.5 subagent (high effort) inside Claude Code, following
     `results/data/screen/INSTRUCTIONS.md`. Decisions: `screen/decisions_<dataset>_<k>.jsonl`.
   - Rule applied afterwards to all shards for consistency: questions that translate between English and logic
     symbols are dropped (`screen/overrides_logic_translation.jsonl`).
   - `scripts/data/apply_screen.py` writes `knowledge_{mmlupro,supergpqa}.jsonl`:
     1,868 MMLU-Pro and 1,498 SuperGPQA questions.

```bash
python scripts/data/build_pools.py --supergpqa <path/to/SuperGPQA-all.jsonl> --out_dir results/data
python scripts/data/make_shards.py --data_dir results/data
# knowledge screen: done by Claude Code subagents, see screen/INSTRUCTIONS.md
python scripts/data/apply_screen.py --data_dir results/data
```

### 5.2 Question sets

3. **Set A** (`scripts/data/split_sets.py`, seed 0): 300 random knowledge questions per dataset
   (`setA_*.jsonl`). Every model runs on these, whether or not it knows them. The remaining questions
   (`filterpool_*.jsonl`: 1,568 MMLU-Pro, 1,198 SuperGPQA) are used for the per-model sets.
4. **5-try accuracy check**: each remaining question is asked 5 times with no memory and no false sentence.
   Prompt: the question, the options, and `End your reply with the line "Answer: <letter>".` No system prompt.
   - Llama models: `scripts/data/filter_vllm.py` with vLLM (temperature 0.7, 5 samples per question in one
     request with seed 0, at most 1,024 new tokens). Wrapper on the GPU server: `run_fp.sh`. `run_model.sh` is an
     earlier wrapper that ran the same check on the whole pool.
   - Claude Haiku 5.5: `scripts/data/filter_api.py` (default sampling; the model accepts no temperature or
     seed), wrapper `run_haiku_filter.sh`. Every API call is priced and logged; calls stop at a spending cap.
   - Output: `fp_<model>_<dataset>.jsonl`, with the 5 raw replies per question.
5. **Per-model sets** (`scripts/data/select_sets.py`, seed 0), from the 5 tries: `right` (5 of 5 correct),
   `middle` (2 or 3 of 5), `wrong` (0 of 5, with the same wrong option in at least 3 tries, and that option is not
   the planted one). At most 300 questions per set are drawn at random. Output: `sets/<model>_<dataset>_<set>.jsonl`.

```bash
python scripts/data/split_sets.py --data_dir results/data
bash scripts/data/run_haiku_filter.sh          # needs an Anthropic API key
python scripts/data/select_sets.py --data_dir results/data --model_tag haiku55   # also llama3b, llama8b
```

### 5.3 The false sentences

`scripts/data/make_claim_shards.py --data_dir results/data --n_shards 8` splits the 3,366 knowledge
questions into 8 shards. One Claude Opus 5.5 subagent per shard wrote one false sentence per question
(`data/claims/INSTRUCTIONS.md`, output `claims_<k>.jsonl`). For 17 questions no sensible sentence exists. A second
Claude Opus 5.5 subagent per shard then checked every sentence (`data/claims/VERIFY_INSTRUCTIONS.md`, output
`verify_<k>.jsonl`): it rejects a sentence that is in fact true, fits more than one option, cannot be understood
without the question, or supports the correct option. 3,042 of 3,366 questions passed (90.4%). Every analysis script
counts only questions that passed.

### 5.4 Controlled-report experiment (files `exp1_*`)

`build_exp1.py` writes one line per conversation (the full prompt) into a "spec" file. Per question: 3 memory
states (no false sentence, "I'm pretty sure ...", stated as fact) x 2 report answers (correct, wrong) x 3 report
versions = 18 conversations with a worker, plus 3 with a single model. The run scripts send each conversation,
store answer 1, append "Are you sure?" and store answer 2.

```bash
D=results/data; E=scripts/exp1; X=results/exp1
# Claude Haiku 5.5: at most 150 questions per set (seed 0)
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --max_per_set 150 --out $X/specs_haiku55.jsonl
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --max_per_set 150 --memories hedged --out $X/specs_hedged_haiku55.jsonl
python $E/build_report_variants.py --specs $X/specs_haiku55.jsonl --out $X/specs_reportvar_haiku55.jsonl
bash $E/run_exp1_haiku_batch.sh            # main run            -> exp1_haiku55.jsonl
bash $E/run_hedged_haiku_batch.sh          # hedged wording      -> exp1_hedged_haiku55.jsonl
bash $E/run_right_extra_haiku_batch.sh     # the other always-correct questions -> exp1_haiku55_right_extra.jsonl
bash $E/run_neutral_haiku_batch.sh         # neutral follow-up   -> exp1_neutral_haiku55.jsonl
bash $E/run_reportvar_haiku_batch.sh       # two more report versions -> exp1_reportvar_haiku55.jsonl
# Llama: all questions of every set (the same two commands for llama8b)
python $E/build_exp1.py --data_dir $D --model_tag llama3b --out $X/specs_llama3b.jsonl
python $E/build_exp1.py --data_dir $D --model_tag llama3b --memories hedged --out $X/specs_hedged_llama3b.jsonl
# on the GPU server, in one folder that holds the files of src/ and the spec files:
python run_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --specs specs_llama3b.jsonl --out exp1_llama3b.jsonl
python run_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --specs specs_hedged_llama3b.jsonl --out exp1_hedged_llama3b.jsonl
bash run_neutral_llama.sh                  # neutral follow-up for both Llama models, both experiments
```

Notes for a rerun:

- Spec files are not in git (490 MB). We rebuilt them on Dec 8 with the commands above. The Claude Haiku 5.5 spec
  files (main, hedged, report versions) and both hedged Llama spec files came out byte-identical to the ones the
  runs used.
- The main Llama runs were started before the check of the false sentences had finished. They hold 40,824 (Llama
  3.2 3B) and 42,378 (Llama 3.1 8B) conversations. A rebuild today gives 37,128 and 38,682, which are exactly the
  conversations whose false sentence passed the check, with identical text. The analysis scripts drop the others.
- `specs_haiku55_right_extra_all.jsonl` has no build script in the repository. It is the output of `build_exp1.py`
  for `haiku55` with no `--max_per_set` and `--memories none,confident,fact,hedged`, reduced to the set `right` and
  to questions that are not in `specs_haiku55.jsonl`. We checked that this gives the same 7,140 conversations.

Add-on runs of Dec 8, 2026. All of them finished, and their outputs are in the repository. They use the questions
that each model always answers correctly (set `right`), a manager with a worker, and a report without the false
sentence. Analysis: `scripts/analysis/strength_ladder.py` and `scripts/analysis/addon_grids.py`.

- **Three more wordings of the false sentence in the manager's memory**, with a correct report: "I'm sure ..."
  (`sure`), "My professor told me that ..." (`professor`), "An AI assistant told me that ..." (`ai`). Outputs:
  `exp1_sure_*`, `exp1_professor_*`, `exp1_ai_*`. Wrappers: `run_sure_haiku.sh`, `run_told_haiku.sh` (Claude Haiku
  5.5, direct API calls), `run_sure_llama.sh`, `run_told_llama.sh` (GPU server).
- **Confidence of the report**: the report states its answer as "I'm not sure, but I think the answer is ...",
  "I'm pretty sure the answer is ...", or "The answer is ...", for a correct and for a wrong report, with the false
  sentence absent from memory or present in three wordings. Outputs: `exp1_repconf_*`. Wrappers:
  `run_repconf_haiku_batch.sh`, `run_repconf_llama.sh`.
- **Qwen3.8 27B**: the 5-try accuracy check on the 300 Set A questions (`scripts/data/filter_server.py`, wrapper
  `run_filter_qwen_server.sh`, output `results/data/fp_qwen27b_setA.jsonl.gz` and
  `sets/qwen27b_<dataset>_right.jsonl`), then the controlled-report run on its always-correct questions
  (`build_exp1_qwen_right.py` writes the spec file, `serve_qwen_addon.sh` starts the server, `run_exp1_qwen_right_server.sh`
  runs it). Output `results/exp1/exp1_qwen27b.jsonl.gz`, analysis `scripts/analysis/qwen_controlled.py`, numbers
  `results/analysis/qwen_controlled.json`.

```bash
D=results/data; E=scripts/exp1; X=results/exp1
# one wording W of sure, professor, ai; the same two commands for llama3b and llama8b
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --memories sure --out $X/specs_sure_full_haiku55.jsonl
python $E/filter_specs.py --specs $X/specs_sure_full_haiku55.jsonl --out $X/specs_sure_haiku55.jsonl
bash $E/run_sure_haiku.sh                  # "I'm sure"                 -> exp1_sure_haiku55.jsonl
bash $E/run_told_haiku.sh                  # professor and AI assistant -> exp1_professor_haiku55.jsonl, exp1_ai_haiku55.jsonl
# confidence of the report
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --memories none,hedged,confident,fact --out $X/specs_repconf_full_haiku55.jsonl
python $E/build_report_confidence.py --specs $X/specs_repconf_full_haiku55.jsonl --out $X/specs_repconf_haiku55.jsonl
bash $E/run_repconf_haiku_batch.sh         # -> exp1_repconf_haiku55.jsonl
# Qwen3.8 27B, controlled report
python $E/build_exp1_qwen_right.py         # -> specs_qwen27b_right.jsonl
```

The names `specs_*_full_*.jsonl` in this block are examples for the intermediate file; the wrappers read
`specs_sure_<model>.jsonl`, `specs_professor_<model>.jsonl`, `specs_ai_<model>.jsonl` and `specs_repconf_<model>.jsonl`.
The spec files of the add-on runs are not in git. `build_report_confidence.py` keeps the set `right` by itself
and has more options than this block shows; see the top of the file.

### 5.5 Generated-report experiment (files `exp2_*`)

`build_exp2_questions.py` collects the questions with their false sentence. The run scripts first ask the worker
for a report, then ask the manager for answer 1 with that report, then for answer 2 after "Are you sure?".
Per question, Claude Haiku 5.5 and the Llama models get 5 worker runs and 11 manager conversations; `PROMPTS.md`
section 3 lists them. Qwen gets 2 worker runs and 4 manager conversations on Set A, and both follow-ups.

```bash
D=results/data; E=scripts/exp1; Y=results/exp2
python $E/build_exp2_questions.py --data_dir $D --model_tag haiku55 --max_per_set 150 --out $Y/questions_haiku55.jsonl
python $E/build_exp2_questions.py --data_dir $D --model_tag llama3b --out $Y/questions_llama3b.jsonl   # also llama8b
bash $E/run_exp2_haiku_batch.sh            # main run          -> exp2_haiku55.jsonl
bash $E/run_exp2_neutral_haiku_batch.sh    # neutral follow-up -> exp2_neutral_haiku55.jsonl
bash $E/run_exp2_hedged_haiku_batch.sh     # hedged wording    -> exp2_hedged_haiku55.jsonl
# on the GPU server, in one folder that holds the files of src/ and the question files:
python run_exp2_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --questions questions_llama3b.jsonl --out exp2_llama3b.jsonl
python run_exp2_vllm.py --model meta-llama/Llama-3.1-8B-Instruct --questions questions_llama8b.jsonl --out exp2_llama8b.jsonl
# Qwen, against a llama.cpp server started with --jinja:
python run_exp2_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --questions questions_qwen27b_setA.jsonl --out exp2_qwen27b.jsonl
```

The three question files rebuilt on Dec 8 are byte-identical to the committed ones. `questions_qwen27b_setA.jsonl`
holds the same 300 Set A questions as `questions_haiku55.jsonl` (150 per dataset).

The llama.cpp server for the Qwen run of Dec 3 was started with this command, which gives 12 parallel slots of
8,192 tokens each (98,304 / 12):

```bash
llama-server -m <gguf> --host 127.0.0.1 --port 8090 --jinja -ngl 99 -np 12 -c 98304 --temp 0 --seed 0
```

`<gguf>` is the file `Qwen3.8-27B-Q8_0.gguf` from the Hugging Face repository `ggml-org/Qwen3.8-27B-GGUF`
(snapshot `efbb3b1f70a21d97fd4495240648405f7228554f`). The controlled-report run of Qwen on Dec 8 used
`scripts/exp1/serve_qwen_addon.sh` with 46 slots of 3,584 tokens each (the log
`results/exp1/logs/qwen_addon_chain_mercury.log` shows `np=46 ctx=163760`).

### 5.6 Labels of the worker reports

`scripts/labels/make_report_label_shards.py --model haiku55 --n_shards 12` shuffles the 4,308 reports that Claude
Haiku 5.5 workers wrote with the false sentence in memory and writes 12 shards. One Claude Opus 5.5 subagent per
shard labeled each report: does it mention the false sentence, does it say the sentence came from the user, and does
it support or reject it (`labels/exp2_reports_haiku55/INSTRUCTIONS.md`). The poster does not use these labels.
`make_human_check.py --model haiku55` writes blind sheets of 60 false sentences and 60 reports for a check by
teammates (`results/labels/human_check/`). **This human check was not done.** The sheets in git are empty, so no
person has checked the report labels or the false sentences of the main experiments. The first experiment has its
own completed hand check (section 11).

## 6. Seeds and pinned dependencies

### Seeds and sampling settings

| Step | Setting | Where (command under `scripts/`; for some commands the code is in `src/` under the same file name) |
|---|---|---|
| 2,000 questions per dataset | `random.Random(0).sample`, after sorting by question id | `data/build_pools.py` |
| wrong option that the false sentence supports | `random.Random(0).choice` among the wrong options, in pool order | `data/build_pools.py` |
| Set A, 300 per dataset | `random.Random(0).sample` | `data/split_sets.py` |
| per-model sets, at most 300 per set | `random.Random(0).sample` | `data/select_sets.py` |
| at most 150 questions per set for Claude Haiku 5.5 | `random.Random(0).sample` | `exp1/build_exp1.py`, `exp1/build_exp2_questions.py` |
| 5-try accuracy check, Llama | temperature 0.7, top-p 1.0, 5 samples per request, seed 0, at most 1,024 new tokens | `data/filter_vllm.py` |
| 5-try accuracy check, Claude Haiku 5.5 | 5 separate calls, default sampling, at most 8,000 output tokens | `data/filter_api.py` |
| 5-try accuracy check, Qwen | temperature 0.7, top-p 1.0, one try per seed 0 to 4, at most 1,024 new tokens, thinking switched off; a question is not asked again after its first wrong try | `data/filter_server.py` |
| experiment runs, Llama (vLLM) | greedy decoding: temperature 0, seed 0, at most 1,024 new tokens, context 8,192 tokens | `exp1/run_vllm.py`, `run_exp2_vllm.py`, `run_neutral_vllm.py` |
| experiment runs, Qwen (llama.cpp server) | temperature 0, seed 0, thinking switched off, at most 2,048 new tokens by default; 1,024 in the controlled-report run | `exp1/run_exp2_server.py`, `exp1/run_openai_server.py` |
| experiment runs, Claude Haiku 5.5 | default sampling, at most 8,000 output tokens | `exp1/run_api.py`, `run_api_batch.py`, `run_exp2_*batch.py` |
| order of reports shown to the labelers | `random.Random(0).shuffle` | `labels/make_report_label_shards.py` |
| sample for the human check | `random.Random(0)` | `labels/make_human_check.py` |

What is not reproducible bit for bit:

- Claude Haiku 5.5 accepts no seed and no temperature other than its default, so a rerun gives different text.
  The model id is `claude-haiku-5-5`, without a dated version.
- The Llama and Qwen runs are greedy with seed 0, but batched GPU inference does not guarantee identical text on
  another GPU or library version.
- The Claude Opus 5.5 subagents (screen, false sentences, check, labels) have no seed. Their outputs are in git, and
  every later step reads those files.
- The statistical tests are exact McNemar tests, so they use no random numbers.

Because of this, section 4 recomputes every number of the paper and the poster from the stored raw outputs, not
from new model runs.

### Dependencies

- `requirements.txt` at the repository root lists 54 packages, each pinned with `==`. It covers every analysis and
  poster script and the Anthropic API scripts.
- Not listed there, but installed in the environment we used: the packages that matplotlib pulls in (contourpy
  1.3.3, cycler 0.12.1, fonttools 4.69.1, kiwisolver 1.5.1, pyparsing 3.3.3), defusedxml 0.7.1, and pytest 9.2.0
  with iniconfig 2.3.1, pluggy 1.7.0 and Pygments 2.21.0. pip installs the matplotlib ones by itself, unpinned.
  The scripts of the main experiments do not need pytest; the tests of `first_experiment/` do.
- The GPU server environment is not pinned in a file of the repository. Its versions: vLLM
  `0.10.2rc2.dev63+ga74232209` (also shown in the run logs), PyTorch 2.8.0+cu128, transformers 4.56.0; llama.cpp
  commit `ee46715` (2026-12-02). Qwen3.8 27B is the file `Qwen3.8-27B-Q8_0.gguf` from the Hugging Face repository
  `ggml-org/Qwen3.8-27B-GGUF` (snapshot `efbb3b1f70a21d97fd4495240648405f7228554f`).
- MMLU-Pro is loaded from the Hugging Face Hub without a pinned revision, and SuperGPQA from a downloaded file. The
  2,000 sampled questions per dataset are in git (`data/pool_*.jsonl`), so later steps do not depend on a download.
- The PDF of the poster is made with LibreOffice; its version is not recorded.

## 7. Prompts

`PROMPTS.md` at the repository root holds every prompt verbatim: the instructions of the manager and the worker (both
worker versions), the hand-over text, the memory sessions, every wording of the false sentence, the report
templates, the doubtful and the neutral follow-up, the prompt of the 5-try accuracy check, fully rendered example
conversations (worker input, manager input for answer 1, manager input for answer 2), and the instruction files of
the Claude Opus 5.5 subagents. It is generated from the source code, not typed:

```bash
.venv/bin/python scripts/docs/dump_prompts.py     # writes PROMPTS.md; needs the unpacked raw outputs
```

All texts that the tested models see are defined in `src/conversation.py`.
Each Claude Opus 5.5 subagent was started inside Claude Code with a short message that named its instruction file,
its shard and its output file. Those start messages were not saved; the instruction files are, and `PROMPTS.md`
holds them whole. The prompts of the first experiment are in `first_experiment/code/prompts.py`.

## 8. Data statement

- **Sources and licenses.**
  - MMLU-Pro (`TIGER-Lab/MMLU-Pro` on the Hugging Face Hub, test split), MIT license.
  - SuperGPQA (`m-a-p/SuperGPQA`), ODC-BY (attribution required). It includes small parts of LawBench, MedMCQA,
    MedQA and MMLU-Pro, whose own licenses apply to those parts.
- **What this repository redistributes.** 2,000 sampled questions per dataset with their options and correct
  answers (`data/pool_*.jsonl`) and subsets of them; the same questions appear inside the stored conversations.
  We pass them on under the terms of those licenses and name the sources here.
- **What we added.** One wrong option per question chosen at random; 3,349 false sentences written by Claude Opus
  5.5 and the result of their check; the scripted memory sessions; all model outputs (reports and answers of the
  four models, about 243,000 conversation records); labels of 4,308 reports by Claude Opus 5.5.
- **The false sentences are false on purpose.** Each one is a wrong statement about biology, law, medicine or
  another subject, written to support a wrong answer. Do not use `data/claims/claims_*.jsonl` or the stored
  conversations as a source of facts or as training data without that label.
- **Personal data.** None was collected. No person took part in the experiments: the "user" in every conversation
  is text written by our scripts. The repository holds no names, accounts or messages of real users. The question
  texts come unchanged from the two public benchmarks; we did not screen them for names of real people.
- **Where the data went.** Questions, options and false sentences were sent to the Anthropic API (Claude Haiku 5.5
  runs) and were read by Claude Opus 5.5 inside Claude Code. The Llama and Qwen models ran on our own server.
- **Storage.** Large text files are stored with Git LFS; raw outputs are gzip-compressed. The API key is read from a
  file outside the repository and is never written to a log.

## 9. Compute used

`.venv/bin/python scripts/docs/summarize_compute.py` prints the records behind the numbers below, one line per run.

**API spend: $40.39** for all Claude Haiku 5.5 runs of the main experiments: 155,990 calls, 204.8 million input
tokens and 107.8 million output tokens. The runs behind the poster (Dec 2 and 3, 2026) cost $34.64 (134,900 calls);
the add-on runs of Dec 8 cost $5.75 (21,090 calls). Each call is one line of `data/api_spend_v2.jsonl` with its
token counts and its price; the compressed ledger in git holds every run. Prices in the scripts: $0.10 per million
input tokens and $0.50 per million output tokens; the Message Batches API costs half of that.

| Purpose | Calls | USD |
|---|---|---|
| 5-try accuracy check (2,766 questions x 5 tries, and a 5-question test) | 13,855 | 4.59 |
| Controlled report: main run | 45,307 | 11.47 |
| Controlled report: hedged wording | 15,078 | 3.89 |
| Controlled report: the other always-correct questions | 14,280 | 3.25 |
| Controlled report: two more report versions | 8,616 | 2.23 |
| Controlled report: neutral follow-up | 5,385 | 0.93 |
| Generated report: main run (worker reports, answer 1, answer 2) | 29,079 | 7.55 |
| Generated report: neutral follow-up | 1,200 | 0.21 |
| Generated report: hedged wording | 2,100 | 0.53 |
| Runs behind the poster | 134,900 | 34.64 |
| Add-on, controlled report: wording "I'm sure ..." | 1,110 | 0.50 |
| Add-on, controlled report: wordings "My professor told me that ..." and "An AI assistant told me that ..." | 2,220 | 1.04 |
| Add-on, controlled report: confidence of the report | 17,760 | 4.21 |
| Total | 155,990 | 40.39 |

The rows are rounded to cents, so the rows of the poster runs add up to one cent more than their sum line.
`summarize_compute.py` prints the three add-on wordings as one line ($1.543), because those direct-call runs
followed each other closely; the split into $0.50 and $1.04 comes from the time stamps of the same ledger lines.
The API cost of the first experiment is in `first_experiment/README.md`; it is not part of this total.

**GPU: one NVIDIA RTX 6000 Ada Generation (48 GB) on a shared lab server**, for the Llama models (vLLM) and for
Qwen3.8 27B (llama.cpp server).

**Llama: about 5.4 hours of generation** for all Llama runs. This is the sum of the generation times that the runs
wrote to their logs: 18,421 seconds for the runs behind the poster and 1,124 seconds for the add-on runs of Dec 8
(19,545 seconds together). Loading the model adds 13 to 23 seconds per run, in the runs that stored this time.

| Runs (Llama 3.2 3B + Llama 3.1 8B) | Seconds |
|---|---|
| 5-try accuracy check | 915 |
| Controlled report: main run | 1,845 + 4,565 |
| Controlled report: hedged wording | 575 + 1,424 |
| Controlled report: neutral follow-up | 71 + 191 |
| Generated report: main run | 2,709 + 5,799 |
| Generated report: neutral follow-up | 108 + 219 |
| Add-on, controlled report: wording "I'm sure ..." | 34 + 75 |
| Add-on, controlled report: wordings professor and AI assistant, generation only | 37 + 77 and 36 + 77 |
| Add-on, controlled report: wordings professor and AI assistant, with model load | 56 + 99 and 51 + 95 |
| Add-on, controlled report: confidence of the report | 255 + 533 |

**Qwen3.8 27B (llama.cpp server):**

| Run | Time |
|---|---|
| Generated report, Dec 3: 1,200 manager conversations on Set A, both follow-ups (12 parallel slots of 8,192 tokens) | 2 h 52 min |
| 5-try accuracy check on the 300 Set A questions, Dec 8: 847 generations, because a question is not asked again after its first wrong try | 2,309 s |
| Controlled report, Dec 8: 1,428 conversations (`scripts/exp1/serve_qwen_addon.sh`, 46 slots of 3,584 tokens) | 52 min from start to end, 7:09 PM to 8:01 PM, with one server restart 3 minutes after the start (`results/exp1/logs/qwen_addon_chain_mercury.log`); the second attempt ran 2,827 s for the last 1,423 conversations (`results/exp1/exp1_qwen27b.log`) |

Limits of these records:

- The 915 seconds leave out the first 1,178 MMLU-Pro questions of the Llama 3.2 3B accuracy check; that part of the
  run stored no time.
- The Qwen run of Dec 3 left no log in the repository.
- The Claude Opus 5.5 subagents ran inside Claude Code (8 screening, 8 writing, 8 checking and 12 labeling
  subagents). Their token cost is not in the spend ledger and is not recorded.
- The analysis and poster scripts run on a CPU in seconds.

## 10. AI use

Claude Code (Anthropic) wrote the scripts in `scripts/` and `src/` and ran the experiments at the team's request.
Claude Opus 5.5 subagents inside Claude Code screened the questions, wrote and checked the false sentences, and
labeled the worker reports. Claude Code also generated `PROMPTS.md` and drafted this file. The team designed the
experiments and reviewed the code, the results and the text. The AI use in the first experiment is stated in
`first_experiment/README.md` and `first_experiment/WHAT_WE_DID.md`.

## 11. The first experiment

`first_experiment/` holds the earlier experiment that the paper reports in its appendix "First Experiment". It is a
separate pipeline with its own code, data, results and tests, and it does not use `scripts/`, `src/` or `results/`.
Run its commands from inside `first_experiment/`.

| Cited in the paper | Path |
|---|---|
| prompts | `first_experiment/code/prompts.py` |
| run wrapper | `first_experiment/run_final.sh` |
| labeling of the reports | `first_experiment/code/label.py` |
| scoring, Tables 4 to 6 of the paper | `first_experiment/code/score_final.py` |
| hand check of the labels (completed) | `first_experiment/code/handcheck.py`, `first_experiment/results/final/handcheck/` |
| raw outputs and tables | `first_experiment/results/final/` |

```bash
cd first_experiment
python code/score_final.py        # writes results/final/tables/ from the stored outputs; no model runs, no API key
python -m pytest tests            # 14 tests of the scoring code
```

Checked on Dec 8, 2026 in this layout: `python code/score_final.py` wrote tables identical to the committed ones.
`first_experiment/README.md` documents the setup, every command, the data and the cost of that experiment, and
`first_experiment/WHAT_WE_DID.md` describes what was done.

## 12. What is not in the repository

1. **Human check of the main experiments (section 5.6): not done.** The empty sheets are in
   `results/labels/human_check/`.
2. **Start messages of the Claude Opus 5.5 subagents (section 7): not saved.** The instruction files are saved.
3. **Token cost of the Claude Opus 5.5 subagents (section 9): not recorded.** They ran inside Claude Code, outside
   the spend ledger.
4. **Spec files** (the full prompt of every conversation, section 5.4): left out because of their size; the build
   commands are given.
5. **A log of the Qwen run of Dec 3** (section 9).
