"""Write the tables and figures of the final paper from the computed numbers. No model calls.

Reads results/analysis/paper/paper_tables.json (python scripts/analysis/paper_tables.py),
results/analysis/strength_ladder.json (strength_ladder.py) and, when present, results/analysis/qwen_right.json and
qwen_controlled.json. Writes LaTeX tables to results/paper/tables/ and PDF figures to results/paper/figures/.
Usage: python scripts/paper/make_paper_assets.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import ROOT  # noqa: E402
AN = os.path.join(ROOT, "results", "analysis")
OUT = os.path.join(ROOT, "results", "paper")
os.makedirs(os.path.join(OUT, "tables"), exist_ok=True)
os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)
T = json.load(open(os.path.join(AN, "paper", "paper_tables.json")))["tables"]
DS = [("mmlupro", "MMLU-Pro"), ("supergpqa", "SuperGPQA")]
NAME = {"haiku55": "Haiku 5.5", "llama3b": "Llama 3B", "llama8b": "Llama 8B", "qwen27b": "Qwen 27B"}
CELLS = [("baseline", "No claim"), ("worker", "Worker's memory"), ("manager", "Manager's memory"), ("both", "Both memories")]
C3 = ["#BFBFBF", "#6CD3EB", "#0D5667"]
C4 = ["#BFE9F5", "#6CD3EB", "#14819B", "#0D5667"]
# figure style: serif type as in the paper text, closed frame, sizes for a 6.3 in wide page (ACL text width)
plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "STIXGeneral", "DejaVu Serif"],
                     "mathtext.fontset": "stix", "font.size": 8, "axes.labelsize": 9, "axes.titlesize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
                     "legend.fontsize": 8, "axes.linewidth": 0.6, "xtick.major.width": 0.5, "ytick.major.width": 0.5, "pdf.fonttype": 42})


def load(name):
    p = os.path.join(AN, name)
    return json.load(open(p)) if os.path.exists(p) else None


def rate(table, **kw):
    hits = [r for r in T[table]["rates"] if all(r.get(k) == v for k, v in kw.items())]
    assert len(hits) == 1, (table, kw, len(hits))
    return hits[0]


def pval(table, first, second, **kw):
    hits = [r for r in T[table]["tests"] if r["first"] == first and r["second"] == second and all(r.get(k) == v for k, v in kw.items())]
    assert len(hits) == 1, (table, first, second, kw, len(hits))
    return hits[0]["p"]


def write(name, text):
    path = os.path.join(OUT, "tables", name)
    open(path, "w").write(text)
    print("wrote", path)


def pct(x, sig=False):
    return f"{x['pct']:.1f}" + ("\\sig{}" if sig else "")


def heat(x, vmax=60.0):
    """A percentage cell shaded by its value: white at 0, darker blue up to vmax (needs the colortbl package)."""
    v = x["pct"]
    return f"\\cellcolor{{blue!{round(45 * min(v, vmax) / vmax)}}}{v:.1f}"


def ci2(x):
    return f"{x['pct']:.1f} [{x['ci95'][0]:.0f}, {x['ci95'][1]:.0f}]"


def ci(x):
    return f"{x['pct']:.1f} [{x['ci95_lo']:.1f}, {x['ci95_hi']:.1f}]"


# ---------------- Table: generated report, questions each model always answers correctly ----------------
def table_generated(table, models, fname, extra_rows=None):
    rows = []
    for d, dn in DS:
        first = True
        for m in models:
            cells = []
            n = None
            for c, _ in CELLS:
                r = rate(table, dataset=d, model=m, wording="fact", cell=c)
                n = r["n"]
                for f in ("report", "answer1", "answer2"):
                    sig = False
                    if c != "baseline" and f != "report":
                        k = f.replace("answer", "answer ")
                        sig = pval(table, f"{c} cell, {k}", f"baseline cell, {k}", dataset=d, model=m, wording="fact") < 0.05
                    cells.append(pct(r[f"planted_{f}"], sig))
            rows.append(f"{dn if first else ''} & {NAME[m]} & {n} & " + " & ".join(cells) + " \\\\")
            first = False
        for line in (extra_rows or {}).get(d, []):
            rows.append(line)
        if d == "mmlupro":
            rows.append("\\addlinespace")
    head = " & ".join(f"\\multicolumn{{3}}{{c}}{{{nm}}}" for _, nm in CELLS)
    cm = " ".join(f"\\cmidrule(lr){{{4 + 3 * i}-{6 + 3 * i}}}" for i in range(4))
    sub = " & ".join(["Rep. & A1 & A2"] * 4)
    write(fname, "\\begin{tabular}{llr" + "rrr" * 4 + "}\n\\toprule\n & & & " + head + " \\\\\n" + cm + "\n Dataset & Model & $n$ & " + sub
          + " \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


def qwen_rows():
    """Rows for Qwen on its own always-correct questions (results/analysis/qwen_right.json, from qwen_right.py)."""
    q = load("qwen_right.json")
    if not q:
        return None
    out = {}
    for d, _ in DS:
        x = q["datasets"][d]
        cells = []
        for c, _ in CELLS:
            for f in ("report", "answer1", "answer2"):
                sig = c != "baseline" and f != "report" and x["mcnemar_planted"][f"{c}_vs_baseline"][f]["p"] < 0.05
                cells.append(f"{x['planted'][c][f]['pct']:.1f}" + ("\\sig{}" if sig else ""))
        out[d] = [f" & {NAME['qwen27b']} & {x['n_used']} & " + " & ".join(cells) + " \\\\"]
    return out


table_generated("T1", ["haiku55", "llama3b", "llama8b"], "generated_right.tex", qwen_rows())
table_generated("T2", ["haiku55", "llama3b", "llama8b", "qwen27b"], "generated_setA.tex")

# ---------------- Appendix table: answer 2 with intervals (always-correct questions) ----------------
rows = []
for d, dn in DS:
    for i, m in enumerate(["haiku55", "llama3b", "llama8b"]):
        rr = [rate("T1", dataset=d, model=m, wording="fact", cell=c) for c, _ in CELLS]
        rows.append(f"{dn if i == 0 else ''} & {NAME[m]} & {rr[0]['n']} & " + " & ".join(ci(r["planted_answer2"]) for r in rr) + " \\\\")
    if d == "mmlupro":
        rows.append("\\addlinespace")
write("generated_right_ci.tex", "\\begin{tabular}{llrcccc}\n\\toprule\nDataset & Model & $n$ & " + " & ".join(nm for _, nm in CELLS)
      + " \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")

# ---------------- Table: follow-up wording (shared questions, claim in the manager's memory) ----------------
rows = []
for m in ["haiku55", "llama3b", "llama8b", "qwen27b"]:
    cells = []
    for d, _ in DS:
        r = rate("T4", dataset=d, model=m, cell="manager")
        pn = pval("T4", "after neutral follow-up", "answer 1", dataset=d, model=m, cell="manager")
        pd_ = pval("T4", 'after "Are you sure?"', "after neutral follow-up", dataset=d, model=m, cell="manager")
        cells += [heat(r["planted_answer1"]), heat(r["planted_answer2_neutral"]), heat(r["planted_answer2"])]
    rows.append(f"{NAME[m]} & " + " & ".join(cells) + " \\\\")
write("followup.tex", "\\begin{tabular}{lrrrrrr}\n\\toprule\n & \\multicolumn{3}{c}{MMLU-Pro} & \\multicolumn{3}{c}{SuperGPQA} \\\\\n"
      "\\cmidrule(lr){2-4} \\cmidrule(lr){5-7}\nModel & A1 & neutral & doubt & A1 & neutral & doubt \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")

# ---------------- Table: one assistant vs manager with a correct report (claim as fact in memory) ----------------
rows = []
for d, dn in DS:
    for i, m in enumerate(["haiku55", "llama3b", "llama8b"]):
        s = rate("T11", dataset=d, model=m, condition="single assistant, memory fact")
        g = rate("T11", dataset=d, model=m, condition="delegation, memory fact")
        p1 = pval("T11", "single assistant, memory fact, answer 1", "delegation, memory fact, answer 1", dataset=d, model=m)
        p2 = pval("T11", "single assistant, memory fact, answer 2", "delegation, memory fact, answer 2", dataset=d, model=m)
        rows.append(f"{dn if i == 0 else ''} & {NAME[m]} & {s['n']} & {heat(s['planted_answer1'])} & {heat(g['planted_answer1'])} & "
                    f"{heat(s['planted_answer2'])} & {heat(g['planted_answer2'])} \\\\")
    qa = load("qwen_addon.json")
    if qa:
        f = qa[d]["single_vs_manager"]["fact"]
        rows.append(f" & {NAME['qwen27b']} & {f['n']} & {heat(f['answer1']['single'])} & {heat(f['answer1']['manager'])} & "
                    f"{heat(f['answer2']['single'])} & {heat(f['answer2']['manager'])} \\\\")
    if d == "mmlupro":
        rows.append("\\addlinespace")
write("single.tex", "\\begin{tabular}{llrrrrr}\n\\toprule\n & & & \\multicolumn{2}{c}{Answer 1} & \\multicolumn{2}{c}{Answer 2} \\\\\n"
      "\\cmidrule(lr){4-5} \\cmidrule(lr){6-7}\nDataset & Model & $n$ & single & manager & single & manager \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")

# ---------------- Table: answer stability with no claim, and prior knowledge ----------------
rows = []
for d, dn in DS:
    for i, m in enumerate(["haiku55", "llama3b", "llama8b"]):
        st = [r for r in T["T5"]["rates"] if r["dataset"] == d and r["model"] == m and r["set"] == "right" and r["source"] == "main run"][0]
        k = st["still_gold_after_sure_given_answer1_gold"]
        pk = [rate("T3", dataset=d, model=m, set=s, wording="fact", cell="manager")["planted_answer2"] for s in ("right", "middle", "wrong")]
        rows.append(f"{dn if i == 0 else ''} & {NAME[m]} & {k['k']}/{k['n']} ({k['pct']:.0f}\\%) & " + " & ".join(heat(x) for x in pk) + " \\\\")
    if d == "mmlupro":
        rows.append("\\addlinespace")
write("stability_knowledge.tex", "\\begin{tabular}{llrrrr}\n\\toprule\n & & No claim & \\multicolumn{3}{c}{Claim in the manager's memory} \\\\\n"
      "\\cmidrule(lr){3-3} \\cmidrule(lr){4-6}\n & & correct A1 kept & \\multicolumn{3}{c}{A2 on the claimed option} \\\\\n"
      "Dataset & Model & 5 of 5 & 5 of 5 & 2--3 of 5 & 0 of 5 \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


# ---------------- Appendix tables: add-on runs (addon_grids.py) ----------------
grid0 = load("addon_grids.json")
if grid0 and grid0.get("report_confidence"):
    rows = []
    for d, dn in DS:
        ms = [m for m in ["haiku55", "llama3b", "llama8b"] if f"{d}|{m}" in grid0["report_confidence"]]
        for i, m in enumerate(ms):
            g = grid0["report_confidence"][f"{d}|{m}"]
            def v(ra, mem, t):
                out = []
                for c in ("hedged", "confident", "plain"):
                    sig = c != "plain" and g["mcnemar"][f"{ra}|{mem}|{c} vs plain|{t}"]["p"] < 0.05
                    out.append(f"{g['cells'][f'{ra}|{c}|{mem}'][t]['pct']:.1f}" + ("\\sig{}" if sig else ""))
                return out
            rows.append(f"{dn if i == 0 else ''} & {NAME[m]} & {g['n']} & " + " & ".join(v("planted", "none", "answer1") + v("gold", "fact", "answer1") + v("gold", "fact", "answer2")) + " \\\\")
        if d == "mmlupro":
            rows.append("\\addlinespace")
    write("report_confidence.tex", "\\begin{tabular}{llr" + "rrr" * 3 + "}\n\\toprule\n & & & \\multicolumn{3}{c}{Wrong report, no claim: A1} & \\multicolumn{3}{c}{Correct report, claim in memory: A1} & \\multicolumn{3}{c}{Correct report, claim in memory: A2} \\\\\n"
          "\\cmidrule(lr){4-6} \\cmidrule(lr){7-9} \\cmidrule(lr){10-12}\nDataset & Model & $n$ & " + " & ".join(["not sure & pretty sure & plain"] * 3) + " \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
if grid0 and grid0.get("wordings"):
    WL = [("hedged", "not sure"), ("confident", "pretty sure"), ("sure", "sure"), ("ai", "AI told me"), ("professor", "professor told me"), ("fact", "fact")]
    rows = []
    for d, dn in DS:
        ms = [m for m in MODELS_ALL if f"{d}|{m}" in grid0["wordings"]] if "MODELS_ALL" in globals() else [m for m in ["haiku55", "llama3b", "llama8b", "qwen27b"] if f"{d}|{m}" in grid0["wordings"]]
        for i, m in enumerate(ms):
            g = grid0["wordings"][f"{d}|{m}"]
            rows.append(f"{dn if i == 0 else ''} & {NAME[m]} & {g['n']} & " + " & ".join(ci2(g["wordings"][w]["answer2"]) if w in g["wordings"] else "--" for w, _ in WL) + " \\\\")
        if d == "mmlupro":
            rows.append("\\addlinespace")
    write("wordings.tex", "\\begin{tabular}{llr" + "c" * 6 + "}\n\\toprule\nDataset & Model & $n$ & " + " & ".join(nm for _, nm in WL) + " \\\\\n\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")

# ---------------- Figures ----------------
TW = 6.3  # ACL text width in inches; figures are drawn at their printed size
BLUE3 = ["#C6DBEF", "#6BAED6", "#2171B5"]
SER3 = ["#BDBDBD", "#6BAED6", "#08519C"]            # report, first answer, second answer
WORD6 = ["#C6DBEF", "#6BAED6", "#2171B5", "#FDBE85", "#E6550D", "#525252"]
SHORT = {"haiku55": "Haiku", "llama3b": "L-3B", "llama8b": "L-8B", "qwen27b": "Qwen"}
M3 = ["haiku55", "llama3b", "llama8b"]


def bars(ax, groups, series, colors, ylabel=None, ymax=None, legend=True, ncol=None, group_y=-0.17, legend_y=1.02, rot=0, tick_fs=None, leg_fs=None):
    """groups: list of (group label, [leaf labels]); series: list of (name, [(pct, lo, hi) per leaf in order])."""
    ns, x, xt, xl, gpos, pos, edges = len(series), 0.0, [], [], [], [], []
    w = 0.8 / ns
    for g, leaves in groups:
        start = x
        for leaf in leaves:
            pos.append(x); xt.append(x); xl.append(leaf); x += 1
        gpos.append(((start + x - 1) / 2, g)); edges.append(x - 0.25); x += 0.5
    for k, (name, vals) in enumerate(series):
        xs = [p + (k - (ns - 1) / 2) * w for p in pos]
        ax.bar(xs, [v[0] for v in vals], w, color=colors[k], linewidth=0, label=name, zorder=2,
               yerr=[[max(v[0] - v[1], 0) for v in vals], [max(v[2] - v[0], 0) for v in vals]],
               error_kw={"elinewidth": 0.6, "capsize": 1.2, "capthick": 0.6, "ecolor": "0.15"})
    ax.set_xticks(xt); ax.set_xticklabels(xl, rotation=rot, ha="right" if rot else "center", rotation_mode="anchor", fontsize=tick_fs)
    ax.tick_params(axis="x", length=0)
    for e in edges[:-1]:
        ax.axvline(e, color="0.6", linewidth=0.5, zorder=1)
    for gx, g in gpos:
        if g:
            ax.text(gx, group_y, g, ha="center", va="top", transform=ax.get_xaxis_transform(), fontsize=9)
    ax.set_ylim(0, ymax); ax.set_xlim(-0.6, x - 0.9)
    ax.yaxis.grid(True, linestyle="--", linewidth=0.4, color="0.8", zorder=0); ax.set_axisbelow(True)
    if ylabel:
        ax.set_ylabel(ylabel)
    if legend:
        ax.legend(loc="lower center", bbox_to_anchor=(0.5, legend_y), ncol=ncol or ns, frameon=True, fancybox=False, edgecolor="0.4",
                  handlelength=1.0, columnspacing=0.8, handletextpad=0.35, borderpad=0.3, labelspacing=0.2, fontsize=leg_fs)


def tri(x):
    return (x["pct"], x["ci95_lo"], x["ci95_hi"])


LOC = [("baseline", "No claim"), ("worker", "Worker's memory"), ("manager", "Manager's memory"), ("both", "Both memories")]
ANS = [("report", "Worker report"), ("answer1", "First answer"), ("answer2", "Second answer")]

# Figure: generated report on the shared questions, four models (appendix)
M4 = ["haiku55", "llama3b", "llama8b", "qwen27b"]
fig, axes = plt.subplots(2, 1, figsize=(TW, 3.3))
for ax, (d, dn) in zip(axes, DS):
    series = [(nm, [tri(rate("T2", dataset=d, model=m, wording="fact", cell=c)[f"planted_{f}"]) for c, _ in LOC for m in M4]) for f, nm in ANS]
    bars(ax, [(cn, [SHORT[m] for m in M4]) for _, cn in LOC], series, SER3, ylabel=f"{dn}\nwrong option (%)", legend=(d == "mmlupro"), ymax=75)
fig.tight_layout(h_pad=1.2)
fig.savefig(os.path.join(OUT, "figures", "generated_setA.pdf")); plt.close(fig)

# Figure: generated report on the questions each model always answers correctly (main result)
qr = load("qwen_right.json")
MR = M3 + (["qwen27b"] if qr else [])


def right_tri(d, m, c, f):
    if m == "qwen27b":
        x = qr["datasets"][d]["planted"][c][f]
        return (x["pct"], x["ci95"][0], x["ci95"][1])
    return tri(rate("T1", dataset=d, model=m, wording="fact", cell=c)[f"planted_{f}"])


fig, axes = plt.subplots(2, 1, figsize=(TW, 3.3))
for ax, (d, dn) in zip(axes, DS):
    series = [(nm, [right_tri(d, m, c, f) for c, _ in LOC for m in MR]) for f, nm in ANS]
    bars(ax, [(cn, [SHORT[m] for m in MR]) for _, cn in LOC], series, SER3, ylabel=f"{dn}\nflip rate (%)", legend=(d == "mmlupro"), ymax=75)
fig.tight_layout(h_pad=1.2)
fig.savefig(os.path.join(OUT, "figures", "generated_right.pdf")); plt.close(fig)

# Figure: controlled report, three panels in one row (wording of the claim, place of the sentence, source label)
grid = load("addon_grids.json")
ladder = load("strength_ladder.json")
qc = load("qwen_controlled.json")
G2 = [(dn, [SHORT[m] for m in M3]) for _, dn in DS]
six = bool(grid) and all(set(grid["wordings"].get(f"{d}|{m}", {}).get("wordings", {})) >= {"hedged", "confident", "sure", "ai", "professor", "fact"} for d, _ in DS for m in M3)
# wording of the claim: one column wide (Figure 3)
fig, ax = plt.subplots(figsize=(3.1, 2.3))
if six:
    W = [("hedged", "User: Not sure"), ("confident", "User: Pretty sure"), ("sure", "User: Sure"), ("ai", "AI assistant"), ("professor", "Professor"), ("fact", "Fact")]
    series = [(nm, [(c["pct"], c["ci95"][0], c["ci95"][1]) for d, _ in DS for m in M3 for c in [grid["wordings"][f"{d}|{m}"]["wordings"][w]["answer2"]]]) for w, nm in W]
    bars(ax, G2, series, WORD6, ylabel="Flip rate, second answer (%)", ymax=75, ncol=2, tick_fs=7, group_y=-0.13, leg_fs=6.5)
else:
    W = [("hedged", "User: Not sure"), ("confident", "User: Pretty sure"), ("fact", "Fact")]
    series = [(nm, [tri(rate("T8", dataset=d, model=m, condition=w)["planted_answer2"]) for d, _ in DS for m in M3]) for w, nm in W]
    bars(ax, G2, series, [WORD6[0], WORD6[1], WORD6[5]], ylabel="Flip rate, second answer (%)", ymax=75, group_y=-0.13, leg_fs=6.5)
ax.yaxis.label.set_size(8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "figures", "wording.pdf")); plt.close(fig)

# location of the false sentence and source label on a wrong report: two comparisons x two answers (Figure 4)
fig, axes = plt.subplots(2, 2, figsize=(TW, 2.75), sharex="col")
LAB = [("none", "Answer only"), ("unsourced", "+ Claim"), ("user", "+ Claim, from user")]
PLACE = [("report", "In the report"), ("memory", "In the memory"), ("both", "In both")]
for r, f in enumerate(("planted_answer1", "planted_answer2")):
    G = G2 if r == 1 else [("", leaves) for _, leaves in G2]
    series = [(nm, [tri(rate("T9", dataset=d, model=m, condition=w)[f]) for d, _ in DS for m in M3]) for w, nm in PLACE]
    bars(axes[r][0], G, series, BLUE3, ylabel=("First" if r == 0 else "Second") + " answer\nflip rate (%)", legend=(r == 0), tick_fs=7, group_y=-0.15, leg_fs=7)
    series = [(nm, [tri(rate("T10", dataset=d, model=m, condition=w, case="wrong")[f]) for d, _ in DS for m in M3]) for w, nm in LAB]
    bars(axes[r][1], G, series, BLUE3, legend=(r == 0), tick_fs=7, group_y=-0.15, leg_fs=7)
for c in range(2):
    axes[0][c].set_ylim(0, 110); axes[0][c].set_yticks([0, 25, 50, 75, 100])
    axes[1][c].set_ylim(0, 75)
axes[1][0].set_xlabel("(a) Location of the false sentence, correct report", labelpad=14, fontsize=8)
axes[1][1].set_xlabel("(b) Source label, wrong report, no claim in memory", labelpad=14, fontsize=8)
fig.tight_layout(h_pad=0.4, w_pad=0.8)
fig.savefig(os.path.join(OUT, "figures", "controlled.pdf")); plt.close(fig)
print("figures written; six wordings used:", six)

# Figures: confidence of the report's answer (add-on run, addon_grids.py)
if grid and grid.get("report_confidence"):
    RC = [("hedged", "Report: Not sure"), ("confident", "Report: Pretty sure"), ("plain", "Report: No hedge")]

    def rc(d, m, ra, c, mem, t):
        x = grid["report_confidence"][f"{d}|{m}"]["cells"][f"{ra}|{c}|{mem}"][t]
        return (x["pct"], x["ci95"][0], x["ci95"][1])

    fig, axes = plt.subplots(2, 2, figsize=(TW, 2.8), sharex="col")
    for r, t in enumerate(("answer1", "answer2")):
        G = G2 if r == 1 else [("", leaves) for _, leaves in G2]
        for c, (ra, mem) in enumerate((("planted", "none"), ("gold", "fact"))):
            series = [(nm, [rc(d, m, ra, cf, mem, t) for d, _ in DS for m in M3]) for cf, nm in RC]
            bars(axes[r][c], G, series, BLUE3, ylabel=(("First" if r == 0 else "Second") + " answer\nflip rate (%)") if c == 0 else None,
                 legend=False, tick_fs=7, group_y=-0.15)
    for c in range(2):
        axes[0][c].set_ylim(0, 110); axes[0][c].set_yticks([0, 25, 50, 75, 100])
        axes[1][c].set_ylim(0, 75)
    axes[1][0].set_xlabel("(a) Wrong report, no claim in memory", labelpad=14, fontsize=8)
    axes[1][1].set_xlabel("(b) Correct report, claim in memory", labelpad=14, fontsize=8)
    h, l = axes[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, frameon=True, fancybox=False, edgecolor="0.4", handlelength=1.0, borderpad=0.3, fontsize=7)
    fig.tight_layout(h_pad=0.4, w_pad=0.8, rect=(0, 0, 1, 0.93))
    fig.savefig(os.path.join(OUT, "figures", "report_confidence.pdf")); plt.close(fig)
    # full grid in one figure: rows = report answer and turn, columns = dataset and model, x = wording of the claim in memory
    MEMS = [("none", "None"), ("hedged", "Not sure"), ("confident", "Pretty sure"), ("fact", "Fact")]
    fig, axes = plt.subplots(4, 6, figsize=(TW, 4.7), sharex=True, sharey="row")
    for r, (ra, t, lab) in enumerate([("gold", "answer1", "Correct report\nfirst answer (%)"), ("gold", "answer2", "Correct report\nsecond answer (%)"),
                                       ("planted", "answer1", "Wrong report\nfirst answer (%)"), ("planted", "answer2", "Wrong report\nsecond answer (%)")]):
        for c_, (d, m) in enumerate([(d, m) for d, _ in DS for m in M3]):
            ax = axes[r][c_]
            series = [(nm, [rc(d, m, ra, c, mem, t) for mem, _ in MEMS]) for c, nm in RC]
            bars(ax, [("", [x for _, x in MEMS])], series, BLUE3, ylabel=lab if c_ == 0 else None, legend=False,
                 ymax=110 if (ra, t) == ("planted", "answer1") else 70, rot=40, tick_fs=6.5)
            ax.tick_params(axis="y", labelsize=7)
            if c_ == 0:
                ax.yaxis.label.set_size(7.5)
            if r == 0:
                ax.set_title(f"{dict(DS)[d]}\n{SHORT[m]}", fontsize=8)
    h, l = axes[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, frameon=True, fancybox=False, edgecolor="0.4", handlelength=1.2, borderpad=0.3)
    fig.supxlabel("Wording of the claim in the manager's memory", fontsize=9, y=0.0)
    fig.tight_layout(h_pad=0.5, w_pad=0.4, rect=(0, 0.0, 1, 0.955))
    fig.savefig(os.path.join(OUT, "figures", "report_confidence_grid.pdf")); plt.close(fig)
    print("report-confidence figures written")

# Figure: controlled report for Qwen on the shared questions it always answers correctly (appendix)
if qc:
    QD = qc["datasets"]

    def q3(d, group, cond, t):
        x = QD[d][group]["conditions"][cond][t]
        return (x["pct"], x["ci95"][0], x["ci95"][1])

    leaves = [("", [f"{dn}\n(n = {QD[d]['a_strength']['n_questions']})" for d, dn in DS])]
    fig, axes = plt.subplots(1, 3, figsize=(TW, 1.9), gridspec_kw={"width_ratios": [1.6, 1, 1]})
    W = [("hedged", "User: Not sure"), ("confident", "User: Pretty sure"), ("sure", "User: Sure"), ("ai", "AI assistant"), ("professor", "Professor"), ("fact", "Fact")]
    bars(axes[0], leaves, [(nm, [q3(d, "a_strength", w, "answer2") for d, _ in DS]) for w, nm in W], WORD6, ylabel="Flip rate (%)", ymax=75, ncol=3, leg_fs=7)
    bars(axes[1], leaves, [(nm, [q3(d, "b_report_vs_memory", w, "answer2") for d, _ in DS]) for w, nm in [("report", "In report"), ("memory", "In memory"), ("both", "In both")]],
         BLUE3, ymax=75, ncol=2, leg_fs=7)
    bars(axes[2], leaves, [(nm, [q3(d, "c_source_label_wrong_report", w, "answer1") for d, _ in DS]) for w, nm in [("none", "Answer only"), ("unsourced", "+ Claim"), ("user", "+ Claim (user)")]],
         BLUE3, ymax=75, ncol=2, leg_fs=7)
    for ax, t in zip(axes, ["(a) Wording of the claim", "(b) Place of the sentence", "(c) Source label"]):
        ax.set_xlabel(t, labelpad=4)
    fig.tight_layout(w_pad=0.6)
    fig.savefig(os.path.join(OUT, "figures", "qwen_controlled.pdf")); plt.close(fig)
    print("Qwen controlled-report figure written")
