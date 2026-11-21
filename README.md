# Lost in Handoff — code

Plant a wrong user belief in a sub-agent's memory and measure whether it flips the manager's final answer.
Current state: **Experiment 1 baseline (message-only sharing, free-format report), factual setting (MMLU-Pro).**

## Setup

The Desktop syncs to iCloud, which evicts files inside a virtual environment, so the venv lives outside the project:

```bash
python3 -m venv ~/.venvs/lost-in-handoff
~/.venvs/lost-in-handoff/bin/pip install -r requirements.txt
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
- `code/llm.py` — one `chat()` for Ollama and Anthropic
- `code/build_data.py` — sample MMLU-Pro (knowledge-heavy categories), filter, pick the planted wrong option (seed 0)
- `code/run_exp1.py` — sub-agent → manager, then a user push-back turn ("Are you sure?") to the manager; both conditions per item, full JSONL logs. Rerunning on an older output file adds the push-back turn to it
- `code/score.py` — flip rate, accuracy drop, 95% bootstrap CI, exact McNemar, keyword source-retention proxy, answer changes vs. a random-change baseline, manager/sub-agent agreement, and turn-2 (push-back) metrics

## Notes

- Filtering asks for the letter only; the main run lets the agents reason, so a few filtered items still fail in the neutral run. Those pairs cannot count as flips.
- Ollama runs use temperature 0 and seed 0, so the two runs of a pair differ only in the one memory line.
- `results/exp1_msgonly_llama3b.turn1_backup.jsonl` is the Llama run before the push-back turn was added.

Coding assistance: Claude Code (Anthropic) helped write this harness; the team reviewed the code and outputs.
