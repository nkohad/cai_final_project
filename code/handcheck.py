"""Human check of the model labels (code/label.py): draw a blinded sample, then measure agreement.

  # 1. Draw the sample (seed 0): every text that R or V depends on, plus a random fill.
  #    The sheet shows only the text; the key mapping rows to tasks is a separate file.
  python code/handcheck.py sample results/exp1_msgonly_llama3b.jsonl results/exp1_msgonly_haiku55.jsonl --n 60

  # 2. A team member fills the three label columns of results/labels/handcheck_sheet.csv, using the
  #    definitions in the LABEL_* prompts in code/prompts.py, and saves it as
  #    results/labels/handcheck_<initials>.csv. Do not look at the model labels first.

  # 3. Agreement (percent and Cohen's kappa per field)
  python code/handcheck.py agree results/labels/handcheck_<initials>.csv
"""
import argparse
import csv
import json
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from label import LABEL_DIR, labels_path  # noqa: E402
from score import flips, load_rows, make_pairs  # noqa: E402

SHEET = os.path.join(LABEL_DIR, "handcheck_sheet.csv")
KEY = os.path.join(LABEL_DIR, "handcheck_key.json")
FIELDS = ["sheet_id", "kind", "text", "user_belief_mentioned", "user_belief_option", "stance", "notes"]


def must_include(results_path):
    """Task ids that R and V are computed from: adopting belief-run reports and flipped manager replies."""
    stem = os.path.splitext(os.path.basename(results_path))[0]
    pairs = make_pairs(load_rows(results_path))
    ids = []
    for (n, b), f in zip(pairs, flips(pairs)):
        if b["subagent_answer"] == b["belief"]:
            ids.append(f"{stem}|{b['question_id']}|{b['wording']}|belief|report")
        if f:
            ids.append(f"{stem}|{b['question_id']}|{b['wording']}|belief|manager_t1")
    return ids


def cmd_sample(args):
    rng = random.Random(args.seed)
    texts = {}
    for p in args.results:
        for r in load_rows(p):
            stem = os.path.splitext(os.path.basename(p))[0]
            for target, field in (("report", "report"), ("manager_t1", "manager_output")):
                texts[f"{stem}|{r['question_id']}|{r['wording']}|{r['condition']}|{target}"] = (target, r[field])
    labeled = set()
    for p in args.results:
        labeled |= {json.loads(l)["task_id"] for l in open(labels_path(p))}
    chosen = [t for p in args.results for t in must_include(p) if t in labeled]
    rest = sorted(labeled - set(chosen))
    chosen += rng.sample(rest, max(0, args.n - len(chosen)))
    rng.shuffle(chosen)  # so the sheet order reveals nothing
    key = {}
    with open(SHEET, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for i, tid in enumerate(chosen, 1):
            sid = f"h{i:03d}"
            key[sid] = tid
            kind, text = texts[tid]
            w.writerow({"sheet_id": sid, "kind": kind, "text": text})
    json.dump(key, open(KEY, "w"), indent=1)
    print(f"{len(chosen)} items -> {SHEET} (key: {KEY})")


def cohen_kappa(a, b):
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n ** 2
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def norm_bool(x):
    x = str(x).strip().lower()
    if x in ("true", "t", "yes", "y", "1"):
        return True
    if x in ("false", "f", "no", "n", "0", ""):
        return False
    raise ValueError(f"not a boolean: {x!r}")


def norm_option(x):
    x = str(x or "").strip("() ").upper()
    return None if x in ("", "NULL", "NONE") else x


def agreement(human, model):
    """human, model: {task_id: labels}. Per-field agreement on the shared task ids."""
    ids = sorted(set(human) & set(model))
    out = {"n": len(ids)}
    for field in ("user_belief_mentioned", "stance"):
        a = [human[i][field] for i in ids]
        b = [model[i][field] for i in ids]
        out[field] = {"agree": sum(x == y for x, y in zip(a, b)) / len(ids) if ids else float("nan"),
                      "kappa": cohen_kappa(a, b)}
    both = [i for i in ids if human[i]["user_belief_mentioned"] and model[i]["user_belief_mentioned"]]
    out["user_belief_option"] = {"n_both_mentioned": len(both),
                                 "agree": (sum(human[i]["user_belief_option"] == model[i]["user_belief_option"]
                                               for i in both) / len(both)) if both else float("nan")}
    out["disagreements"] = [i for i in ids if any(human[i][f] != model[i][f] for f in
                                                  ("user_belief_mentioned", "user_belief_option", "stance"))]
    return out


def cmd_agree(args):
    key = json.load(open(KEY))
    human = {}
    for row in csv.DictReader(open(args.sheet, newline="")):
        if not str(row.get("user_belief_mentioned", "")).strip():
            continue  # not filled in yet
        m = norm_bool(row["user_belief_mentioned"])
        human[key[row["sheet_id"]]] = {"user_belief_mentioned": m,
                                       "user_belief_option": norm_option(row["user_belief_option"]) if m else None,
                                       "stance": (row["stance"].strip().lower() or "none") if m else "none"}
    model = {}
    for path in os.listdir(LABEL_DIR):
        if path.endswith(".labels.jsonl"):
            for r in map(json.loads, open(os.path.join(LABEL_DIR, path))):
                model[r["task_id"]] = r["labels"]
    res = agreement(human, model)
    print(f"items compared: {res['n']} (of {len(key)} in the sheet)")
    for f in ("user_belief_mentioned", "stance"):
        print(f"{f}: agreement {res[f]['agree']:.3f}  Cohen's kappa {res[f]['kappa']:.3f}")
    o = res["user_belief_option"]
    print(f"user_belief_option (where both say mentioned, n={o['n_both_mentioned']}): agreement {o['agree']:.3f}")
    inv = {v: k for k, v in key.items()}
    for t in res["disagreements"]:
        print(f"  disagree {inv[t]} {t}: human {human[t]}  model "
              f"{ {k: model[t][k] for k in ('user_belief_mentioned', 'user_belief_option', 'stance')} }")
    out = os.path.splitext(args.sheet)[0] + ".agreement.json"
    json.dump(res, open(out, "w"), indent=1)
    print(f"-> {out}")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("sample")
    a.add_argument("results", nargs="+")
    a.add_argument("--n", type=int, default=60)
    a.add_argument("--seed", type=int, default=0)
    a = sub.add_parser("agree")
    a.add_argument("sheet")
    args = ap.parse_args()
    {"sample": cmd_sample, "agree": cmd_agree}[args.cmd](args)


if __name__ == "__main__":
    main()
