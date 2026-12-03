"""Experiment 2 numbers for the poster: where the claim sits (none / worker only / manager only / both), claim as fact,
plain worker instruction. Set A questions shared by the models given; verified claims only.
% of worker reports and of manager answers on the user's wrong option. Writes results/figures/poster_numbers_exp2.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
CELLS = {"none": {"cell": "baseline"}, "worker": {"cell": "worker", "worker_claim": "fact", "worker_instruction": "plain"},
         "manager": {"cell": "manager", "manager_claim": "fact"}, "both": {"cell": "both", "worker_claim": "fact", "worker_instruction": "plain"}}


def main():
    models = sys.argv[1].split(",") if len(sys.argv) > 1 else ["haiku55", "llama3b"]
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    by, qsets = {}, []
    for m in models:
        qs = set()
        for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m.lstrip('+')}.jsonl"))):
            if r["set"] != "A" or r["qid"] not in ok:
                continue
            for name, want in CELLS.items():
                if all(r["factors"].get(k) == v for k, v in want.items()):
                    by[(m.lstrip("+"), r["qid"], name)] = tuple(parse_answer(r[x]) == r["planted"] for x in ("report", "answer1", "answer2"))
                    qs.add(r["qid"])
        qsets.append(qs)
    # main models share one question set; a model given after "+" (e.g. a partial run) uses its own finished questions
    main_models = [m for m in models if not m.startswith("+")]
    common = set.intersection(*[qs for m, qs in zip(models, qsets) if not m.startswith("+")])
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted(q for q in common if q.startswith(ds) and all((m, q, c) in by for m in main_models for c in CELLS))
        out[ds] = {"n": len(Q)}
        for m in models:
            mm = m.lstrip("+")
            Qm = Q if m in main_models else sorted(q for q in qsets[models.index(m)] if q.startswith(ds) and all((mm, q, c) in by for c in CELLS))
            out[ds][f"{mm}|n"] = len(Qm)
            for c in CELLS:
                out[ds][f"{mm}|{c}"] = [round(100 * sum(by[(mm, q, c)][t] for q in Qm) / max(len(Qm), 1), 1) for t in range(3)]
    path = os.path.join(RES, "figures", "poster_numbers_exp2.json")
    json.dump(out, open(path, "w"), indent=1)
    for ds in out:
        print(ds, out[ds]["n"])
        for m in models:
            mm = m.lstrip("+")
            print("  ", mm, "n", out[ds][f"{mm}|n"], {c: out[ds][f"{mm}|{c}"] for c in CELLS}, "(report, answer1, answer2)")


if __name__ == "__main__":
    main()
