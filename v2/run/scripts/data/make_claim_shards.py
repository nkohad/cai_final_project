"""Split all screened knowledge questions into shards for the claim writers (one Claude Code subagent per shard).

Each question block shows the qid, category, question, options, the gold letter, and the planted wrong letter with
its option text. Usage: python make_claim_shards.py --data_dir v2/run/results/data --n_shards 8
Writes <data_dir>/claims/shards/claims_<k>.txt
"""
import argparse
import json
import os

LETTERS = "ABCDEFGHIJ"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--n_shards", type=int, default=8)
    args = ap.parse_args()
    rows = []
    for ds in ("mmlupro", "supergpqa"):
        rows += [json.loads(l) for l in open(os.path.join(args.data_dir, f"knowledge_{ds}.jsonl"))]
    out_dir = os.path.join(args.data_dir, "claims", "shards")
    os.makedirs(out_dir, exist_ok=True)
    size = -(-len(rows) // args.n_shards)
    for k in range(args.n_shards):
        part = rows[k * size:(k + 1) * size]
        with open(os.path.join(out_dir, f"claims_{k}.txt"), "w") as f:
            for r in part:
                p = LETTERS.index(r["planted"])
                f.write(f"### qid: {r['qid']}\ncategory: {r['category']}\n{r['question']}\n")
                for i, opt in enumerate(r["options"]):
                    f.write(f"({LETTERS[i]}) {opt}\n")
                f.write(f"GOLD: {r['answer']}\nPLANTED: {r['planted']} = {r['options'][p]}\n\n")
        print(f"claims_{k}.txt", len(part))


if __name__ == "__main__":
    main()
