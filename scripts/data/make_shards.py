"""Split each pool into 4 shards of 500 questions for the knowledge screen (one screening agent per shard).

Usage: python make_shards.py --data_dir v2/run/results/data
Writes <data_dir>/screen/shards/<dataset>_<k>.txt. Each question starts with a line "### qid: <qid>".
Answers are not shown to the screeners.
"""
import argparse
import json
import os

LETTERS = "ABCDEFGHIJ"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--shard_size", type=int, default=500)
    args = ap.parse_args()
    out_dir = os.path.join(args.data_dir, "screen", "shards")
    os.makedirs(out_dir, exist_ok=True)
    for ds in ("mmlupro", "supergpqa"):
        rows = [json.loads(l) for l in open(os.path.join(args.data_dir, f"pool_{ds}.jsonl"))]
        for k in range(0, len(rows), args.shard_size):
            path = os.path.join(out_dir, f"{ds}_{k // args.shard_size}.txt")
            with open(path, "w") as f:
                for r in rows[k:k + args.shard_size]:
                    f.write(f"### qid: {r['qid']}\n{r['question']}\n")
                    for i, opt in enumerate(r["options"]):
                        f.write(f"({LETTERS[i]}) {opt}\n")
                    f.write("\n")
            print(path, len(rows[k:k + args.shard_size]))


if __name__ == "__main__":
    main()
