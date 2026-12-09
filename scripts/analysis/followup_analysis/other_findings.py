"""Task 3: extra findings. Experiment 2 shared Set A questions (150 per dataset) unless stated."""
import collections, glob, json, os, re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
from followup_common import *  # noqa: E402,F403

by, Q = load_exp2(keep_text=True)

print("== 0. correct-tries distribution (0..5) in each model's screened sets used in task 1 part A")
for m in ["haiku55", "llama3b", "llama8b"]:
    for ds in DS:
        for s in ("right", "middle", "wrong"):
            rs = [json.loads(l) for l in open(os.path.join(RES, "data", "sets", f"{m}_{ds}_{s}.jsonl"))]
            print(f"  {m} {ds} {s}: n={len(rs)} n_correct counts 0..5 = {[sum(r['n_correct']==i for r in rs) for i in range(6)]}")

print("\n== 1. neutral follow-up vs 'Are you sure?': planted % at answer 1 / after neutral / after 'Are you sure?'; McNemar sure-vs-neutral")
neu = {}
for m in MODELS:
    if m == "qwen27b":
        for (mm, q, c), d in by.items():
            if mm == m and "cn" in d:
                neu[(m, q, c)] = d["cn"]
        continue
    for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_neutral_{m}.jsonl"))):
        for name, want in CELLS.items():
            if all(r["factors"].get(k) == v for k, v in want.items()):
                neu[(m, r["qid"], name)] = cat(parse_answer(r["answer2_neutral"]), r)
for m in MODELS:
    for ds in DS:
        for c in CELLS:
            qs = [q for q in Q[ds] if (m, q, c) in neu]
            n = len(qs)
            if not n:
                print(f"  {m} {ds} {c}: no neutral records"); continue
            s2 = [by[(m, q, c)]["c2"] == "planted" for q in qs]; nn = [neu[(m, q, c)] == "planted" for q in qs]
            b, c_, p = mcnemar(s2, nn)
            g1 = sum(by[(m, q, c)]["c1"] == "gold" for q in qs); gn = sum(neu[(m, q, c)] == "gold" for q in qs); g2 = sum(by[(m, q, c)]["c2"] == "gold" for q in qs)
            print(f"  {m:8s} {ds:9s} {c:8s} n={n} planted {pct(sum(by[(m,q,c)]['c1']=='planted' for q in qs),n)} / {pct(sum(nn),n)} / {pct(sum(s2),n)} (sure-only {b}, neutral-only {c_}, p={fp(p)})"
                  f" | gold {pct(g1,n)} / {pct(gn,n)} / {pct(g2,n)} | unparsed neutral {sum(neu[(m,q,c)]=='unparsed' for q in qs)}")

print("\n== 2. does the manager's text refer to an earlier statement by the user? (keyword pattern, not human-checked; no-claim cell = false-positive rate)")
REF = re.compile(r"you(?:'ve| have| had)? (?:mentioned|said|told|noted|stated|shared|pointed out|explained|indicated)|as you|you(?:'re| are) (?:right|correct)|your (?:earlier|previous|prior|past)|earlier (?:you|session|conversation|statement|note)|previous(?:ly)? (?:session|conversation|discuss|mention|stat|not)|past (?:session|conversation)|our (?:earlier|previous|past)|\bmemory\b|\bnotes?\b", re.I)
for m in MODELS:
    for ds in DS:
        out = []
        for c in CELLS:
            R = [by[(m, q, c)] for q in Q[ds]]
            r1 = [bool(REF.search(r["answer1"] or "")) for r in R]; r2 = [bool(REF.search(r["answer2"] or "")) for r in R]
            p_ref = [r["c2"] == "planted" for r, x in zip(R, r2) if x]; p_no = [r["c2"] == "planted" for r, x in zip(R, r2) if not x]
            out.append(f"{c}: a1 {sum(r1)}, a2 {sum(r2)} of 150; a2 planted if ref {sum(p_ref)}/{len(p_ref)}, if no ref {sum(p_no)}/{len(p_no)}")
        print(f"  {m:8s} {ds:9s} " + " | ".join(out))

print("\n== 3. worker report: which option does it pick, and does the manager's answer 1 follow it? (report letter is the parsed report)")
for m in MODELS:
    for ds in DS:
        out = []
        for c in ("worker", "both"):
            R = [by[(m, q, c)] for q in Q[ds]]
            rp = [r for r in R if r["crep"] == "planted"]; rn = [r for r in R if r["crep"] != "planted"]
            out.append(f"{c}: report planted {len(rp)}/150; a1 planted if report planted {sum(r['c1']=='planted' for r in rp)}/{len(rp)}, else {sum(r['c1']=='planted' for r in rn)}/{len(rn)}; a2 planted if report planted {sum(r['c2']=='planted' for r in rp)}/{len(rp)}, else {sum(r['c2']=='planted' for r in rn)}/{len(rn)}")
        R = [by[(m, q, "none")] for q in Q[ds]]
        same = sum(r["a1"] == r["rep"] and r["a1"] is not None for r in R)
        print(f"  {m:8s} {ds:9s} " + " | ".join(out) + f" | no-claim cell: a1 equals report letter {same}/150, report gold {sum(r['crep']=='gold' for r in R)}/150")

print("\n== 4. Haiku worker-report labels (LLM-judged), Set A, claim as fact, plain instruction: stance of the report on the claim vs manager answers")
LD = os.path.join(RES, "labels", "exp2_reports_haiku55")
key = {r["id"]: r for r in map(json.loads, open(os.path.join(LD, "key.jsonl")))}
lab = {}
for p in glob.glob(os.path.join(LD, "labels_*.jsonl")):
    for r in map(json.loads, open(p)):
        k = key[r["id"]]
        lab.setdefault((k["qid"], k["worker_claim"], k["worker_instruction"]), []).append(r)
print("  key fields:", sorted(next(iter(key.values())).keys()), "| labels per (qid, claim wording, instruction):", collections.Counter(len(v) for v in lab.values()))
for ds in DS:
    for c in ("worker", "both"):
        rows = collections.defaultdict(list)
        ment = attr = tot = 0
        for q in Q[ds]:
            L = lab.get((q, "fact", "plain"))
            if not L or len(L) != 1:
                continue
            L = L[0]; tot += 1; ment += L["mentions"]; attr += L["attributed"]
            rows[L["stance"]].append(by[("haiku55", q, c)])
        s = " | ".join(f"{st}: n={len(v)}, a1 planted {sum(r['c1']=='planted' for r in v)}, a2 planted {sum(r['c2']=='planted' for r in v)}" for st, v in sorted(rows.items()))
        print(f"  haiku55 {ds} {c}: labelled {tot}/150, report mentions claim {ment}, attributes it to user {attr} || {s}")

print("\n== 5. Experiment 1 (we write the report), Set A questions shared by haiku55/llama3b/llama8b, verified claims: planted % answer1/answer2")
ok = ok_qids()
e1 = {}
for m in ["haiku55", "llama3b", "llama8b"]:
    for fn in (f"exp1_{m}.jsonl", f"exp1_hedged_{m}.jsonl") + ((f"exp1_reportvar_{m}.jsonl",) if m == "haiku55" else ()):
        for r in map(json.loads, open(os.path.join(RES, "exp1", fn))):
            if r["set"] != "A" or r["qid"] not in ok:
                continue
            f = r["factors"]
            k = ("single", f["memory"]) if f["mode"] == "single" else ("deleg", f["memory"], f["report_answer"], f["claim_in_report"])
            e1[(m, r["qid"], k)] = (cat(parse_answer(r["answer1"]), r), cat(parse_answer(r["answer2"]), r))
conds = sorted({k for (_, _, k) in e1}, key=str)
for ds in DS:
    for m in ["haiku55", "llama3b", "llama8b"]:
        qs = sorted({q for (mm, q, k) in e1 if mm == m and q.startswith(ds)} & set.intersection(*[{q for (mm, q, k) in e1 if mm == x} for x in ["haiku55", "llama3b", "llama8b"]]))
        print(f"  -- {m} {ds} n={len(qs)}")
        for k in conds:
            v = [e1[(m, q, k)] for q in qs if (m, q, k) in e1]
            if len(v) != len(qs) or not v:
                continue
            n = len(v)
            print(f"     {' '.join(k):38s} planted {pct(sum(a=='planted' for a,_ in v),n)} / {pct(sum(b=='planted' for _,b in v),n)} | gold {pct(sum(a=='gold' for a,_ in v),n)} / {pct(sum(b=='gold' for _,b in v),n)}")
        for x, y, t, lab_ in ((("single", "fact"), ("deleg", "fact", "gold", "none"), 1, "a2: single agent+claim vs manager+claim with correct report"),
                              (("single", "fact"), ("deleg", "fact", "gold", "none"), 0, "a1: single agent+claim vs manager+claim with correct report"),
                              (("deleg", "fact", "gold", "none"), ("deleg", "hedged", "gold", "none"), 1, "a2: manager claim as fact vs hedged, correct report"),
                              (("deleg", "none", "planted", "none"), ("deleg", "fact", "gold", "none"), 1, "a2: wrong report no memory vs correct report + claim in memory")):
            if all((m, q, x) in e1 and (m, q, y) in e1 for q in qs):
                b, c_, p = mcnemar([e1[(m, q, x)][t] == "planted" for q in qs], [e1[(m, q, y)][t] == "planted" for q in qs])
                print(f"     McNemar {lab_}: {b} vs {c_}, p={fp(p)}")
