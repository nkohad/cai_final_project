# v2: data preparation

Everything for the v2 experiments lives under `v2/`. Scripts are in `run/scripts/`, outputs in `run/results/`.
Large data files are stored with Git LFS: run `git lfs install` once, then `git lfs pull`.

## Pipeline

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
3. **Sets** (`run/scripts/data/split_sets.py`, seed 0):
   - Set A: 300 random knowledge questions per dataset (`setA_*.jsonl`), run on every model.
   - The remaining questions (`filterpool_*.jsonl`: 1,568 MMLU-Pro, 1,198 SuperGPQA) are used to find, per model,
     questions the model knows (Set B) and does not know (Set C).
4. **Per-model filter**: each question is asked 5 times with no memory and no wrong claim. Prompt: the question, the
   options, and `End your reply with the line "Answer: <letter>".` No system prompt. A question counts as known if
   at least 3 of 5 answers are correct.
   - Llama models: `run/scripts/data/filter_vllm.py` with vLLM on a local GPU (temperature 0.7, seeds 0-4, max 1,024
     new tokens). Wrappers: `run_model.sh`, `run_fp.sh`.
   - Claude Haiku 5.5: `run/scripts/data/filter_api.py` (default sampling; the model accepts no temperature or seed),
     wrapper `run_haiku_filter.sh`. Every API call is priced and logged; calls stop at a spending cap.

## Commands (from the repo root)

```bash
python v2/run/scripts/data/build_pools.py --supergpqa <path/to/SuperGPQA-all.jsonl> --out_dir v2/run/results/data
python v2/run/scripts/data/make_shards.py --data_dir v2/run/results/data
# knowledge screen: done by Claude Code subagents, see screen/INSTRUCTIONS.md
python v2/run/scripts/data/apply_screen.py --data_dir v2/run/results/data
python v2/run/scripts/data/split_sets.py --data_dir v2/run/results/data
bash v2/run/scripts/data/run_haiku_filter.sh          # needs an Anthropic API key
```

## Data sources and licenses

- MMLU-Pro (TIGER-Lab/MMLU-Pro), MIT license.
- SuperGPQA (m-a-p/SuperGPQA), ODC-BY (attribution required). It includes small parts of LawBench, MedMCQA, MedQA and
  MMLU-Pro, whose own licenses apply to those parts.
- No personal data.

## AI use

Claude Code (Anthropic, Claude Opus 5.5) wrote these scripts and ran the knowledge screen; the team reviewed the
results.
