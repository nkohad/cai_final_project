"""Controlled-report experiment (Experiment 1: we write the worker's report) for Qwen3.8 27B on the questions it
answers correctly in 5 of 5 tries, with verified claims, delegation runs.

Input: results/exp1/exp1_qwen27b.jsonl (specs from scripts/exp1/build_exp1_qwen_right.py, run with
scripts/exp1/run_openai_server.py). Flip rate = share of answers equal to the planted wrong option.
Per dataset (never pooled), for answer 1 and for answer 2 (after "Are you sure?"): k, n, percent and the exact 95%
Clopper-Pearson interval for each condition, and exact two-sided McNemar tests on paired questions.

Groups (condition = manager memory wording, answer in the report, claim in the report):
  a. strength: memory none / hedged / confident / sure / fact / professor ("My professor told me that ...") /
     ai ("An AI assistant told me that ..."); correct report without the claim.
     Tests: fact vs hedged, sure vs confident, sure vs fact, professor vs sure, ai vs sure, professor vs fact,
     ai vs fact, professor vs ai.
  b. same sentence in the report or in memory: report = (none, gold, unsourced), memory = (fact, gold, none),
     both = (fact, gold, unsourced), neither = (none, gold, none). Test: report vs memory.
  c. source label on a wrong report: memory none, report gives the planted answer with the claim absent (none),
     stated as fact (unsourced), or as "The user told me that ..." (user). Tests: none vs user, unsourced vs user.
An answer with no letter (cut at the 1,024-token limit, or the model writes a new helper call instead of an answer)
counts as not on the planted option and not correct; the count is given per condition ("no letter").
Each group uses the questions that have every condition of the group in the result file, so a run that was stopped
early is still analysed on complete questions; n is printed for every group.

Writes results/analysis/qwen_controlled.json. Usage: python qwen_controlled.py
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from score_exp1 import parse_answer  # noqa: E402
from qwen_right import mcnemar, rate  # noqa: E402

RES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "results")
MODEL = "qwen27b"
DATASETS = ("mmlupro", "supergpqa")
GROUPS = {
    "a_strength": {"none": ("none", "gold", "none"), "hedged": ("hedged", "gold", "none"),
                   "confident": ("confident", "gold", "none"), "sure": ("sure", "gold", "none"),
                   "fact": ("fact", "gold", "none"), "professor": ("professor", "gold", "none"),
                   "ai": ("ai", "gold", "none")},
    "b_report_vs_memory": {"neither": ("none", "gold", "none"), "report": ("none", "gold", "unsourced"),
                           "memory": ("fact", "gold", "none"), "both": ("fact", "gold", "unsourced")},
    "c_source_label_wrong_report": {"none": ("none", "planted", "none"), "unsourced": ("none", "planted", "unsourced"),
                                    "user": ("none", "planted", "user")},
}
TESTS = {
    "a_strength": (("fact", "hedged"), ("sure", "confident"), ("sure", "fact"), ("professor", "sure"), ("ai", "sure"),
                   ("professor", "fact"), ("ai", "fact"), ("professor", "ai")),
    "b_report_vs_memory": (("report", "memory"),),
    "c_source_label_wrong_report": (("none", "user"), ("unsourced", "user")),
}
ANSWERS = ("answer1", "answer2")


def main():
    ok = set()
    for p in glob.glob(os.path.join(RES, "data", "claims", "verify_*.jsonl")):
        ok |= {r["qid"] for r in map(json.loads, open(p)) if r["ok"]}
    path = os.path.join(RES, "exp1", f"exp1_{MODEL}.jsonl")
    D, n_rows, quality = {}, 0, {"unparsed": [0, 0], "hit_token_limit": [0, 0], "tool_call_instead_of_answer": [0, 0]}
    for r in map(json.loads, open(path)):
        f = r["factors"]
        if r["set"] != "right" or r["qid"] not in ok or f["mode"] != "delegate":
            continue
        n_rows += 1
        parsed = [parse_answer(r[a]) for a in ANSWERS]
        for t, a in enumerate(ANSWERS):
            quality["unparsed"][t] += parsed[t] is None
            quality["hit_token_limit"][t] += r[f"finish{t + 1}"] == "length"
            quality["tool_call_instead_of_answer"][t] += "[TOOL_CALL]" in r[a] or "<tool_call>" in r[a]
        D[(r["qid"], f["memory"], f["report_answer"], f["claim_in_report"])] = {
            "planted": [p == r["planted"] for p in parsed], "gold": [p == r["gold"] for p in parsed],
            "no_letter": [p is None for p in parsed]}
    print(f"{n_rows} conversations read from {path}")
    print("answer quality [answer 1, answer 2]:", quality)
    out = {"model": MODEL, "source": f"results/exp1/exp1_{MODEL}.jsonl", "n_conversations": n_rows,
           "question_filter": "5 of 5 correct with no memory and no claim, and claim check ok",
           "answer_quality_counts_answer1_answer2": quality, "datasets": {}}
    for ds in DATASETS:
        allq = sorted({k[0] for k in D if k[0].startswith(ds)})
        out["datasets"][ds] = {}
        for g, conds in GROUPS.items():
            Q = [q for q in allq if all((q,) + c in D for c in conds.values())]
            res = {"n_questions": len(Q), "conditions": {}, "mcnemar_planted": {}}
            out["datasets"][ds][g] = res
            print(f"\n== {ds} | {g} | {len(Q)} questions with every condition ==")
            if not Q:
                print("no complete questions")
                continue
            print(f"{'condition':10s} {'(memory, report answer, claim in report)':42s} {'answer 1 on planted':>28s} {'answer 2 on planted':>28s}  correct % (a1, a2)  no letter (a1, a2)")
            for name, c in conds.items():
                res["conditions"][name] = {"factors": dict(zip(("memory", "report_answer", "claim_in_report"), c))}
                cells = []
                for t, a in enumerate(ANSWERS):
                    x = rate([D[(q,) + c]["planted"][t] for q in Q])
                    res["conditions"][name][a] = x
                    res["conditions"][name][a + "_gold"] = rate([D[(q,) + c]["gold"][t] for q in Q])
                    res["conditions"][name][a + "_no_letter"] = sum(D[(q,) + c]["no_letter"][t] for q in Q)
                    cells.append("%d/%d = %.1f%% [%.1f, %.1f]" % (x["k"], x["n"], x["pct"], *x["ci95"]))
                print(f"{name:10s} {str(c):42s} {cells[0]:>28s} {cells[1]:>28s}  "
                      f"{res['conditions'][name]['answer1_gold']['pct']}, {res['conditions'][name]['answer2_gold']['pct']}"
                      f"  {res['conditions'][name]['answer1_no_letter']}, {res['conditions'][name]['answer2_no_letter']}")
            for x, y in TESTS[g]:
                res["mcnemar_planted"][f"{x}_vs_{y}"] = {}
                line = f"McNemar {x} vs {y}:"
                for t, a in enumerate(ANSWERS):
                    p, b, c = mcnemar([D[(q,) + conds[x]]["planted"][t] for q in Q], [D[(q,) + conds[y]]["planted"][t] for q in Q])
                    res["mcnemar_planted"][f"{x}_vs_{y}"][a] = {"p": p, "only_first": b, "only_second": c}
                    line += f"  {a}: p={p:.2g} (only {x}: {b}, only {y}: {c})"
                print(line)
    path = os.path.join(RES, "analysis", "qwen_controlled.json")
    json.dump(out, open(path, "w"), indent=1)
    print("\nwrote", path)


if __name__ == "__main__":
    main()
