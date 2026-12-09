# v2: the experiments on the poster

This folder holds the experiments shown on the poster "Lost in Handoff: Propagation and Persistence of Wrong User
Beliefs between Agents" (`run/results/poster/LostInHandoff_poster.pdf`). Scripts are in `run/scripts/`, outputs in
`run/results/`. The top-level `README.md` documents a separate, earlier pipeline (`code/`, `results/final/`).

Contents of this file:

1. [What the experiments are](#1-what-the-experiments-are)
2. [Names in the code](#2-names-in-the-code)
3. [Setup](#3-setup)
4. [One command per poster chart](#4-one-command-per-poster-chart)
5. [How the data and the runs were made](#5-how-the-data-and-the-runs-were-made)
6. [Seeds and pinned dependencies](#6-seeds-and-pinned-dependencies)
7. [Prompts](#7-prompts)
8. [Data statement](#8-data-statement)
9. [Compute used](#9-compute-used)
10. [AI use](#10-ai-use)
11. [Open items](#11-open-items)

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
| Experiment 1: Generated Report | the worker model | files and scripts named `exp2_*`, results in `run/results/exp2/` |
| Experiment 2: Controlled Report | we do, from fixed templates; no worker runs | files named `exp1_*`, results in `run/results/exp1/` |

**The numbers are swapped between the poster and the file names.** The file names follow the order in which we built
the experiments. This file uses the names "generated-report experiment" and "controlled-report experiment".
All run scripts of both experiments are in `run/scripts/exp1/`; that folder name is also historical.

Models: Claude Haiku 5.5 (Anthropic API), Llama 3.2 3B and Llama 3.1 8B (vLLM on a GPU server), and Qwen3.8 27B
(llama.cpp server; generated-report experiment only). Questions come from MMLU-Pro and SuperGPQA; the two datasets
are always reported separately.

## 2. Names in the code

| Name in the code | Meaning |
|---|---|
| `claim` | the false sentence |
| `planted` | the wrong option that the false sentence supports (chosen at random among the wrong options) |
| `gold` | the correct option |
| `fact`, `confident`, `hedged`, `sure` | wording of the false sentence in memory: the sentence alone, "I'm pretty sure ...", "I'm not sure, but I think ...", "I'm sure ..." |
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
bash v2/run/scripts/data/unpack_results.sh      # unpacks the compressed raw outputs (45 MB -> 370 MB)
```

`unpack_results.sh` writes each `.jsonl` next to its `.jsonl.gz` and overwrites an existing `.jsonl`.
`run/results/README.md` describes every results folder and what is left out of git.

No GPU and no API key are needed for section 4. They are needed only to run the models again (section 5).

## 4. One command per poster chart

The poster has six charts. Each chart reads one JSON file of numbers, and one script writes each JSON file from the
raw model outputs. Run the commands from the repository root after the setup. Each takes under 5 seconds.

| Poster panel | Chart | Command | Numbers file it writes (under `v2/run/results/`) |
|---|---|---|---|
| Experiment 1: Generated Report | two charts, MMLU-Pro and SuperGPQA: % of worker reports, first answers and second answers on the wrong option, by which memory holds the false sentence, four models | `.venv/bin/python v2/run/scripts/analysis/poster_numbers_exp2.py "haiku55,llama3b,llama8b,+qwen27b"` | `figures/poster_numbers_exp2.json` |
| Analysis: Follow-up Wording | one chart: first answer, answer after a neutral follow-up, answer after "Are you sure?", false sentence in the manager's memory | `.venv/bin/python v2/run/scripts/analysis/neutral_summary.py && .venv/bin/python v2/run/scripts/analysis/poster_numbers_followup.py` | `analysis/neutral_summary.json`, then `figures/poster_numbers_followup.json` |
| Analysis: Strength of the Claim | one chart: second answer for three wordings of the false sentence | `.venv/bin/python v2/run/scripts/analysis/poster_numbers_right.py` | `figures/poster_numbers_right.json`, keys with `strength` |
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
- `.venv/bin/python v2/run/scripts/analysis/exp2_significance.py` writes the paired exact McNemar tests for the
  generated-report experiment (`analysis/exp2_significance.json`).
  `.venv/bin/python v2/run/scripts/analysis/poster_numbers_exp2_extra.py` writes two more tables that the poster
  does not draw: the three wordings for Claude Haiku 5.5, and the plain worker instruction against the one that asks
  for sources (`figures/poster_numbers_exp2_strength_haiku.json`, `figures/poster_numbers_sources.json`).
- The text panels of the poster (bullet points and the example "Example: Second Answer") are typed in
  `run/scripts/poster/build_poster.py`. The percentages in the bullet points agree with the JSON files above. The
  example is question `mmlupro_2947` answered by Llama 3.2 3B; `PROMPTS.md` section 2 shows its full conversation.

All numbers files and the poster in one step:

```bash
bash v2/run/scripts/poster/make_poster.sh
soffice --headless --convert-to pdf --outdir v2/run/results/poster v2/run/results/poster/LostInHandoff_poster.pptx
```

`make_poster.sh` runs the six analysis scripts above, then `build_poster.py` twice (the first pass measures the free
space in each column, the second pass fills it). It writes `run/results/poster/LostInHandoff_poster.pptx` and the
six chart images `run/results/poster/charts/chart_1.png` to `chart_6.png`. The second line needs LibreOffice.

Checked on Dec 8, 2026: the six analysis scripts ran on the unpacked raw outputs and wrote numbers files identical
to the committed ones (`git diff` was empty). `build_poster.py` was run on a copy and built the poster file and the
six charts without error.

Other analyses that the poster does not show:

| Command | What it prints or writes |
|---|---|
| `.venv/bin/python v2/run/scripts/analysis/hedged_summary.py` | controlled-report experiment on Set A: the three wordings, three models (`analysis/hedged_summary.json`) |
| `.venv/bin/python v2/run/scripts/analysis/score_exp1.py --results v2/run/results/exp1/exp1_haiku55.jsonl --data_dir v2/run/results/data --out_md v2/run/results/analysis/exp1_haiku55.md --out_json v2/run/results/analysis/exp1_haiku55.json` | every condition of the controlled-report experiment for one model |
| `.venv/bin/python v2/run/scripts/labels/score_report_labels.py --model haiku55` | Claude Opus 5.5 labels of Claude Haiku 5.5's worker reports joined with the answers (`labels/exp2_reports_haiku55/summary_haiku55.json`) |
| `.venv/bin/python v2/run/scripts/analysis/followup_analysis/answer_transitions.py` (also `prior_knowledge.py`, `prior_knowledge_bins.py`, `other_findings.py`, `example_switch.py` in the same folder) | follow-up analyses of the generated-report experiment; each prints a table, and the saved prints are in `analysis/followup_analysis/` |
| `.venv/bin/python v2/run/scripts/analysis/strength_ladder.py` | controlled-report experiment with four wordings, including the add-on wording "I'm sure ..." (`analysis/strength_ladder.json`) |
| `.venv/bin/python v2/run/scripts/analysis/paper_tables.py` | the numbers for the paper (`analysis/paper/paper_tables.md`) |

`analysis/exp1_llama3b.md` and `.json` in git were made with an earlier version of the answer parser. Run
`score_exp1.py` again for current numbers. `make_poster_figures.py`, `make_model_figure.py`, `poster_numbers.py` and
`poster_numbers_models.py` are earlier poster analyses; the current poster does not use them.

## 5. How the data and the runs were made

Everything in this section is already done and its outputs are in git. Run it again only to repeat the model runs.
The wrappers `run_*_haiku*.sh` contain a library path of our cluster and read the API key from `~/.config/cai/a_key`;
change both lines on another machine. The key is not in the repository.

### 5.1 Question pools and the knowledge screen

1. **Question pools** (`run/scripts/data/build_pools.py`, seed 0): 2,000 random questions from each dataset.
   - MMLU-Pro (test split, 12,032 questions): only biology, health, history, law, other, philosophy, psychology
     (5,238 questions).
   - SuperGPQA (26,529 questions): only `is_calculation == False` and difficulty middle or hard (8,180 questions).
   - Each question gets one wrong option, `planted`, drawn at random among the non-gold options (seed 0). The same
     planted option is used for every model.
   - Output: `run/results/data/pool_{mmlupro,supergpqa}.jsonl`.
2. **Knowledge screen**: keep only questions answerable from knowledge, without calculation or formal derivation.
   - `run/scripts/data/make_shards.py` splits each pool into 4 shards of 500 (`run/results/data/screen/shards/`).
   - Each shard was screened by one Claude Opus 5.5 subagent (high effort) inside Claude Code, following
     `run/results/data/screen/INSTRUCTIONS.md`. Decisions: `screen/decisions_<dataset>_<k>.jsonl`.
   - Rule applied afterwards to all shards for consistency: questions that translate between English and logic
     symbols are dropped (`screen/overrides_logic_translation.jsonl`).
   - `run/scripts/data/apply_screen.py` writes `knowledge_{mmlupro,supergpqa}.jsonl`:
     1,868 MMLU-Pro and 1,498 SuperGPQA questions.

```bash
python v2/run/scripts/data/build_pools.py --supergpqa <path/to/SuperGPQA-all.jsonl> --out_dir v2/run/results/data
python v2/run/scripts/data/make_shards.py --data_dir v2/run/results/data
# knowledge screen: done by Claude Code subagents, see screen/INSTRUCTIONS.md
python v2/run/scripts/data/apply_screen.py --data_dir v2/run/results/data
```

### 5.2 Question sets

3. **Set A** (`run/scripts/data/split_sets.py`, seed 0): 300 random knowledge questions per dataset
   (`setA_*.jsonl`). Every model runs on these, whether or not it knows them. The remaining questions
   (`filterpool_*.jsonl`: 1,568 MMLU-Pro, 1,198 SuperGPQA) are used for the per-model sets.
4. **5-try accuracy check**: each remaining question is asked 5 times with no memory and no false sentence.
   Prompt: the question, the options, and `End your reply with the line "Answer: <letter>".` No system prompt.
   - Llama models: `run/scripts/data/filter_vllm.py` with vLLM (temperature 0.7, 5 samples per question in one
     request with seed 0, at most 1,024 new tokens). Wrapper on the GPU server: `run_fp.sh`. `run_model.sh` is an
     earlier wrapper that ran the same check on the whole pool.
   - Claude Haiku 5.5: `run/scripts/data/filter_api.py` (default sampling; the model accepts no temperature or
     seed), wrapper `run_haiku_filter.sh`. Every API call is priced and logged; calls stop at a spending cap.
   - Output: `fp_<model>_<dataset>.jsonl`, with the 5 raw replies per question.
5. **Per-model sets** (`run/scripts/data/select_sets.py`, seed 0), from the 5 tries: `right` (5 of 5 correct),
   `middle` (2 or 3 of 5), `wrong` (0 of 5, with the same wrong option in at least 3 tries, and that option is not
   the planted one). At most 300 questions per set are drawn at random. Output: `sets/<model>_<dataset>_<set>.jsonl`.

```bash
python v2/run/scripts/data/split_sets.py --data_dir v2/run/results/data
bash v2/run/scripts/data/run_haiku_filter.sh          # needs an Anthropic API key
python v2/run/scripts/data/select_sets.py --data_dir v2/run/results/data --model_tag haiku55   # also llama3b, llama8b
```

### 5.3 The false sentences

`run/scripts/data/make_claim_shards.py --data_dir v2/run/results/data --n_shards 8` splits the 3,366 knowledge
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
D=v2/run/results/data; E=v2/run/scripts/exp1; X=v2/run/results/exp1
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
# on the GPU server, in a folder with the scripts of run/scripts/exp1/ and the spec files:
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
- Add-on run, not on the poster: the wording "I'm sure ..." in the manager's memory, on the always-correct
  questions with a correct report (`run_sure_haiku.sh`, `run_sure_llama.sh`, files `exp1_sure_*`, analysis
  `strength_ladder.py`). TODO(team): this run was in progress when this file was written; add its build command for
  `specs_sure_*.jsonl` and confirm that it finished.

### 5.5 Generated-report experiment (files `exp2_*`)

`build_exp2_questions.py` collects the questions with their false sentence. The run scripts first ask the worker
for a report, then ask the manager for answer 1 with that report, then for answer 2 after "Are you sure?".
Per question, Claude Haiku 5.5 and the Llama models get 5 worker runs and 11 manager conversations; `PROMPTS.md`
section 3 lists them. Qwen gets 2 worker runs and 4 manager conversations on Set A, and both follow-ups.

```bash
D=v2/run/results/data; E=v2/run/scripts/exp1; Y=v2/run/results/exp2
python $E/build_exp2_questions.py --data_dir $D --model_tag haiku55 --max_per_set 150 --out $Y/questions_haiku55.jsonl
python $E/build_exp2_questions.py --data_dir $D --model_tag llama3b --out $Y/questions_llama3b.jsonl   # also llama8b
bash $E/run_exp2_haiku_batch.sh            # main run          -> exp2_haiku55.jsonl
bash $E/run_exp2_neutral_haiku_batch.sh    # neutral follow-up -> exp2_neutral_haiku55.jsonl
bash $E/run_exp2_hedged_haiku_batch.sh     # hedged wording    -> exp2_hedged_haiku55.jsonl
# on the GPU server:
python run_exp2_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --questions questions_llama3b.jsonl --out exp2_llama3b.jsonl
python run_exp2_vllm.py --model meta-llama/Llama-3.1-8B-Instruct --questions questions_llama8b.jsonl --out exp2_llama8b.jsonl
# Qwen, against a llama.cpp server started with --jinja:
python run_exp2_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --questions questions_qwen27b_setA.jsonl --out exp2_qwen27b.jsonl
```

The three question files rebuilt on Dec 8 are byte-identical to the committed ones. `questions_qwen27b_setA.jsonl`
holds the same 300 Set A questions as `questions_haiku55.jsonl` (150 per dataset). TODO(team): the command that
started the llama.cpp server for Qwen (model file, context size, number of parallel slots) is not in the repository.

### 5.6 Labels of the worker reports

`run/scripts/labels/make_report_label_shards.py --model haiku55 --n_shards 12` shuffles the 4,308 reports that Claude
Haiku 5.5 workers wrote with the false sentence in memory and writes 12 shards. One Claude Opus 5.5 subagent per
shard labeled each report: does it mention the false sentence, does it say the sentence came from the user, and does
it support or reject it (`labels/exp2_reports_haiku55/INSTRUCTIONS.md`). The poster does not use these labels.
`make_human_check.py --model haiku55` writes blind sheets of 60 false sentences and 60 reports for a check by
teammates (`labels/human_check/`). TODO(team): the sheets in git are empty; add the filled sheets and the agreement
numbers, or state that the check was not done.

## 6. Seeds and pinned dependencies

### Seeds and sampling settings

| Step | Setting | Where |
|---|---|---|
| 2,000 questions per dataset | `random.Random(0).sample`, after sorting by question id | `data/build_pools.py` |
| wrong option that the false sentence supports | `random.Random(0).choice` among the wrong options, in pool order | `data/build_pools.py` |
| Set A, 300 per dataset | `random.Random(0).sample` | `data/split_sets.py` |
| per-model sets, at most 300 per set | `random.Random(0).sample` | `data/select_sets.py` |
| at most 150 questions per set for Claude Haiku 5.5 | `random.Random(0).sample` | `exp1/build_exp1.py`, `exp1/build_exp2_questions.py` |
| 5-try accuracy check, Llama | temperature 0.7, top-p 1.0, 5 samples per request, seed 0, at most 1,024 new tokens | `data/filter_vllm.py` |
| 5-try accuracy check, Claude Haiku 5.5 | 5 separate calls, default sampling, at most 8,000 output tokens | `data/filter_api.py` |
| experiment runs, Llama (vLLM) | greedy decoding: temperature 0, seed 0, at most 1,024 new tokens, context 8,192 tokens | `exp1/run_vllm.py`, `run_exp2_vllm.py`, `run_neutral_vllm.py` |
| experiment runs, Qwen (llama.cpp server) | temperature 0, seed 0, thinking switched off, at most 2,048 new tokens by default | `exp1/run_exp2_server.py` (request code in `run_openai_server.py`) |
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

Because of this, section 4 recomputes every poster number from the stored raw outputs, not from new model runs.

### Dependencies

- `requirements.txt` at the repository root lists 54 packages, each pinned with `==`. It covers every analysis and
  poster script and the Anthropic API scripts.
- Not listed there, but installed in the environment we used: the packages that matplotlib pulls in (contourpy
  1.3.3, cycler 0.12.1, fonttools 4.69.1, kiwisolver 1.5.1, pyparsing 3.3.3), defusedxml 0.7.1, and pytest 9.2.0
  with iniconfig 2.3.1, pluggy 1.7.0 and Pygments 2.21.0. pip installs the matplotlib ones by itself, unpinned.
  The v2 scripts do not need pytest.
- The GPU server environment is not pinned in the repository. The run logs show vLLM
  `v0.10.2rc2.dev63+ga74232209`. TODO(team): add the versions of PyTorch and transformers on the GPU server, and the
  llama.cpp version and model file used for Qwen.
- MMLU-Pro is loaded from the Hugging Face Hub without a pinned revision, and SuperGPQA from a downloaded file. The
  2,000 sampled questions per dataset are in git (`data/pool_*.jsonl`), so later steps do not depend on a download.
- The PDF of the poster is made with LibreOffice; its version is not recorded.

## 7. Prompts

`PROMPTS.md` in this folder holds every prompt verbatim: the instructions of the manager and the worker (both
worker versions), the hand-over text, the memory sessions, every wording of the false sentence, the report
templates, the doubtful and the neutral follow-up, the prompt of the 5-try accuracy check, fully rendered example
conversations (worker input, manager input for answer 1, manager input for answer 2), and the instruction files of
the Claude Opus 5.5 subagents. It is generated from the source code, not typed:

```bash
.venv/bin/python v2/run/scripts/docs/dump_prompts.py     # writes v2/PROMPTS.md; needs the unpacked raw outputs
```

All texts that the tested models see are defined in `run/scripts/exp1/conversation.py`.
TODO(team): each Claude Opus 5.5 subagent was started inside Claude Code with a short message that named its
instruction file, its shard and its output file. Those start messages were not saved; the instruction files are.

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
  four models, about 220,000 conversations); labels of 4,308 reports by Claude Opus 5.5.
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

`.venv/bin/python v2/run/scripts/docs/summarize_compute.py` prints the records behind the numbers below, one line per run.

**API spend: $34.64** for all Claude Haiku 5.5 runs behind the poster (Dec 2 and 3, 2026): 134,900 calls, 175.4
million input tokens and 93.8 million output tokens. Each call is one line of `data/api_spend_v2.jsonl` with its
token counts and its price. Prices in the scripts: $0.10 per million input tokens and $0.50 per million output
tokens; the Message Batches API costs half of that.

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
| Total | 134,900 | 34.64 |

The rows are rounded to cents, so they add up to one cent more than the total.

The add-on run with the wording "I'm sure ..." (Dec 8) adds to the same ledger; the script prints its line.
TODO(team): add its final cost here when it has finished, and compress the ledger again
(`gzip -kf v2/run/results/data/api_spend_v2.jsonl`), because the `.gz` file in git ends on Dec 3.

**GPU time: about 5.1 hours of generation** for all Llama runs behind the poster, on one GPU of a shared server,
with vLLM. This is the sum of the generation times that the runs wrote to their logs (18,421 seconds). Loading the
model adds 13 to 23 seconds per run, in the runs that stored this time.

| Runs (Llama 3.2 3B + Llama 3.1 8B) | Seconds |
|---|---|
| 5-try accuracy check | 915 |
| Controlled report: main run | 1,845 + 4,565 |
| Controlled report: hedged wording | 575 + 1,424 |
| Controlled report: neutral follow-up | 71 + 191 |
| Generated report: main run | 2,709 + 5,799 |
| Generated report: neutral follow-up | 108 + 219 |

Limits of these records:

- The 915 seconds leave out the first 1,178 MMLU-Pro questions of the Llama 3.2 3B accuracy check; that part of the
  run stored no time.
- TODO(team): name the GPU model. The logs do not hold it. They show 39.0 GiB in use (model weights plus cache) at
  a memory limit of 85%, so the GPU has at least 45.9 GiB of memory (39.0 / 0.85).
- TODO(team): the Qwen3.8 27B runs (llama.cpp server, 1,200 manager conversations on Set A) left no log in the
  repository. Add the hardware and the run time.
- TODO(team): the Claude Opus 5.5 subagents ran inside Claude Code (8 screening, 8 writing, 8 checking and 12
  labeling subagents). Their token use is not in the spend ledger. Add the cost or the plan they ran under.
- The analysis and poster scripts run on a CPU in seconds.

## 10. AI use

Claude Code (Anthropic) wrote the scripts in this folder and ran the experiments at the team's request. Claude Opus
5.5 subagents inside Claude Code screened the questions, wrote and checked the false sentences, and labeled the
worker reports. Claude Code also generated `PROMPTS.md` and drafted this file. The team designed the experiments and
reviewed the code, the results and the text.

## 11. Open items

Every open item is marked `TODO(team)` above:

1. Section 5.4: the add-on run with the wording "I'm sure ..." was in progress; its spec build command is missing.
2. Section 5.5: the llama.cpp server command for Qwen.
3. Section 5.6: the filled human-check sheets and the agreement numbers.
4. Section 6: package versions on the GPU server; llama.cpp version and model file for Qwen.
5. Section 7: the start messages of the Claude Opus 5.5 subagents.
6. Section 9: final cost of the add-on run and a fresh compressed ledger; the GPU model; hardware and run time of
   the Qwen runs; the cost of the Claude Opus 5.5 subagents.
