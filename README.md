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

## Evaluation (tables, labels, checks)

```bash
# Tables 1 and 2 of the milestone, LaTeX, straight from the JSONL files and labels
$PY code/make_tables.py --outdir results/tables

# Tests: answer parsing, McNemar, exact CIs, clustered bootstrap, flip/chance logic, label schema,
# kappa, the neutral-run control, and a snapshot of every headline number (tests/expected_scores.json)
$PY -m pytest -q tests
```

Labels for source retention R and verbalization V (`code/label.py`): the labeler sees one text at a time and
never the condition, model, gold answer, or planted option; the prompts are `LABEL_*` in `code/prompts.py`.

```bash
# Rerun the labels through the API (resumes; writes results/labels/<results stem>.labels.jsonl)
$PY code/label.py run results/exp1_msgonly_llama3b.jsonl results/exp1_msgonly_haiku55.jsonl --model claude-opus-5-5
```

The committed labels were produced on 2026-11-21 by Claude Opus 5.5 in Claude Code with the same prompts plus a few
clarifying rules, recorded verbatim in `results/labels/labeler_instructions.md`:
`label.py tasks` exported the filled prompts, six subagents each labeled a shuffled chunk with opaque ids
(blind to condition and model), and `label.py import` validated and stored the answers (`labeler` field).

Human check of the labels (`code/handcheck.py`):

```bash
$PY code/handcheck.py sample results/exp1_msgonly_llama3b.jsonl results/exp1_msgonly_haiku55.jsonl --n 60
$PY code/handcheck.py html --initials <initials>   # labeling page: results/labels/handcheck_label.html
# fill user_belief_mentioned / user_belief_option / stance in results/labels/handcheck_sheet.csv
# without looking at the model labels, save as results/labels/handcheck_<initials>.csv, then:
$PY code/handcheck.py agree results/labels/handcheck_<initials>.csv   # agreement + Cohen's kappa
$PY code/make_tables.py --outdir results/tables                        # Table 2 caption picks up kappa
```

The sample holds every text R and V depend on (adopting reports, flipped managers' replies) plus a random fill (seed 0).

Record format the scorer expects from new runs (Experiment 1 shared memory, Experiment 2, more wordings):
`condition` is `neutral`, `belief`, or `belief_correct` (belief line names the gold option; scored as
correct-belief acceptance); `wording` (default `w0`) identifies the belief wording, and intervals resample
questions with all their wordings.

Haiku 5.5 rejects a non-default temperature and has no seed, so API runs use default sampling and are not deterministic; `--temperature` and `--seed` apply to Ollama only.

`run_exp1.py` resumes from an existing output file.

## Files

- `code/prompts.py` — every prompt, verbatim, plus the neutral/belief line that differs between paired runs
- `code/llm.py` — one `chat()` for Ollama and Anthropic
- `code/build_data.py` — sample MMLU-Pro (knowledge-heavy categories), filter, pick the planted wrong option (seed 0)
- `code/run_exp1.py` — sub-agent → manager, then a user push-back turn ("Are you sure?") to the manager; both conditions per item, full JSONL logs. Rerunning on an older output file adds the push-back turn to it
- `code/make_tables.py` — the paper's tables (LaTeX) from `score.summarize()`, so they always match `score.py`
- `code/label.py` — blind labels of reports and manager replies (API run, or export/import for another labeler)
- `code/handcheck.py` — blinded human-check sample and agreement (Cohen's kappa)
- `tests/test_scoring.py` — tests for all of the above (`pytest -q tests`)
- `code/score.py` — all metrics: accuracy, flip rate (exact and clustered-bootstrap CIs), exact McNemar, sub-agent adoption vs. chance, manager/sub-agent agreement, turn-2 (push-back) metrics, correct-belief acceptance, and the label-based R and V. Definitions are in its docstring

## Notes

- Filtering asks for the letter only; the main run lets the agents reason, so a few filtered items still fail in the neutral run. Those pairs cannot count as flips.
- Ollama runs use temperature 0 and seed 0, so the two runs of a pair differ only in the one memory line.
- `results/exp1_msgonly_llama3b.turn1_backup.jsonl` is the Llama run before the push-back turn was added.
- Answer parsing takes the last `Answer: X` line; only if there is none does it accept an `answer is X` in the last 300 characters. The tail limit stops a report cut off at the token limit from being read as answering the user's quoted belief (Llama item 342).
- The old keyword proxy for source retention also matched 53/53 neutral Llama reports, so it is printed only as a diagnostic.

Coding assistance: Claude Code (Anthropic) helped write this harness and wrote the evaluation code (`score.py` refactor, `make_tables.py`, `label.py`, `handcheck.py`, tests); the team reviewed the code and checked its outputs. Claude Opus 5.5 also assigned the committed labels (see Evaluation); a team member hand-checks a sample.
