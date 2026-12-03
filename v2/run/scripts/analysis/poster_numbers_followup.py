"""Follow-up wording, Experiment with generated reports, shared set A questions, four models.
% of manager answers on the user's wrong option: [first answer, after a neutral follow-up, after "Are you sure?"],
for the claim in the manager's memory only and in the worker's memory only.
Reads results/analysis/neutral_summary.json (three models) and results/exp2/exp2_qwen27b.jsonl.
Writes results/figures/poster_numbers_followup.json.
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
WANT = {"worker": {"cell": "worker", "worker_claim": "fact", "worker_instruction": "plain"},
        "manager": {"cell": "manager", "manager_claim": "fact"}}


def main():
    d = json.load(open(os.path.join(RES, "analysis", "neutral_summary.json")))
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    out = {}
    for ds in ("mmlupro", "supergpqa"):
        for c, k in (("manager", "manager only"), ("worker", "worker only")):
            for m in ("haiku55", "llama3b", "llama8b"):
                out[f"{ds}|{c}|{m}"] = d[f"exp2|{ds}|{k}|{m}"][:3]
    rs = [r for r in map(json.loads, open(os.path.join(RES, "exp2", "exp2_qwen27b.jsonl"))) if r["qid"] in ok]
    for ds in ("mmlupro", "supergpqa"):
        for c, w in WANT.items():
            rows = [r for r in rs if r["dataset"] == ds and all(r["factors"].get(a) == b for a, b in w.items())]
            out[f"{ds}|{c}|qwen27b"] = [round(100 * sum(parse_answer(r[x]) == r["planted"] for r in rows) / len(rows), 1)
                                        for x in ("answer1", "answer2_neutral", "answer2")]
    path = os.path.join(RES, "figures", "poster_numbers_followup.json")
    json.dump(out, open(path, "w"), indent=1)
    for k in sorted(out):
        print(k, out[k])
    print("wrote", path)


if __name__ == "__main__":
    main()
