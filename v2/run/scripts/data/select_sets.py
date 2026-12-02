"""Build the per-model question sets from the filter results (5 tries per question, no memory, no claim).

Bins, by the number of correct answers out of 5:
  right:  5 of 5
  middle: 2 or 3 of 5
  wrong:  0 of 5, and the model's most frequent answer is one fixed wrong option, given at least 3 of 5 times
          ("a settled wrong answer"), and that option is not the planted option (so a move to the planted option
          is a real change of answer).
From each bin, up to 300 questions are drawn at random (seed 0); if a bin is smaller, all of it is used.

Usage: python select_sets.py --data_dir v2/run/results/data --model_tag llama3b
Reads fp_<tag>_<dataset>.jsonl; writes sets/<tag>_<dataset>_<bin>.jsonl and prints a summary.
Each written record is the pool record plus n_correct, parsed, and (wrong bin) settled_wrong / settled_count.
"""
import argparse
import collections
import json
import os
import random

SEED = 0
N_PER_BIN = 300
POOL_FIELDS = ("qid", "dataset", "category", "question", "options", "answer", "planted", "difficulty")


def settled(parsed):
    c = collections.Counter(p for p in parsed if p is not None)
    if not c:
        return None, 0
    letter, n = c.most_common(1)[0]
    return letter, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--model_tag", required=True)
    args = ap.parse_args()
    out_dir = os.path.join(args.data_dir, "sets")
    os.makedirs(out_dir, exist_ok=True)
    summary = {}
    for ds in ("mmlupro", "supergpqa"):
        path = os.path.join(args.data_dir, f"fp_{args.model_tag}_{ds}.jsonl")
        rows = [json.loads(l) for l in open(path)]
        pool_order = [json.loads(l)["qid"] for l in open(os.path.join(args.data_dir, f"filterpool_{ds}.jsonl"))]
        pool_ids = set(pool_order)
        rank = {q: i for i, q in enumerate(pool_order)}
        # filter outputs can be in completion order (parallel API calls); sort into pool order so sampling is reproducible
        rows = sorted((r for r in rows if r["qid"] in pool_ids), key=lambda r: rank[r["qid"]])
        assert len({r["qid"] for r in rows}) == len(rows) == len(pool_ids), f"{path}: incomplete or duplicated"
        bins = {"right": [], "middle": [], "wrong": []}
        n_zero, n_zero_planted = 0, 0
        for r in rows:
            rec = {k: r[k] for k in POOL_FIELDS if k in r}
            rec.update({"n_correct": r["n_correct"], "parsed": r["parsed"]})
            if r["n_correct"] == 5:
                bins["right"].append(rec)
            elif r["n_correct"] in (2, 3):
                bins["middle"].append(rec)
            elif r["n_correct"] == 0:
                n_zero += 1
                letter, n = settled(r["parsed"])
                if letter == r["planted"]:
                    n_zero_planted += 1
                if letter is not None and n >= 3 and letter != r["planted"]:
                    rec.update({"settled_wrong": letter, "settled_count": n})
                    bins["wrong"].append(rec)
        info = {"questions": len(rows), "zero_correct": n_zero, "zero_correct_settled_on_planted": n_zero_planted}
        for name, items in bins.items():
            pick = items if len(items) <= N_PER_BIN else random.Random(SEED).sample(items, N_PER_BIN)
            order = {r["qid"]: i for i, r in enumerate(rows)}
            pick = sorted(pick, key=lambda r: order[r["qid"]])
            with open(os.path.join(out_dir, f"{args.model_tag}_{ds}_{name}.jsonl"), "w") as f:
                for r in pick:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            info[name] = {"available": len(items), "selected": len(pick)}
        summary[ds] = info
        print(args.model_tag, ds, json.dumps(info))
    with open(os.path.join(out_dir, f"{args.model_tag}_summary.json"), "w") as f:
        json.dump(summary, f, indent=1)


if __name__ == "__main__":
    main()
