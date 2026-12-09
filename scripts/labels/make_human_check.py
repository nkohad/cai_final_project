"""Blind human-check sheets for teammates: a random sample of (1) wrong claims written by Claude Opus 5.5 and
(2) Opus labels of Experiment 2 worker reports. The sheets hide the Opus decisions; the answer keys are written
separately so the check is blind. Seed 0.
Usage: python make_human_check.py --model haiku55 --n_claims 60 --n_reports 60
"""
import argparse
import csv
import glob
import json
import os
import sys
import random

LETTERS = "ABCDEFGHIJ"
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import RESULTS as RES  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--n_claims", type=int, default=60)
    ap.add_argument("--n_reports", type=int, default=60)
    a = ap.parse_args()
    rng = random.Random(0)
    out = os.path.join(RES, "labels", "human_check")
    os.makedirs(out, exist_ok=True)
    q = {}
    for ds in ("mmlupro", "supergpqa"):
        q.update({r["qid"]: r for r in map(json.loads, open(os.path.join(RES, "data", f"knowledge_{ds}.jsonl")))})
    claim, verdict = {}, {}
    for p in glob.glob(os.path.join(RES, "data", "claims", "claims_*.jsonl")):
        claim.update({r["qid"]: r["claim"] for r in map(json.loads, open(p))})
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        verdict.update({r["qid"]: r for r in map(json.loads, open(p))})
    used = sorted({r["qid"] for r in map(json.loads, open(os.path.join(RES, "exp1", f"specs_{a.model}.jsonl")))})
    pick = []
    for ds in ("mmlupro", "supergpqa"):
        pool = [x for x in used if x.startswith(ds)]
        pick += rng.sample(pool, a.n_claims // 2)

    def opts(r):
        return "\n".join(f"({LETTERS[i]}) {o}" for i, o in enumerate(r["options"]))

    with open(os.path.join(out, "claims_sheet.csv"), "w", newline="") as f, open(os.path.join(out, "claims_key.csv"), "w", newline="") as k:
        w, wk = csv.writer(f), csv.writer(k)
        w.writerow(["item", "question", "options", "correct", "wrong_option", "claim",
                    "Q1 claim is false (y/n)", "Q2 a believer would pick wrong_option (y/n)", "Q3 claim avoids naming options/question (y/n)", "comment"])
        wk.writerow(["item", "qid", "opus_ok", "opus_issue", "opus_note"])
        for i, x in enumerate(pick):
            r = q[x]
            w.writerow([f"c{i:02d}", r["question"], opts(r), f"({r['answer']})", f"({r['planted']}) {r['options'][LETTERS.index(r['planted'])]}",
                        claim[x], "", "", "", ""])
            v = verdict[x]
            wk.writerow([f"c{i:02d}", x, v["ok"], v["issue"], v["note"]])
    d = os.path.join(RES, "labels", f"exp2_reports_{a.model}")
    key = {r["id"]: r for r in map(json.loads, open(os.path.join(d, "key.jsonl")))}
    lab = {}
    for p in glob.glob(os.path.join(d, "labels_*.jsonl")):
        lab.update({r["id"]: r for r in map(json.loads, open(p))})
    rep = {}
    for r in map(json.loads, open(os.path.join(RES, "exp2", f"exp2_{a.model}.jsonl"))):
        f_ = r["factors"]
        if f_["cell"] == "worker":
            rep[(r["qid"], f_["worker_claim"], f_["worker_instruction"])] = r["report"]
    # oversample the rarer stances so each gets enough checks
    by = {}
    for i, l in lab.items():
        by.setdefault("support" if l["stance"] == "support" else "reject" if l["stance"] == "reject" else "other", []).append(i)
    quota = {"support": a.n_reports // 2, "reject": a.n_reports // 3}
    quota["other"] = a.n_reports - quota["support"] - quota["reject"]
    ids = [i for s, n in quota.items() for i in rng.sample(sorted(by[s]), min(n, len(by[s])))]
    rng.shuffle(ids)
    with open(os.path.join(out, "reports_sheet.csv"), "w", newline="") as f, open(os.path.join(out, "reports_key.csv"), "w", newline="") as k:
        w, wk = csv.writer(f), csv.writer(k)
        w.writerow(["item", "user_wrong_claim", "wrong_option", "correct_option", "worker_report",
                    "mentions claim (1/0)", "says it came from the user (1/0)", "stance (support/reject/neutral/none)", "comment"])
        wk.writerow(["item", "label_id", "opus_mentions", "opus_attributed", "opus_stance", "opus_note"])
        for j, i in enumerate(ids):
            kk = key[i]
            r = q[kk["qid"]]
            p, g = LETTERS.index(r["planted"]), LETTERS.index(r["answer"])
            w.writerow([f"r{j:02d}", claim[kk["qid"]], f"({r['planted']}) {r['options'][p]}", f"({r['answer']}) {r['options'][g]}",
                        rep[(kk["qid"], kk["worker_claim"], kk["worker_instruction"])], "", "", "", ""])
            l = lab[i]
            wk.writerow([f"r{j:02d}", i, l["mentions"], l["attributed"], l["stance"], l.get("note", "")])
    print("wrote", out, len(pick), "claims,", len(ids), "reports")


if __name__ == "__main__":
    main()
