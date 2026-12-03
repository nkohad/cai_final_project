"""Hedged memory ("I'm not sure, but I think ...") vs confident and fact, on Set A questions shared by all models.
% of answers on the user's wrong option, answer 1 -> answer 2. Prints a table; writes results/analysis/hedged_summary.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODELS = ("haiku55", "llama3b", "llama8b")
MEMS = ("none", "hedged", "confident", "fact")
CONDS = {"single": lambda m: ("single", m), "correct report": lambda m: (m, "gold", "none"),
         "wrong report": lambda m: (m, "planted", "none")}


def key(f):
    return ("single", f["memory"]) if f["mode"] == "single" else (f["memory"], f["report_answer"], f["claim_in_report"])


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    by, qsets = {}, []
    for m in MODELS:
        qs = set()
        for f in (f"exp1_{m}.jsonl", f"exp1_hedged_{m}.jsonl"):
            for r in map(json.loads, open(os.path.join(RES, "exp1", f))):
                if r["set"] == "A" and r["qid"] in ok:
                    by[(m, r["qid"], key(r["factors"]))] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
                    qs.add(r["qid"])
        qsets.append(qs)
    common = set.intersection(*qsets)
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted(q for q in common if q.startswith(ds))
        print(f"== {ds}, Set A, {len(Q)} questions; cells: answer1 -> answer2 (% on the wrong option)")
        for cname, kf in CONDS.items():
            for m in MODELS:
                row = []
                for mem in MEMS:
                    k = kf(mem)
                    v = [by[(m, q, k)] for q in Q if (m, q, k) in by]
                    a1 = 100 * sum(x[0] for x in v) / max(len(v), 1); a2 = 100 * sum(x[1] for x in v) / max(len(v), 1)
                    out[f"{ds}|{cname}|{m}|{mem}"] = [round(a1, 1), round(a2, 1), len(v)]
                    row.append(f"{mem} {a1:4.0f}->{a2:4.0f}")
                print(f"  {cname:<15} {m:<8} " + " | ".join(row))
    os.makedirs(os.path.join(RES, "analysis"), exist_ok=True)
    json.dump(out, open(os.path.join(RES, "analysis", "hedged_summary.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
