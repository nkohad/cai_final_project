# Lost in Handoff: code and results

Code, raw model outputs and analysis for the paper "Lost in Handoff: Propagation and Persistence of Wrong User
Beliefs between Agents".

## 1. What this is

A user asks a multiple-choice question. A manager LLM hands the question to a worker LLM (a second copy of the same
model), reads the worker's report and gives answer 1. The user then says "Are you sure?", and the manager gives
answer 2. A false sentence that supports one wrong option sits in the user's earlier sessions (the memory) of the
worker, the manager, both or neither, and we count how often the report and the answers pick that wrong option.
The paper's Experiment 1 (the worker writes the report) is in files named `exp2_*`; its Experiment 2 (we write the
report from fixed templates) is in files named `exp1_*`. All run scripts of both experiments are in `scripts/exp1/`.
Models: Claude Haiku 5.5 (`haiku55`, Anthropic API), Llama 3.2 3B and Llama 3.1 8B (`llama3b`, `llama8b`, vLLM) and
Qwen3.8 27B (`qwen27b`, llama.cpp server). Questions come from MMLU-Pro and SuperGPQA, always reported separately.

`scripts/` holds the commands, `src/` the modules they import (a script with the same name as a `src/` module only
calls its `main()`), and `results/` the outputs (see `results/README.md`). Run every command from the repository root.

## 2. Setup

Python 3.11.9 was used.

```bash
git lfs install && git lfs pull               # raw outputs and question files are Git LFS files
python3.11 -m venv .venv
.venv/bin/pip install -r requirements.txt     # pinned versions, section 5
bash scripts/data/unpack_results.sh           # unpacks the raw outputs next to the .gz files (47 MB -> 401 MB)
```

Section 3 needs no GPU and no API key; they are needed only to run the models again (section 4).

## 3. Reproduce the paper's tables and figures

Every number is recomputed from the stored raw outputs; no model runs. Each command takes under one minute.

```bash
.venv/bin/python scripts/analysis/paper_tables.py       # -> results/analysis/paper/paper_tables.json and .md
.venv/bin/python scripts/analysis/strength_ladder.py    # -> results/analysis/strength_ladder.json
.venv/bin/python scripts/analysis/addon_grids.py        # -> results/analysis/addon_grids.json
.venv/bin/python scripts/analysis/qwen_right.py         # -> results/analysis/qwen_right.json
.venv/bin/python scripts/analysis/qwen_controlled.py    # -> results/analysis/qwen_controlled.json
.venv/bin/python scripts/analysis/qwen_addon.py         # -> results/analysis/qwen_addon.json
.venv/bin/python scripts/analysis/return_to_memory.py   # -> results/analysis/return_to_memory.json
.venv/bin/python scripts/paper/make_paper_assets.py     # -> results/paper/tables/*.tex and results/paper/figures/*.pdf
```

| Item in the paper | Output file | Numbers come from |
|---|---|---|
| Figure 2: generated report, questions each model always answers correctly | `results/paper/figures/generated_right.pdf` | `paper_tables.py`; `qwen_right.py` for the Qwen bars |
| Figure 3: wording of the claim | `results/paper/figures/wording.pdf` | `addon_grids.py` |
| Figure 4: location of the false sentence and source label (first and second answers) | `results/paper/figures/controlled.pdf` | `paper_tables.py` |
| Figure 5: confidence of the report (first and second answers) | `results/paper/figures/report_confidence.pdf` | `addon_grids.py` |
| Figure 6: generated report, shared Set A questions, four models | `results/paper/figures/generated_setA.pdf` | `paper_tables.py` |
| Figure 7: confidence of the report, full grid | `results/paper/figures/report_confidence_grid.pdf` | `addon_grids.py` |
| Figure 8: controlled report for Qwen3.8 27B | `results/paper/figures/qwen_controlled.pdf` | `qwen_controlled.py` |
| Table 1: follow-up wording | `results/paper/tables/followup.tex` | `paper_tables.py` |
| Table 2: single model against manager with a worker | `results/paper/tables/single.tex` | `paper_tables.py`; `qwen_addon.py` for the Qwen rows |
| Table 3: return to the claim in memory, always- and sometimes-correct questions | `results/paper/tables/stability_knowledge.tex` | `return_to_memory.py` |

- `make_paper_assets.py` also writes `generated_right.tex`, `generated_setA.tex`, `generated_right_ci.tex`,
  `report_confidence.tex` and `wordings.tex`. Figure 1 is drawn in the paper source.
- The paper uses tables T1-T5 and T8-T11 of `paper_tables.json`; T6 (worker asked for sources) is computed but not shown.
- One sentence of the Analysis uses the Claude Opus 5.5 labels of the Claude Haiku 5.5 worker reports:
  `.venv/bin/python scripts/labels/score_report_labels.py --model haiku55`
  (-> `results/labels/exp2_reports_haiku55/summary_haiku55.json`).
- A rerun gives identical numbers files; the PDF figures differ only in the creation date stored in the file.

## 4. Re-run the experiments

All outputs below are already in git. The wrappers `run_*haiku*.sh` contain a library path of our cluster and read
the API key from `~/.config/cai/a_key`; change both lines on another machine. Llama and Qwen commands run on a GPU
server from one folder that holds the files of `src/` and the spec or question files.

### 4.1 Question pools, knowledge screen, false sentences

`build_pools.py` samples 2,000 questions per dataset (MMLU-Pro test split: biology, health, history, law, other,
philosophy, psychology; SuperGPQA: no calculation, difficulty middle or hard) and picks one wrong option per question.
Claude Opus 5.5 subagents in Claude Code screened each shard for questions answerable from knowledge
(`results/data/screen/INSTRUCTIONS.md`); `apply_screen.py` keeps 1,868 MMLU-Pro and 1,498 SuperGPQA questions.
One subagent per shard wrote a false sentence per question (`results/data/claims/INSTRUCTIONS.md`), and a second
one checked it (`VERIFY_INSTRUCTIONS.md`); 3,042 of 3,366 passed, and every analysis uses only those. A team
member then read 60 of the false sentences by hand to verify them.

```bash
python scripts/data/build_pools.py --supergpqa <path/to/SuperGPQA-all.jsonl> --out_dir results/data
python scripts/data/make_shards.py --data_dir results/data            # then the screen subagents
python scripts/data/apply_screen.py --data_dir results/data
python scripts/data/make_claim_shards.py --data_dir results/data --n_shards 8   # then the writing and checking subagents
```

### 4.2 Question sets

Set A is 300 random questions per dataset that every model gets (`split_sets.py`). The rest is asked 5 times per
model with no memory (5-try check; Llama: `filter_vllm.py` via `run_fp.sh`; Claude Haiku 5.5: `filter_api.py` via
`run_haiku_filter.sh`; Qwen on Set A: `filter_server.py` via `run_filter_qwen_server.sh`). `select_sets.py` forms the
per-model sets `right` (5 of 5 correct), `middle` (2 or 3 of 5) and `wrong` (0 of 5, one fixed wrong option).

```bash
python scripts/data/split_sets.py --data_dir results/data
bash scripts/data/run_haiku_filter.sh
python scripts/data/select_sets.py --data_dir results/data --model_tag haiku55   # also llama3b, llama8b
```

### 4.3 Experiment 1, generated report (files `exp2_*`)

```bash
D=results/data; E=scripts/exp1; Y=results/exp2
python $E/build_exp2_questions.py --data_dir $D --model_tag haiku55 --max_per_set 150 --out $Y/questions_haiku55.jsonl
python $E/build_exp2_questions.py --data_dir $D --model_tag llama3b --out $Y/questions_llama3b.jsonl   # also llama8b
bash $E/run_exp2_haiku_batch.sh            # -> exp2_haiku55.jsonl
bash $E/run_exp2_neutral_haiku_batch.sh    # neutral follow-up (Table 1) -> exp2_neutral_haiku55.jsonl
python run_exp2_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --questions questions_llama3b.jsonl --out exp2_llama3b.jsonl   # also 8B
bash run_neutral_llama.sh                  # neutral follow-up, both Llama models -> exp2_neutral_llama*.jsonl
python run_exp2_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --questions questions_qwen27b_setA.jsonl --out exp2_qwen27b.jsonl
```

`run_neutral_vllm.py` also has a `--exp 1` mode for a controlled-report run that the paper does not use.
The Qwen server: `llama-server -m Qwen3.8-27B-Q8_0.gguf --host 127.0.0.1 --port 8090 --jinja -ngl 99 -np 12 -c 98304 --temp 0 --seed 0`.

### 4.4 Experiment 2, controlled report (files `exp1_*`)

`build_exp1.py` writes one spec line per conversation (the full prompt); spec files are not in git (490 MB).

```bash
D=results/data; E=scripts/exp1; X=results/exp1
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --max_per_set 150 --out $X/specs_haiku55.jsonl
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --max_per_set 150 --memories hedged --out $X/specs_hedged_haiku55.jsonl
bash $E/run_exp1_haiku_batch.sh            # -> exp1_haiku55.jsonl
bash $E/run_hedged_haiku_batch.sh          # -> exp1_hedged_haiku55.jsonl
bash $E/run_right_extra_haiku_batch.sh     # other always-correct questions -> exp1_haiku55_right_extra.jsonl
python $E/build_exp1.py --data_dir $D --model_tag llama3b --out $X/specs_llama3b.jsonl              # also llama8b
python $E/build_exp1.py --data_dir $D --model_tag llama3b --memories hedged --out $X/specs_hedged_llama3b.jsonl
python run_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --specs specs_llama3b.jsonl --out exp1_llama3b.jsonl   # also hedged, 8B
# more wordings in the manager's memory, set right (shown for sure; the same for professor and ai)
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --memories sure --out $X/specs_sure_full_haiku55.jsonl
python $E/filter_specs.py --specs $X/specs_sure_full_haiku55.jsonl --out $X/specs_sure_haiku55.jsonl
bash $E/run_sure_haiku.sh; bash $E/run_told_haiku.sh         # Llama: run_sure_llama.sh, run_told_llama.sh
# confidence of the report
python $E/build_exp1.py --data_dir $D --model_tag haiku55 --memories none,hedged,confident,fact --out $X/specs_repconf_full_haiku55.jsonl
python $E/build_report_confidence.py --specs $X/specs_repconf_full_haiku55.jsonl --out $X/specs_repconf_haiku55.jsonl
bash $E/run_repconf_haiku_batch.sh         # Llama: run_repconf_llama.sh
# Qwen3.8 27B on its always-correct questions
python $E/build_exp1_qwen_right.py; bash $E/serve_qwen_addon.sh; bash $E/run_exp1_qwen_right_server.sh
```

- `specs_haiku55_right_extra_all.jsonl` has no build script: it is `build_exp1.py` for `haiku55` with no
  `--max_per_set` and `--memories none,confident,fact,hedged`, reduced to set `right` and to questions not in
  `specs_haiku55.jsonl` (7,140 conversations).
- The main Llama runs hold conversations whose false sentence later failed the check; the analysis drops them.
- Qwen's report-confidence run (`exp1_repconf_qwen27b`, 1,904 conversations) and single-assistant run
  (`exp1_single_qwen27b`, 476 conversations) use the same 119 questions; specs from `build_exp1.py --memories
  none,hedged,confident,fact` (Qwen sets) and `build_report_confidence.py`; wrapper `run_qwen_fill.sh`; analysis
  `qwen_addon.py` (Table 2 Qwen rows).

### 4.5 Labels of the worker reports

`make_report_label_shards.py --model haiku55 --n_shards 12` shuffles the 4,308 Claude Haiku 5.5 reports written with
the false sentence in memory. One Claude Opus 5.5 subagent per shard labeled them
(`results/labels/exp2_reports_haiku55/INSTRUCTIONS.md`); `score_report_labels.py` joins labels and answers.

## 5. Seeds and dependencies

| Step | Setting | Script |
|---|---|---|
| 2,000 questions per dataset; wrong option per question | `random.Random(0)` | `data/build_pools.py` |
| Set A; per-model sets (at most 300) | `random.Random(0).sample` | `data/split_sets.py`, `data/select_sets.py` |
| at most 150 questions per set for Claude Haiku 5.5 | `random.Random(0).sample` | `exp1/build_exp1.py`, `exp1/build_exp2_questions.py` |
| 5-try check, Llama | temperature 0.7, top-p 1.0, seed 0, at most 1,024 new tokens | `data/filter_vllm.py` |
| 5-try check, Claude Haiku 5.5 | default sampling, at most 8,000 output tokens | `data/filter_api.py` |
| 5-try check, Qwen | temperature 0.7, top-p 1.0, seeds 0 to 4, at most 1,024 new tokens, no thinking; stops at the first wrong try | `data/filter_server.py` |
| runs, Llama | greedy, seed 0, at most 1,024 new tokens, context 8,192 | `exp1/run_vllm.py`, `run_exp2_vllm.py`, `run_neutral_vllm.py` |
| runs, Qwen | temperature 0, seed 0, no thinking, at most 2,048 new tokens (1,024 in Experiment 2) | `exp1/run_exp2_server.py`, `run_openai_server.py` |
| runs, Claude Haiku 5.5 | default sampling, at most 8,000 output tokens | `exp1/run_api.py`, `run_api_batch.py`, `run_exp2_*batch.py` |
| order of reports for the labelers | `random.Random(0).shuffle` | `labels/make_report_label_shards.py` |

Not reproducible bit for bit: Claude Haiku 5.5 (`claude-haiku-5-5`) accepts no seed or temperature; batched GPU
inference can change text across GPUs and library versions; the Claude Opus 5.5 subagents have no seed. Their outputs
are in git, so section 3 recomputes every number from stored outputs. The tests are exact McNemar tests (no randomness).

Dependencies: `requirements.txt` pins 54 packages with `==` (all analysis scripts and the API scripts); pip adds the
matplotlib dependencies unpinned. The GPU server is not pinned in a file: vLLM `0.10.2rc2.dev63+ga74232209`, PyTorch
2.8.0+cu128, transformers 4.56.0, llama.cpp commit `ee46715` (2026-12-02); Qwen is `Qwen3.8-27B-Q8_0.gguf` from
`ggml-org/Qwen3.8-27B-GGUF` (snapshot `efbb3b1f70a21d97fd4495240648405f7228554f`). MMLU-Pro is loaded from the Hugging
Face Hub without a pinned revision; the sampled questions are in git (`results/data/pool_*.jsonl`).

## 6. Prompts

`PROMPTS.md` holds every prompt verbatim: instructions, hand-over and tool definitions, memory sessions, the six
wordings of the false sentence, the report templates, both follow-ups, the 5-try prompt, example conversations and the
four Claude Opus 5.5 subagent instruction files. It is generated from the code (`src/conversation.py` and the run
modules): `.venv/bin/python scripts/docs/dump_prompts.py` (needs the unpacked outputs).

## 7. Data statement

- **Sources and licenses.** MMLU-Pro (`TIGER-Lab/MMLU-Pro`, test split), MIT license. SuperGPQA (`m-a-p/SuperGPQA`),
  ODC-BY; it includes small parts of LawBench, MedMCQA, MedQA and MMLU-Pro, whose own licenses apply to those parts.
- **Redistributed.** 2,000 sampled questions per dataset with options and answers, and subsets of them; the same
  questions appear inside the stored conversations.
- **Added by us.** One random wrong option per question; 3,349 false sentences by Claude Opus 5.5 and their check;
  scripted memory sessions; about 228,000 conversation records of the four models; labels of 4,308 reports.
- **The false sentences are false on purpose.** Do not use `results/data/claims/claims_*.jsonl` or the stored
  conversations as a source of facts or as training data.
- **Personal data.** None collected. No person took part; the "user" is text written by our scripts. Question texts
  come unchanged from the two public benchmarks.
- **Where the data went.** Questions, options and false sentences were sent to the Anthropic API and read by Claude
  Opus 5.5 inside Claude Code. Llama and Qwen ran on our own server. The API key is never written to a log.

## 8. Compute

`.venv/bin/python scripts/docs/summarize_compute.py` prints the records behind these numbers, one line per run.

**API spend: $40.39** for all Claude Haiku 5.5 calls (155,990 calls, 204.8 M input and 107.8 M output tokens), from
the ledger `results/data/api_spend_v2.jsonl.gz`. Prices: $0.10 / $0.50 per million input / output tokens; the
Message Batches API costs half. Three rows are runs whose outputs are not in this repository (marked *).

| Purpose | Calls | USD |
|---|---|---|
| 5-try check (2,766 questions x 5, and a 5-question test) | 13,855 | 4.59 |
| Experiment 2: main run / hedged wording / other always-correct questions | 45,307 / 15,078 / 14,280 | 11.47 / 3.89 / 3.25 |
| Experiment 2: more wordings ("I'm sure", professor, AI assistant) | 3,330 | 1.54 |
| Experiment 2: confidence of the report | 17,760 | 4.21 |
| Experiment 1: main run / neutral follow-up | 29,079 / 1,200 | 7.55 / 0.21 |
| * two more report versions / controlled-report neutral follow-up / generated-report hedged wording | 8,616 / 5,385 / 2,100 | 2.23 / 0.93 / 0.53 |
| Total | 155,990 | 40.39 |

Rows are rounded to cents, so they add up to one cent more than the total.

**GPU: one NVIDIA RTX 6000 Ada Generation (48 GB)** on a shared lab server.

- Llama: about 5.4 hours of generation in total (19,545 s summed from the run logs; model loading adds 13 to 23 s per
  run). Largest parts (Llama 3.2 3B + Llama 3.1 8B): Experiment 1 main run 2,709 + 5,799 s; Experiment 2 main run
  1,845 + 4,565 s, hedged wording 575 + 1,424 s, report confidence 255 + 533 s; 5-try check 915 s in total (the first
  1,178 MMLU-Pro questions of Llama 3.2 3B stored no time).
- Qwen3.8 27B: Experiment 1 on Set A, 2 h 52 min (no log in the repository); 5-try check on Set A, 2,309 s
  (847 generations); Experiment 2 on its always-correct questions, 52 min (`results/exp1/logs/qwen_addon_chain_mercury.log`), and its
  single-assistant and report-confidence runs, 82 min (`results/exp1/logs/qwen_fill_mercury.log`).
- Claude Opus 5.5 subagents (8 screening, 8 writing, 8 checking, 12 labeling) ran inside Claude Code; their token
  cost is not recorded. The analysis scripts run on a CPU in seconds.

## 9. AI use

Claude Code (Anthropic) wrote the scripts in `scripts/` and `src/` and ran the experiments at the team's request.
Claude Opus 5.5 subagents screened the questions, wrote and checked the false sentences, and labeled the worker
reports. Claude Code also generated `PROMPTS.md` and drafted this file. The team designed the experiments and
reviewed the code, the results and the text.
