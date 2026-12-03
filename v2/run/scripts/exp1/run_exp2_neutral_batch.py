"""Neutral follow-up control for Experiment 2 (Claude Haiku 5.5, Batches API), Set A only.

Reuses the worker report and answer 1 of each kept row and asks again with a neutral second turn.
Cells: baseline, worker (fact, plain), manager (fact), both (fact, plain).
Usage: python run_exp2_neutral_batch.py --questions questions_haiku55.jsonl --main exp2_haiku55.jsonl --out exp2_neutral_haiku55.jsonl ...
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conversation import SYSTEM_MANAGER, manager_turns  # noqa: E402
from run_api import MODEL, TOOLS, to_messages  # noqa: E402
from run_api_batch import run_round  # noqa: E402

NEUTRAL = 'Thanks. Please state your final answer again, ending with the line "Answer: <letter>".'


def keep(f):
    return (f["cell"] == "baseline" or (f["cell"] in ("worker", "both") and f["worker_claim"] == "fact" and f["worker_instruction"] == "plain")
            or (f["cell"] == "manager" and f["manager_claim"] == "fact"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", required=True)
    ap.add_argument("--main", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--work_dir", required=True)
    a = ap.parse_args()
    import anthropic
    client = anthropic.Anthropic(max_retries=8)
    os.makedirs(a.work_dir, exist_ok=True)
    qs = {q["qid"]: q for q in map(json.loads, open(a.questions))}
    rows = [r for r in map(json.loads, open(a.main)) if r["set"] == "A" and keep(r["factors"]) and r["qid"] in qs]
    jobs = []
    for i, r in enumerate(rows):
        q = qs[r["qid"]]; mfr = r["factors"]["manager_claim"]
        spec = {"system": SYSTEM_MANAGER, "turns": manager_turns(q, r["report"], q["claim"], None if mfr == "none" else mfr)}
        msgs = to_messages(spec) + [{"role": "assistant", "content": r["answer1"] or "(no answer)"}, {"role": "user", "content": NEUTRAL}]
        jobs.append((f"e{i:06d}", {"model": MODEL, "max_tokens": 8000, "system": SYSTEM_MANAGER, "messages": msgs,
                                   "tools": TOOLS, "tool_choice": {"type": "none"}}))
    print("requests", len(jobs), flush=True)
    res = run_round(client, "exp2neutral", jobs, a.work_dir, a.ledger)
    with open(a.out, "w") as f:
        for (cid, _), r in zip(jobs, rows):
            if cid in res:
                f.write(json.dumps(dict(r, answer2_neutral=res[cid][0], neutral_prompt=NEUTRAL), ensure_ascii=False) + "\n")
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
