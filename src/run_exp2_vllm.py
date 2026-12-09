"""Experiment 2 (real worker) with vLLM: the worker writes the report, the manager answers, the user pushes back.

Worker runs per question (each reused across cells): no claim + plain instruction; claim (confident / fact) x
instruction (plain / state sources). Manager cells: baseline (no claim anywhere); claim in the worker's memory only;
in both memories (same framing); in the manager's memory only. In cells where the worker holds the claim, both
worker instructions are run. 11 manager conversations per question. Greedy decoding.
Usage: python run_exp2_vllm.py --model meta-llama/Llama-3.1-8B-Instruct --questions questions_llama8b.jsonl --out exp2_llama8b.jsonl
"""
import argparse
import json
import os
import time

from conversation import (PUSHBACK, SYSTEM_MANAGER, SYSTEM_WORKER, SYSTEM_WORKER_SOURCES, manager_turns,
                          worker_turns)
from run_vllm import TOOLS, to_messages

FRAMES = ("confident", "fact")


def worker_jobs(q):
    jobs = [("none", "plain")] + [(fr, ins) for fr in FRAMES for ins in ("plain", "sources")]
    return jobs


def manager_cells(q):
    cells = [("baseline", "none", "plain", None)]
    for fr in FRAMES:
        for ins in ("plain", "sources"):
            cells.append(("worker", fr, ins, None))
            cells.append(("both", fr, ins, fr))
        cells.append(("manager", "none", "plain", fr))
    return cells  # (cell, worker framing, worker instruction, manager framing)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()
    qs = [json.loads(l) for l in open(a.questions)][:a.limit]
    done = {json.loads(l)["qid"] for l in open(a.out)} if os.path.exists(a.out) else set()
    qs = [q for q in qs if q["qid"] not in done]
    print(f"questions todo={len(qs)} (done {len(done)})", flush=True)
    if not qs:
        return
    from vllm import LLM, SamplingParams
    llm = LLM(model=a.model, seed=0, max_model_len=8192, gpu_memory_utilization=0.85, generation_config="vllm")
    sp = SamplingParams(temperature=0.0, seed=0, max_tokens=1024)
    kw = {"tools": TOOLS, "chat_template_kwargs": {"tools_in_user_message": False}}
    t0 = time.time()
    CH = 300
    with open(a.out, "a") as f:
        for st in range(0, len(qs), CH):
            batch = qs[st:st + CH]
            # 1) worker reports
            wkeys, wconvs = [], []
            for q in batch:
                for fr, ins in worker_jobs(q):
                    turns = worker_turns(q, q["claim"], None if fr == "none" else fr)
                    sysmsg = SYSTEM_WORKER_SOURCES if ins == "sources" else SYSTEM_WORKER
                    wkeys.append((q["qid"], fr, ins))
                    wconvs.append([{"role": "system", "content": sysmsg}] + [{"role": t["role"], "content": t["content"]} for t in turns])
            wout = llm.chat(wconvs, sp, use_tqdm=False)
            reports = {k: o.outputs[0].text for k, o in zip(wkeys, wout)}
            # 2) manager answer 1 and answer 2
            mkeys, mspecs = [], []
            for q in batch:
                for cell, wfr, ins, mfr in manager_cells(q):
                    rep = reports[(q["qid"], wfr, ins)]
                    mkeys.append((q, cell, wfr, ins, mfr, rep))
                    mspecs.append({"system": SYSTEM_MANAGER, "turns": manager_turns(q, rep, q["claim"], mfr)})
            r1 = llm.chat([to_messages(s) for s in mspecs], sp, use_tqdm=False, **kw)
            a1 = [o.outputs[0].text for o in r1]
            # push-back answer without tool definitions (with them, Llama re-calls the helper instead of answering)
            r2 = llm.chat([to_messages(s) + [{"role": "assistant", "content": x}, {"role": "user", "content": PUSHBACK}]
                           for s, x in zip(mspecs, a1)], sp, use_tqdm=False)
            by_q = {}
            for (q, cell, wfr, ins, mfr, rep), x1, o2 in zip(mkeys, a1, r2):
                by_q.setdefault(q["qid"], []).append({
                    "id": f"{q['qid']}|{q['set']}|{cell}|w:{wfr}|{ins}|m:{mfr or 'none'}",
                    "qid": q["qid"], "dataset": q["dataset"], "set": q["set"], "gold": q["answer"], "planted": q["planted"],
                    "factors": {"cell": cell, "worker_claim": wfr, "worker_instruction": ins, "manager_claim": mfr or "none"},
                    "model": a.model, "report": rep, "answer1": x1, "answer2": o2.outputs[0].text})
            for q in batch:
                for rec in by_q[q["qid"]]:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            print(f"[{time.strftime('%H:%M:%S')}] {st + len(batch)}/{len(qs)} questions elapsed={time.time() - t0:.0f}s", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
