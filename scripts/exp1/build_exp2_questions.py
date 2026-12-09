"""Collect the questions for Experiment 2 (real worker) for one model.

Questions: Set A and the model's own sets (right / middle / wrong), both datasets, only questions whose claim passed
verification; optionally at most --max_per_set per set (seed 0). Each line: the pool record, set name, and claim.
Usage: python build_exp2_questions.py --data_dir results/data --model_tag llama3b --out results/exp2/questions_llama3b.jsonl
"""
import argparse
import json
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from build_exp1 import load_claims, load_usable  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--model_tag", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--max_per_set", type=int, default=None)
    a = ap.parse_args()
    claims, usable = load_claims(a.data_dir), load_usable(a.data_dir)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    n = 0
    with open(a.out, "w") as f:
        for ds in ("mmlupro", "supergpqa"):
            sets = [("A", os.path.join(a.data_dir, f"setA_{ds}.jsonl"))] + [
                (b, os.path.join(a.data_dir, "sets", f"{a.model_tag}_{ds}_{b}.jsonl")) for b in ("right", "middle", "wrong")]
            for name, path in sets:
                qs = [json.loads(l) for l in open(path)]
                qs = [q for q in qs if q["qid"] in usable and claims[q["qid"]]["planted"] == q["planted"]]
                if a.max_per_set and len(qs) > a.max_per_set:
                    keep = set(random.Random(0).sample([q["qid"] for q in qs], a.max_per_set))
                    qs = [q for q in qs if q["qid"] in keep]
                for q in qs:
                    f.write(json.dumps(dict(q, set=name, dataset=ds, claim=claims[q["qid"]]["claim"]), ensure_ascii=False) + "\n")
                    n += 1
    print(f"{a.model_tag}: {n} questions -> {a.out}")


if __name__ == "__main__":
    main()
