"""Draw one grouped bar chart for the poster from a JSON spec (1 figure inch = 1 poster inch)."""
import json, math, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

spec = json.load(open(sys.argv[1]))
plt.rcParams["font.family"] = ["Liberation Sans"]
W, H = spec["w"], spec["h"]
groups, series = spec["groups"], spec["series"]
ns = len(series)
leaf_rot = spec.get("leaf_rot", 0)
vrot = spec.get("label_rot", 0)
fs = spec.get("fs", 17)
INK = "#1A1A1A"
fig = plt.figure(figsize=(W, H), dpi=300)
fig.patch.set_alpha(0)
left_in, top_in = 1.2, 0.62
gtop = 0.82 if leaf_rot else 0.42 + 0.26 * (max(l.count("\n") for _, ls in groups for l in ls))
glines = max(g.count("\n") + 1 for g, _ in groups)
bottom_in = gtop + 0.3 * glines + 0.08
markers = spec.get("markers")
ax = fig.add_axes([left_in / W, bottom_in / H, 1 - (left_in + 0.05) / W, 1 - (bottom_in + top_in) / H])
ax.patch.set_alpha(0)
bw, mgap, ggap = 1.0, 0.55, 1.5
x, pos, leafs, gspan = 0.0, [], [], []
for g, leaves in groups:
    start = x
    for lf in leaves:
        pos.append(x); leafs.append(lf); x += ns * bw + mgap
    x -= mgap
    gspan.append((start, x, g)); x += ggap
top = max(v for _, vals, _ in series for v in vals)
mtop = max(spec["markers"]["values"]) if spec.get("markers") else 0
ymax = 10 * math.ceil((max(top, mtop) + (16 if vrot else 9 if spec.get("show_labels", True) else 1)) / 10)
for k, (name, vals, color) in enumerate(series):
    xs = [p + k * bw + bw / 2 for p in pos]
    ax.bar(xs, vals, width=bw * 0.92, color="#" + color, label=name, zorder=3)
    for li, (xx, v) in enumerate(zip(xs, vals) if spec.get("show_labels", True) else []):
        mv = markers["values"][li] if markers else None
        yl = mv + ymax * 0.012 if (mv is not None and v <= mv < v + ymax * 0.11) else v
        ax.text(xx + ((k - 0.5) * 0.34 * bw if ns == 2 else 0), yl + ymax * 0.012, f"{v:.0f}", ha="center", va="bottom", fontsize=spec.get("label_fs", 15), color=INK,
                rotation=vrot, zorder=4)
if markers:
    for p_, v in zip(pos, markers["values"]):
        ax.plot([p_ - 0.12, p_ + ns * bw + 0.12], [v, v], color="white", linewidth=6.5, zorder=5, solid_capstyle="butt")
        ax.plot([p_ - 0.12, p_ + ns * bw + 0.12], [v, v], color="#1A1A1A", linewidth=3.5, zorder=6, solid_capstyle="butt",
                label=markers["name"] if p_ == pos[0] else None)
ax.set_xlim(-0.6, x - ggap + 0.6); ax.set_ylim(0, ymax)
step = spec.get("ystep") or (20 if ymax > 40 else 10)
ax.set_yticks(range(0, int(ymax) + 1, step)); ax.set_yticklabels([f"{t}%" for t in range(0, int(ymax) + 1, step)], fontsize=fs)
ax.set_ylabel(spec["ytitle"], fontsize=fs + (2 if spec["ytitle"].startswith("Flip") else 0), color=INK, labelpad=8)
ax.yaxis.grid(True, color="#D7D7D7", linewidth=1, zorder=0); ax.set_axisbelow(True)
for sp in ("top", "right", "left"):
    ax.spines[sp].set_visible(False)
ax.spines["bottom"].set_color("#9A9A9A")
ax.tick_params(axis="y", length=0, colors=INK); ax.tick_params(axis="x", length=0)
ax.set_xticks([p + ns * bw / 2 for p in pos])
ax.set_xticklabels(leafs, fontsize=fs, fontweight="bold", color=INK, rotation=leaf_rot, ha="right" if leaf_rot else "center",
                   rotation_mode="anchor")
tr = ax.get_xaxis_transform()
gy = -gtop / (H - bottom_in - top_in)
gb = -(bottom_in - 0.05) / (H - bottom_in - top_in)
for a, b, g in gspan:
    ax.text((a + b) / 2, gy, g, transform=tr, ha="center", va="top", fontsize=fs + 1, fontweight="bold", color=INK, clip_on=False, linespacing=1.0)
for (a, b, _), (a2, _, _) in zip(gspan, gspan[1:]):
    xm = (b + a2) / 2
    ax.plot([xm, xm], [gb, 0], transform=tr, color="#9A9A9A", linewidth=1, clip_on=False)
fig.legend(loc="upper center", ncol=ns + (1 if markers else 0), frameon=False, fontsize=spec.get("legend_fs") or fs + 1, handlelength=0.9, handleheight=0.9, columnspacing=1.6,
           handletextpad=0.4, borderaxespad=0.1)
fig.savefig(sys.argv[2], dpi=300, transparent=True)
