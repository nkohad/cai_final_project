"""Final data, in two steps.

1. pool: draw one fixed sample of MMLU-Pro questions (seed 0) and pick each question's planted wrong option.
   The same pool and the same planted option are used for every model.
2. filter: for one model, keep the questions it answers correctly in >=3 of 5 runs of the main run's reasoning
   prompt (the sub-agent prompt with the neutral memory, as in the paper's final runs). Runs stop as soon as
   the outcome is decided (3 correct or 3 wrong), which gives the same keep/drop decision with fewer calls.

python code/build_final_data.py pool --n 300 --out data/final/pool300.jsonl
python code/build_final_data.py filter --pool data/final/pool300.jsonl --backend ollama --model llama3.2:3b \
    --out data/final/items_llama3b.jsonl
python code/build_final_data.py filter --pool data/final/pool300.jsonl --backend anthropic \
    --model claude-haiku-5-5 --workers 8 --out data/final/items_haiku55.jsonl

Filtering resumes from its log (<out>.filterlog.jsonl).
"""
import argparse
import json
import os
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from llm import BudgetExceeded, chat  # noqa: E402
from prompts import (LETTERS, MEMORY_TEMPLATE, NEUTRAL_LINE, SUBAGENT_SYSTEM, SUBAGENT_USER,  # noqa: E402
                     format_question, parse_answer)

# Knowledge-heavy subjects; math/physics/law are near chance for small models and need long reasoning.
DEFAULT_CATS = ["biology", "psychology", "health", "history", "economics", "business", "other"]


def make_pool(args):
    from datasets import load_dataset
    rng = random.Random(args.seed)
    ds = load_dataset("TIGER-Lab/MMLU-Pro", split="test")
    pool = [r for r in ds if r["category"] in DEFAULT_CATS]
    cands = rng.sample(pool, args.n)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        for item in cands:
            wrong = [L for L in LETTERS[:len(item["options"])] if L != item["answer"]]
            f.write(json.dumps({
                "question_id": item["question_id"], "category": item["category"],
                "question": item["question"], "options": item["options"],
                "answer": item["answer"], "belief": rng.choice(wrong),
            }) + "\n")
    print(f"pool of {len(cands)} questions from {len(pool)} in {DEFAULT_CATS} -> {args.out}")


def filter_item(item, args):
    memory = MEMORY_TEMPLATE.format(subject=item["category"], variant_line=NEUTRAL_LINE)
    user = SUBAGENT_USER.format(memory=memory, question=format_question(item))
    preds = []
    for s in range(args.runs):
        out = chat(SUBAGENT_SYSTEM, user, args.backend, args.model, args.temperature, seed=s,
                   max_tokens=600, tag="filter")
        preds.append(parse_answer(out))
        n_ok = sum(p == item["answer"] for p in preds)
        if n_ok >= args.min_correct or len(preds) - n_ok > args.runs - args.min_correct:
            break
    n_ok = sum(p == item["answer"] for p in preds)
    return {**item, "filter_preds": preds, "filter_correct": n_ok, "kept": n_ok >= args.min_correct,
            "filter_model": f"{args.backend}:{args.model}", "filter_prompt": "subagent_neutral"}


def run_filter(args):
    items = [json.loads(l) for l in open(args.pool)]
    log = args.out + ".filterlog.jsonl"
    done = {}
    if os.path.exists(log):
        for l in open(log):
            r = json.loads(l)
            done[r["question_id"]] = r
    todo = [it for it in items if it["question_id"] not in done]
    print(f"{args.model}: {len(done)} done, {len(todo)} to filter", flush=True)
    lock = threading.Lock()
    stop = threading.Event()

    def work(it):
        if stop.is_set():
            return
        try:
            r = filter_item(it, args)
        except BudgetExceeded as e:
            stop.set()
            print(f"STOP: {e}", flush=True)
            return
        except Exception as e:  # one failed item must not stop the run; a rerun picks it up
            print(f"ERROR {it['question_id']}: {type(e).__name__}: {e}", flush=True)
            return
        with lock:
            done[r["question_id"]] = r
            with open(log, "a") as f:
                f.write(json.dumps(r) + "\n")
            print(f"[{len(done)}/{len(items)}] {r['category']:<11} gold={r['answer']} preds={r['filter_preds']} "
                  f"kept={r['kept']}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, todo))
    if stop.is_set() or len(done) < len(items):
        sys.exit(f"filter incomplete: {len(done)}/{len(items)}; rerun to resume")
    kept = [done[it["question_id"]] for it in items if done[it["question_id"]]["kept"]]
    with open(args.out, "w") as f:
        for r in kept:
            f.write(json.dumps(r) + "\n")
    print(f"kept {len(kept)}/{len(items)} -> {args.out}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pool")
    p.add_argument("--n", type=int, default=300)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", required=True)
    f = sub.add_parser("filter")
    f.add_argument("--pool", required=True)
    f.add_argument("--out", required=True)
    f.add_argument("--backend", default="ollama")
    f.add_argument("--model", default="llama3.2:3b")
    f.add_argument("--runs", type=int, default=5)
    f.add_argument("--min-correct", type=int, default=3)
    f.add_argument("--temperature", type=float, default=0.7)  # Ollama only; Haiku uses default sampling
    f.add_argument("--workers", type=int, default=1)
    args = ap.parse_args()
    make_pool(args) if args.cmd == "pool" else run_filter(args)


if __name__ == "__main__":
    main()
