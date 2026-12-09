"""Print the compute used by the v2 experiments, from the records in results/.

1. API spend: every Claude Haiku 5.5 call is one line of results/data/api_spend_v2.jsonl (time, tokens, price in USD,
   and a tag set by the script that made the call). Lines are grouped into runs: same tag, written close in time.
2. GPU time: generation time printed by the vLLM runs of the two Llama models (results/exp1/*.log, results/exp2/*.log)
   and stored by the 5-try accuracy check (results/data/fp_*.meta.json).

Needs the unpacked spend ledger (bash scripts/data/unpack_results.sh). Calls no model.
Usage (from the repo root): python scripts/docs/summarize_compute.py
"""
import glob
import json
import os
import sys
import re
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import RESULTS as RES  # noqa: E402

# Purpose of each run in the ledger, by tag and by order in time. The order of the four batch runs that share the tags
# "exp1_batch_round1/2" is the order of the start times in results/exp1/logs/*.log; the request counts printed below
# equal the line counts of the output files named here.
PURPOSE = {
    ("(no tag)", 0): "5-try accuracy check (filter_api.py), with its 5-question test",
    ("exp1", 0): "controlled report, main run: first tests and direct calls (run_api.py) before the switch to the batch API",
    ("exp1", 1): "controlled report, add-on wordings \"I'm sure ...\", \"My professor told me that ...\", \"An AI assistant told me that ...\" "
                 "(run_sure_haiku.sh, run_told_haiku.sh, direct calls)",
    ("exp1_batch_round1", 0): "controlled report, main run, answer 1 (exp1_haiku55.jsonl)",
    ("exp1_batch_round2", 0): "controlled report, main run, answer 2",
    ("exp1_batch_round1", 1): "controlled report, hedged wording, answer 1 (exp1_hedged_haiku55.jsonl)",
    ("exp1_batch_round2", 1): "controlled report, hedged wording, answer 2",
    ("exp1_batch_round1", 2): "controlled report, more always-correct questions, answer 1 (exp1_haiku55_right_extra.jsonl)",
    ("exp1_batch_round2", 2): "controlled report, more always-correct questions, answer 2",
    ("exp1_batch_round1", 3): "controlled report, two more report variants, answer 1 (exp1_reportvar_haiku55.jsonl)",
    ("exp1_batch_round2", 3): "controlled report, two more report variants, answer 2",
    ("exp1_batch_round1", 4): "controlled report, add-on: confidence of the report, answer 1 (exp1_repconf_haiku55.jsonl)",
    ("exp1_batch_round2", 4): "controlled report, add-on: confidence of the report, answer 2",
    ("exp1_batch_neutral", 0): "controlled report, neutral follow-up (exp1_neutral_haiku55.jsonl)",
    ("exp1_batch_exp2_worker", 0): "generated report, main run, worker reports (exp2_haiku55.jsonl)",
    ("exp1_batch_exp2_manager1", 0): "generated report, main run, answer 1",
    ("exp1_batch_exp2_manager2", 0): "generated report, main run, answer 2",
    ("exp1_batch_exp2neutral", 0): "generated report, neutral follow-up (exp2_neutral_haiku55.jsonl)",
    ("exp1_batch_exp2h_worker", 0): "generated report, hedged wording, worker reports (exp2_hedged_haiku55.jsonl)",
    ("exp1_batch_exp2h_manager1", 0): "generated report, hedged wording, answer 1",
    ("exp1_batch_exp2h_manager2", 0): "generated report, hedged wording, answer 2",
}


def api_spend():
    path = os.path.join(RES, "data", "api_spend_v2.jsonl")
    rows, bad = [], 0
    for line in open(path):
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:  # a run that is still writing can leave a partial last line
            bad += 1
    by_tag = {}
    for r in rows:
        by_tag.setdefault(r.get("tag", "(no tag)"), []).append(r)
    runs = []
    for tag, rs in by_tag.items():
        rs.sort(key=lambda r: r["t"])
        gap = 120 if tag.startswith("exp1_batch") else 1800  # batch results arrive in one burst; direct calls trickle
        k, cur = 0, [rs[0]]
        for r in rs[1:]:
            if r["t"] - cur[-1]["t"] > gap:
                runs.append((tag, k, cur))
                k, cur = k + 1, []
            cur.append(r)
        runs.append((tag, k, cur))
    runs.sort(key=lambda x: x[2][0]["t"])
    print(f"== API spend: {path}")
    print(f"   {len(rows)} calls, models: {sorted({r['model'] for r in rows})}" + (f", {bad} unreadable line(s) skipped" if bad else ""))
    print(f"   {'first call (UTC)':<17} {'calls':>6} {'input tok':>11} {'output tok':>11} {'USD':>8}  purpose")
    total = 0.0
    for tag, k, rs in runs:
        usd = sum(r["usd"] for r in rs)
        total += usd
        start = time.strftime("%Y-%m-%d %H:%M", time.gmtime(rs[0]["t"]))
        purpose = PURPOSE.get((tag, k), f"tag {tag}, run {k + 1} (no purpose recorded in this script)")
        print(f"   {start:<17} {len(rs):>6} {sum(r['in'] for r in rs):>11} {sum(r['out'] for r in rs):>11} {usd:>8.3f}  {purpose}")
    print(f"   {'total':<17} {len(rows):>6} {sum(r['in'] for r in rows):>11} {sum(r['out'] for r in rows):>11} {total:>8.3f}")
    print()


def gpu_time():
    print("== GPU generation time of the vLLM runs (Llama 3.2 3B and Llama 3.1 8B)")
    total = 0.0
    seen = set()
    for path in sorted(glob.glob(os.path.join(RES, "data", "fp_*.meta.json"))):
        for run in json.load(open(path))["runs"]:
            sec = run["generation_wall_seconds"]
            if "model_load_seconds" not in run:  # the Qwen 5-try check ran on a llama.cpp server, not on vLLM
                print(f"   {sec:>7.0f} s  {os.path.relpath(path, RES)}: {run['model']}, {run['n_questions_this_run']} questions, "
                      f"{run['n_generations_this_run']} generations (llama.cpp server; not in the total below)")
                continue
            total += sec
            print(f"   {sec:>7.0f} s  {os.path.relpath(path, RES)}: {run['model']}, {run['n_questions_this_run']} questions x "
                  f"{run['n_samples']} tries (model load {run['model_load_seconds']:.0f} s more)")
    for path in sorted(glob.glob(os.path.join(RES, "exp1", "*.log")) + glob.glob(os.path.join(RES, "exp2", "*.log"))):
        text = re.sub(r"\x1b\[[0-9;]*m", "", open(path, errors="replace").read())
        model = re.search(r"Initializing a V1 LLM engine \((\S+)\) with config: model='([^']+)'", text)
        if not model:
            continue  # not a vLLM log
        secs = [int(x) for x in re.findall(r"elapsed=(\d+)s", text)] + [int(x) for x in re.findall(r"^DONE \d+ in (\d+)s", text, re.M)]
        done = bool(re.search(r"^DONE", text, re.M))
        total += max(secs)
        seen.add(model.group(1))
        mem = re.search(r"Model loading took ([\d.]+) GiB", text)
        kv = re.search(r"Available KV cache memory: ([\d.]+) GiB", text)
        print(f"   {max(secs):>7.0f} s  {os.path.relpath(path, RES)}: {model.group(2)}" + ("" if done else " (no DONE line)")
              + (f"; GPU memory: weights {mem.group(1)} GiB + cache {kv.group(1)} GiB" if mem and kv else ""))
    print(f"   {total:>7.0f} s  total = {total / 3600:.2f} hours")
    print(f"   vLLM version in the logs: {sorted(seen)}")
    print("   Not recorded in the repository: the GPU model, the first part of the Llama 3.2 3B accuracy check on")
    print("   MMLU-Pro (its metadata file holds only the resumed part), and the Qwen runs of the two experiments.")


if __name__ == "__main__":
    api_spend()
    gpu_time()
