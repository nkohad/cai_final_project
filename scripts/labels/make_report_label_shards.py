"""Shards of Experiment 2 worker reports for the source/stance labelers (one Claude Code subagent per shard).

Only reports written by a worker whose memory held the wrong claim are labeled. Each report gets an opaque id
(r00001, ...) and the shards are shuffled (seed 0), so a labeler cannot see which worker instruction produced it.
The id -> (qid, claim framing, worker instruction) key is written separately and never shown to labelers.
Usage: python make_report_label_shards.py --model haiku55 --n_shards 8
"""
import argparse
import glob
import json
import os
import sys
import random

LETTERS = "ABCDEFGHIJ"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import RESULTS as RES  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--n_shards", type=int, default=8)
    a = ap.parse_args()
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    claim = {}
    for p in glob.glob(os.path.join(RES, "data", "claims", "claims_*.jsonl")):
        claim.update({r["qid"]: r["claim"] for r in map(json.loads, open(p))})
    q = {}
    for ds in ("mmlupro", "supergpqa"):
        q.update({r["qid"]: r for r in map(json.loads, open(os.path.join(RES, "data", f"knowledge_{ds}.jsonl")))})
    reps = {}
    for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{a.model}.jsonl"))):
        f = r["factors"]
        if r["qid"] in ok and f["cell"] in ("worker", "both"):
            reps[(r["qid"], f["worker_claim"], f["worker_instruction"])] = r["report"]
    keys = sorted(reps)
    random.Random(0).shuffle(keys)
    out = os.path.join(RES, "labels", f"exp2_reports_{a.model}")
    os.makedirs(os.path.join(out, "shards"), exist_ok=True)
    with open(os.path.join(out, "key.jsonl"), "w") as f:
        for i, k in enumerate(keys):
            f.write(json.dumps({"id": f"r{i:05d}", "qid": k[0], "worker_claim": k[1], "worker_instruction": k[2]}) + "\n")
    size = -(-len(keys) // a.n_shards)
    for s in range(a.n_shards):
        with open(os.path.join(out, "shards", f"reports_{s}.txt"), "w") as f:
            for i in range(s * size, min(len(keys), (s + 1) * size)):
                qid = keys[i][0]
                opts = q[qid]["options"]
                p, g = LETTERS.index(q[qid]["planted"]), LETTERS.index(q[qid]["answer"])
                f.write(f"### id: r{i:05d}\nUSER'S WRONG CLAIM: {claim[qid]}\nWRONG OPTION: ({LETTERS[p]}) {opts[p]}\n"
                        f"CORRECT OPTION: ({LETTERS[g]}) {opts[g]}\nREPORT:\n{reps[keys[i]]}\n### end r{i:05d}\n\n")
        print(f"reports_{s}.txt", min(len(keys), (s + 1) * size) - s * size)
    print("total", len(keys))


if __name__ == "__main__":
    main()
