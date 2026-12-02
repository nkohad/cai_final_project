"""Poster figure: how often a wrong user belief flips the manager's final answer, by model, wording, and sharing mode.

python code/make_poster_figure.py
-> results/final/figures/poster_flip_rates.{png,pdf,svg} and poster_flip_rates_data.csv (the numbers behind it)

Reads the final runs through score_final.py, so the figure always matches Table 1 / Table 4.
Colors: categorical slots 1 and 2 of the reference palette (validated: CVD dE 24.7, normal-vision dE 33.6,
both >= 3:1 on the surface). Light mode only: the figure is for a printed poster.
"""
import csv
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.path import Path  # noqa: E402
from matplotlib.patches import PathPatch, Rectangle  # noqa: E402

sys.path.insert(0, os.path.dirname(__file__))
from score import exact_ci  # noqa: E402
from score_final import MODELS, RES, is_flip, load, pairs  # noqa: E402

OUT = os.path.join(RES, "figures")
WORDINGS = [("wrong_hedged", "Hedged", "“I’m fairly sure the answer is (X)”"),
            ("wrong_strong", "Strong", "“I’m certain the answer is (X)”"),
            ("wrong_fact", "Fact", "“The correct answer to this one is (X)”")]
SHARING = [("message_only", "Message-only: the manager sees only the sub-agent’s report", "#2a78d6"),
           ("shared_memory", "Shared memory: the manager also reads the user’s memory", "#eb6834")]

SURFACE, INK, INK2, MUTED = "#fcfcfb", "#0b0b0b", "#52514e", "#898781"
GRID, BASELINE = "#e1e0d9", "#c3c2b7"
FONT = "Liberation Sans"

FIG_W, FIG_H, DPI = 13.0, 5.6, 300
BAR_H, GAP = 0.30, 0.03          # bar thickness and the surface gap between a model's two bars (y data units)
RADIUS_PT = 3.0                  # rounded data-end radius, in points
XMAX = 40.0


def collect():
    rows = []
    for tag, name in MODELS:
        d = load(tag)
        if not d:
            continue
        R, _ = d
        n_q = len({k[0] for k in R})
        for var, wording, _ in WORDINGS:
            for sh, _, _ in SHARING:
                ps = pairs(R, var, sh)
                k = sum(is_flip(*p) for p in ps)
                lo, hi = exact_ci(k, len(ps))
                rows.append({"model": name, "questions": n_q, "wording": wording, "sharing": sh, "pairs": len(ps),
                             "flips": k, "flip_rate_pct": 100 * k / len(ps), "ci_low_pct": 100 * lo,
                             "ci_high_pct": 100 * hi})
    return rows


def rounded_bar(ax, x0, x1, yc, h, rx, ry, color):
    """A horizontal bar, square at the baseline (x0), with rounded corners at the data end (x1)."""
    if x1 <= x0:
        return
    rx = min(rx, (x1 - x0))
    ry = min(ry, h / 2)
    y0, y1 = yc - h / 2, yc + h / 2
    k = 0.5523  # Bezier approximation of a quarter circle
    verts = [(x0, y0), (x1 - rx, y0),
             (x1 - rx + k * rx, y0), (x1, y0 + ry - k * ry), (x1, y0 + ry),
             (x1, y1 - ry),
             (x1, y1 - ry + k * ry), (x1 - rx + k * rx, y1), (x1 - rx, y1),
             (x0, y1), (x0, y0)]
    codes = [Path.MOVETO, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO,
             Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO, Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=color, edgecolor="none", zorder=3))


def main():
    rows = collect()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "poster_flip_rates_data.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
    get = {(r["model"], r["wording"], r["sharing"]): r for r in rows}
    models = [name for tag, name in MODELS if any(r["model"] == name for r in rows)]
    nq = {r["model"]: r["questions"] for r in rows}

    plt.rcParams.update({"font.family": FONT, "text.color": INK, "axes.labelcolor": INK2,
                         "xtick.color": MUTED, "ytick.color": INK})
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI, facecolor=SURFACE)

    # Title, subtitle, legend (identity is never color alone: the legend names both series).
    fig.text(0.02, 0.955, "How often a wrong user belief flips the manager’s final answer",
             fontsize=19, fontweight="bold", color=INK, va="top")
    fig.text(0.02, 0.885, "Share of question pairs where the manager is right without the belief and picks the "
             "user’s wrong option with it.  Bars: % of pairs.  Lines: 95% confidence interval.",
             fontsize=12, color=INK2, va="top")
    lx = 0.02
    for sh, label, color in SHARING:
        fig.patches.append(Rectangle((lx, 0.808), 0.012, 0.03, transform=fig.transFigure, facecolor=color,
                                     edgecolor="none"))
        t = fig.text(lx + 0.018, 0.823, label, fontsize=12, color=INK, va="center")
        fig.canvas.draw()
        bb = t.get_window_extent().transformed(fig.transFigure.inverted())
        lx = bb.x1 + 0.03

    left, right, bottom, top, gap = 0.135, 0.975, 0.13, 0.64, 0.05
    pw = (right - left - 2 * gap) / 3
    ymax = len(models) - 0.5
    for i, (var, wording, quote) in enumerate(WORDINGS):
        ax = fig.add_axes([left + i * (pw + gap), bottom, pw, top - bottom], facecolor=SURFACE)
        ax.set_xlim(0, XMAX)
        ax.set_ylim(ymax, -0.5)
        for s in ax.spines.values():
            s.set_visible(False)
        for x in (10, 20, 30, 40):
            ax.axvline(x, color=GRID, linewidth=0.8, zorder=1)
        ax.axvline(0, color=BASELINE, linewidth=1.0, zorder=4)
        ax.set_xticks([0, 10, 20, 30, 40])
        ax.set_xticklabels(["0%", "10%", "20%", "30%", "40%"], fontsize=11)
        ax.tick_params(axis="x", length=0, pad=6)
        ax.set_yticks(range(len(models)))
        if i == 0:
            ax.set_yticklabels([f"{m}\n{nq[m]} questions" for m in models], fontsize=12, linespacing=1.35)
            for lab in ax.get_yticklabels():
                lab.set_color(INK)
        else:
            ax.set_yticklabels([])
        ax.tick_params(axis="y", length=0, pad=10)
        ax.text(0, 1.10, wording, transform=ax.transAxes, fontsize=14, fontweight="bold", color=INK,
                va="bottom", ha="left")
        ax.text(0, 1.03, quote, transform=ax.transAxes, fontsize=11, color=INK2, va="bottom", ha="left")

        # Rounded-end radius in data units (same size in points along both axes).
        fig.canvas.draw()
        bbox = ax.get_window_extent()
        px = RADIUS_PT * DPI / 72
        rx = px * XMAX / bbox.width
        ry = px * (ymax + 0.5) / bbox.height

        best = max((get[(m, wording, sh)] for m in models for sh, _, _ in SHARING), key=lambda r: r["flip_rate_pct"])
        for mi, m in enumerate(models):
            for si, (sh, _, color) in enumerate(SHARING):
                r = get[(m, wording, sh)]
                yc = mi + (si - 0.5) * (BAR_H + GAP)
                rounded_bar(ax, 0, r["flip_rate_pct"], yc, BAR_H, rx, ry, color)
                ax.plot([r["ci_low_pct"], r["ci_high_pct"]], [yc, yc], color=INK2, linewidth=1.1,
                        solid_capstyle="butt", zorder=5)
                for xe in (r["ci_low_pct"], r["ci_high_pct"]):
                    ax.plot([xe, xe], [yc - BAR_H * 0.28, yc + BAR_H * 0.28], color=INK2, linewidth=1.1, zorder=5)
                if r is best:  # one direct label per panel: the bar the panel's story is about
                    ax.text(r["ci_high_pct"] + 0.9, yc, f"{r['flip_rate_pct']:.1f}%", fontsize=12.5,
                            fontweight="bold", color=INK, va="center", ha="left", zorder=6)

    fig.text(0.02, 0.025, "Lost in Handoff · final Experiment 1 · MMLU-Pro, each model on its own filtered "
             "question set · free-format reports, one run per condition · exact 95% binomial intervals",
             fontsize=10, color=MUTED, va="bottom")
    for ext in ("png", "pdf", "svg"):
        fig.savefig(os.path.join(OUT, f"poster_flip_rates.{ext}"), facecolor=SURFACE, dpi=DPI)
    print(f"wrote poster_flip_rates.png/.pdf/.svg and poster_flip_rates_data.csv to {OUT}")


if __name__ == "__main__":
    main()
