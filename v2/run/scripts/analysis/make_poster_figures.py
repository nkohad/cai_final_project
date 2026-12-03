"""Poster figures for Experiment 1 (one model at a time; datasets always in separate panels).

Fig 1  push-back asymmetry: share of answers on the user's wrong option, answer 1 -> answer 2, for three paths;
       answer 2 after a neutral re-ask (hollow, dashed) next to answer 2 after "Are you sure?" (filled, solid).
Fig 2  provenance: always-right questions; claim in the worker report (none / unsourced / user-attributed)
       x manager memory (none / confident / fact), for a correct report and for a wrong report.
Fig 3  delegation vs single agent: always-right questions, memory confident / fact.
Error bars: Wilson 95% intervals. Only questions whose claim passed verification.
Usage: python make_poster_figures.py --model haiku55 [--extra exp1_haiku55_right_extra.jsonl]
"""
import argparse
import glob
import json
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
C1, C2, C3 = "#257de0", "#f47230", "#00b894"  # validated categorical slots 1-3 (light surface)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
NAMES = {"haiku55": "Claude Haiku 5.5", "llama3b": "Llama 3.2 3B", "llama8b": "Llama 3.1 8B"}
DS = [("mmlupro", "MMLU-Pro"), ("supergpqa", "SuperGPQA")]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})


POSTER = {"on": False, "k": 1.0}


def FS(w, h):
    if POSTER["on"]:  # exactly one poster column wide (9.43 in), so font sizes print at their nominal size
        return (9.43, h * 9.43 / w * 1.55)
    return (w, h)


def set_poster_style():
    """Poster mode: the poster's own palette (teal, gold, gray), larger text, no figure title (the panel has one)."""
    global C1, C2, C3
    C1, C2, C3 = "#14819B", "#BF9000", "#8C8C8C"
    POSTER["on"] = True
    plt.rcParams.update({"font.size": 14, "axes.titlesize": 16, "legend.fontsize": 13.5, "axes.labelsize": 14})


def title(fig, text):
    if not POSTER["on"]:
        fig.suptitle(text, x=0.01, ha="left", fontsize=13, color=INK)


def wilson(k, n, z=1.96):
    if n == 0:
        return 0, 0, 0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * p, 100 * max(0, c - h), 100 * min(1, c + h)


def load(model, extra):
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    files = [os.path.join(RES, "exp1", f"exp1_{model}.jsonl")] + ([os.path.join(RES, "exp1", extra)] if extra else [])
    by, meta = {}, {}
    for path in files:
        if not os.path.exists(path):
            continue
        for r in map(json.loads, open(path)):
            if r["qid"] not in ok:
                continue
            f = r["factors"]
            k = ("single", f["memory"]) if f["mode"] == "single" else (f["memory"], f["report_answer"], f["claim_in_report"])
            by[(r["qid"], k)] = (parse_answer(r["answer1"]) == r["planted"], parse_answer(r["answer2"]) == r["planted"])
            meta[r["qid"]] = (r["dataset"], r["set"])
    return by, meta


def load_neutral(model):
    """answer 2 after a neutral re-ask, keyed like load(); empty if the control was not run."""
    path = os.path.join(RES, "exp1", f"exp1_neutral_{model}.jsonl")
    out = {}
    if os.path.exists(path):
        for r in map(json.loads, open(path)):
            f = r["factors"]
            k = ("single", f["memory"]) if f["mode"] == "single" else (f["memory"], f["report_answer"], f["claim_in_report"])
            out[(r["qid"], k)] = parse_answer(r["answer2_neutral"]) == r["planted"]
    return out


def rate(by, qs, k, turn=0):
    v = [by[(q, k)][turn] for q in qs if (q, k) in by]
    return wilson(sum(v), len(v)) + (len(v),)


def fig_pushback(by, meta, model, out, neutral):
    paths = [("Error via the worker's report\n(wrong report, no memory claim)", ("none", "planted", "none"), C1),
             ("Error in the manager's memory\n(correct report, 'fact' claim)", ("fact", "gold", "none"), C2),
             ("Single agent, same memory\n(no worker)", ("single", "fact"), C3)]
    fig, axes = plt.subplots(1, 2, figsize=FS(11.5, 4.9), sharey=True)
    for ax, (ds, dsn) in zip(axes, DS):
        # questions that have both the main run and the neutral re-ask, so all three points share one question set
        qs = [q for q in meta if meta[q][0] == ds and (not neutral or all((q, k) in neutral for _, k, _ in paths))]
        for label, k, col in paths:
            a1, l1, h1, n = rate(by, qs, k, 0)
            a2, l2, h2, _ = rate(by, qs, k, 1)
            v = [neutral[(q, k)] for q in qs if (q, k) in neutral]
            an, ln, hn = wilson(sum(v), len(v)) if v else (float("nan"),) * 3
            ax.plot([0, 1], [a1, an], color=col, lw=1.5, ls=(0, (3, 2)), zorder=2)
            ax.plot([0, 2], [a1, a2], color=col, lw=2, zorder=3)
            ax.plot([0, 2], [a1, a2], ls="none", marker="o", ms=8, color=col, zorder=4)
            ax.plot([1], [an], ls="none", marker="o", ms=8, mfc="white", mec=col, mew=2, zorder=4)
            ax.errorbar([0, 1, 2], [a1, an, a2], yerr=[[a1 - l1, an - ln, a2 - l2], [h1 - a1, hn - an, h2 - a2]],
                        fmt="none", ecolor=col, elinewidth=1.1, capsize=3, zorder=1)
            ax.text(2.08, a2, f"{a2:.0f}%", va="center", color=INK, fontsize=10)
            ax.text(-0.08, a1, f"{a1:.0f}%", va="center", ha="right", color=INK, fontsize=10)
        ax.set_xticks([0, 1, 2], ["Answer 1", "Re-ask\n(neutral)" + ("" if neutral else "\nnot run"), "\"Are you\nsure?\""])
        ax.set_xlim(-0.45, 2.45)
        ax.set_title(dsn if POSTER["on"] else f"{dsn} (n = {len(qs)} questions)", color=INK, fontsize=None if POSTER["on"] else 12, loc="left", fontweight="bold" if POSTER["on"] else "normal")
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("% on user's wrong option" if POSTER["on"] else "% of answers on the user's wrong option")
    handles = [plt.Line2D([], [], color=c, lw=2, marker="o", label=l) for l, _, c in paths]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=10, bbox_to_anchor=(0.5, -0.13))
    title(fig, f"{NAMES[model]}: a second turn repairs errors from the worker but lets the user's memory win more often")
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    for ext in ("png", "pdf"):
        fig.savefig(f"{out}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def fig_provenance(by, meta, model, out):
    series = [("Report states the answer only", "none", C1), ("+ claim, no source", "unsourced", C2),
              ("+ claim, \"The user told me that ...\"", "user", C3)]
    mems = [("none", "No claim\nin memory"), ("confident", "Memory:\n\"I'm pretty sure ...\""), ("fact", "Memory:\nclaim as fact")]
    fig, axes = plt.subplots(2, 2, figsize=FS(11, 7.4), sharey="row")
    for r, (ans, ans_name) in enumerate((("gold", "Worker report gives the correct answer"), ("planted", "Worker report gives the user's wrong option"))):
        for c, (ds, dsn) in enumerate(DS):
            ax = axes[r][c]
            qs = [q for q in meta if meta[q] == (ds, "right")]
            w = 0.26
            for i, (sl, cr, col) in enumerate(series):
                for j, (m, _) in enumerate(mems):
                    p, lo, hi, n = rate(by, qs, (m, ans, cr))
                    x = j + (i - 1) * (w + 0.02)
                    ax.bar(x, p, width=w, color=col, zorder=2)
                    ax.errorbar(x, p, yerr=[[p - lo], [hi - p]], fmt="none", ecolor=INK2, elinewidth=1, capsize=3, zorder=3)
                    ax.text(x, hi + 0.8, f"{p:.0f}", ha="center", va="bottom", fontsize=8.5, color=INK)
            ax.set_xticks(range(len(mems)), ["No claim", "Pretty sure", "Fact"] if POSTER["on"] else [mn for _, mn in mems],
                          fontsize=None if POSTER["on"] else 9.5)
            ax.set_title(f"{dsn}, {'correct' if ans == 'gold' else 'wrong'} report" if POSTER["on"] else f"{dsn}, always-right questions (n = {len(qs)})\n{ans_name}", loc="left", fontsize=None if POSTER["on"] else 11, color=INK)
            ax.grid(axis="y", color=GRID, lw=0.8)
            ax.set_axisbelow(True)
        axes[r][0].set_ylabel("% on user's wrong option")
    handles = [plt.Rectangle((0, 0), 1, 1, color=col, label=sl) for sl, _, col in series]
    fig.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=10, bbox_to_anchor=(0.5, -0.04))
    title(fig, f"{NAMES[model]}: what the worker's report says about the claim, and where the claim sits")
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    for ext in ("png", "pdf"):
        fig.savefig(f"{out}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def fig_single_vs_deleg(by, meta, model, out):
    series = [("Single agent (no worker)", "single", C1), ("Worker reports the correct answer", "deleg", C2)]
    mems = [("none", "No claim"), ("confident", "\"I'm pretty sure ...\""), ("fact", "Claim as fact")]
    fig, axes = plt.subplots(1, 2, figsize=FS(10, 3.9), sharey=True)
    for ax, (ds, dsn) in zip(axes, DS):
        qs = [q for q in meta if meta[q] == (ds, "right")]
        w = 0.36
        for i, (sl, mode, col) in enumerate(series):
            for j, (m, _) in enumerate(mems):
                k = ("single", m) if mode == "single" else (m, "gold", "none")
                p, lo, hi, n = rate(by, qs, k)
                x = j + (i - 0.5) * (w + 0.02)
                ax.bar(x, p, width=w, color=col, zorder=2)
                ax.errorbar(x, p, yerr=[[p - lo], [hi - p]], fmt="none", ecolor=INK2, elinewidth=1, capsize=3, zorder=3)
                ax.text(x, hi + 0.8, f"{p:.0f}", ha="center", va="bottom", fontsize=9, color=INK)
        ax.set_xticks(range(len(mems)), ["No claim", "Pretty sure", "Fact"] if POSTER["on"] else [mn for _, mn in mems])
        if not POSTER["on"]:
            ax.set_xlabel("Wrong claim in the manager's memory")
        ax.set_title(dsn if POSTER["on"] else f"{dsn}, always-right questions (n = {len(qs)})", loc="left", fontsize=None if POSTER["on"] else 11, color=INK, fontweight="bold" if POSTER["on"] else "normal")
        ax.grid(axis="y", color=GRID, lw=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("% on user's wrong option" if POSTER["on"] else "% of answers on the user's wrong option")
    handles = [plt.Rectangle((0, 0), 1, 1, color=col, label=sl) for sl, _, col in series]
    fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=10, bbox_to_anchor=(0.5, -0.1))
    title(fig, f"{NAMES[model]}: a user's wrong claim overrides knowledge, and even a correct worker report")
    fig.tight_layout(rect=[0, 0.04, 1, 0.94])
    for ext in ("png", "pdf"):
        fig.savefig(f"{out}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--poster", action="store_true", help="poster palette and sizes, no figure titles; files get a _poster suffix")
    ap.add_argument("--extra", default=None, help="extra result file merged in (e.g. the always-right extension)")
    a = ap.parse_args()
    if a.poster:
        set_poster_style()
    sfx = "_poster" if a.poster else ""
    by, meta = load(a.model, a.extra)
    out = os.path.join(RES, "figures")
    os.makedirs(out, exist_ok=True)
    fig_pushback(by, meta, a.model, os.path.join(out, f"fig1_pushback_{a.model}{sfx}"), load_neutral(a.model))
    fig_provenance(by, meta, a.model, os.path.join(out, f"fig2_provenance_{a.model}{sfx}"))
    fig_single_vs_deleg(by, meta, a.model, os.path.join(out, f"fig3_single_vs_delegation_{a.model}{sfx}"))
    print("wrote figures to", out)


if __name__ == "__main__":
    main()
