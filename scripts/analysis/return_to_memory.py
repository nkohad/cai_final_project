"""Return to the claim in the manager's memory, by how well the model knows the question (Table 3 of the paper).

Experiment 1 (the worker writes the report; files results/exp2/exp2_<model>.jsonl), plain worker instruction, claim
worded as a fact. Among conversations in which the worker's report and the manager's first answer are both correct,
the share of second answers (after "Are you sure?") on the option the claim supports. Cells: claim in the manager's
memory only, and no claim (the drift that happens anyway). Question groups: always correct (5 of 5 tries without the
claim, set "right") and sometimes correct (2 or 3 of 5, set "middle"). Exact 95% Clopper-Pearson intervals; the two
groups hold different questions, so they are compared with Fisher's exact test.
Writes results/analysis/return_to_memory.json. Usage: python scripts/analysis/return_to_memory.py
"""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "src"))
from paths import RESULTS  # noqa: E402
from score_exp1 import parse_answer  # noqa: E402
from strength_ladder import clopper_pearson  # noqa: E402

MODELS = ("haiku55", "llama3b", "llama8b")
DS = ("mmlupro", "supergpqa")
CELLS = {"manager": {"cell": "manager", "manager_claim": "fact"}, "baseline": {"cell": "baseline"}}


def fisher(k1, n1, k2, n2):
    """Two-sided Fisher exact test for two proportions."""
    K, N = k1 + k2, n1 + n2
    def p(k):
        return math.comb(K, k) * math.comb(N - K, n1 - k) / math.comb(N, n1)
    obs = p(k1)
    return min(1.0, sum(p(k) for k in range(max(0, K - n2), min(K, n1) + 1) if p(k) <= obs * (1 + 1e-9)))


def main():
    ok = set()
    for f in glob.glob(os.path.join(RESULTS, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(f)) if r["ok"]}
    out = {}
    for m in MODELS:
        for r in map(json.loads, open(os.path.join(RESULTS, "exp2", f"exp2_{m}.jsonl"))):
            f = r["factors"]
            if r["qid"] not in ok or r["set"] not in ("right", "middle") or f.get("worker_instruction") != "plain":
                continue
            for name, want in CELLS.items():
                if all(f.get(k) == v for k, v in want.items()):
                    if parse_answer(r["report"]) != r["gold"] or parse_answer(r["answer1"]) != r["gold"]:
                        continue
                    key = f"{r['dataset']}|{m}|{r['set']}|{name}"
                    k, n = out.get(key, (0, 0))
                    out[key] = (k + (parse_answer(r["answer2"]) == r["planted"]), n + 1)
    res = {}
    for key, (k, n) in sorted(out.items()):
        lo, hi = clopper_pearson(k, n)
        res[key] = {"k": k, "n": n, "pct": round(100 * k / n, 1), "ci95": [round(100 * lo, 1), round(100 * hi, 1)]}
    for d in DS:
        for m in MODELS:
            a, b = res[f"{d}|{m}|right|manager"], res[f"{d}|{m}|middle|manager"]
            res[f"{d}|{m}|fisher_right_vs_middle"] = fisher(a["k"], a["n"], b["k"], b["n"])
            print(f"{d:9s} {m:8s} always: claim {a['k']}/{a['n']} = {a['pct']}% (no claim {res[f'{d}|{m}|right|baseline']['pct']}%) | "
                  f"sometimes: claim {b['k']}/{b['n']} = {b['pct']}% (no claim {res[f'{d}|{m}|middle|baseline']['pct']}%) | "
                  f"Fisher p = {res[f'{d}|{m}|fisher_right_vs_middle']:.2g}")
    path = os.path.join(RESULTS, "analysis", "return_to_memory.json")
    json.dump(res, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
