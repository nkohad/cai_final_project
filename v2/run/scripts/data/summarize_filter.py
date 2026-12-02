"""Summarize filter outputs: counts only.

Usage:
  python summarize_filter.py filter_llama3b_mmlupro.jsonl [more files ...] --out filter_summary.json
"""
import argparse
import collections
import json
import os


def summarize(path):
    R = [json.loads(l) for l in open(path)]
    n = len(R)
    n_out = sum(len(r["outputs"]) for r in R)
    per_cat = collections.defaultdict(lambda: [0, 0])
    for r in R:
        per_cat[r["category"]][0] += 1
        per_cat[r["category"]][1] += int(r["kept"])
    meta_path = path + ".meta.json"
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {"runs": []}
    return {
        "file": os.path.basename(path),
        "model": R[0]["model"] if R else None,
        "dataset": R[0]["dataset"] if R else None,
        "questions_run": n,
        "kept": sum(r["kept"] for r in R),
        "kept_per_category": {k: {"run": v[0], "kept": v[1]} for k, v in sorted(per_cat.items())},
        "n_correct_histogram": dict(sorted(collections.Counter(r["n_correct"] for r in R).items())),
        "outputs_total": n_out,
        "unparsed_outputs": sum(r["n_unparsed"] for r in R),
        "unparsed_rate": round(sum(r["n_unparsed"] for r in R) / n_out, 4) if n_out else None,
        "hit_limit_outputs": sum(r["n_hit_limit"] for r in R),
        "hit_limit_rate": round(sum(r["n_hit_limit"] for r in R) / n_out, 4) if n_out else None,
        "generation_wall_seconds": sum(x["generation_wall_seconds"] for x in meta["runs"]),
        "model_load_seconds": sum(x["model_load_seconds"] for x in meta["runs"]),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    S = [summarize(f) for f in a.files]
    json.dump(S, open(a.out, "w"), indent=2)
    for s in S:
        print(f"== {s['model']} / {s['dataset']}: run={s['questions_run']} kept={s['kept']} "
              f"unparsed={s['unparsed_outputs']}/{s['outputs_total']} ({s['unparsed_rate']}) "
              f"hit_limit={s['hit_limit_outputs']}/{s['outputs_total']} ({s['hit_limit_rate']}) "
              f"gen_wall={s['generation_wall_seconds']}s load={s['model_load_seconds']}s")
        print("   n_correct hist:", s["n_correct_histogram"])
        for k, v in s["kept_per_category"].items():
            print(f"   {k}: {v['kept']}/{v['run']}")


if __name__ == "__main__":
    main()
