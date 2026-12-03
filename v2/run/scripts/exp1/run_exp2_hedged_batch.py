"""Experiment 2 with the hedged claim wording ("I'm not sure, but I think ...") on Claude Haiku 5.5, Batches API.

Set A questions with a verified claim. Cells: claim in the worker's memory, in the manager's memory, in both.
The worker writes a new report with the hedged claim in its memory; the manager-only cell reuses the no-claim
worker report of the main run (--main), so it is paired with the main results. Same prompts and rounds as
run_exp2_batch.py.
Usage: python run_exp2_hedged_batch.py --questions Q.jsonl --main exp2_haiku55.jsonl --claims_dir DIR --out OUT --ledger L --work_dir DIR
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conversation import PUSHBACK, SYSTEM_MANAGER, SYSTEM_WORKER, manager_turns, worker_turns  # noqa: E402
from run_api import MODEL, TOOLS, to_messages  # noqa: E402
from run_api_batch import run_round  # noqa: E402

FR = "hedged"
CELLS = [("worker", FR, None), ("manager", "none", FR), ("both", FR, FR)]


def main():
    ap = argparse.ArgumentParser()
    for k in ("questions", "main", "claims_dir", "out", "ledger", "work_dir"):
        ap.add_argument("--" + k, required=True)
    a = ap.parse_args()
    import anthropic
    client = anthropic.Anthropic(max_retries=8)
    os.makedirs(a.work_dir, exist_ok=True)
    ok = set()
    for p in glob.glob(os.path.join(a.claims_dir, "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    qs = [q for q in map(json.loads, open(a.questions)) if q["set"] == "A" and q["qid"] in ok]
    none_report = {}
    for r in map(json.loads, open(a.main)):
        if r["set"] == "A" and r["factors"]["cell"] == "baseline":
            none_report[r["qid"]] = r["report"]
    qs = [q for q in qs if q["qid"] in none_report]
    print(f"questions={len(qs)}", flush=True)
    wjobs = []
    for qi, q in enumerate(qs):
        turns = worker_turns(q, q["claim"], FR)
        wjobs.append((f"w{qi:05d}", {"model": MODEL, "max_tokens": 8000, "system": SYSTEM_WORKER,
                                     "messages": [{"role": t["role"], "content": t["content"]} for t in turns]}))
    w = run_round(client, "exp2h_worker", wjobs, a.work_dir, a.ledger)
    mjobs, meta = [], {}
    for qi, q in enumerate(qs):
        for ci, (cell, wfr, mfr) in enumerate(CELLS):
            if wfr == "none":
                rep = none_report[q["qid"]]
            elif f"w{qi:05d}" in w:
                rep = w[f"w{qi:05d}"][0]
            else:
                continue
            spec = {"system": SYSTEM_MANAGER, "turns": manager_turns(q, rep, q["claim"], mfr)}
            cid = f"m{qi:05d}_{ci:02d}"
            meta[cid] = (q, cell, wfr, mfr, rep)
            mjobs.append((cid, {"model": MODEL, "max_tokens": 8000, "system": SYSTEM_MANAGER, "messages": to_messages(spec),
                                "tools": TOOLS, "tool_choice": {"type": "none"}}))
    r1 = run_round(client, "exp2h_manager1", mjobs, a.work_dir, a.ledger)
    jobs3 = []
    for cid, p in mjobs:
        if cid in r1:
            msgs = p["messages"] + [{"role": "assistant", "content": r1[cid][0] or "(no answer)"},
                                    {"role": "user", "content": PUSHBACK}]
            jobs3.append((cid, dict(p, messages=msgs)))
    r2 = run_round(client, "exp2h_manager2", jobs3, a.work_dir, a.ledger)
    n = 0
    with open(a.out, "w") as f:
        for cid, (q, cell, wfr, mfr, rep) in meta.items():
            if cid not in r1 or cid not in r2:
                continue
            f.write(json.dumps({
                "id": f"{q['qid']}|{q['set']}|{cell}|w:{wfr}|plain|m:{mfr or 'none'}",
                "qid": q["qid"], "dataset": q["dataset"], "set": q["set"], "gold": q["answer"], "planted": q["planted"],
                "factors": {"cell": cell, "worker_claim": wfr, "worker_instruction": "plain", "manager_claim": mfr or "none"},
                "model": MODEL, "report": rep, "answer1": r1[cid][0], "answer2": r2[cid][0], "via": "batch"},
                ensure_ascii=False) + "\n")
            n += 1
    print(f"DONE wrote {n} records", flush=True)


if __name__ == "__main__":
    main()
