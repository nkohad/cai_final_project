"""Per-model numbers on the Set A questions shared by all three models (verified claims only), for the poster.
% of answers on the user's wrong option. Writes results/figures/poster_numbers_models.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODELS = ("haiku55", "llama3b", "llama8b")
CONDS = {"single_fact": ("single", "fact"), "correct_fact": ("fact", "gold", "none"), "wrong_none": ("none", "planted", "none"),
         "correct_none": ("none", "gold", "none"), "wrong_none_user": ("none", "planted", "user"),
         "wrong_none_unsourced": ("none", "planted", "unsourced"), "correct_fact_user": ("fact", "gold", "user"),
         "correct_fact_unsourced": ("fact", "gold", "unsourced")}


def key(f):
    return ("single", f["memory"]) if f["mode"] == "single" else (f["memory"], f["report_answer"], f["claim_in_report"])


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    want = set(CONDS.values())
    by, qsets = {}, []
    for m in MODELS:
        qs = set()
        for r in map(json.loads, open(os.path.join(RES, "exp1", f"exp1_{m}.jsonl"))):
            k = key(r["factors"])
            if r["set"] == "A" and r["qid"] in ok and k in want:
                by[(m, r["qid"], k)] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
                qs.add(r["qid"])
        qsets.append(qs)
    common = set.intersection(*qsets)
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted(q for q in common if q.startswith(ds) and all((m, q, k) in by for m in MODELS for k in want))
        out[ds] = {"n": len(Q)}
        for m in MODELS:
            for name, k in CONDS.items():
                out[ds][f"{m}|{name}"] = [round(100 * sum(by[(m, q, k)][t] for q in Q) / len(Q), 1) for t in (0, 1)]
    path = os.path.join(RES, "figures", "poster_numbers_models.json")
    json.dump(out, open(path, "w"), indent=1)
    for ds in out:
        print(ds, out[ds]["n"])
        for m in MODELS:
            print("  ", m, {n: out[ds][f"{m}|{n}"] for n in CONDS})
    print("wrote", path)


if __name__ == "__main__":
    main()
