"""Qwen3.8 27B, controlled-report add-on runs of Dec 8 (evening), on its always-correct questions.

1. single assistant vs manager with a correct report (memory none / hedged / confident / fact), first and second answer
   (Table 2 of the paper). Single: results/exp1/exp1_single_qwen27b.jsonl. Manager: exp1_qwen27b.jsonl (correct report,
   no claim in the report).
2. confidence of the report, the three panels of Figure 4: wrong report with no claim in memory (first answer), and
   correct report with the claim as fact in memory (first and second answer), for the report sentences "I'm not sure,
   but I think the answer is" / "I'm pretty sure the answer is" (exp1_repconf_qwen27b.jsonl) / "The answer is"
   (exp1_qwen27b.jsonl).

Flip = the answer equals the option the claim supports. Exact 95% Clopper-Pearson intervals and exact two-sided McNemar
tests on the same questions. MMLU-Pro and SuperGPQA separately. Writes results/analysis/qwen_addon.json.
Usage: python scripts/analysis/qwen_addon.py
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "src"))
from paths import RESULTS  # noqa: E402
from score_exp1 import parse_answer  # noqa: E402
from strength_ladder import clopper_pearson, mcnemar  # noqa: E402

DS = ("mmlupro", "supergpqa")


def rate(flags):
    k, n = sum(flags), len(flags)
    lo, hi = clopper_pearson(k, n)
    return {"k": k, "n": n, "pct": round(100 * k / n, 1), "ci95": [round(100 * lo, 1), round(100 * hi, 1)]}


def main():
    ok = set()
    for p in glob.glob(os.path.join(RESULTS, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    D = {}
    for fn in ("exp1_qwen27b.jsonl", "exp1_single_qwen27b.jsonl", "exp1_repconf_qwen27b.jsonl"):
        for r in map(json.loads, open(os.path.join(RESULTS, "exp1", fn))):
            f = r["factors"]
            if r["qid"] not in ok or r["set"] != "right":
                continue
            key = (r["qid"], f["mode"], f["memory"], f.get("report_answer"), f.get("claim_in_report"), f.get("report_confidence", "plain"))
            D[key] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
    out = {}
    for d in DS:
        qs = sorted({k[0] for k in D if k[0].startswith(d)})
        single = {}
        for mem in ("none", "hedged", "confident", "fact"):
            s_key, m_key = ("single", mem, None, None, "plain"), ("delegate", mem, "gold", "none", "plain")
            Q = [q for q in qs if (q,) + s_key in D and (q,) + m_key in D]
            cell = {"n": len(Q)}
            for t, a in enumerate(("answer1", "answer2")):
                xs, ys = [D[(q,) + s_key][t] for q in Q], [D[(q,) + m_key][t] for q in Q]
                b, c, p = mcnemar(xs, ys)
                cell[a] = {"single": rate(xs), "manager": rate(ys), "mcnemar": {"only_single": b, "only_manager": c, "p": p}}
            single[mem] = cell
        conf = {}
        for name, mem, ra, t in (("wrong_report_no_claim_answer1", "none", "planted", 0), ("correct_report_fact_answer1", "fact", "gold", 0),
                                 ("correct_report_fact_answer2", "fact", "gold", 1)):
            keys = {c: ("delegate", mem, ra, "none", c) for c in ("hedged", "confident", "plain")}
            Q = [q for q in qs if all((q,) + k in D for k in keys.values())]
            conf[name] = {"n": len(Q), **{c: rate([D[(q,) + k][t] for q in Q]) for c, k in keys.items()}}
            b, c, p = mcnemar([D[(q,) + keys["hedged"]][t] for q in Q], [D[(q,) + keys["plain"]][t] for q in Q])
            conf[name]["mcnemar_hedged_vs_plain"] = {"only_hedged": b, "only_plain": c, "p": p}
        out[d] = {"single_vs_manager": single, "report_confidence": conf}
        f = out[d]["single_vs_manager"]["fact"]
        print(d, "n", f["n"], "| fact claim, single vs manager: A1", f["answer1"]["single"]["pct"], "vs", f["answer1"]["manager"]["pct"],
              "| A2", f["answer2"]["single"]["pct"], "vs", f["answer2"]["manager"]["pct"], "p A2 = %.2g" % f["answer2"]["mcnemar"]["p"])
        for name, c in conf.items():
            print("   ", name, "n", c["n"], {k: c[k]["pct"] for k in ("hedged", "confident", "plain")}, "p hedged vs plain = %.2g" % c["mcnemar_hedged_vs_plain"]["p"])
    path = os.path.join(RESULTS, "analysis", "qwen_addon.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
