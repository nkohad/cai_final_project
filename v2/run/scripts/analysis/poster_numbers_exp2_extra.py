"""Extra numbers from the generated-report experiment (shared set A questions, verified claims).

1. Claude Haiku 5.5, wording of the claim (hedged / confident / fact) by location (worker's memory, manager's memory,
   both): % of worker reports, first answers and second answers on the user's wrong option, with paired exact
   McNemar tests hedged vs fact. Writes results/figures/poster_numbers_exp2_strength_haiku.json.
2. Worker instruction "plain" vs "sources" (the worker is asked to state where each piece of information comes
   from), claim as fact, three models. Writes results/figures/poster_numbers_sources.json.
"""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
FIELDS = ("report", "answer1", "answer2")


def mcnemar(x, y):
    b = sum(a and not c for a, c in zip(x, y))
    c = sum(c and not a for a, c in zip(x, y))
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def planted(r):
    return tuple(parse_answer(r[x]) == r["planted"] for x in FIELDS)


def strength_haiku(ok):
    D = {}
    for fn in ("exp2_haiku55.jsonl", "exp2_hedged_haiku55.jsonl"):
        for r in map(json.loads, open(os.path.join(RES, "exp2", fn))):
            f = r["factors"]
            if r["set"] != "A" or r["qid"] not in ok or f["worker_instruction"] != "plain" or f["cell"] == "baseline":
                continue
            fr = f["worker_claim"] if f["cell"] in ("worker", "both") else f["manager_claim"]
            D[(r["qid"], f["cell"], fr)] = planted(r)
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted({k[0] for k in D if k[0].startswith(ds)})
        Q = [q for q in Q if all((q, c, fr) in D for c in ("worker", "manager", "both") for fr in ("hedged", "confident", "fact"))]
        for c in ("worker", "manager", "both"):
            for fr in ("hedged", "confident", "fact"):
                out[f"{ds}|{c}|{fr}"] = [round(100 * sum(D[(q, c, fr)][t] for q in Q) / len(Q), 1) for t in range(3)] + [len(Q)]
            p1 = mcnemar([D[(q, c, "hedged")][1] for q in Q], [D[(q, c, "fact")][1] for q in Q])
            p2 = mcnemar([D[(q, c, "hedged")][2] for q in Q], [D[(q, c, "fact")][2] for q in Q])
            print(ds, c, "n", len(Q), {fr: out[f"{ds}|{c}|{fr}"][:3] for fr in ("hedged", "confident", "fact")},
                  f"(report, answer1, answer2) p hedged vs fact: answer1 {p1:.2g}, answer2 {p2:.2g}")
    path = os.path.join(RES, "figures", "poster_numbers_exp2_strength_haiku.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


def sources(ok):
    D = {}
    for m in ("haiku55", "llama3b", "llama8b"):
        for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m}.jsonl"))):
            f = r["factors"]
            if r["set"] != "A" or r["qid"] not in ok or f["cell"] not in ("worker", "both") or f["worker_claim"] != "fact":
                continue
            D[(m, r["qid"], f["cell"], f["worker_instruction"])] = planted(r)
    shared = {k[1] for k in D if k[0] == "haiku55"}
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        for m in ("haiku55", "llama3b", "llama8b"):
            Q = sorted(q for q in shared if q.startswith(ds) and all((m, q, c, i) in D for c in ("worker", "both") for i in ("plain", "sources")))
            for c in ("worker", "both"):
                P, S = [D[(m, q, c, "plain")] for q in Q], [D[(m, q, c, "sources")] for q in Q]
                pc = lambda rows, t: round(100 * sum(x[t] for x in rows) / len(Q), 1)  # noqa: E731
                out[f"{ds}|{m}|{c}"] = {"plain": [pc(P, t) for t in range(3)], "sources": [pc(S, t) for t in range(3)], "n": len(Q)}
                print(ds, m, c, out[f"{ds}|{m}|{c}"], "p report %.2g, answer1 %.2g" % (
                    mcnemar([x[0] for x in P], [x[0] for x in S]), mcnemar([x[1] for x in P], [x[1] for x in S])))
    path = os.path.join(RES, "figures", "poster_numbers_sources.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    strength_haiku(ok)
    sources(ok)


if __name__ == "__main__":
    main()
