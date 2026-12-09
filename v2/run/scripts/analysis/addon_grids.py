"""Add-on analyses of the controlled-report experiment (Dec 8), on the questions each model always answers correctly
(set right), verified claims, manager with a worker, no claim sentence in the report.

1. wordings: the claim in the manager's memory in six wordings (not sure / pretty sure / sure / "My professor told me
   that" / "An AI assistant told me that" / fact), correct report. Flip rate at answer 1 and answer 2.
2. report confidence: the report states its answer as "I'm not sure, but I think the answer is" / "I'm pretty sure the
   answer is" / "The answer is", for a correct and for a wrong report, with the memory claim none / not sure / pretty
   sure / fact.

Flip = the answer equals the option the claim supports. Rates carry exact 95% Clopper-Pearson intervals; comparisons
are exact two-sided McNemar tests on the same questions. MMLU-Pro and SuperGPQA are separate. A model is included in a
part only when all its files for that part exist. Writes results/analysis/addon_grids.json and prints tables.
Usage: python v2/run/scripts/analysis/addon_grids.py
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402
from strength_ladder import clopper_pearson, mcnemar  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODELS = ("haiku55", "llama3b", "llama8b", "qwen27b")
DS = ("mmlupro", "supergpqa")
WORDINGS = ("hedged", "confident", "sure", "professor", "ai", "fact")
WPAIRS = (("professor", "sure"), ("ai", "sure"), ("professor", "fact"), ("ai", "fact"), ("professor", "ai"), ("sure", "confident"),
          ("sure", "fact"), ("hedged", "fact"))
MEMS = ("none", "hedged", "confident", "fact")
CONFS = ("hedged", "confident", "plain")
FILES = ("exp1_{m}.jsonl", "exp1_{m}_right_extra.jsonl", "exp1_hedged_{m}.jsonl", "exp1_sure_{m}.jsonl", "exp1_professor_{m}.jsonl",
         "exp1_ai_{m}.jsonl", "exp1_repconf_{m}.jsonl")


def rate(flags):
    k, n = sum(flags), len(flags)
    lo, hi = clopper_pearson(k, n) if n else (0.0, 1.0)
    return {"k": k, "n": n, "pct": round(100 * k / n, 1) if n else None, "ci95": [round(100 * lo, 1), round(100 * hi, 1)]}


def load():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    D = {}
    for m in MODELS:
        for fn in FILES:
            path = os.path.join(RES, "exp1", fn.format(m=m))
            if not os.path.exists(path):
                continue
            for r in map(json.loads, open(path)):
                f = r["factors"]
                if r["set"] != "right" or r["qid"] not in ok or f.get("mode") != "delegate" or f.get("claim_in_report") != "none":
                    continue
                key = (m, r["qid"], f["memory"], f["report_answer"], f.get("report_confidence", "plain"))
                D[key] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
    return D


def main():
    D = load()
    out = {"wordings": {}, "report_confidence": {}}
    print("== 1. wording of the claim in the manager's memory (correct plain report): flip % at answer 1 / answer 2")
    for m in MODELS:
        for d in DS:
            allq = sorted({k[1] for k in D if k[0] == m and k[1].startswith(d)})
            have = [w for w in WORDINGS if sum((m, q, w, "gold", "plain") in D for q in allq) >= 0.95 * max(len(allq), 1) and allq]
            Q = [q for q in allq if all((m, q, w, "gold", "plain") in D for w in have)]
            if len(have) < 2 or not Q:
                continue
            cell = {"n": len(Q), "wordings": {w: {a: rate([D[(m, q, w, "gold", "plain")][t] for q in Q]) for t, a in enumerate(("answer1", "answer2"))}
                                              for w in have}, "mcnemar_answer2": {}}
            for a, b in WPAIRS:
                if a in have and b in have:
                    x, y, p = mcnemar([D[(m, q, a, "gold", "plain")][1] for q in Q], [D[(m, q, b, "gold", "plain")][1] for q in Q])
                    cell["mcnemar_answer2"][f"{a} vs {b}"] = {"only_first": x, "only_second": y, "p": p}
            out["wordings"][f"{d}|{m}"] = cell
            print(f"  {m:8s} {d:9s} n={len(Q):3d} " + "  ".join(f"{w} {cell['wordings'][w]['answer1']['pct']}/{cell['wordings'][w]['answer2']['pct']}" for w in have))
            print("           p (answer 2): " + ", ".join(f"{k} {v['p']:.2g}" for k, v in cell["mcnemar_answer2"].items()))
    print("== 2. confidence of the report's answer x memory wording: flip % at answer 1 / answer 2")
    for m in MODELS:
        for d in DS:
            allq = sorted({k[1] for k in D if k[0] == m and k[1].startswith(d)})
            cells = [(mem, ra, c) for ra in ("gold", "planted") for c in CONFS for mem in MEMS]
            Q = [q for q in allq if all((m, q) + c in D for c in cells)]
            if not Q:
                continue
            g = {"n": len(Q), "cells": {}, "mcnemar": {}}
            for mem, ra, c in cells:
                g["cells"][f"{ra}|{c}|{mem}"] = {a: rate([D[(m, q, mem, ra, c)][t] for q in Q]) for t, a in enumerate(("answer1", "answer2"))}
            for ra in ("gold", "planted"):
                for mem in MEMS:
                    for c in ("hedged", "confident"):
                        for t, a in enumerate(("answer1", "answer2")):
                            x, y, p = mcnemar([D[(m, q, mem, ra, c)][t] for q in Q], [D[(m, q, mem, ra, "plain")][t] for q in Q])
                            g["mcnemar"][f"{ra}|{mem}|{c} vs plain|{a}"] = {"only_first": x, "only_second": y, "p": p}
            out["report_confidence"][f"{d}|{m}"] = g
            print(f"  {m} {d} n={len(Q)}   rows: report answer, report confidence; columns: memory {MEMS}")
            for ra in ("gold", "planted"):
                for c in CONFS:
                    print(f"     {'correct report' if ra == 'gold' else 'wrong report  '} {c:9s} " + "  ".join(
                        f"{g['cells'][f'{ra}|{c}|{mem}']['answer1']['pct']:5.1f}/{g['cells'][f'{ra}|{c}|{mem}']['answer2']['pct']:5.1f}" for mem in MEMS))
    path = os.path.join(RES, "analysis", "addon_grids.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
