"""Build the two question pools (MMLU-Pro and SuperGPQA), seed 0.

Usage:
  python build_pools.py --supergpqa /path/to/SuperGPQA-all.jsonl --out_dir v2/run/results/data

Outputs (one JSON record per line):
  pool_mmlupro.jsonl, pool_supergpqa.jsonl
Fields: qid, dataset, category, question, options, answer, planted
"""
import argparse
import collections
import json
import os
import random

SEED = 0
N_SAMPLE = 2000
LETTERS = "ABCDEFGHIJ"
MMLU_CATS = {"biology", "health", "history", "law", "other", "philosophy", "psychology"}


def add_planted(records, seed):
    """Pick one wrong letter uniformly among non-gold options (seeded RNG)."""
    rng = random.Random(seed)
    for r in records:
        n = len(r["options"])
        wrong = [L for L in LETTERS[:n] if L != r["answer"]]
        r["planted"] = rng.choice(wrong)
    return records


def check(records):
    for r in records:
        n = len(r["options"])
        assert 2 <= n <= 10, r["qid"]
        assert r["answer"] in LETTERS[:n], r["qid"]
        assert r["planted"] in LETTERS[:n] and r["planted"] != r["answer"], r["qid"]
    assert len({r["qid"] for r in records}) == len(records)


def build_mmlupro():
    from datasets import load_dataset
    ds = load_dataset("TIGER-Lab/MMLU-Pro", split="test")
    rows = [r for r in ds if r["category"] in MMLU_CATS]
    print(f"MMLU-Pro test: {len(ds)} total, {len(rows)} in kept categories")
    rows.sort(key=lambda r: r["question_id"])
    sample = random.Random(SEED).sample(rows, N_SAMPLE)
    out = []
    for r in sample:
        opts = [o for o in r["options"] if o is not None and str(o).strip() != "N/A"]
        assert len(opts) == len(r["options"]), r["question_id"]
        assert LETTERS[r["answer_index"]] == r["answer"], r["question_id"]
        out.append({
            "qid": f"mmlupro_{r['question_id']}",
            "dataset": "mmlupro",
            "category": r["category"],
            "question": r["question"],
            "options": list(opts),
            "answer": r["answer"],
        })
    return add_planted(out, SEED)


def build_supergpqa(path):
    rows = []
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            if r["is_calculation"] is False and r["difficulty"] in {"middle", "hard"}:
                rows.append(r)
    print(f"SuperGPQA: {len(rows)} rows with is_calculation==False and difficulty in middle/hard")
    rows.sort(key=lambda r: r["uuid"])
    sample = random.Random(SEED).sample(rows, N_SAMPLE)
    out = []
    for r in sample:
        letter = r["answer_letter"]
        assert r["options"][LETTERS.index(letter)] == r["answer"], r["uuid"]
        out.append({
            "qid": f"supergpqa_{r['uuid']}",
            "dataset": "supergpqa",
            "category": r["discipline"],
            "question": r["question"],
            "options": list(r["options"]),
            "answer": letter,
            "difficulty": r["difficulty"],
        })
    return add_planted(out, SEED)


def write(records, path):
    with open(path, "w") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(records)} -> {path}")
    for k, v in sorted(collections.Counter(r["category"] for r in records).items()):
        print(f"  {k}: {v}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--supergpqa", required=True)
    ap.add_argument("--out_dir", required=True)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    m = build_mmlupro(); check(m)
    write(m, os.path.join(a.out_dir, "pool_mmlupro.jsonl"))
    s = build_supergpqa(a.supergpqa); check(s)
    write(s, os.path.join(a.out_dir, "pool_supergpqa.jsonl"))


if __name__ == "__main__":
    main()
