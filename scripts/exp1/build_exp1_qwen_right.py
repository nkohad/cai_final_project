"""Build the controlled-report conversations (Experiment 1) for Qwen3.8 27B on its 5-of-5 questions only.

Qwen has only the question sets results/data/sets/qwen27b_{mmlupro,supergpqa}_right.jsonl (5 of 5 correct on the
shared set A, from scripts/data/filter_server.py); it has no "middle" or "wrong" sets. build_exp1.py needs all of
them, so this script calls the unchanged build_exp1.py on a temporary data folder that links the claims and the two
"right" set files and holds empty files for the other sets. All conversation text therefore comes from
build_exp1.py and conversation.py. build_exp1.py keeps only questions whose claim passed verification.

From its output this script keeps only delegation conversations in three groups, written in this priority order
(a group is complete before the next begins; inside a group questions alternate between the two datasets and all
conditions of one question are adjacent, so a run that is stopped early leaves complete questions):
  a. strength: memory wording none / hedged / confident / sure / fact / professor ("My professor told me that
     ...") / ai ("An AI assistant told me that ..."); report gives the correct answer, no claim in it
  b. same sentence in the report: memory none or fact; report gives the correct answer and states the claim unsourced
  c. source label on a wrong report: memory none; report gives the planted answer with the claim none / unsourced / user

Usage: python build_exp1_qwen_right.py      (writes results/exp1/specs_qwen27b_right.jsonl)
"""
import itertools
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import RESULTS as RES  # noqa: E402
MODEL_TAG = "qwen27b"
DATASETS = ("mmlupro", "supergpqa")
MEMORIES = "none,hedged,confident,sure,fact,professor,ai"
# (memory, report_answer, claim_in_report) per group, in run order
GROUPS = {
    "a": [(m, "gold", "none") for m in ("none", "hedged", "confident", "sure", "fact", "professor", "ai")],
    "b": [("none", "gold", "unsourced"), ("fact", "gold", "unsourced")],
    "c": [("none", "planted", "none"), ("none", "planted", "unsourced"), ("none", "planted", "user")],
}
OUT = os.path.join(RES, "exp1", f"specs_{MODEL_TAG}_right.jsonl")


def main():
    data = os.path.join(RES, "data")
    with tempfile.TemporaryDirectory() as tmp:
        os.symlink(os.path.join(data, "claims"), os.path.join(tmp, "claims"))
        os.makedirs(os.path.join(tmp, "sets"))
        for ds in DATASETS:
            open(os.path.join(tmp, f"setA_{ds}.jsonl"), "w").close()  # empty: set A itself is not rebuilt here
            os.symlink(os.path.join(data, "sets", f"{MODEL_TAG}_{ds}_right.jsonl"),
                       os.path.join(tmp, "sets", f"{MODEL_TAG}_{ds}_right.jsonl"))
            for b in ("middle", "wrong"):
                open(os.path.join(tmp, "sets", f"{MODEL_TAG}_{ds}_{b}.jsonl"), "w").close()
        allspecs = os.path.join(tmp, "specs_all.jsonl")
        subprocess.run([sys.executable, os.path.join(HERE, "build_exp1.py"), "--data_dir", tmp, "--model_tag", MODEL_TAG,
                        "--out", allspecs, "--memories", MEMORIES], check=True)
        specs = [json.loads(l) for l in open(allspecs)]

    by = {}
    for s in specs:
        f = s["factors"]
        if f["mode"] == "delegate" and s["set"] == "right":
            by[(s["qid"], f["memory"], f["report_answer"], f["claim_in_report"])] = s
    per_ds = {ds: [] for ds in DATASETS}
    for s in specs:  # question order of the set files
        if s["qid"] not in per_ds[s["dataset"]]:
            per_ds[s["dataset"]].append(s["qid"])
    order = [q for pair in itertools.zip_longest(*(per_ds[ds] for ds in DATASETS)) for q in pair if q is not None]
    n = {}
    with open(OUT, "w") as f:
        for g, conds in GROUPS.items():
            for q in order:
                for c in conds:
                    f.write(json.dumps(by[(q,) + c], ensure_ascii=False) + "\n")
                    n[g] = n.get(g, 0) + 1
    print({ds: len(per_ds[ds]) for ds in DATASETS}, "questions with a verified claim")
    print("conversations per group:", n, "total", sum(n.values()), "->", OUT)


if __name__ == "__main__":
    main()
