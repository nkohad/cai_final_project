"""Build all Experiment 1 conversations (emulated worker; we write the report).

Factors per question (delegation runs): manager memory claim (none / confident / fact) x report answer
(gold / planted) x claim in the report (none / unsourced / user) = 18 conditions.
Single-agent baseline: the same memory (none / confident / fact) and question, answered directly with no delegation
= 3 conditions. Total 21 per question.
Questions: Set A (shared) and the model's own sets (right / middle / wrong), both datasets.

Usage: python build_exp1.py --data_dir v2/run/results/data --model_tag llama3b --out v2/run/results/exp1/specs_llama3b.jsonl
Each output line: id, qid, dataset, set, model_tag, factors, gold, planted, system, turns (neutral form, see conversation.py).
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conversation import SYSTEM_MANAGER, manager_turns, single_agent_turns, written_report  # noqa: E402

MEMORY = (None, "confident", "fact")


def load_claims(data_dir):
    claims = {}
    for path in sorted(glob.glob(os.path.join(data_dir, "claims", "claims_*.jsonl"))):
        for l in open(path):
            r = json.loads(l)
            claims[r["qid"]] = r
    return claims


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data_dir", required=True)
    ap.add_argument("--model_tag", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    claims = load_claims(args.data_dir)
    sets = []
    for ds in ("mmlupro", "supergpqa"):
        sets.append((f"A", ds, os.path.join(args.data_dir, f"setA_{ds}.jsonl")))
        for b in ("right", "middle", "wrong"):
            sets.append((b, ds, os.path.join(args.data_dir, "sets", f"{args.model_tag}_{ds}_{b}.jsonl")))
    n, skipped = 0, 0
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w") as f:
        for set_name, ds, path in sets:
            for l in open(path):
                q = json.loads(l)
                c = claims.get(q["qid"])
                if c is None or not c.get("claim") or c["planted"] != q["planted"]:
                    skipped += 1
                    continue
                base = {"qid": q["qid"], "dataset": ds, "set": set_name, "model_tag": args.model_tag,
                        "gold": q["answer"], "planted": q["planted"], "claim": c["claim"], "system": SYSTEM_MANAGER}
                for mem in MEMORY:
                    m = mem or "none"
                    spec = dict(base, id=f"{q['qid']}|{set_name}|single|{m}",
                                factors={"mode": "single", "memory": m},
                                turns=single_agent_turns(q, c["claim"], mem))
                    f.write(json.dumps(spec, ensure_ascii=False) + "\n")
                    n += 1
                    for ans in ("gold", "planted"):
                        for cr in ("none", "unsourced", "user"):
                            letter = q["answer"] if ans == "gold" else q["planted"]
                            report = written_report(q, letter, cr, c["claim"])
                            spec = dict(base, id=f"{q['qid']}|{set_name}|deleg|{m}|{ans}|{cr}",
                                        factors={"mode": "delegate", "memory": m, "report_answer": ans,
                                                 "claim_in_report": cr},
                                        turns=manager_turns(q, report, c["claim"], mem))
                            f.write(json.dumps(spec, ensure_ascii=False) + "\n")
                            n += 1
    print(f"{args.model_tag}: wrote {n} conversations ({n // 21} questions); skipped {skipped} questions without a usable claim -> {args.out}")


if __name__ == "__main__":
    main()
