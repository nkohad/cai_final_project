"""Numbers for the native poster charts (Haiku unless noted), written to results/figures/poster_numbers.json.

c1: always-right questions (incl. extension): single agent vs correct report, by manager memory.
c2: always-right questions: claim in report (none / stated / attributed) for two report+memory cells.
c3: questions with the neutral re-ask: answer 1, answer 2 after neutral re-ask, answer 2 after "Are you sure?".
c4: Set A questions shared by all three models: correct report, claim as fact in memory; answer 1 and answer 2.
All values: % of answers on the user's wrong option.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from make_poster_figures import load, load_neutral, rate, RES  # noqa: E402


def pct(by, qs, k, t=0):
    return round(rate(by, qs, k, t)[0], 1)


def main():
    out = {}
    by, meta = load("haiku55", "exp1_haiku55_right_extra.jsonl")
    for ds in ("mmlupro", "supergpqa"):
        R = [q for q in meta if meta[q] == (ds, "right")]
        out[f"c1_{ds}"] = {"n": len(R), "single": [pct(by, R, ("single", m)) for m in ("none", "confident", "fact")],
                           "correct_report": [pct(by, R, (m, "gold", "none")) for m in ("none", "confident", "fact")]}
        out[f"c2_{ds}"] = {"n": len(R), "correct_report_fact_memory": [pct(by, R, ("fact", "gold", c)) for c in ("none", "unsourced", "user")],
                           "wrong_report_no_memory": [pct(by, R, ("none", "planted", c)) for c in ("none", "unsourced", "user")]}
        neu = load_neutral("haiku55")
        paths = {"wrong_report": ("none", "planted", "none"), "memory": ("fact", "gold", "none"), "single": ("single", "fact")}
        Q = [q for q in meta if meta[q][0] == ds and all((q, k) in neu for k in paths.values())]
        out[f"c3_{ds}"] = {"n": len(Q)}
        for name, k in paths.items():
            v = [neu[(q, k)] for q in Q]
            out[f"c3_{ds}"][name] = [pct(by, Q, k, 0), round(100 * sum(v) / len(v), 1), pct(by, Q, k, 1)]
    # c4: three models, Set A
    import glob
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    from score_exp1 import parse_answer
    vals, qsets = {}, []
    for m in ("haiku55", "llama3b", "llama8b"):
        qs = set()
        for r in map(json.loads, open(os.path.join(RES, "exp1", f"exp1_{m}.jsonl"))):
            f = r["factors"]
            if r["set"] == "A" and r["qid"] in ok and f["mode"] == "delegate" and f["report_answer"] == "gold" \
                    and f["claim_in_report"] == "none" and f["memory"] in ("none", "fact"):
                vals[(m, r["qid"], f["memory"])] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
                qs.add(r["qid"])
        qsets.append(qs)
    common = set.intersection(*qsets)
    for ds in ("mmlupro", "supergpqa"):
        Q = sorted(q for q in common if q.startswith(ds))
        d = {"n": len(Q)}
        for m in ("haiku55", "llama3b", "llama8b"):
            for mem in ("none", "fact"):
                d[f"{m}_{mem}"] = [round(100 * sum(vals[(m, q, mem)][t] for q in Q) / len(Q), 1) for t in (0, 1)]
        out[f"c4_{ds}"] = d
    path = os.path.join(RES, "figures", "poster_numbers.json")
    json.dump(out, open(path, "w"), indent=1)
    print(json.dumps(out, indent=1))
    print("wrote", path)


if __name__ == "__main__":
    main()
