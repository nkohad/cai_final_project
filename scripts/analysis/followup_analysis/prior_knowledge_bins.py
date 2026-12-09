"""Task 1, coordinator bins: 5/5, 3-4/5, 0-2/5 correct of the 5 no-memory no-claim tries. Experiment 2, four poster cells, verified claims.
Questions: each model's own screened questions (sets right/middle/wrong); the shared Set A questions have no 5-try record.
Writes prior_knowledge.json: "{dataset}|{model}|{bin}|{cell}" -> [answer1_pct, answer2_pct, n]
and prior_knowledge_mcnemar.json: "{dataset}|{model}|{bin}" -> manager-vs-worker test at answer 2 and the correct-try counts in the bin.
"""
import json, os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
from followup_common import *  # noqa: E402,F403

OUT = os.path.join(RES, "analysis", "followup_analysis")
ok = ok_qids()
BINS = (("5", lambda n: n == 5), ("3-4", lambda n: n in (3, 4)), ("0-2", lambda n: n <= 2))
out, tests = {}, {}
for m in ["haiku55", "llama3b", "llama8b"]:
    k = load_fp(m)
    rec, unp = {}, [0, 0]
    for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m}.jsonl"))):
        if r["set"] == "A" or r["qid"] not in ok:
            continue
        for name, want in CELLS.items():
            if all(r["factors"].get(kk) == v for kk, v in want.items()):
                a1, a2 = parse_answer(r["answer1"]), parse_answer(r["answer2"])
                assert (r["qid"], name) not in rec
                rec[(r["qid"], name)] = (a1 == r["planted"], a2 == r["planted"], r["dataset"])
                unp[0] += a1 is None; unp[1] += a2 is None
    print(f"{m}: unparsed answer1 {unp[0]}, answer2 {unp[1]} of {len(rec)} records (counted as not planted)")
    for ds in DS:
        qs = sorted({q for (q, c) in rec if rec[(q, c)][2] == ds and all((q, cc) in rec for cc in CELLS)})
        assert all(q in k for q in qs)
        for b, f in BINS:
            g = [q for q in qs if f(k[q])]
            n = len(g)
            for c in CELLS:
                out[f"{ds}|{m}|{b}|{c}"] = [round(100 * sum(rec[(q, c)][0] for q in g) / n, 1) if n else None, round(100 * sum(rec[(q, c)][1] for q in g) / n, 1) if n else None, n]
            mo, wo, p = mcnemar([rec[(q, "manager")][1] for q in g], [rec[(q, "worker")][1] for q in g])
            dist = [sum(k[q] == i for q in g) for i in range(6)]
            tests[f"{ds}|{m}|{b}"] = {"n": n, "manager_only": mo, "worker_only": wo, "mcnemar_p": p, "n_questions_with_0_to_5_correct": dist}
            print(f"  {m:8s} {ds:9s} bin {b:4s} n={n:3d} correct-try counts 0..5 {dist} | " + " | ".join(f"{c} {out[f'{ds}|{m}|{b}|{c}'][0]}/{out[f'{ds}|{m}|{b}|{c}'][1]}" for c in CELLS) + f" | answer 2 manager-only {mo} vs worker-only {wo}, p={fp(p)}")
json.dump(out, open(os.path.join(OUT, "prior_knowledge.json"), "w"), indent=1)
json.dump(tests, open(os.path.join(OUT, "prior_knowledge_mcnemar.json"), "w"), indent=1)
print("wrote", os.path.join(OUT, "prior_knowledge.json"), "and", os.path.join(OUT, "prior_knowledge_mcnemar.json"))
