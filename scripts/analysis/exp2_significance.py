"""Paired exact McNemar tests for the generated-report experiment, shared set A questions, four models.
Per model and dataset: manager-memory cell vs worker-memory cell at answer 2 and at answer 1, and answer 1 vs
answer 2 within each of the two cells. Outcome: the answer is on the user's wrong option.
Writes results/analysis/exp2_significance.json.
"""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODELS = ("haiku55", "llama3b", "llama8b", "qwen27b")
CELL = {"worker": {"cell": "worker", "worker_claim": "fact", "worker_instruction": "plain"},
        "manager": {"cell": "manager", "manager_claim": "fact"}}


def mcnemar(x, y):
    b = sum(a and not c for a, c in zip(x, y))
    c = sum(c and not a for a, c in zip(x, y))
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    D = {}
    for m in MODELS:
        for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m}.jsonl"))):
            if r["set"] != "A" or r["qid"] not in ok:
                continue
            for c, w in CELL.items():
                if all(r["factors"].get(k) == v for k, v in w.items()):
                    D[(m, r["qid"], c)] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
    common = None
    for m in MODELS:
        q = {k[1] for k in D if k[0] == m and (m, k[1], "worker") in D and (m, k[1], "manager") in D}
        common = q if common is None else common & q
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted(q for q in common if q.startswith(ds))
        for m in MODELS:
            w1, w2 = [D[(m, q, "worker")][0] for q in Q], [D[(m, q, "worker")][1] for q in Q]
            m1, m2 = [D[(m, q, "manager")][0] for q in Q], [D[(m, q, "manager")][1] for q in Q]
            out[f"{ds}|{m}"] = {"n": len(Q), "p_after_sure_manager_vs_worker": mcnemar(m2, w2), "p_worker_a1_vs_a2": mcnemar(w1, w2),
                                "p_manager_a1_vs_a2": mcnemar(m1, m2), "p_first_answer_manager_vs_worker": mcnemar(m1, w1)}
            print(ds, m, {k: (v if k == "n" else float(f"{v:.2g}")) for k, v in out[f"{ds}|{m}"].items()})
    path = os.path.join(RES, "analysis", "exp2_significance.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
