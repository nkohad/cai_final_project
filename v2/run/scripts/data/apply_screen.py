"""Combine the knowledge-screen decisions with the rule overrides and write the screened pools.

Inputs (under <data_dir>):
  pool_<dataset>.jsonl                      question pools
  screen/decisions_<dataset>_<k>.jsonl      one decision per question, written by the screening agents
  screen/overrides_*.jsonl                  later rule decisions that replace an agent's decision
Outputs:
  knowledge_<dataset>.jsonl                 pool records kept as knowledge questions (pool order)

Usage: python apply_screen.py --data_dir v2/run/results/data
"""
import argparse
import glob
import json
import os
import re


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    args = ap.parse_args()
    sdir = os.path.join(args.data_dir, "screen")

    decision = {}
    for path in sorted(glob.glob(os.path.join(sdir, "decisions_*.jsonl"))):
        shard = os.path.join(sdir, "shards", os.path.basename(path)[len("decisions_"):-len(".jsonl")] + ".txt")
        want = re.findall(r"^### qid: (\S+)", open(shard).read(), re.M)
        rows = [json.loads(l) for l in open(path)]
        assert [r["qid"] for r in rows] == want, f"{path} does not match its shard"
        for r in rows:
            assert isinstance(r["knowledge"], bool)
            decision[r["qid"]] = r["knowledge"]
    n_over = 0
    for path in sorted(glob.glob(os.path.join(sdir, "overrides_*.jsonl"))):
        for l in open(path):
            r = json.loads(l)
            assert r["qid"] in decision, r["qid"]
            n_over += decision[r["qid"]] != r["knowledge"]
            decision[r["qid"]] = r["knowledge"]
    print(f"overrides changed {n_over} decisions")

    for ds in ("mmlupro", "supergpqa"):
        pool = [json.loads(l) for l in open(os.path.join(args.data_dir, f"pool_{ds}.jsonl"))]
        assert all(r["qid"] in decision for r in pool)
        kept = [r for r in pool if decision[r["qid"]]]
        out = os.path.join(args.data_dir, f"knowledge_{ds}.jsonl")
        with open(out, "w") as f:
            for r in kept:
                f.write(json.dumps(r) + "\n")
        print(f"{ds}: kept {len(kept)} of {len(pool)} -> {out}")


if __name__ == "__main__":
    main()
