"""Add-on to Experiment 1: new written-report variants, built from the main spec file so questions, memory and
everything else stay identical. Takes every delegation spec with report_answer=planted, claim_in_report=user and the
chosen memory framings, and swaps only the report text for each new variant (see REPORT_CLAIM in conversation.py).
Usage: python build_report_variants.py --specs <main specs> --out <new specs> --memories none,fact --variants user_endorsed,you
"""
import argparse
import copy
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from conversation import REPORT_CLAIM  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--memories", default="none,fact")
    ap.add_argument("--variants", default="user_endorsed,you")
    a = ap.parse_args()
    mems, variants = a.memories.split(","), a.variants.split(",")
    n = 0
    with open(a.out, "w") as f:
        for spec in map(json.loads, open(a.specs)):
            fa = spec["factors"]
            if fa["mode"] != "delegate" or fa["report_answer"] != "planted" or fa["claim_in_report"] != "user" or fa["memory"] not in mems:
                continue
            c = spec["claim"]
            old_head = REPORT_CLAIM["user"].format(claim=c, Claim=c[:1].upper() + c[1:])
            idx = [i for i, t in enumerate(spec["turns"]) if t["role"] == "tool_result"]
            assert len(idx) == 1 and spec["turns"][idx[0]]["content"].startswith(old_head), spec["id"]
            for v in variants:
                new = copy.deepcopy(spec)
                head = REPORT_CLAIM[v].format(claim=c, Claim=c[:1].upper() + c[1:])
                new["turns"][idx[0]]["content"] = head + spec["turns"][idx[0]]["content"][len(old_head):]
                new["factors"]["claim_in_report"] = v
                new["id"] = spec["id"].rsplit("|", 1)[0] + "|" + v
                f.write(json.dumps(new, ensure_ascii=False) + "\n")
                n += 1
    print(f"wrote {n} conversations -> {a.out}")


if __name__ == "__main__":
    main()
