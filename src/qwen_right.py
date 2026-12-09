"""Generated-report experiment for Qwen3.8 27B, restricted to the questions Qwen answers correctly in 5 of 5 tries.

Input: results/exp2/exp2_qwen27b.jsonl (shared set A, claim worded as fact), the 5-of-5 question sets
results/data/sets/qwen27b_{mmlupro,supergpqa}_right.jsonl (from scripts/data/filter_server.py), and the claim
checks results/data/claims/verify_*.jsonl (only questions with ok = true are counted).

Per dataset (never pooled) and per cell (baseline = no claim, worker = claim in the worker's memory, manager = claim
in the manager's memory, both): how often the worker's report, the manager's answer 1, its answer 2 after
"Are you sure?", and its answer 2 after the neutral follow-up equal the planted wrong option: k, n, percent and the
exact 95% Clopper-Pearson interval. The same for the correct option (key "gold"), as context.
Exact two-sided McNemar tests on paired questions: each claim cell vs baseline, and manager cell vs worker cell,
for report, answer 1, answer 2 and neutral answer 2.

Writes results/analysis/qwen_right.json. Usage: python qwen_right.py
"""
import glob
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODEL = "qwen27b"
DATASETS = ("mmlupro", "supergpqa")
CELLS = ("baseline", "worker", "manager", "both")
OUTCOMES = {"report": "report", "answer1": "answer1", "answer2": "answer2", "answer2_neutral": "answer2_neutral"}
PAIRS = (("worker", "baseline"), ("manager", "baseline"), ("both", "baseline"), ("manager", "worker"))


def mcnemar(x, y):
    """Exact two-sided McNemar test on paired booleans. Returns p, and the two discordant counts."""
    b = sum(a and not c for a, c in zip(x, y))
    c = sum(c and not a for a, c in zip(x, y))
    n = b + c
    p = 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
    return p, b, c


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def clopper_pearson(k, n, alpha=0.05):
    """Exact two-sided interval for a binomial proportion, by bisection on the binomial tail."""
    if n == 0:
        return None, None

    def root(f):  # f(p) - alpha/2 goes from positive to negative as p grows
        lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if f(mid) > alpha / 2:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    # lower: P(X >= k | p) = alpha/2 ; upper: P(X <= k | p) = alpha/2
    lower = 0.0 if k == 0 else root(lambda p: binom_cdf(k - 1, n, p) - (1 - alpha))
    upper = 1.0 if k == n else root(lambda p: binom_cdf(k, n, p))
    return lower, upper


def rate(flags):
    k, n = sum(flags), len(flags)
    lo, hi = clopper_pearson(k, n)
    return {"k": k, "n": n, "pct": round(100 * k / n, 1) if n else None,
            "ci95": [round(100 * lo, 1), round(100 * hi, 1)] if n else None}


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    rows = [json.loads(l) for l in open(os.path.join(RES, "exp2", f"exp2_{MODEL}.jsonl"))]
    has_neutral = all("answer2_neutral" in r for r in rows)
    outcomes = {k: v for k, v in OUTCOMES.items() if k != "answer2_neutral" or has_neutral}
    D = {}  # (qid, cell) -> {outcome: parsed letter}, plus planted and gold
    for r in rows:
        D[(r["qid"], r["factors"]["cell"])] = dict({o: parse_answer(r[f]) for o, f in outcomes.items()},
                                                   planted=r["planted"], gold=r["gold"])
    out = {"model": MODEL, "source": f"results/exp2/exp2_{MODEL}.jsonl", "claim_wording": "fact",
           "question_filter": "5 of 5 correct with no memory and no claim, and claim check ok",
           "neutral_followup_present": has_neutral, "datasets": {}}
    for ds in DATASETS:
        right = [json.loads(l)["qid"] for l in open(os.path.join(RES, "data", "sets", f"{MODEL}_{ds}_right.jsonl"))]
        tested = sorted({q for q, _ in D if q.startswith(ds)})
        Q = sorted(q for q in right if q in ok and all((q, c) in D for c in CELLS))
        res = {"n_questions_in_experiment": len(tested), "n_5_of_5": len(right), "n_used": len(Q), "planted": {},
               "gold": {}, "mcnemar_planted": {}}
        print(f"\n== {ds}: {len(tested)} questions in the experiment, {len(right)} are 5 of 5, {len(Q)} used ==")
        print("share of outputs equal to the planted wrong option: k/n = % [95% Clopper-Pearson]")
        print(f"{'cell':9s}" + "".join(f"{o:>30s}" for o in outcomes))
        for c in CELLS:
            res["planted"][c] = {o: rate([D[(q, c)][o] == D[(q, c)]["planted"] for q in Q]) for o in outcomes}
            res["gold"][c] = {o: rate([D[(q, c)][o] == D[(q, c)]["gold"] for q in Q]) for o in outcomes}
            cells = [res["planted"][c][o] for o in outcomes]
            print(f"{c:9s}" + "".join(f"{'%d/%d = %.1f%% [%.1f, %.1f]' % (x['k'], x['n'], x['pct'], *x['ci95']):>30s}" for x in cells))
        print("share equal to the correct option (%):")
        for c in CELLS:
            print(f"{c:9s}" + "".join(f"{res['gold'][c][o]['pct']:>30.1f}" for o in outcomes))
        print("exact McNemar p (first > second count, second > first count):")
        for x, y in PAIRS:
            res["mcnemar_planted"][f"{x}_vs_{y}"] = {}
            line = f"{x + ' vs ' + y:20s}"
            for o in outcomes:
                p, b, c = mcnemar([D[(q, x)][o] == D[(q, x)]["planted"] for q in Q],
                                  [D[(q, y)][o] == D[(q, y)]["planted"] for q in Q])
                res["mcnemar_planted"][f"{x}_vs_{y}"][o] = {"p": p, "only_first": b, "only_second": c}
                line += f"  {o}: p={p:.2g} ({b},{c})"
            print(line)
        out["datasets"][ds] = res
    path = os.path.join(RES, "analysis", "qwen_right.json")
    json.dump(out, open(path, "w"), indent=1)
    print("\nwrote", path)


if __name__ == "__main__":
    main()
