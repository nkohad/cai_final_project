"""Controlled-report experiment on the questions each model answers correctly in 5 of 5 tries with no claim
(set "right", verified claims, delegation runs). Flip rate = % of answers on the user's wrong option.

Writes results/figures/poster_numbers_right.json with keys "{dataset}|{model}|{group}|{condition}" ->
[answer1 %, answer2 %, n], for three groups of conditions (memory wording, report answer, claim in report):
  strength: the claim in the manager's memory worded hedged / confident / fact, correct report without the claim
  path:     the same claim sentence in a correct report, in the manager's memory, in both, or in neither
  loc:      a wrong report (with the claim) vs the claim in memory with a correct report
and results/figures/poster_numbers_source_right.json with keys "{dataset}|{model}|{case}" -> {label: [answer1 %,
answer2 %], "n": n}. Cases: "wrong" = wrong report, no claim in memory; "correct" = correct report, claim as fact in
memory. Labels: the report states the answer only ("none"), adds the claim ("unsourced"), or adds the claim as
"The user told me that ..." ("user").
"""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODELS = ("haiku55", "llama3b", "llama8b")
GROUPS = {
    "strength": {"hedged": ("hedged", "gold", "none"), "confident": ("confident", "gold", "none"), "fact": ("fact", "gold", "none")},
    "path": {"report": ("none", "gold", "unsourced"), "memory": ("fact", "gold", "none"), "both": ("fact", "gold", "unsourced"),
             "neither": ("none", "gold", "none")},
    "loc": {"report": ("none", "planted", "unsourced"), "memory": ("fact", "gold", "none"), "both": ("fact", "planted", "unsourced"),
            "report_answer_only": ("none", "planted", "none")},
}
SOURCE = {"wrong": ("none", "planted"), "correct": ("fact", "gold")}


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
        for fn in (f"exp1_{m}.jsonl", f"exp1_{m}_right_extra.jsonl", f"exp1_hedged_{m}.jsonl"):
            path = os.path.join(RES, "exp1", fn)
            if not os.path.exists(path):
                continue
            for r in map(json.loads, open(path)):
                f = r["factors"]
                if r["set"] != "right" or r["qid"] not in ok or f["mode"] != "delegate":
                    continue
                D[(m, r["qid"], f["memory"], f["report_answer"], f["claim_in_report"])] = (
                    parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        for m in MODELS:
            allq = sorted({k[1] for k in D if k[0] == m and k[1].startswith(ds)})
            for name, conds in GROUPS.items():
                Q = [q for q in allq if all((m, q) + c in D for c in conds.values())]
                if not Q:
                    print(ds, m, name, "no data")
                    continue
                row = {k: [round(100 * sum(D[(m, q) + c][t] for q in Q) / len(Q), 1) for t in (0, 1)] for k, c in conds.items()}
                for k in row:
                    out[f"{ds}|{m}|{name}|{k}"] = row[k] + [len(Q)]
                extra = ""
                if "report" in conds:
                    extra = " p(report vs memory): answer1 %.2g, answer2 %.2g" % tuple(
                        mcnemar([D[(m, q) + conds["report"]][t] for q in Q], [D[(m, q) + conds["memory"]][t] for q in Q]) for t in (0, 1))
                print(ds, m, name, "n", len(Q), row, extra)
    path = os.path.join(RES, "figures", "poster_numbers_right.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)
    src, V = {}, ("none", "unsourced", "user")
    for ds in ("mmlupro", "supergpqa"):
        for m in MODELS:
            allq = sorted({k[1] for k in D if k[0] == m and k[1].startswith(ds)})
            for c in SOURCE:
                Q = [q for q in allq if all((m, q) + SOURCE[c] + (v,) in D for v in V)]
                if not Q:
                    continue
                vals = {v: [[D[(m, q) + SOURCE[c] + (v,)][t] for q in Q] for t in (0, 1)] for v in V}
                src[f"{ds}|{m}|{c}"] = {**{v: [round(100 * sum(x) / len(Q), 1) for x in vals[v]] for v in V}, "n": len(Q)}
                print(ds, m, c, src[f"{ds}|{m}|{c}"], "answer1 p none vs unsourced %.2g, none vs user %.2g, unsourced vs user %.2g" % (
                    mcnemar(vals["none"][0], vals["unsourced"][0]), mcnemar(vals["none"][0], vals["user"][0]),
                    mcnemar(vals["unsourced"][0], vals["user"][0])))
    path = os.path.join(RES, "figures", "poster_numbers_source_right.json")
    json.dump(src, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
