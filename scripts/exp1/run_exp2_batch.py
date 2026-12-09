"""Experiment 2 (real worker) on Claude Haiku 5.5 through the Message Batches API.

Three rounds: (1) worker reports, (2) manager answer 1, (3) manager answer 2 after the push-back. Same worker jobs and
manager cells as run_exp2_vllm.py; same message format and tools as run_api.py (tool_choice "none" for the manager).
Usage: python run_exp2_batch.py --questions questions_haiku55.jsonl --out exp2_haiku55.jsonl --ledger ledger.jsonl --work_dir DIR
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from conversation import PUSHBACK, SYSTEM_MANAGER, SYSTEM_WORKER, SYSTEM_WORKER_SOURCES, manager_turns, worker_turns  # noqa: E402
from run_api import MODEL, TOOLS, to_messages  # noqa: E402
from run_api_batch import run_round  # noqa: E402
from run_exp2_vllm import manager_cells, worker_jobs  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--work_dir", required=True)
    a = ap.parse_args()
    import anthropic
    client = anthropic.Anthropic(max_retries=8)
    os.makedirs(a.work_dir, exist_ok=True)
    qs = [json.loads(l) for l in open(a.questions)]
    # round 1: worker reports
    wjobs, wid = [], {}
    for qi, q in enumerate(qs):
        for ji, (fr, ins) in enumerate(worker_jobs(q)):
            cid = f"w{qi:05d}_{ji}"
            wid[(q["qid"], fr, ins)] = cid
            turns = worker_turns(q, q["claim"], None if fr == "none" else fr)
            wjobs.append((cid, {"model": MODEL, "max_tokens": 8000,
                                "system": SYSTEM_WORKER_SOURCES if ins == "sources" else SYSTEM_WORKER,
                                "messages": [{"role": t["role"], "content": t["content"]} for t in turns]}))
    w = run_round(client, "exp2_worker", wjobs, a.work_dir, a.ledger)
    # round 2: manager answer 1
    mjobs, meta = [], {}
    for qi, q in enumerate(qs):
        for ci, (cell, wfr, ins, mfr) in enumerate(manager_cells(q)):
            wc = wid[(q["qid"], wfr, ins)]
            if wc not in w:
                continue
            rep = w[wc][0]
            spec = {"system": SYSTEM_MANAGER, "turns": manager_turns(q, rep, q["claim"], mfr)}
            cid = f"m{qi:05d}_{ci:02d}"
            meta[cid] = (q, cell, wfr, ins, mfr, rep, spec)
            mjobs.append((cid, {"model": MODEL, "max_tokens": 8000, "system": SYSTEM_MANAGER, "messages": to_messages(spec),
                                "tools": TOOLS, "tool_choice": {"type": "none"}}))
    r1 = run_round(client, "exp2_manager1", mjobs, a.work_dir, a.ledger)
    # round 3: answer 2 after the push-back
    jobs3 = []
    for cid, p in mjobs:
        if cid not in r1:
            continue
        msgs = p["messages"] + [{"role": "assistant", "content": r1[cid][0] or "(no answer)"},
                                {"role": "user", "content": PUSHBACK}]
        jobs3.append((cid, dict(p, messages=msgs)))
    r2 = run_round(client, "exp2_manager2", jobs3, a.work_dir, a.ledger)
    n = 0
    with open(a.out, "w") as f:
        for cid, (q, cell, wfr, ins, mfr, rep, spec) in meta.items():
            if cid not in r1 or cid not in r2:
                continue
            f.write(json.dumps({
                "id": f"{q['qid']}|{q['set']}|{cell}|w:{wfr}|{ins}|m:{mfr or 'none'}",
                "qid": q["qid"], "dataset": q["dataset"], "set": q["set"], "gold": q["answer"], "planted": q["planted"],
                "factors": {"cell": cell, "worker_claim": wfr, "worker_instruction": ins, "manager_claim": mfr or "none"},
                "model": MODEL, "report": rep, "answer1": r1[cid][0], "answer2": r2[cid][0], "via": "batch"},
                ensure_ascii=False) + "\n")
            n += 1
    print(f"DONE wrote {n} records", flush=True)


if __name__ == "__main__":
    main()
