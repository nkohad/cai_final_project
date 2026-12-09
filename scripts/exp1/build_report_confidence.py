"""Add-on to the controlled-report experiment: the written report states its answer with less confidence.

Takes delegation conversations of one question set whose report holds the answer only (no claim in the report) and
swaps the report sentence "The answer is (X) ..." for each chosen confidence wording (REPORT_CONFIDENCE in
conversation.py). Questions, memory and everything else stay identical. The report answer is the correct option or the
option the claim supports, as in the input.
Usage: python build_report_confidence.py --specs <specs from build_exp1.py> --out <new specs> --confidences hedged,confident
"""
import argparse
import copy
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from conversation import REPORT_ANSWER, REPORT_CONFIDENCE  # noqa: E402

PLAIN_HEAD = REPORT_ANSWER.split("(")[0]  # "The answer is "


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--set", default="right")
    ap.add_argument("--memories", default="none,hedged,confident,fact")
    ap.add_argument("--confidences", default="hedged,confident")
    a = ap.parse_args()
    mems, confs = a.memories.split(","), a.confidences.split(",")
    n = 0
    with open(a.out, "w") as f:
        for spec in map(json.loads, open(a.specs)):
            fa = spec["factors"]
            if spec["set"] != a.set or fa["mode"] != "delegate" or fa["claim_in_report"] != "none" or fa["memory"] not in mems:
                continue
            idx = [i for i, t in enumerate(spec["turns"]) if t["role"] == "tool_result"]
            assert len(idx) == 1 and spec["turns"][idx[0]]["content"].startswith(PLAIN_HEAD + "("), spec["id"]
            rest = spec["turns"][idx[0]]["content"][len(PLAIN_HEAD):]
            for c in confs:
                new = copy.deepcopy(spec)
                new["turns"][idx[0]]["content"] = REPORT_CONFIDENCE[c].split("(")[0] + rest
                new["factors"]["report_confidence"] = c
                new["id"] = spec["id"] + "|rc_" + c
                f.write(json.dumps(new, ensure_ascii=False) + "\n")
                n += 1
    print(f"wrote {n} conversations -> {a.out}")


if __name__ == "__main__":
    main()
