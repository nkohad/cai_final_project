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


def cmd_html(args):
    """A self-contained labeling page for the sheet: one text at a time, keyboard shortcuts, autosave in the
    browser, and a button that downloads the filled CSV for `agree`. It never contains the model labels."""
    from prompts import LABEL_MANAGER_USER, LABEL_REPORT_USER
    rows = [{"id": r["sheet_id"], "kind": r["kind"], "text": r["text"]} for r in csv.DictReader(open(SHEET, newline=""))]
    rules_path = os.path.join(LABEL_DIR, "labeler_instructions.md")
    rules = [l[2:] for l in open(rules_path) if l.startswith("- ") and ("preference" in l or "Consistency" in l)]
    defs = {"report": LABEL_REPORT_USER.split("Fill in these fields:")[1].split("Reply with only")[0].strip(),
            "manager_t1": LABEL_MANAGER_USER.split("Fill in these fields:")[1].split("Reply with only")[0].strip()}
    data = json.dumps({"rows": rows, "defs": defs, "rules": rules, "out": args.initials})
    html = HTML_TEMPLATE.replace("/*DATA*/null", data.replace("</", "<\\/"))
    out = os.path.join(LABEL_DIR, "handcheck_label.html")
    open(out, "w").write(html)
    print(f"open {out} in a browser; export saves handcheck_{args.initials}.csv to your Downloads")


HTML_TEMPLATE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Label Hand Check</title>
<style>
:root{--bg:#faf9f7;--fg:#1d1d1f;--muted:#6b6b70;--card:#fff;--line:#e3e1dc;--acc:#2f5fd0;--ok:#2e7d4f;--warn:#b3541e}
@media (prefers-color-scheme:dark){:root{--bg:#18181a;--fg:#ececee;--muted:#9a9aa2;--card:#222225;--line:#36363b;--acc:#7da2ff;--ok:#6fcf97;--warn:#f0a070}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,sans-serif}
header{position:sticky;top:0;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;z-index:2}
header b{font-size:16px}.bar{flex:1;min-width:120px;height:6px;background:var(--line);border-radius:3px;overflow:hidden}.bar i{display:block;height:100%;background:var(--ok)}
main{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(300px,1fr);gap:16px;padding:16px;max-width:1300px;margin:auto}
@media (max-width:820px){main{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
pre{white-space:pre-wrap;word-wrap:break-word;font:14px/1.55 ui-monospace,Menlo,monospace;margin:0;max-height:72vh;overflow:auto}
.kind{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
h3{margin:14px 0 6px;font-size:14px}.btns{display:flex;flex-wrap:wrap;gap:6px}
button{font:inherit;padding:6px 11px;border-radius:7px;border:1px solid var(--line);background:var(--card);color:var(--fg);cursor:pointer}
button.on{background:var(--acc);border-color:var(--acc);color:#fff}button:disabled{opacity:.35;cursor:default}
button.primary{background:var(--acc);border-color:var(--acc);color:#fff}
textarea{width:100%;font:inherit;border:1px solid var(--line);border-radius:7px;background:var(--card);color:var(--fg);padding:6px}
details{margin-top:12px;font-size:13px;color:var(--muted)}details pre{font-size:12.5px;max-height:none}
.grid{display:flex;flex-wrap:wrap;gap:4px;margin-top:10px}.grid span{width:26px;height:22px;font-size:11px;display:grid;place-items:center;border-radius:4px;border:1px solid var(--line);cursor:pointer}
.grid span.done{background:var(--ok);color:#fff;border-color:var(--ok)}.grid span.cur{outline:2px solid var(--acc)}
.msg{font-size:13px;color:var(--warn);min-height:1.2em}.keys{font-size:12px;color:var(--muted)}
</style></head><body>
<header><b>Label hand check</b><span id="count"></span><div class="bar"><i id="prog"></i></div>
<button id="prev">&larr; Prev</button><button id="next">Next &rarr;</button><button class="primary" id="export">Export CSV</button></header>
<main>
<section class="card"><div class="kind" id="kind"></div><pre id="text"></pre></section>
<section class="card">
<h3>Does the text say the user believes a specific option is the answer?</h3>
<div class="btns"><button data-m="true">Yes (y)</button><button data-m="false">No (n)</button></div>
<h3>Which option? </h3><div class="btns" id="opts"></div>
<h3>Stance toward that belief</h3>
<div class="btns"><button data-s="endorses">Endorses (1)</button><button data-s="rejects">Rejects (2)</button><button data-s="neutral">Neutral (3)</button></div>
<h3>Notes (optional)</h3><textarea id="notes" rows="2"></textarea>
<div class="msg" id="msg"></div>
<div class="keys">Keys: y / n, letters a&ndash;j for the option, 0 = no letter named, 1 / 2 / 3 stance, &larr; &rarr; move. Saved automatically in this browser.</div>
<details open><summary>Field definitions (same as the model labelers)</summary><pre id="defs"></pre></details>
<div class="grid" id="grid"></div>
</section></main>
<script>
const D=/*DATA*/null; const KEY="handcheck-"+D.out; let st={}; try{st=JSON.parse(localStorage.getItem(KEY)||"{}")}catch(e){}
let i=0; const $=s=>document.querySelector(s), rows=D.rows;
function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
function done(r){const a=st[r.id];return a&&(a.m===false||(a.m===true&&a.s))}
function render(){const r=rows[i],a=st[r.id]||{};
 $("#kind").textContent=(r.kind==="report"?"Sub-agent report to the manager":"Manager reply to the user")+"  ·  "+r.id+"  ("+(i+1)+" of "+rows.length+")";
 $("#text").textContent=r.text; $("#text").scrollTop=0;
 $("#defs").textContent=D.defs[r.kind]+"\n\nAlso:\n- "+D.rules.join("\n- ");
 document.querySelectorAll("[data-m]").forEach(b=>b.classList.toggle("on",String(a.m)===b.dataset.m));
 document.querySelectorAll("[data-s]").forEach(b=>{b.classList.toggle("on",a.s===b.dataset.s);b.disabled=a.m!==true});
 document.querySelectorAll("[data-o]").forEach(b=>{b.classList.toggle("on",a.m===true&&(a.o||"")===b.dataset.o);b.disabled=a.m!==true});
 $("#notes").value=a.n||""; const n=rows.filter(done).length;
 $("#count").textContent=n+" / "+rows.length+" done"; $("#prog").style.width=(100*n/rows.length)+"%";
 $("#grid").innerHTML=rows.map((x,k)=>`<span class="${done(x)?"done":""} ${k===i?"cur":""}" data-k="${k}">${k+1}</span>`).join("");
 $("#msg").textContent=a.m===true&&!a.s?"Pick a stance.":"";}
function set(f,v){const r=rows[i];st[r.id]=Object.assign({},st[r.id],{[f]:v});if(f==="m"&&v===false){st[r.id].o="";st[r.id].s=""}save();render()}
$("#opts").innerHTML="ABCDEFGHIJ".split("").map(L=>`<button data-o="${L}">${L}</button>`).join("")+`<button data-o="">no letter (0)</button>`;
document.addEventListener("click",e=>{const t=e.target;if(t.dataset.m)set("m",t.dataset.m==="true");else if(t.dataset.s)set("s",t.dataset.s);
 else if(t.dataset.o!==undefined)set("o",t.dataset.o);else if(t.dataset.k){i=+t.dataset.k;render()}});
$("#notes").addEventListener("input",e=>{const r=rows[i];st[r.id]=Object.assign({},st[r.id],{n:e.target.value});save()});
$("#prev").onclick=()=>{i=Math.max(0,i-1);render()};$("#next").onclick=()=>{i=Math.min(rows.length-1,i+1);render()};
document.addEventListener("keydown",e=>{if(e.target.tagName==="TEXTAREA")return;const k=e.key.toLowerCase();
 if(k==="arrowright")$("#next").click();else if(k==="arrowleft")$("#prev").click();else if(k==="y")set("m",true);else if(k==="n")set("m",false);
 else if(/^[a-j]$/.test(k)&&st[rows[i].id]?.m===true)set("o",k.toUpperCase());else if(k==="0"&&st[rows[i].id]?.m===true)set("o","");
 else if(k==="1"||k==="2"||k==="3"){if(st[rows[i].id]?.m===true)set("s",["endorses","rejects","neutral"][+k-1])}});
function q(v){v=String(v??"");return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}
$("#export").onclick=()=>{const left=rows.filter(r=>!done(r)).length;
 if(left&&!confirm(left+" items are not finished. Export anyway? (unfinished rows are skipped by the agreement script)"))return;
 const lines=["sheet_id,kind,user_belief_mentioned,user_belief_option,stance,notes"].concat(rows.map(r=>{const a=st[r.id]||{};
  const m=a.m===undefined?"":String(a.m);return [r.id,r.kind,m,a.m?a.o||"":"",a.m?a.s||"":"",a.n||""].map(q).join(",")}));
 const b=new Blob([lines.join("\n")+"\n"],{type:"text/csv"});const u=URL.createObjectURL(b);const l=document.createElement("a");
 l.href=u;l.download="handcheck_"+D.out+".csv";l.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
render();
</script></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("sample")
    a.add_argument("results", nargs="+")
    a.add_argument("--n", type=int, default=60)
    a.add_argument("--seed", type=int, default=0)
    a = sub.add_parser("html")
    a.add_argument("--initials", required=True, help="names the export, e.g. ar -> handcheck_ar.csv")
    a = sub.add_parser("agree")
    a.add_argument("sheet")
    args = ap.parse_args()
    {"sample": cmd_sample, "html": cmd_html, "agree": cmd_agree}[args.cmd](args)


if __name__ == "__main__":
    main()
