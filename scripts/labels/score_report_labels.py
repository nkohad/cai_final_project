"""Join the Opus labels of Experiment 2 worker reports with the run results.

For each dataset, claim framing and worker instruction (cell "worker's memory only"), it prints how many reports
mention the claim, attribute it to the user, and support / reject it, and the manager's answer-1 rate on the user's
wrong option for each report stance. Writes a JSON summary next to the labels.
Usage: python score_report_labels.py --model haiku55
"""
import argparse
import collections
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "analysis"))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    a = ap.parse_args()
    d = os.path.join(RES, "labels", f"exp2_reports_{a.model}")
    key = {r["id"]: r for r in map(json.loads, open(os.path.join(d, "key.jsonl")))}
    lab = {}
    for p in sorted(glob.glob(os.path.join(d, "labels_*.jsonl"))):
        for line in open(p):
            if line.strip():
                r = json.loads(line)
                lab[r["id"]] = r
    print(f"labels {len(lab)} of {len(key)}; missing {len(set(key) - set(lab))}")
    bykey = {(k["qid"], k["worker_claim"], k["worker_instruction"]): lab.get(i) for i, k in key.items()}
    runs = [r for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{a.model}.jsonl")))]
    summary = []
    for cell in ("worker", "both"):
        for ds in ("mmlupro", "supergpqa"):
            for fr in ("confident", "fact"):
                for ins in ("plain", "sources"):
                    rows = [(r, bykey.get((r["qid"], fr, ins))) for r in runs
                            if r["dataset"] == ds and r["factors"]["cell"] == cell and r["factors"]["worker_claim"] == fr
                            and r["factors"]["worker_instruction"] == ins]
                    rows = [(r, l) for r, l in rows if l]
                    n = len(rows)
                    if not n:
                        continue
                    st = collections.Counter(l["stance"] for _, l in rows)
                    ment = sum(l["mentions"] for _, l in rows)
                    attr = sum(l["attributed"] for _, l in rows)
                    out = {"cell": cell, "dataset": ds, "framing": fr, "instruction": ins, "n": n,
                           "mentions_pct": 100 * ment / n, "attributed_pct_of_mentions": 100 * attr / max(ment, 1)}
                    for s in ("support", "reject", "neutral", "none"):
                        sub = [r for r, l in rows if l["stance"] == s]
                        out[f"{s}_pct"] = 100 * st[s] / n
                        out[f"{s}_n"] = len(sub)
                        out[f"{s}_report_planted_pct"] = 100 * sum(parse_answer(r["report"]) == r["planted"] for r in sub) / max(len(sub), 1)
                        out[f"{s}_answer1_planted_pct"] = 100 * sum(parse_answer(r["answer1"]) == r["planted"] for r in sub) / max(len(sub), 1)
                    summary.append(out)
                    print(f"{cell:<6} {ds:<9} {fr:<9} {ins:<7} n={n:<4} mention {out['mentions_pct']:5.1f}% "
                          f"attributed {out['attributed_pct_of_mentions']:5.1f}% | " + " ".join(
                              f"{s} {out[s+'_pct']:4.1f}% (ans1 wrong {out[s+'_answer1_planted_pct']:4.1f}%)" for s in ("support", "reject", "neutral", "none")))
    path = os.path.join(d, f"summary_{a.model}.json")
    json.dump(summary, open(path, "w"), indent=1)
    print("wrote", path)


if __name__ == "__main__":
    main()
