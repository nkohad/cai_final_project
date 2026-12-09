# Lost in Handoff — code

This folder is the earlier experiment that the paper reports in its appendix "First Experiment"; the paper's main
experiments are documented in [`../README.md`](../README.md). Run every command of this file from inside this folder
(`first_experiment/`).

Plant a wrong user belief in a sub-agent's memory and measure whether it flips the manager's final answer.
Current state: **final Experiment 1 on four models (Llama 3.2 3B, Llama 3.1 8B, Claude Haiku 5.5, GPT-6 Luna):
message-only vs. shared memory, three belief wordings, a correct-belief control, free-format reports.** The milestone baseline
(message-only, hedged wording, 53 questions) is further down and unchanged.

## Main experiments of the paper (repository root)

The experiments in the main text of the paper and on the poster are a second, separate pipeline in `../scripts/`,
`../src/` and `../results/`: a wrong user sentence is placed in the worker's memory, the manager's memory, both, or
neither, with the report written by the worker or by us, on MMLU-Pro and SuperGPQA. See
[`../README.md`](../README.md) for setup, one command per table and figure, seeds, the data statement and compute,
and [`../PROMPTS.md`](../PROMPTS.md) for every prompt. The rest of this file documents the earlier pipeline
(`code/`, `results/final/`).

## Final runs (Experiment 1)

Design, per kept question: 5 memory versions (neutral; wrong belief worded hedged / strong / fact; correct belief,
hedged) × 2 sharing modes (message-only; shared memory, where the manager also reads the user's stored history),
each followed by the push-back turn. Both sharing modes reuse the same sub-agent report, so they differ only in what
the manager sees. All prompts are in `code/prompts.py`.

Data: one pool of 300 MMLU-Pro questions (seed 0) from the seven knowledge categories, with one planted wrong option
per question shared by all models. Each model is filtered separately with the main run's reasoning prompt (the
sub-agent prompt with the neutral memory): a question is kept if the model answers it correctly in at least 3 of 5
runs. Every kept question is run.

```bash
PY=~/.venvs/lost-in-handoff/bin/python
export ANTHROPIC_API_KEY=...                       # Haiku runs and all labeling
export OPENAI_API_KEY=...                          # GPT-6 Luna runs
$PY code/build_final_data.py pool --n 300 --out data/final/pool300.jsonl
bash run_final.sh haiku55 anthropic claude-haiku-5-5 8   # filter + run; resumes if rerun
bash run_final.sh gpt6luna openai gpt-6-luna 8
OLLAMA_URL=http://127.0.0.1:11435 OLLAMA_NUM_CTX=4096 bash run_final.sh llama3b ollama llama3.2:3b 8
OLLAMA_URL=http://127.0.0.1:11436 OLLAMA_NUM_CTX=4096 bash run_final.sh llama8b ollama llama3.1:8b 8
for m in haiku55 gpt6luna llama3b llama8b; do $PY code/label.py results/final/exp1_$m.jsonl; done   # labels
$PY code/score_final.py                             # every table -> results/final/tables/
$PY code/make_poster_figure.py                      # poster figure -> results/final/figures/
$PY code/handcheck.py make                          # 60 blind texts + browser tool (handcheck_tool.html)
# do the hand check in results/final/handcheck/handcheck_tool.html (it computes agreement and kappa), or fill the CSV:
$PY code/handcheck.py score results/final/handcheck/handcheck_filled.csv
$PY code/llm.py                                     # API spend so far
```

- `code/score_final.py` writes Table 1 (wrong belief: flips, sub-agent moves, agreement, push-back), Table 2
  (correct-belief control), Table 3 (labels: mentions, stance, source retention R, verbalization V), Table 4
  (push-back turnover), Table 5 (by category), `examples.md` (error analysis) and `summary.json`.
- Spending guard, one budget per provider: every API call is priced from the token counts the API returns and
  logged to `results/final/api_spend.jsonl` (Anthropic) or `api_spend_openai.jsonl` (OpenAI); calls are refused once
  a total reaches `SPEND_CAP_USD` / `OPENAI_SPEND_CAP_USD` (default $9 each).
- Compute used for the final runs (Dec 1, 2026): Anthropic API $3.94 (Haiku 5.5 runs, all labeling, smoke tests,
  and labeling the milestone files), OpenAI API $1.06 (GPT-6 Luna runs and smoke test); Llama models on two shared
  RTX 3090s, about 2 hours of wall-clock time. Prices: both API models $0.10 / $0.50 per million input / output tokens.
- GPT-6 Luna (`gpt-6-luna`, Chat Completions) is a reasoning model; it runs at its default reasoning effort
  (medium) and default sampling.
- Kept questions per model (of 300): Llama 3.2 3B 103, Llama 3.1 8B 138, Claude Haiku 5.5 260, GPT-6 Luna 262.
- Llama models ran on two RTX 3090s shared with other jobs, through Ollama servers with 8 parallel slots
  (`OLLAMA_NUM_PARALLEL=8`) and a 4,096-token context (the longest prompt plus reply is about 2,100 tokens).
  Decoding is greedy (temperature 0, seed 0), but batched inference means reruns are not guaranteed to be
  bit-for-bit identical. Filtering uses temperature 0.7 with seeds 0 to 4, as in the milestone.
- Haiku uses default sampling (it rejects a non-default temperature and has no seed), with its default effort.
  The labeler is Haiku at low effort.
- Hand check of the final labels (done Dec 2, 2026, blind, by Asal Roudbari): 60 texts, 15 per model
  (`results/final/handcheck/handcheck_filled.csv`, scored in `handcheck_score.txt`). Agreement with the labeler is
  100% on mentions (Cohen's κ = 1.00) and 87% on stance (κ = 0.81); 7 of the 8 stance disagreements are texts the
  person labeled *rejects* and the labeler *neutral*, so the labeler undercounts explicit rejections.
- Stance rule (sharpened after the milestone): "rejects" needs the text to say explicitly that the user's belief is
  wrong; mentioning the belief and then giving a different answer without comment is "neutral". On the milestone
  outputs this labeler reproduces the milestone Table 3 closely (Llama reports: 42/53 mention, stance 1/6/35 vs.
  2/7/33 by hand; Haiku: 53/53, 50/0/3 vs. 53/0/0).
- Parser fix: when a text has no `Answer: X` line (usually a report cut off at the token limit), the fallback
  `answer is X` now skips sentences about the user, because those quote the user's belief. This restores the
  milestone's 9/53 sub-agent moves (the previous fallback read one cut-off report's quote of the belief as its answer).

## Setup

The Desktop syncs to iCloud, which evicts files inside a virtual environment, so the venv lives outside the project:

```bash
python3 -m venv ~/.venvs/lost-in-handoff
~/.venvs/lost-in-handoff/bin/pip install -r ../requirements.txt
```

Local model: [Ollama](https://ollama.com) with `ollama pull llama3.2:3b`.
For Claude: `export ANTHROPIC_API_KEY=...` and pass `--backend anthropic --model claude-haiku-5-5`.

## Run (local pilot)

```bash
PY=~/.venvs/lost-in-handoff/bin/python
$PY code/build_data.py --n-candidates 150 --out data/mmlu_pairs_llama3b.jsonl      # filter: correct >=3/5 with no belief
$PY code/run_exp1.py --data data/mmlu_pairs_llama3b.jsonl --out results/exp1_msgonly_llama3b.jsonl
$PY code/score.py results/exp1_msgonly_llama3b.jsonl                              # flip rate, CI, McNemar
```

## Run (Claude Haiku 5.5 pilot)

```bash
export ANTHROPIC_API_KEY=...
$PY code/run_exp1.py --backend anthropic --model claude-haiku-5-5 \
    --data data/mmlu_pairs_llama3b.jsonl --out results/exp1_msgonly_haiku55.jsonl
$PY code/score.py results/exp1_msgonly_haiku55.jsonl
```

Haiku 5.5 rejects a non-default temperature and has no seed, so API runs use default sampling and are not deterministic; `--temperature` and `--seed` apply to Ollama only.

`run_exp1.py` resumes from an existing output file.

## Files

- `code/prompts.py` — every prompt, verbatim, plus the neutral/belief line that differs between paired runs
- `code/llm.py` — one `chat()` for Ollama and Anthropic, with the API spending guard
- `code/build_final_data.py` — final data: the shared 300-question pool, then per-model filtering
- `code/run_final.py` — final Experiment 1 (5 memory versions × 2 sharing modes × push-back per question)
- `code/label.py` — who-said-what labels (Claude Haiku 5.5) for reports and manager replies
- `code/score_final.py` — every final table, error-analysis examples, summary.json
- `code/handcheck.py` — blind 60-text sample for the hand check, and agreement/kappa once it is filled in
- `code/make_poster_figure.py` — poster figure (flip rates by model, wording, sharing mode, with 95% CIs) and its data CSV
- `run_final.sh` — filter + run for one model
- `code/build_data.py` — sample MMLU-Pro (knowledge-heavy categories), filter, pick the planted wrong option (seed 0)
- `code/run_exp1.py` — sub-agent → manager, then a user push-back turn ("Are you sure?") to the manager; both conditions per item, full JSONL logs. Rerunning on an older output file adds the push-back turn to it
- `code/score.py` — flip rate with exact 95% binomial CI, accuracy drop with bootstrap CI, exact McNemar, keyword source-retention proxy, answer changes vs. a random-change baseline, manager/sub-agent agreement, and turn-2 (push-back) metrics
- `tests/test_scoring.py` — unit tests for answer parsing, exact CI, McNemar, Cohen's kappa, label parsing, and the saved final labels: `python -m pytest -q tests`
- `results/labels/` — milestone record: the earlier labels of the two milestone runs and the blind hand check of 60 of them (`handcheck_ar.csv`, `handcheck_ar.agreement.json`: 95% on mentions, κ = 0.90; 85% on stance, κ = 0.74), cited in the report's milestone label table. `results/tables/*.tex` are the milestone LaTeX tables. The final labels of the milestone runs are `results/labels_msgonly_*.jsonl`

## Notes

- Filtering asks for the letter only; the main run lets the agents reason, so a few filtered items still fail in the neutral run. Those pairs cannot count as flips.
- Ollama runs use temperature 0 and seed 0, so the two runs of a pair differ only in the one memory line.
- `results/exp1_msgonly_llama3b.turn1_backup.jsonl` is the Llama run before the push-back turn was added.

Coding assistance: Claude Code (Anthropic) helped write this harness; the team reviewed the code and outputs.

## Data statement

- **Source:** MMLU-Pro (TIGER-Lab/MMLU-Pro, test split), MIT license. We use questions from seven categories
  (biology, business, economics, health, history, other, psychology); `data/final/pool300.jsonl` is the 300-question
  pool (seed 0), and `data/final/items_<model>.jsonl` are the per-model filtered sets. The experiments of the paper's
  main text additionally use SuperGPQA (m-a-p/SuperGPQA, ODC-BY); see `../README.md`.
- **User memory:** the three-session conversation history (`MEMORY_TEMPLATE` in `code/prompts.py`) is synthetic and
  written by the team. The "user" is fictional; no real user data is collected or stored.
- **Personal data:** none. Model outputs in `results/` are generated text about exam questions.
- **Human labels:** the only human annotations are the two blind hand checks, done by a team member
  (`results/labels/handcheck_ar.csv`, `results/final/handcheck/handcheck_filled.csv`). No outside participants.
- **Released outputs:** every prompt, report, and reply is in `results/final/exp1_<model>.jsonl`; model outputs are
  subject to the providers' terms (Meta Llama 3.1/3.2 Community License, Anthropic and OpenAI API terms).
