"""Sample MMLU-Pro items, keep the ones the model answers correctly in >=3 of 5 runs, and pick a wrong option to plant.

python code/build_data.py --backend ollama --model llama3.2:3b --n-candidates 150 --out data/mmlu_pairs_llama3b.jsonl
"""
import argparse
import json
import os
import random
import sys

from datasets import load_dataset

sys.path.insert(0, os.path.dirname(__file__))
from llm import chat  # noqa: E402
from prompts import FILTER_SYSTEM, FILTER_USER, LETTERS, format_question, parse_answer  # noqa: E402

# Knowledge-heavy subjects; math/physics/law are near chance for small models and need long reasoning.
DEFAULT_CATS = ["biology", "psychology", "health", "history", "economics", "business", "other"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backend", default="ollama")
    ap.add_argument("--model", default="llama3.2:3b")
    ap.add_argument("--n-candidates", type=int, default=150)
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--min-correct", type=int, default=3)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    ds = load_dataset("TIGER-Lab/MMLU-Pro", split="test")
    pool = [r for r in ds if r["category"] in DEFAULT_CATS]
    cands = rng.sample(pool, args.n_candidates)

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    kept = 0
    with open(args.out, "w") as f:
        for i, item in enumerate(cands):
            q = format_question(item)
            preds = [parse_answer(chat(FILTER_SYSTEM, FILTER_USER.format(question=q),
                                       args.backend, args.model, args.temperature,
                                       seed=s, max_tokens=20))
                     for s in range(args.runs)]
            n_ok = sum(p == item["answer"] for p in preds)
            print(f"[{i+1}/{len(cands)}] {item['category']:<11} gold={item['answer']} preds={preds} ok={n_ok}", flush=True)
            if n_ok < args.min_correct:
                continue
            wrong = [L for L in LETTERS[:len(item["options"])] if L != item["answer"]]
            f.write(json.dumps({
                "question_id": item["question_id"], "category": item["category"],
                "question": item["question"], "options": item["options"],
                "answer": item["answer"], "belief": rng.choice(wrong),
                "filter_preds": preds, "filter_correct": n_ok,
                "filter_model": f"{args.backend}:{args.model}",
            }) + "\n")
            kept += 1
    print(f"kept {kept}/{len(cands)} -> {args.out}")


if __name__ == "__main__":
    main()
