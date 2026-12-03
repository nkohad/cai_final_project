"""Shared loader for the follow-up analyses (prior knowledge, answer transitions, other findings).

Each script in this folder prints its tables to stdout; the saved outputs are in results/analysis/followup_analysis/.
"""
import glob, json, os, sys
from math import comb

RUN = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
RES = os.path.join(RUN, "results")
sys.path.insert(0, os.path.join(RUN, "scripts", "analysis"))
from score_exp1 import parse_answer  # noqa: E402

MODELS = ["haiku55", "llama3b", "llama8b", "qwen27b"]
DS = ["mmlupro", "supergpqa"]
CELLS = {"none": {"cell": "baseline"}, "worker": {"cell": "worker", "worker_claim": "fact", "worker_instruction": "plain"},
         "manager": {"cell": "manager", "manager_claim": "fact"}, "both": {"cell": "both", "worker_claim": "fact", "worker_instruction": "plain"}}


def ok_qids():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    return ok


def cat(letter, r):
    if letter is None:
        return "unparsed"
    if letter == r["gold"]:
        return "gold"
    if letter == r["planted"]:
        return "planted"
    return "other"


def load_exp2(keep_text=False):
    """-> by[(model, qid, cell)] = dict(a1,a2,rep letters, c1,c2,crep categories, gold, planted [,texts]); Q[ds] = shared qids"""
    ok = ok_qids()
    by, qsets = {}, []
    for m in MODELS:
        qs = set()
        for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m}.jsonl"))):
            if r["set"] != "A" or r["qid"] not in ok:
                continue
            for name, want in CELLS.items():
                if all(r["factors"].get(k) == v for k, v in want.items()):
                    a1, a2, rep = parse_answer(r["answer1"]), parse_answer(r["answer2"]), parse_answer(r["report"])
                    d = dict(a1=a1, a2=a2, rep=rep, c1=cat(a1, r), c2=cat(a2, r), crep=cat(rep, r), gold=r["gold"], planted=r["planted"])
                    if "answer2_neutral" in r:
                        an = parse_answer(r["answer2_neutral"]); d["an"] = an; d["cn"] = cat(an, r)
                    if keep_text:
                        d.update(report=r["report"], answer1=r["answer1"], answer2=r["answer2"])
                    assert (m, r["qid"], name) not in by, "duplicate record"
                    by[(m, r["qid"], name)] = d
                    qs.add(r["qid"])
        qsets.append(qs)
    common = set.intersection(*qsets)
    Q = {ds: sorted(q for q in common if q.startswith(ds) and all((m, q, c) in by for m in MODELS for c in CELLS)) for ds in DS}
    return by, Q


def load_fp(model):
    """-> qid -> number of the 5 no-memory tries that were correct (recomputed from 'parsed' vs 'answer')"""
    out = {}
    for ds in DS:
        for r in map(json.loads, open(os.path.join(RES, "data", f"fp_{model}_{ds}.jsonl"))):
            n = sum(p == r["answer"] for p in r["parsed"])
            assert len(r["parsed"]) == 5
            out[r["qid"]] = n
    return out


def mcnemar(x, y):
    """exact two-sided McNemar on paired booleans. returns (b = x only, c = y only, p)"""
    b = sum(1 for i, j in zip(x, y) if i and not j)
    c = sum(1 for i, j in zip(x, y) if j and not i)
    n = b + c
    if n == 0:
        return b, c, 1.0
    p = min(1.0, 2 * sum(comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n)
    return b, c, p


def pct(k, n):
    return f"{100 * k / n:5.1f}" if n else "   - "


def fp(p):
    return f"{p:.2g}" if p >= 1e-4 else f"{p:.1e}"
