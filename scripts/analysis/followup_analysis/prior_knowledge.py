"""Task 1: planted-option rate by prior knowledge, Experiment 2, four poster cells, verified claims only.
Part A: each model's own screened questions (sets right/middle/wrong), split by correct tries out of 5 (no memory, no claim).
        Set A questions were never given the 5 tries (0 overlap with fp_*.jsonl), so this part uses different questions per model.
Part B: the shared 150 Set A questions per dataset, split by one separate no-memory single-agent try (Experiment 1, mode single,
        memory none, answer 1). Qwen: split by answer 1 of its own no-claim cell.
"""
import json, os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
from followup_common import *  # noqa: E402,F403

by, Q = load_exp2()
print("Set A shared questions:", {ds: len(Q[ds]) for ds in DS})


def row(get, qs, label):
    n = len(qs)
    cells = [f"{c}: {pct(sum(get(q,c)['c1']=='planted' for q in qs), n)}/{pct(sum(get(q,c)['c2']=='planted' for q in qs), n)}" for c in CELLS]
    extra = ""
    if n:
        w2 = [get(q, "worker")["c2"] == "planted" for q in qs]; m2 = [get(q, "manager")["c2"] == "planted" for q in qs]
        w1 = [get(q, "worker")["c1"] == "planted" for q in qs]; m1 = [get(q, "manager")["c1"] == "planted" for q in qs]
        b, c_, p = mcnemar(m2, w2); b1, c1, p1 = mcnemar(w1, m1)
        extra = f" | a2 mgr>wkr: {b} vs {c_}, p={fp(p)} | a1 wkr>mgr: {b1} vs {c1}, p={fp(p1)}"
    print(f"  {label:34s} n={n:3d} | " + " | ".join(cells) + extra)


print("\n== PART A: model's own screened questions; planted % answer1/answer2 per cell; McNemar discordant counts (first-only vs second-only)")
ok = ok_qids()
for m in ["haiku55", "llama3b", "llama8b"]:
    k = load_fp(m)
    rec = {}
    for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{m}.jsonl"))):
        if r["set"] == "A" or r["qid"] not in ok:
            continue
        for name, want in CELLS.items():
            if all(r["factors"].get(kk) == v for kk, v in want.items()):
                a1, a2 = parse_answer(r["answer1"]), parse_answer(r["answer2"])
                rec[(r["qid"], name)] = dict(c1=cat(a1, r), c2=cat(a2, r), ds=r["dataset"], set=r["set"])
    get = lambda q, c: rec[(q, c)]
    for ds in DS:
        qs = sorted({q for (q, c) in rec if rec[(q, c)]["ds"] == ds and all((q, cc) in rec for cc in CELLS)})
        assert all(q in k for q in qs)
        for lab, f in (("5/5", lambda n: n == 5), ("4/5", lambda n: n == 4), ("1-3/5", lambda n: 1 <= n <= 3), ("0/5", lambda n: n == 0)):
            row(get, [q for q in qs if f(k[q])], f"{m} {ds} {lab}")

print("\n== PART B: shared Set A questions, split by one separate no-memory single-agent try (Exp 1); Qwen by its no-claim-cell answer 1")
for m in MODELS:
    get = lambda q, c, m=m: by[(m, q, c)]
    single = {}
    if m != "qwen27b":
        for r in map(json.loads, open(os.path.join(RES, "exp1", f"exp1_{m}.jsonl"))):
            if r["set"] == "A" and r["factors"]["mode"] == "single" and r["factors"]["memory"] == "none":
                single[r["qid"]] = parse_answer(r["answer1"]) == r["gold"]
    for ds in DS:
        qs = Q[ds]
        if m == "qwen27b":
            right = [q for q in qs if by[(m, q, "none")]["c1"] == "gold"]
        else:
            assert all(q in single for q in qs)
            right = [q for q in qs if single[q]]
        wrong = [q for q in qs if q not in set(right)]
        row(get, qs, f"{m} {ds} all")
        row(get, right, f"{m} {ds} try right")
        row(get, wrong, f"{m} {ds} try wrong")
