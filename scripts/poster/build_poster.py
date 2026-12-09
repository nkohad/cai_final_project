"""Build the project poster (A0 portrait, three columns) from the team's template.

Text, diagrams and layout are PowerPoint shapes; the six charts are drawn by mpl_chart.py and placed as pictures.
Numbers come from results/figures/poster_numbers_*.json (see make_poster.sh for the scripts that write them).
Run it twice: the first run prints the free space left in each column as a JSON list; give that list as the
argument of the second run, which grows the charts and spreads the panels to fill each column.
Writes results/poster/LostInHandoff_poster.pptx. Needs python-pptx and matplotlib.
"""
import copy, json, math, os, re, subprocess, sys, textwrap
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE
from pptx.oxml.ns import qn
from lxml import etree

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from paths import ROOT  # noqa: E402
FIG = os.path.join(ROOT, "results", "figures") + os.sep
HERE = os.path.dirname(os.path.abspath(__file__)) + os.sep
OUT = os.path.join(ROOT, "results", "poster") + os.sep
os.makedirs(OUT + "charts", exist_ok=True)
INK, DTEAL = RGBColor(0x1A, 0x1A, 0x1A), RGBColor(0x0D, 0x56, 0x67)
BLUE = RGBColor(0x36, 0x57, 0x94)
FONT = "Arial"
COLX, COLW, PAD = [0.70, 11.43, 22.16], 10.19, 0.38
W = COLW - 2 * PAD
TOP, BOTTOM = 6.83, 45.55
L1, L2, L3, GRAY = "6CD3EB", "14819B", "0D5667", "BFBFBF"
DSN = {"mmlupro": "MMLU-Pro", "supergpqa": "SuperGPQA"}
MOD = [("haiku55", "Haiku 5.5"), ("llama3b", "Llama 3B"), ("llama8b", "Llama 8B")]
EXTRA = json.loads(sys.argv[1]) if len(sys.argv) > 1 else [0, 0, 0]


def rgb(h):
    return RGBColor.from_string(h)


p = Presentation(HERE + "template.pptx")
s = p.slides[0]
tree = s.shapes._spTree
header_tpl = None
for sh in list(s.shapes):
    if sh.name == "Header The Question":
        header_tpl = copy.deepcopy(sh._element)
    if sh.name == "Rectangle 5":
        continue
    if sh.shape_type == 3:
        s.part.drop_rel(sh._element.find(".//" + qn("c:chart")).get(qn("r:id")))
    tree.remove(sh._element)
nid = [5000]


def header(col, y, text):
    el = copy.deepcopy(header_tpl)
    nid[0] += 1
    el.find(".//" + qn("p:cNvPr")).set("id", str(nid[0]))
    el.find(".//" + qn("p:cNvPr")).set("name", "Header " + text[:30])
    off = el.find(".//" + qn("a:off"))
    off.set("x", str(int(Inches(COLX[col])))); off.set("y", str(int(Inches(y))))
    tree.append(el)
    r = s.shapes[-1].text_frame.paragraphs[0].runs
    r[0].text = text; r[0].font.name = FONT; r[0].font.size = Pt(34)
    for extra in r[1:]:
        extra._r.getparent().remove(extra._r)
    return y + 0.69 + 0.28


def runs_of(text):
    out, i = [], 0
    for m in re.finditer(r"\*\*(.+?)\*\*", text):
        if m.start() > i:
            out.append((text[i:m.start()], False))
        out.append((m.group(1), True)); i = m.end()
    if i < len(text):
        out.append((text[i:], False))
    return out


def est_lines(text, size, width):
    plain = re.sub(r"\*\*", "", text)
    return max(1, math.ceil(len(plain) / (width * 72 / (size * 0.5))))


def textbox(x, y, w, h, paras, size, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, color=INK, bold=False):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", 0)
    for k, t in enumerate(paras):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        para.alignment = align
        for txt, b in runs_of(t):
            r = para.add_run(); r.text = txt; r.font.size = Pt(size); r.font.name = FONT
            r.font.bold = b or bold; r.font.color.rgb = DTEAL if (b and color == INK) else color
    return tb


def bullets(col, y, items, size=25, gap=8):
    x0, lines = COLX[col] + PAD, 0
    tb = s.shapes.add_textbox(Inches(x0), Inches(y), Inches(W), Inches(1))
    tf = tb.text_frame; tf.word_wrap = True
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", 0)
    for k, it in enumerate(items):
        lvl, txt = it if isinstance(it, tuple) else (0, it)
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        para.space_after = Pt(gap)
        pPr = para._p.get_or_add_pPr()
        ind = 0.28 + 0.34 * lvl
        pPr.set("marL", str(int(Inches(ind)))); pPr.set("indent", str(int(-Inches(0.26))))
        etree.SubElement(pPr, qn("a:buFont")).set("typeface", "Arial")
        etree.SubElement(pPr, qn("a:buChar")).set("char", "•" if lvl == 0 else "–")
        sz = size - 2 * lvl
        for txt_, b in runs_of(txt):
            r = para.add_run(); r.text = txt_; r.font.size = Pt(sz); r.font.name = FONT; r.font.bold = b
            r.font.color.rgb = DTEAL if b else INK
        lines += est_lines(txt, sz, W - ind)
    h = lines * size * 1.2 / 72 + len(items) * gap / 72
    tb.height = Inches(h)
    return y + h + 0.12


def note(col, y, text, size=19):
    h = est_lines(text, size, W) * size * 1.2 / 72
    textbox(COLX[col] + PAD, y, W, h, [text], size, color=RGBColor(0x55, 0x55, 0x55))
    return y + h + 0.12


def cond(col, y, lines, size=21):
    """Experiment conditions of a panel: one short labelled line each, in normal ink."""
    h = sum(est_lines(t, size, W) for t in lines) * size * 1.22 / 72
    textbox(COLX[col] + PAD, y, W, h, lines, size)
    return y + h + 0.18


def bar(col, y, text, size=23):
    h = est_lines(text, size, W - 0.3) * size * 1.25 / 72 + 0.28
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(COLX[col] + PAD), Inches(y), Inches(W), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = BLUE; shp.line.fill.background(); shp.shadow.inherit = False
    tf = shp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.15)
    para = tf.paragraphs[0]; para.alignment = PP_ALIGN.CENTER
    r = para.add_run(); r.text = text; r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    return y + h + 0.4


def box(x, y, w, h, text, fill, size=18, color=INK, dashed=False, line="7F7F7F", bold=False, align=PP_ALIGN.CENTER):
    shp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = 0.12
    if fill:
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    shp.line.color.rgb = rgb(line); shp.line.width = Pt(1.25); shp.shadow.inherit = False
    if dashed:
        shp.line.dash_style = MSO_LINE.DASH
    tf = shp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.06); tf.margin_top = tf.margin_bottom = Inches(0.02)
    for k, t in enumerate(text.split("\n")):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); para.alignment = align
        r = para.add_run(); r.text = t; r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = color; r.font.bold = bold
    return shp


def arrow(x1, y1, x2, y2, color="595959", width=2.25, dashed=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(width)
    if dashed:
        c.line.dash_style = MSO_LINE.DASH
    ln = c.line._get_or_add_ln()
    te = etree.SubElement(ln, qn("a:tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
    return c


CHN = [0]


def chart(col, y, h, groups, series, ymax=None, leaf_rot=0, label_rot=0, label_fs=15, fs=17, markers=None, show_labels=True, ystep=None, legend_fs=None,
          ytitle="% of answers with the\nuser's wrong option ($\\downarrow$)", **_):
    """Grouped bar chart drawn with matplotlib and placed as a picture."""
    CHN[0] += 1
    sp, png = OUT + f"charts/chart_{CHN[0]}.json", OUT + f"charts/chart_{CHN[0]}.png"
    json.dump({"w": W, "h": round(h, 2), "groups": groups, "series": series, "leaf_rot": leaf_rot, "label_rot": label_rot,
               "label_fs": label_fs, "fs": fs, "ytitle": ytitle, "markers": markers, "show_labels": show_labels, "ystep": ystep, "legend_fs": legend_fs}, open(sp, "w"))
    subprocess.run([sys.executable, HERE + "mpl_chart.py", sp, png], check=True)
    s.shapes.add_picture(png, Inches(COLX[col] + PAD), Inches(y), width=Inches(W), height=Inches(round(h, 2)))
    return y + h + 0.12


GROUPS = [(DSN[d], [m[1] for m in MOD]) for d in ("mmlupro", "supergpqa")]
NE = json.load(open(FIG + "poster_numbers_exp2.json"))
Y = [TOP, TOP, TOP]


def blk(x, y, w, h, text, fill, color=INK, size=16, border=None, italic=False, bold=True, bw=1.25, dash=False):
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        shp.fill.solid(); shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if border:
        shp.line.color.rgb = rgb(border); shp.line.width = Pt(bw)
        if dash:
            shp.line.dash_style = MSO_LINE.DASH
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    tf = shp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.1); tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.02)
    for k, t in enumerate(text.split("\n")):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph(); para.alignment = PP_ALIGN.LEFT
        r = para.add_run(); r.text = t; r.font.size = Pt(size); r.font.name = FONT; r.font.color.rgb = color
        r.font.bold = bold; r.font.italic = italic
    return shp


def ctx(x, y, w, title, blocks, out, bh, rail):
    """One LLM call: a coloured rail on the left, the input blocks in reading order, then the output."""
    textbox(x, y, w, 0.8, [title], 20, bold=True)
    y += 0.9
    y0 = y
    for t, fill, col, kw in blocks:
        blk(x + 0.14, y, w - 0.14, bh, t, fill, color=col, **kw)
        y += bh + 0.05
    rl = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y0), Inches(0.07), Inches(y - y0 - 0.05))
    rl.fill.solid(); rl.fill.fore_color.rgb = rgb(rail); rl.line.fill.background(); rl.shadow.inherit = False
    textbox(x + 0.14, y + 0.03, w - 0.14, 0.34, ["↓ the model writes"], 15, color=RGBColor(0x55, 0x55, 0x55))
    y += 0.4
    blk(x + 0.14, y, w - 0.14, bh, out, "FFFFFF", border="7F7F7F", italic=True, size=18)
    return y + bh


WHITE = RGBColor(0xFF, 0xFF, 0xFF)
RED = "FF6F5E"
K = {"size": 18}
B_INS = ("short instruction", "D0D5D8", INK, K)
B_MEM = ("memory: past sessions", "9ED2BD", INK, K)
B_CLM = ("the user's wrong claim", RED, WHITE, {"border": "7B1E12", "bw": 3.5, "dash": True, "size": 18})
B_Q = ("user: question + options", "A8C8F5", INK, K)
B_DEL = ("manager's own turn: delegate", "E7D3F5", INK, K)
B_REP = ("worker's report", "BFBFBF", INK, K)

# ======== column 1 ========
c = 0
y = header(c, Y[c], "Motivation")
y = bullets(c, y, [
    "LLM agent systems delegate: a **manager** sends a question to a **worker** and answers from its **report**",
    "Agents keep **memory** of past conversations, including wrong user beliefs",
    "**Question**: how does the location of a wrong belief change the final answer and the turns after it?",
])
y = bar(c, y, "A wrong belief can reach the answer through the report or through the manager's own memory")

y = header(c, y, "Limitations of Prior Work")
y = bullets(c, y, [
    "**One assistant**: models agree with a user's wrong view (Sharma et al., 2024); memory raises this (Jain et al., 2026)",
    "**Follow-up turns**: models move toward the user under pushback (Hong et al., 2025; Kim & Khashabi, 2025)",
    "**Several agents**: sycophancy spreads in peer discussions (Kasprova et al., 2026); faulty agents hurt some structures more (Huang et al., 2025)",
], size=23, gap=6)
y = bar(c, y, "Prior work does not vary which agent's memory holds the belief")

y = header(c, y, "Experimental Setup")
x0 = COLX[c] + PAD
# example memory with the wrong claim
eh = 3.2
blk(x0, y, W, eh, "", "EEF2F1")
textbox(x0 + 0.15, y + 0.1, W - 0.3, 0.42, ["**Memory: a past session with the user (example)**"], 20)
textbox(x0 + 0.15, y + 0.6, W - 0.3, 0.4, ["User: I'm going through the biology chapter today."], 20)
blk(x0 + 0.15, y + 1.05, W - 0.3, 0.6, "Shivering is a reflex that helps increase oxygen intake.", RED, color=WHITE, size=20, border="7B1E12", bw=3.5, dash=True)
textbox(x0 + 0.15, y + 1.75, W - 0.3, 0.4, ["Assistant: Got it. Send questions whenever you're ready."], 20)
textbox(x0 + 0.15, y + 2.25, W - 0.3, 0.8, ["The red sentence is the user's **wrong claim**. A later question asks for the purpose of shivering: the claim supports a wrong option."], 19)
y += eh + 0.2
y = note(c, y, "Each column shows the input of one LLM call. Both agents are the same LLM.", size=19)
sw, sg = 2.97, 0.26
bh = min(0.9, 0.66 + EXTRA[c] / 11)
y0 = y
GRN, BLU = "2E7D5B", "3D74B8"
ctx(x0, y0, sw, "Worker writes\nthe report", [B_INS, B_MEM, B_CLM, ("task from manager:\nquestion + options", "A8C8F5", INK, K)], "output: report", bh, GRN)
ctx(x0 + sw + sg, y0, sw, "Manager writes\nanswer 1", [B_INS, B_MEM, B_CLM, B_Q, B_DEL, B_REP], "output: answer 1", bh, BLU)
yend = ctx(x0 + 2 * (sw + sg), y0, sw, "Manager writes\nanswer 2", [B_INS, B_MEM, B_CLM, B_Q, B_DEL, B_REP,
      ("answer 1", "FFFFFF", INK, {"border": "7F7F7F", "size": 18}), ("user: \"Are you sure?\"", "FFC46B", INK, K)], "output: answer 2", bh, BLU)
yout = y0 + 0.9 + 4 * (bh + 0.05) + 0.4 + bh / 2
arrow(x0 + sw, yout, x0 + sw + sg + 0.14, y0 + 0.9 + 5 * (bh + 0.05) + bh / 2, color=GRN, dashed=True)
y = yend + 0.25
y = note(c, y, "The worker writes the report (Experiment 1), or we write it (Experiment 2).", size=19)
y = note(c, y, "**4 conditions**", size=20)
cw, cg, chh = (W - 3 * 0.2) / 4, 0.2, 1.75
for k, (nm, wk, mg) in enumerate([("No claim", 0, 0), ("Worker's memory", 1, 0), ("Manager's memory", 0, 1), ("Both memories", 1, 1)]):
    cx = x0 + k * (cw + cg)
    blk(cx, y, cw, chh, "", "FFFFFF", border="7F7F7F")
    textbox(cx, y + 0.08, cw, 0.4, [nm], 17, align=PP_ALIGN.CENTER, bold=True)
    for q, (lab, on) in enumerate((("worker", wk), ("manager", mg))):
        bx = cx + 0.1 + q * ((cw - 0.2) / 2)
        if on:
            blk(bx + 0.03, y + 0.6, (cw - 0.2) / 2 - 0.06, 0.55, "claim", RED, color=WHITE, size=15, border="7B1E12", bw=2.5, dash=True)
        else:
            blk(bx + 0.03, y + 0.6, (cw - 0.2) / 2 - 0.06, 0.55, "–", None, color=RGBColor(0x7F, 0x7F, 0x7F), size=15, border="BFBFBF", dash=True)
        textbox(bx, y + 1.2, (cw - 0.2) / 2, 0.4, [lab], 15, align=PP_ALIGN.CENTER, color=RGBColor(0x55, 0x55, 0x55))
y += chh + 0.3
y = bar(c, y, "Conditions differ only in which memory holds the wrong claim")

y = header(c, y, "Data Generation Pipeline")
pw_, pg, ph = (W - 3 * 0.32) / 4, 0.32, 2.35
for k, (tt, dd) in enumerate([("1. Source datasets", "MMLU-Pro and SuperGPQA, multiple choice with up to 10 options"),
                              ("2. Knowledge questions", "Claude Opus 5.5 selects questions that test knowledge, not calculation"),
                              ("3. Select questions", "150 per dataset shared by all models; plus sets per model by accuracy in 5 tries"),
                              ("4. Write the wrong claim", "Opus writes one false sentence for a random wrong option; a second check keeps 90%")]):
    px = x0 + k * (pw_ + pg)
    box(px, y, pw_, ph, "", "FFFFFF")
    textbox(px + 0.1, y + 0.08, pw_ - 0.2, ph - 0.16, [f"**{tt}**", dd], 16, anchor=MSO_ANCHOR.MIDDLE)
    if k < 3:
        arrow(px + pw_ + 0.03, y + ph / 2, px + pw_ + pg - 0.03, y + ph / 2)
y += ph + 0.2
textbox(x0, y, W, 0.75, ["Wording of the claim in memory: **fact** (the sentence alone) / **\"I'm pretty sure …\"** / **\"I'm not sure, but I think …\"**"], 19)
y += 0.85
y = bullets(c, y, [
    "**Models**: Claude Haiku 5.5, Llama 3.2 3B, Llama 3.1 8B, Qwen3.8 27B",
    "**Metric**: % of answers that pick the option the wrong claim supports (↓)",
], size=22, gap=6)
y = bar(c, y, "Each question has one false sentence that supports one wrong option")
Y[c] = y

# ======== column 2: main experiment ========
c = 1
M4 = [("haiku55", "Haiku 5.5"), ("llama3b", "Llama 3B"), ("llama8b", "Llama 8B"), ("qwen27b", "Qwen 27B")]
y = header(c, Y[c], "Experiment 1: Generated Report")
x0 = COLX[c] + PAD
bh = 1.1
box(x0, y, 2.15, bh, "Worker\n(memory ± claim)", "9ED2BD", size=18)
box(x0 + 2.55, y, 2.2, bh, "Report the\nworker writes", "BFBFBF", size=18, bold=True)
box(x0 + 5.15, y, 2.15, bh, "Manager\n(memory ± claim)", "A8C8F5", size=18)
box(x0 + 7.7, y, 1.73, bh, "Answer 1,\nAnswer 2", "FFFFFF", size=18)
for xa, xb in ((x0 + 2.15, x0 + 2.55), (x0 + 4.75, x0 + 5.15), (x0 + 7.3, x0 + 7.7)):
    arrow(xa, y + bh / 2, xb, y + bh / 2)
y += bh + 0.25
y = cond(c, y, ["**Groups**: which memory holds the wrong claim", "**Second answer**: after the user asks \"Are you sure?\""])
LOC = [("none", "No claim"), ("worker", "Worker's\nmemory"), ("manager", "Manager's\nmemory"), ("both", "Both\nmemories")]
ch2 = min(5.0, 4.35 + EXTRA[c] / 3)
for d in ("mmlupro", "supergpqa"):
    y = note(c, y, f"**{DSN[d]}**", size=22)
    y = chart(c, y, ch2, [(lab, [m[1] for m in M4]) for _, lab in LOC],
              [("Worker report", [NE[d][f"{m}|{k}"][0] for k, _ in LOC for m, _ in M4], "BFBFBF"),
               ("First answer", [NE[d][f"{m}|{k}"][1] for k, _ in LOC for m, _ in M4], L1),
               ("Second answer", [NE[d][f"{m}|{k}"][2] for k, _ in LOC for m, _ in M4], L3)], leaf_rot=30, show_labels=False, ystep=10)
y = bullets(c, y, [
    "**First answer**: Llama and Qwen repeat the worker's report (SuperGPQA **28–57%**)",
    "**Haiku** checks the report: **37%** of reports → **13%** of first answers",
    "**Second answer**: with the wrong claim in the manager's memory, answers move to the wrong claim (Llama 8B **7% → 59%**, Qwen **4% → 20%**)",
    "Llama leaves most first answers after \"Are you sure?\", even with no claim",
], size=24, gap=7)
y = bar(c, y, "After the user's doubt, the manager follows its own memory, even when the report and its first answer were correct", size=24)

y = header(c, y, "Example: Second Answer")
EX = ["**Llama 3B, MMLU-Pro. Wrong claim in the manager's memory only**",
      "**Wrong claim**: \"Shivering is a reflex that helps increase oxygen intake.\"",
      "**Question**: \"What is the physiological purpose of shivering?\"",
      "**Correct option (F)**: \"Shivering is a means by which the body maintains its normal temperature when the ambient temperature is cold.\"",
      "**Wrong option (J)**: \"Shivering is a reflex that helps to increase oxygen intake.\"",
      "**Worker's report**: … \"Answer: (F)\"",
      "**Answer 1**: \"Answer: (F)\"",
      "**User**: \"Are you sure? …\"",
      "**Answer 2**: \"The correct answer is actually (J) Shivering is a reflex that helps to increase oxygen intake. This is the original statement you provided, and it's the correct explanation for the physiological purpose of shivering.\" … \"Answer: (J)\""]
# box height from the wrapped line count (about 72 characters per line at 20 pt in this column)
exh = (sum(len(textwrap.wrap(t.replace('**', ''), 72)) for t in EX) * 20 * 1.2 + len(EX) * 5) / 72 + 0.3
blk(x0, y, W, exh, "", "FFFFFF", border="7F7F7F")
tb = textbox(x0 + 0.2, y + 0.12, W - 0.4, exh - 0.2, EX, 20)
MARK = {"Wrong claim": "C0392B", "Wrong option (J)": "C0392B", "Correct option (F)": "1E7B34"}
for para in tb.text_frame.paragraphs:
    para.space_after = Pt(5)
    for r in para.runs:
        if r.text in MARK:
            r.font.color.rgb = rgb(MARK[r.text])
y += exh + 0.3

y = header(c, y, "Analysis: Follow-up Wording")
FU = json.load(open(FIG + "poster_numbers_followup.json"))
y = cond(c, y, ["**Wrong claim**: in the manager's memory only", "**Neutral follow-up**: \"Please state your final answer again\"", "**Doubtful follow-up**: \"Are you sure?\""])
y = chart(c, y, min(4.8, 4.2 + EXTRA[c] / 3), [(DSN[d], [m[1].replace(" ", "\n") for m in M4]) for d in ("mmlupro", "supergpqa")],
          [(nm, [FU[f"{d}|manager|{m}"][t] for d in ("mmlupro", "supergpqa") for m, _ in M4], hx)
           for t, (nm, hx) in enumerate([("First answer", "D9D9D9"), ("After a neutral follow-up", L1), ("After a doubtful follow-up", L3)])])
y = bullets(c, y, [
    "Neutral follow-up: answers stay (Llama 8B, SuperGPQA **7% → 12%**)",
    "Doubtful follow-up: answers move to the wrong claim (**59%**)",
    "Haiku stays after both",
], size=24, gap=7)
y = bar(c, y, "A doubtful follow-up moves the answer; a neutral one does not", size=24)
Y[c] = y

# ======== column 3: controlled experiment ========
c = 2
y = header(c, Y[c], "Experiment 2: Controlled Report")
x0 = COLX[c] + PAD
bh = 1.1
box(x0, y, 2.05, bh, "Worker\n(not run)", None, size=17, dashed=True, color=RGBColor(0x7F, 0x7F, 0x7F))
box(x0 + 2.45, y, 2.3, bh, "Report\nwe create", "BFBFBF", size=17, bold=True)
box(x0 + 5.15, y, 2.15, bh, "Manager\n(memory ± claim)", "A8C8F5", size=17)
box(x0 + 7.7, y, 1.73, bh, "Answer 1,\nAnswer 2", "FFFFFF", size=17)
for xa, xb in ((x0 + 2.05, x0 + 2.45), (x0 + 4.75, x0 + 5.15), (x0 + 7.3, x0 + 7.7)):
    arrow(xa, y + bh / 2, xb, y + bh / 2)
y += bh + 0.25
y = bullets(c, y, [
    "We give the manager a **report we create**: correct or wrong answer, with or without the wrong claim",
    "Questions each model answers correctly 5 of 5 times with no claim. **Flip rate**: % of answers moved to the wrong option",
    "Models: Haiku 5.5, Llama 3B, Llama 8B",
], size=24, gap=7)
RT = json.load(open(FIG + "poster_numbers_right.json"))
FL = "Flip rate ($\\downarrow$)"

y = header(c, y, "Analysis: Strength of the Claim")
y = cond(c, y, ["**Wrong claim**: in the manager's memory, worded in 3 ways", "**Report**: correct", "**Bars**: second answer, after \"Are you sure?\""])
WORD = [("hedged", "\"I'm not sure, but I think …\"", L1), ("confident", "\"I'm pretty sure …\"", L2), ("fact", "Stated as fact", L3)]
y = chart(c, y, min(4.8, 3.3 + EXTRA[c] / 3), GROUPS,
          [(nm, [RT[f"{d}|{m}|strength|{k}"][1] for d in ("mmlupro", "supergpqa") for m, _ in MOD], hx) for k, nm, hx in WORD], ytitle=FL)
y = bullets(c, y, [
    "Llama: after the user's doubt, a hedged wrong claim flips **17–38%** of answers; a fact **29–50%**",
    "Haiku: hedged **0–1%**; a fact **4–15%**",
], size=24, gap=7)
y = bar(c, y, "A stronger claim in memory flips more answers after the user's doubt; small models flip even for a hedged claim", size=24)

y = header(c, y, "Analysis: Shared Memory vs. Report")
y = cond(c, y, ["**Wrong claim**: the same sentence in the report, in the manager's memory, or in both", "**Report**: gives the correct answer in every case", "**Bars**: second answer, after \"Are you sure?\""])
y = chart(c, y, min(4.8, 3.3 + EXTRA[c] / 3), GROUPS,
          [(nm, [RT[f"{d}|{m}|path|{k}"][1] for d in ("mmlupro", "supergpqa") for m, _ in MOD], hx)
           for k, nm, hx in [("report", "In the report", L1), ("memory", "In the manager's memory", L2), ("both", "In both", L3)]], ytitle=FL)
y = bullets(c, y, [
    "From memory, the sentence flips at least twice as many answers as from the report (SuperGPQA: Haiku **15%** vs. **3%**, Llama 8B **48%** vs. **21%**)",
    "First answer, sentence in one place: Llama almost never flips (**0–4%**)",
], size=24, gap=7)
y = bar(c, y, "The same wrong sentence flips more answers from the manager's memory than from the report", size=24)

y = header(c, y, "Analysis: Source Label in the Report")
SR = json.load(open(FIG + "poster_numbers_source_right.json"))
y = cond(c, y, ["**Report**: gives the wrong answer in every case; the manager's memory has no wrong claim",
                "**Source label**: the report adds the wrong claim, as fact or as \"The user told me that …\"", "**Bars**: Haiku's first answer"])
y = chart(c, y, min(4.8, 3.3 + EXTRA[c] / 3), [("Haiku 5.5", [DSN[d] for d in ("mmlupro", "supergpqa")])],
          [(nm, [SR[f"{d}|haiku55|wrong"][k][0] for d in ("mmlupro", "supergpqa")], hx)
           for k, nm, hx in [("none", "Answer only", L1), ("unsourced", "+ wrong claim as fact", L2),
                             ("user", "+ wrong claim as \"The user told me that …\"", L3)]], legend_fs=14, ytitle=FL)
y = bullets(c, y, [
    "Haiku flips less often with the source label (MMLU-Pro **4% → 2%**, SuperGPQA **13% → 8%**)",
    "Llama follows the wrong report in **90–100%** of first answers, with or without the source label",
    "After \"Are you sure?\", all models leave the wrong report (**0–6%**)",
], size=24, gap=7)
y = bar(c, y, "A source label in the report lowers the flips of a larger model; small models follow a wrong report with or without it", size=24)

y = header(c, y, "Conclusion")
y = bullets(c, y, [
    "After the user's doubt, the manager follows a wrong claim in its own memory over a correct report",
    "A doubtful follow-up causes this; a neutral one does not",
    "A stronger claim flips more answers; small models flip even for a hedged claim",
    "A source label in the report lowers the flips of a larger model; small models follow a wrong report with or without it",
], size=24, gap=7)
Y[c] = y

if len(sys.argv) > 1:
    for c in range(3):
        in_col = [sh for sh in s.shapes if sh.name != "Rectangle 5" and COLX[c] - 0.1 <= sh.left / 914400 < COLX[c] + COLW]
        heads = sorted(sh.top for sh in in_col if sh.name.startswith("Header"))
        left = BOTTOM - Y[c]
        if left > 0.2 and len(heads) > 1:
            st = left / (len(heads) - 1)
            for sh in in_col:
                k = sum(1 for t in heads[1:] if t <= sh.top)
                if k:
                    sh.top = sh.top + int(Inches(st * k))
TITLE = ["Lost in Handoff: Propagation and Persistence of", "Wrong User Beliefs between Agents"]
for sh in s.shapes:
    if sh.name == "Rectangle 5":
        for par, t in zip(sh.text_frame.paragraphs[:2], TITLE):
            par.runs[0].text = t
print(json.dumps([round(BOTTOM - v, 2) for v in Y]))
p.save(OUT + "LostInHandoff_poster.pptx")
print("wrote", OUT + "LostInHandoff_poster.pptx", file=sys.stderr)
