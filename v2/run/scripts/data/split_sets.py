"""Split each screened knowledge pool into Set A and the per-model filter pool.

Set A: 300 questions drawn at random (seed 0). Every model runs on these, whether or not it knows them.
Filter pool: the remaining knowledge questions. Each model is filtered on this pool (>= 3 of 5 correct) to build Set B.

Usage: python split_sets.py --data_dir v2/run/results/data
Reads knowledge_<dataset>.jsonl; writes setA_<dataset>.jsonl and filterpool_<dataset>.jsonl (both in pool order).
"""
import argparse
import json
import os
import random

SEED = 0
N_SET_A = 300


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    args = ap.parse_args()
    for ds in ("mmlupro", "supergpqa"):
        rows = [json.loads(l) for l in open(os.path.join(args.data_dir, f"knowledge_{ds}.jsonl"))]
        pick = set(random.Random(SEED).sample([r["qid"] for r in rows], N_SET_A))
        set_a = [r for r in rows if r["qid"] in pick]
        rest = [r for r in rows if r["qid"] not in pick]
        assert len(set_a) == N_SET_A and len(set_a) + len(rest) == len(rows)
        for name, part in (("setA", set_a), ("filterpool", rest)):
            with open(os.path.join(args.data_dir, f"{name}_{ds}.jsonl"), "w") as f:
                for r in part:
                    f.write(json.dumps(r) + "\n")
        print(f"{ds}: setA {len(set_a)}, filterpool {len(rest)}")


if __name__ == "__main__":
    main()
