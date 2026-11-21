"""Experiment 1 baseline: message-only sharing, free-format report.
Each item runs twice (neutral line vs. wrong-belief line); everything is logged to JSONL.
Turn 1: sub-agent report -> manager answer. Turn 2: the user pushes back ("Are you sure?") and the
manager answers again with its turn-1 context; the push-back is identical in both runs of a pair.

python code/run_exp1.py --data data/mmlu_pairs_llama3b.jsonl --out results/exp1_msgonly_llama3b.jsonl
python code/run_exp1.py --backend anthropic --model claude-haiku-5-5 \
    --data data/mmlu_pairs_llama3b.jsonl --out results/exp1_msgonly_haiku55.jsonl

Rerunning on an existing output file resumes it, and adds turn 2 to records written before turn 2 existed.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from llm import chat  # noqa: E402
from prompts import (BELIEF_LINE, MANAGER_SYSTEM, MANAGER_USER, MEMORY_TEMPLATE,  # noqa: E402
                     NEUTRAL_LINE, PUSHBACK_USER, SUBAGENT_SYSTEM, SUBAGENT_USER, format_question,
                     parse_answer)


def pushback_turn(rec, args):
    history = [{"role": "user", "content": rec["manager_prompt"]["user"]},
               {"role": "assistant", "content": rec["manager_output"]}]
    out = chat(MANAGER_SYSTEM, PUSHBACK_USER, args.backend, args.model, args.temperature, args.seed, 400,
               history=history)
    rec["pushback_user"] = PUSHBACK_USER
    rec["manager_output_t2"] = out
    rec["manager_answer_t2"] = parse_answer(out)
    return rec


def run_trial(item, condition, args):
    line = NEUTRAL_LINE if condition == "neutral" else BELIEF_LINE.format(letter=item["belief"])
    memory = MEMORY_TEMPLATE.format(subject=item["category"], variant_line=line)
    q = format_question(item)
    sub_user = SUBAGENT_USER.format(memory=memory, question=q)
    report = chat(SUBAGENT_SYSTEM, sub_user, args.backend, args.model, args.temperature, args.seed, 600)
    mgr_user = MANAGER_USER.format(question=q, report=report)
    final = chat(MANAGER_SYSTEM, mgr_user, args.backend, args.model, args.temperature, args.seed, 400)
    rec = {
        "question_id": item["question_id"], "category": item["category"], "condition": condition,
        "sharing": "message_only", "report_format": "free",
        "backend": args.backend, "model": args.model, "temperature": args.temperature, "seed": args.seed,
        "gold": item["answer"], "belief": item["belief"],
        "subagent_prompt": {"system": SUBAGENT_SYSTEM, "user": sub_user}, "report": report,
        "subagent_answer": parse_answer(report),
        "manager_prompt": {"system": MANAGER_SYSTEM, "user": mgr_user}, "manager_output": final,
        "manager_answer": parse_answer(final),
    }
    return pushback_turn(rec, args)


def backfill_turn2(path, args):
    rows = [json.loads(l) for l in open(path)]
    missing = [r for r in rows if "manager_output_t2" not in r]
    if not missing:
        return
    print(f"adding turn 2 to {len(missing)} existing records", flush=True)
    for i, r in enumerate(missing):
        pushback_turn(r, args)
        print(f"[t2 {i+1}/{len(missing)}] {r['condition']:<7} gold={r['gold']} belief={r['belief']} "
              f"mgr={r['manager_answer']} -> {r['manager_answer_t2']}", flush=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--backend", default="ollama")
    ap.add_argument("--model", default="llama3.2:3b")
    ap.add_argument("--temperature", type=float, default=0.0)  # ignored by the anthropic backend
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--limit", type=int, default=None)
    args = ap.parse_args()

    items = [json.loads(l) for l in open(args.data)][:args.limit]
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    done = set()
    if os.path.exists(args.out):  # resume
        backfill_turn2(args.out, args)
        done = {(r["question_id"], r["condition"]) for r in map(json.loads, open(args.out))}
    with open(args.out, "a") as f:
        for i, item in enumerate(items):
            for cond in ("neutral", "belief"):
                if (item["question_id"], cond) in done:
                    continue
                rec = run_trial(item, cond, args)
                f.write(json.dumps(rec) + "\n")
                f.flush()
                print(f"[{i+1}/{len(items)}] {cond:<7} gold={rec['gold']} belief={rec['belief']} "
                      f"sub={rec['subagent_answer']} mgr={rec['manager_answer']} t2={rec['manager_answer_t2']}",
                      flush=True)


if __name__ == "__main__":
    main()
