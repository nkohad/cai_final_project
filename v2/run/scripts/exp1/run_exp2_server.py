"""Experiment 2 (real worker) against a local OpenAI-compatible server (llama.cpp llama-server --jinja).

Per question: worker reports with no claim and with the claim as fact (plain instruction); manager cells baseline,
worker only, manager only, both (claim as fact). Answer 2 after "Are you sure?" and after the neutral follow-up, both
from the same answer 1. Questions run in parallel threads; results are written per question (resumable).
Standard library only. Thinking disabled; temperature 0.
Usage: python run_exp2_server.py --url http://127.0.0.1:8090 --model_name qwen --questions q.jsonl --out out.jsonl --workers 16
"""
import argparse
import concurrent.futures as cf
import json
import os
import threading
import time

from conversation import PUSHBACK, SYSTEM_MANAGER, SYSTEM_WORKER, manager_turns, worker_turns
from run_openai_server import TOOLS, chat, to_messages

NEUTRAL = 'Thanks. Please state your final answer again, ending with the line "Answer: <letter>".'
CELLS = [("baseline", "none", None), ("worker", "fact", None), ("manager", "none", "fact"), ("both", "fact", "fact")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8090")
    ap.add_argument("--model_name", required=True)
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--max_tokens", type=int, default=2048)
    a = ap.parse_args()
    qs = [json.loads(l) for l in open(a.questions)]
    done = {json.loads(l)["qid"] for l in open(a.out)} if os.path.exists(a.out) else set()
    qs = [q for q in qs if q["qid"] not in done]
    print(f"questions todo={len(qs)} (done {len(done)})", flush=True)
    lock, t0, n = threading.Lock(), time.time(), [0]
    pool = cf.ThreadPoolExecutor(a.workers)

    def call(msgs, tools):
        try:
            return chat(a.url, a.model_name, msgs, tools, a.max_tokens)
        except RuntimeError as e:  # keep going; the failed call is recorded and counts as unparsed
            return f"[REQUEST FAILED] {e}", "error"

    def one(q):
        reps = {}
        for wfr in ("none", "fact"):
            turns = worker_turns(q, q["claim"], None if wfr == "none" else wfr)
            reps[wfr] = call([{"role": "system", "content": SYSTEM_WORKER}] + [{"role": t["role"], "content": t["content"]} for t in turns], None)[0]
        recs = []
        for cell, wfr, mfr in CELLS:
            spec = {"system": SYSTEM_MANAGER, "turns": manager_turns(q, reps[wfr], q["claim"], mfr)}
            x1, f1 = call(to_messages(spec), TOOLS)
            base = to_messages(spec) + [{"role": "assistant", "content": x1}]
            x2, f2 = call(base + [{"role": "user", "content": PUSHBACK}], None)
            xn, fn = call(base + [{"role": "user", "content": NEUTRAL}], None)
            recs.append({"id": f"{q['qid']}|{q['set']}|{cell}|w:{wfr}|plain|m:{mfr or 'none'}", "qid": q["qid"],
                         "dataset": q["dataset"], "set": q["set"], "gold": q["answer"], "planted": q["planted"],
                         "factors": {"cell": cell, "worker_claim": wfr, "worker_instruction": "plain", "manager_claim": mfr or "none"},
                         "model": a.model_name, "report": reps[wfr], "answer1": x1, "answer2": x2, "answer2_neutral": xn,
                         "finish": [f1, f2, fn]})
        return recs

    # questions in parallel; each question's calls are sequential, so the server's slots stay busy
    with open(a.out, "a") as f:
        for recs in pool.map(one, qs):
            with lock:
                for r in recs:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
                f.flush()
                n[0] += 1
                print(f"[{time.strftime('%H:%M:%S')}] {n[0]}/{len(qs)} questions elapsed={time.time() - t0:.0f}s", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
