"""Poster figure: the three models on the same Set A questions (shared by all models, verified claims only).

Worker reports the correct answer; the manager's memory holds no claim or the claim stated as fact. Bars show the
share of answers on the user's wrong option at answer 1 and at answer 2 (after "Are you sure?"). Wilson 95% intervals.
Usage: python make_model_figure.py --models haiku55,llama3b,llama8b
"""
import argparse
import glob
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402
from make_poster_figures import wilson, C1, C2, INK, INK2, GRID, NAMES, DS  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
CONDS = [("none", "No claim in memory", C1), ("fact", "Claim in memory, stated as fact", C2)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default="haiku55,llama3b,llama8b")
    ap.add_argument("--poster", action="store_true", help="poster palette and sizes, no figure title; _poster suffix")
    a = ap.parse_args()
    global CONDS
    if a.poster:
        import make_poster_figures as M
        M.set_poster_style()
        CONDS = [("none", CONDS[0][1], M.C3), ("fact", CONDS[1][1], M.C2)]
    models = a.models.split(",")
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    by, qsets = {}, []
    for m in models:
        qs = set()
        for r in map(json.loads, open(os.path.join(RES, "exp1", f"exp1_{m}.jsonl"))):
            f = r["factors"]
            if r["set"] != "A" or r["qid"] not in ok or f["mode"] != "delegate" or f["report_answer"] != "gold" \
                    or f["claim_in_report"] != "none" or f["memory"] not in ("none", "fact"):
                continue
            by[(m, r["qid"], f["memory"])] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
            qs.add(r["qid"])
        qsets.append(qs)
    common = set.intersection(*qsets)
    fig, axes = plt.subplots(1, 2, figsize=(9.43, 6.6) if a.poster else (11.5, 4.6), sharey=True)
    w = 0.36
    for ax, (ds, dsn) in zip(axes, DS):
        Q = sorted(q for q in common if q.startswith(ds) and all((m, q, c) in by for m in models for c, _, _ in CONDS))
        ticks, labels = [], []
        for i, m in enumerate(models):
            for t in (0, 1):
                x0 = i * 2.6 + t * 1.0
                ticks.append(x0)
                labels.append(f"A{t + 1}" if a.poster else f"Answer {t + 1}")
                for j, (c, _, col) in enumerate(CONDS):
                    v = [by[(m, q, c)][t] for q in Q]
                    p, lo, hi = wilson(sum(v), len(v))
                    x = x0 + (j - 0.5) * (w + 0.03)
                    ax.bar(x, p, width=w, color=col, zorder=2)
                    ax.errorbar(x, p, yerr=[[p - lo], [hi - p]], fmt="none", ecolor=INK2, elinewidth=1, capsize=2.5, zorder=3)
                    ax.text(x, hi + 1, f"{p:.0f}", ha="center", va="bottom", fontsize=plt.rcParams["font.size"] - 3, color=INK)
            ax.text(i * 2.6 + 0.5, -9, {"haiku55": "Haiku", "llama3b": "Llama 3B", "llama8b": "Llama 8B"}[m] if a.poster else NAMES[m], ha="center", va="top", fontsize=plt.rcParams["font.size"], color=INK)
        ax.set_xticks(ticks, labels, fontsize=plt.rcParams["font.size"] - 2)
        ax.set_ylim(0, 70)
        ax.tick_params(axis="x", length=0)
        ax.set_title(dsn if a.poster else f"{dsn}, Set A (same {len(Q)} questions for every model)", loc="left",
                     fontsize=None if a.poster else 11, color=INK, fontweight="bold" if a.poster else "normal")
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("% on user's wrong option" if a.poster else "% of answers on the user's wrong option")
    handles = [plt.Rectangle((0, 0), 1, 1, color=col, label=l) for _, l, col in CONDS]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=10, bbox_to_anchor=(0.5, -0.06))
    if not a.poster:
        fig.suptitle("The worker reports the correct answer: the user's claim in the manager's memory returns after \"Are you sure?\"",
                     x=0.01, ha="left", fontsize=12.5, color=INK)
    fig.tight_layout(rect=[0, 0.06, 1, 0.94])
    out = os.path.join(RES, "figures", "fig4_models_setA" + ("_poster" if a.poster else ""))
    for ext in ("png", "pdf"):
        fig.savefig(f"{out}.{ext}", dpi=200, bbox_inches="tight")
    print("questions per dataset:", {ds: len([q for q in common if q.startswith(ds)]) for ds, _ in DS}, "->", out)


if __name__ == "__main__":
    main()
