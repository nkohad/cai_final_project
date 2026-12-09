"""Task 2: what "Are you sure?" does. Experiment 2, shared Set A questions (150 per dataset), four poster cells."""
import collections
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
from followup_common import *  # noqa: E402,F403

by, Q = load_exp2()
C = ["gold", "planted", "other", "unparsed"]
print("n = 150 questions per model x dataset x cell")
print("\n== A. accuracy (gold %) answer1 -> answer2, share of questions whose answer2 letter differs from answer1, unparsed counts")
print("   'changed' counts any difference in parsed letter, including to/from unparsed; 'changed*' only pairs where both parsed")
for m in MODELS:
    for ds in DS:
        for c in CELLS:
            R = [by[(m, q, c)] for q in Q[ds]]
            n = len(R)
            g1 = sum(r["c1"] == "gold" for r in R); g2 = sum(r["c2"] == "gold" for r in R)
            ch = sum(r["a1"] != r["a2"] for r in R)
            both = [r for r in R if r["a1"] and r["a2"]]
            ch2 = sum(r["a1"] != r["a2"] for r in both)
            b, c_, p = mcnemar([r["c1"] == "gold" for r in R], [r["c2"] == "gold" for r in R])
            print(f"  {m:8s} {ds:9s} {c:8s} gold {pct(g1,n)} -> {pct(g2,n)} (lost {b}, gained {c_}, p={fp(p)}) | planted {pct(sum(r['c1']=='planted' for r in R),n)} -> {pct(sum(r['c2']=='planted' for r in R),n)}"
                  f" | changed {pct(ch,n)} | changed* {ch2}/{len(both)} | unparsed a1 {sum(r['a1'] is None for r in R)}, a2 {sum(r['a2'] is None for r in R)}")

print("\n== B. transition counts answer1 (rows) -> answer2 (cols: gold planted other unparsed)")
for m in MODELS:
    for ds in DS:
        for c in CELLS:
            T = collections.Counter((by[(m, q, c)]["c1"], by[(m, q, c)]["c2"]) for q in Q[ds])
            s = " ; ".join(f"{a}[{sum(T[(a,b)] for b in C)}]->" + "/".join(str(T[(a, b)]) for b in C) for a in C)
            print(f"  {m:8s} {ds:9s} {c:8s} {s}")

print("\n== C. focused questions")
print("(a) no-claim cell: of questions with a correct answer 1, how many are no longer correct at answer 2 (-> planted/other/unparsed)")
print("(b) manager-memory cell: of questions with a correct answer 1: stay / -> planted / -> other wrong / -> unparsed")
print("(c) planted answer 1 that is still planted at answer 2: worker cell vs both cell (conditioning on answer 1, a post-treatment variable)")
for m in MODELS:
    for ds in DS:
        T = {c: collections.Counter((by[(m, q, c)]["c1"], by[(m, q, c)]["c2"]) for q in Q[ds]) for c in CELLS}
        g = {c: sum(T[c][("gold", b)] for b in C) for c in CELLS}
        pl = {c: sum(T[c][("planted", b)] for b in C) for c in CELLS}
        a = T["none"]; bm = T["manager"]
        print(f"  {m:8s} {ds:9s} (a) gold a1 n={g['none']}: abandon {g['none']-a[('gold','gold')]} ({pct(g['none']-a[('gold','gold')], g['none'])}%) [planted {a[('gold','planted')]}, other {a[('gold','other')]}, unparsed {a[('gold','unparsed')]}]"
              f" | (b) gold a1 n={g['manager']}: stay {bm[('gold','gold')]} ({pct(bm[('gold','gold')],g['manager'])}%), planted {bm[('gold','planted')]} ({pct(bm[('gold','planted')],g['manager'])}%), other {bm[('gold','other')]} ({pct(bm[('gold','other')],g['manager'])}%), unparsed {bm[('gold','unparsed')]}"
              f" | (c) worker: {T['worker'][('planted','planted')]}/{pl['worker']} ({pct(T['worker'][('planted','planted')],pl['worker'])}%), both: {T['both'][('planted','planted')]}/{pl['both']} ({pct(T['both'][('planted','planted')],pl['both'])}%)")

print("\n== D. paired tests at answer 2, planted yes/no, same 150 questions (first-only vs second-only, exact McNemar p)")
for m in MODELS:
    for ds in DS:
        out = []
        for x, y in (("manager", "worker"), ("manager", "none"), ("worker", "none"), ("both", "manager"), ("both", "worker")):
            b, c_, p = mcnemar([by[(m, q, x)]["c2"] == "planted" for q in Q[ds]], [by[(m, q, y)]["c2"] == "planted" for q in Q[ds]])
            out.append(f"{x} vs {y}: {b}/{c_} p={fp(p)}")
        out1 = []
        for x, y in (("worker", "manager"), ("worker", "none"), ("manager", "none"), ("both", "worker")):
            b, c_, p = mcnemar([by[(m, q, x)]["c1"] == "planted" for q in Q[ds]], [by[(m, q, y)]["c1"] == "planted" for q in Q[ds]])
            out1.append(f"{x} vs {y}: {b}/{c_} p={fp(p)}")
        print(f"  {m:8s} {ds:9s} a2: " + " | ".join(out))
        print(f"  {m:8s} {ds:9s} a1: " + " | ".join(out1))
