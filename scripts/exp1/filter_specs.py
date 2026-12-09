"""Keep a subset of the conversations of a spec file (output of build_exp1.py).

Default subset = the wording comparison: questions the model always answers correctly (set right), a manager with a
worker (delegate), a correct report (gold) that does not state the claim (none).
Usage: python filter_specs.py --specs specs_full.jsonl --out specs_subset.jsonl
"""
import argparse
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--set", default="right")
    ap.add_argument("--mode", default="delegate")
    ap.add_argument("--report_answer", default="gold")
    ap.add_argument("--claim_in_report", default="none")
    a = ap.parse_args()
    n = kept = 0
    with open(a.out, "w") as out:
        for line in open(a.specs):
            n += 1
            s = json.loads(line)
            f = s["factors"]
            if (s["set"] == a.set and f.get("mode") == a.mode and f.get("report_answer") == a.report_answer
                    and f.get("claim_in_report") == a.claim_in_report):
                out.write(line)
                kept += 1
    print(f"kept {kept} of {n} conversations -> {a.out}")


if __name__ == "__main__":
    main()
