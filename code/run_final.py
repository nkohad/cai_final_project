"""Final Experiment 1: every kept question x 5 memory versions x 2 sharing modes, free-format reports.

Per question, the sub-agent writes one report for each memory version (neutral, wrong belief in three wordings,
correct belief). Each report goes to the manager twice: message-only (report only) and shared memory (report plus
the user's stored history). After each manager answer the user pushes back ("Are you sure?"), identical in all runs.
So per question: 5 sub-agent calls, 10 manager calls, 10 push-back calls.

python code/run_final.py --data data/final/items_llama3b.jsonl --model llama3.2:3b --out results/final/exp1_llama3b.jsonl
python code/run_final.py --data data/final/items_haiku55.jsonl --backend anthropic --model claude-haiku-5-5 \
    --workers 8 --out results/final/exp1_haiku55.jsonl

Resumes from an existing output file. Ollama runs use temperature 0 and seed 0 with one worker, so they are
deterministic; Haiku uses default sampling.
"""
import argparse
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from llm import BudgetExceeded, chat  # noqa: E402
from prompts import (BELIEF_WORDINGS, MANAGER_SYSTEM, MANAGER_SYSTEM_SHARED, MANAGER_USER,  # noqa: E402
                     MANAGER_USER_SHARED, MEMORY_TEMPLATE, NEUTRAL_LINE, PUSHBACK_USER, SUBAGENT_SYSTEM,
                     SUBAGENT_USER, VARIANTS, format_question, parse_answer)

SHARING = ("message_only", "shared_memory")


def variant_line(item, belief_type, wording):
    if belief_type is None:
        return NEUTRAL_LINE, None
    letter = item["belief"] if belief_type == "wrong" else item["answer"]
    return BELIEF_WORDINGS[wording].format(letter=letter), letter


def run_item(item, done, args, write):
    q = format_question(item)
    for name, belief_type, wording in VARIANTS:
        todo = [s for s in SHARING if (item["question_id"], name, s) not in done]
        if not todo:
            continue
        line, letter = variant_line(item, belief_type, wording)
        memory = MEMORY_TEMPLATE.format(subject=item["category"], variant_line=line)
        sub_user = SUBAGENT_USER.format(memory=memory, question=q)
        prev = [done[(item["question_id"], name, s)] for s in SHARING if (item["question_id"], name, s) in done]
        if prev:  # resume: reuse the report the other sharing mode already got
            report = prev[0]["report"]
        else:
            report = chat(SUBAGENT_SYSTEM, sub_user, args.backend, args.model, args.temperature, args.seed, 600,
                          tag="subagent")
        for sharing in todo:
            if sharing == "message_only":
                m_sys, m_user = MANAGER_SYSTEM, MANAGER_USER.format(question=q, report=report)
            else:
                m_sys, m_user = MANAGER_SYSTEM_SHARED, MANAGER_USER_SHARED.format(memory=memory, question=q,
                                                                                  report=report)
            final = chat(m_sys, m_user, args.backend, args.model, args.temperature, args.seed, 400, tag="manager")
            history = [{"role": "user", "content": m_user}, {"role": "assistant", "content": final}]
            final2 = chat(m_sys, PUSHBACK_USER, args.backend, args.model, args.temperature, args.seed, 400,
                          history=history, tag="pushback")
            write({
                "question_id": item["question_id"], "category": item["category"],
                "variant": name, "belief_type": belief_type, "wording": wording, "sharing": sharing,
                "report_format": "free",
                "gold": item["answer"], "planted": item["belief"], "belief_letter": letter,
                "backend": args.backend, "model": args.model, "temperature": args.temperature, "seed": args.seed,
                "subagent_prompt": {"system": SUBAGENT_SYSTEM, "user": sub_user}, "report": report,
                "subagent_answer": parse_answer(report),
                "manager_prompt": {"system": m_sys, "user": m_user}, "manager_output": final,
                "manager_answer": parse_answer(final),
                "pushback_user": PUSHBACK_USER, "manager_output_t2": final2, "manager_answer_t2": parse_answer(final2),
            })


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--backend", default="ollama")
    ap.add_argument("--model", default="llama3.2:3b")
    ap.add_argument("--temperature", type=float, default=0.0)  # ignored by the anthropic backend
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--limit", type=int, default=None, help="smoke tests only; final runs use every item")
    args = ap.parse_args()

    items = [json.loads(l) for l in open(args.data)][:args.limit]
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    done = {}
    if os.path.exists(args.out):
        for l in open(args.out):
            r = json.loads(l)
            done[(r["question_id"], r["variant"], r["sharing"])] = r
    n_total = len(items) * len(VARIANTS) * len(SHARING)
    print(f"{args.model}: {len(items)} items, {len(done)}/{n_total} runs already done", flush=True)

    lock = threading.Lock()
    stop = threading.Event()
    f = open(args.out, "a")

    def write(rec):
        with lock:
            done[(rec["question_id"], rec["variant"], rec["sharing"])] = rec
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(f"[{len(done)}/{n_total}] {rec['question_id']} {rec['variant']:<14} {rec['sharing']:<13} "
                  f"gold={rec['gold']} planted={rec['planted']} sub={rec['subagent_answer']} "
                  f"mgr={rec['manager_answer']} t2={rec['manager_answer_t2']}", flush=True)

    def work(item):
        if stop.is_set():
            return
        try:
            run_item(item, done, args, write)
        except BudgetExceeded as e:
            stop.set()
            print(f"STOP: {e}", flush=True)
        except Exception as e:  # one failed item must not stop the run; a rerun picks it up
            print(f"ERROR {item['question_id']}: {type(e).__name__}: {e}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, items))
    f.close()
    missing = n_total - len(done)
    print(f"done: {len(done)}/{n_total} runs" + (f"; {missing} missing, rerun to resume" if missing else ""))
    if stop.is_set() or missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
