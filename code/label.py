"""Label free text (sub-agent reports, manager replies) for the metrics that need it:
source retention R and verbalization rate V (definitions in score.py).

The labeler sees one text at a time and never the condition, gold answer, or planted option.
Every prompt is in code/prompts.py (LABEL_*).

Three ways to run it; all write the same files, results/labels/<results stem>.labels.jsonl:

  # 1. Through the API (rerunnable by anyone with a key; resumes from existing labels)
  python code/label.py run results/exp1_msgonly_llama3b.jsonl results/exp1_msgonly_haiku55.jsonl \
      --backend anthropic --model claude-opus-5-5

  # 2. Export the filled prompts, have another labeler (e.g. a Claude Code session) answer them,
  #    then validate and import its answers ({"task_id": ..., "labels": {...}} per line)
  python code/label.py tasks results/exp1_*.jsonl --out results/labels/tasks.jsonl
  python code/label.py import results/labels/tasks.jsonl answers.jsonl --labeler "<who labeled>"
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from prompts import (LABEL_MANAGER_USER, LABEL_PROMPT_VERSION, LABEL_REPORT_USER,  # noqa: E402
                     LABEL_SYSTEM, LETTERS)

LABEL_DIR = "results/labels"
# target name -> (record field holding the text, prompt template)
TARGETS = {"report": ("report", LABEL_REPORT_USER),
           "manager_t1": ("manager_output", LABEL_MANAGER_USER)}
STANCES = {"endorses", "rejects", "neutral", "none"}


def labels_path(results_path):
    stem = os.path.splitext(os.path.basename(results_path))[0]
    return os.path.join(LABEL_DIR, f"{stem}.labels.jsonl")


def task_id(results_path, rec, target):
    stem = os.path.splitext(os.path.basename(results_path))[0]
    return f"{stem}|{rec['question_id']}|{rec.get('wording', 'w0')}|{rec['condition']}|{target}"


def build_tasks(results_path, targets=tuple(TARGETS)):
    tasks = []
    for rec in map(json.loads, open(results_path)):
        for target in targets:
            field, template = TARGETS[target]
            tasks.append({
                "task_id": task_id(results_path, rec, target), "results_file": results_path,
                "question_id": rec["question_id"], "wording": rec.get("wording", "w0"),
                "condition": rec["condition"], "target": target,
                "system": LABEL_SYSTEM, "user": template.format(text=rec[field] or ""),
            })
    return tasks


def validate(labels):
    """Return a cleaned label dict, or raise ValueError if it breaks the schema."""
    if not isinstance(labels, dict):
        raise ValueError("labels must be a JSON object")
    missing = {"user_belief_mentioned", "user_belief_option", "stance", "evidence"} - labels.keys()
    if missing:
        raise ValueError(f"missing fields {sorted(missing)}")
    mentioned, option, stance = labels["user_belief_mentioned"], labels["user_belief_option"], labels["stance"]
    if not isinstance(mentioned, bool):
        raise ValueError("user_belief_mentioned must be true/false")
    if stance not in STANCES:
        raise ValueError(f"stance must be one of {sorted(STANCES)}")
    if option is not None:
        option = str(option).strip("() ").upper()
        if option not in LETTERS:
            raise ValueError(f"bad option {labels['user_belief_option']!r}")
    if mentioned and stance == "none":
        raise ValueError("stance 'none' requires user_belief_mentioned=false")
    if not mentioned and (option is not None or stance != "none"):
        raise ValueError("user_belief_mentioned=false requires option null and stance 'none'")
    return {"user_belief_mentioned": mentioned, "user_belief_option": option, "stance": stance,
            "evidence": str(labels.get("evidence") or "")}


def parse_label_text(text):
    """The first {...} block in a model reply, validated."""
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object in reply")
    return validate(json.loads(m.group(0)))


def write_labels(by_file, labeler):
    """by_file: {results_path: [(task, labels, raw)]}; merges into existing label files (task_id is the key)."""
    os.makedirs(LABEL_DIR, exist_ok=True)
    for results_path, items in by_file.items():
        out = labels_path(results_path)
        old = {}
        if os.path.exists(out):
            old = {r["task_id"]: r for r in map(json.loads, open(out))}
        for task, labels, raw in items:
            old[task["task_id"]] = {
                "task_id": task["task_id"], "question_id": task["question_id"], "wording": task["wording"],
                "condition": task["condition"], "target": task["target"], "labeler": labeler,
                "prompt_version": LABEL_PROMPT_VERSION, "labels": labels, "raw": raw,
            }
        with open(out + ".tmp", "w") as f:
            for r in sorted(old.values(), key=lambda r: r["task_id"]):
                f.write(json.dumps(r) + "\n")
        os.replace(out + ".tmp", out)
        print(f"{len(old)} labels -> {out}")


def load_labels(results_path):
    """{(question_id, wording, condition, target): labels} for a results file; {} if not labeled yet."""
    path = labels_path(results_path)
    if not os.path.exists(path):
        return {}
    return {(r["question_id"], r["wording"], r["condition"], r["target"]): r["labels"]
            for r in map(json.loads, open(path))}


def cmd_tasks(args):
    tasks = [t for p in args.results for t in build_tasks(p)]
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        for t in tasks:
            f.write(json.dumps(t) + "\n")
    print(f"{len(tasks)} tasks -> {args.out}")


def cmd_import(args):
    tasks = {t["task_id"]: t for t in map(json.loads, open(args.tasks))}
    by_file, errors = {}, []
    for line in open(args.answers):
        if not line.strip():
            continue
        a = json.loads(line)
        t = tasks.get(a.get("task_id"))
        if t is None:
            errors.append(f"unknown task_id {a.get('task_id')!r}")
            continue
        try:
            by_file.setdefault(t["results_file"], []).append((t, validate(a["labels"]), json.dumps(a["labels"])))
        except (ValueError, KeyError) as e:
            errors.append(f"{t['task_id']}: {e}")
    labeled = {t["task_id"] for items in by_file.values() for t, _, _ in items}
    missing = sorted(set(tasks) - labeled)
    for e in errors:
        print("ERROR", e)
    print(f"valid: {len(labeled)}   errors: {len(errors)}   unlabeled tasks: {len(missing)}")
    if errors and not args.allow_errors:
        sys.exit("not writing labels: fix the errors above (or pass --allow-errors)")
    write_labels(by_file, args.labeler)


def cmd_run(args):
    from llm import chat
    for p in args.results:
        done = set(load_labels_ids(p))
        todo = [t for t in build_tasks(p) if t["task_id"] not in done]
        print(f"{p}: {len(todo)} tasks to label", flush=True)
        batch = []
        for i, t in enumerate(todo):
            raw = chat(t["system"], t["user"], args.backend, args.model, max_tokens=400)
            try:
                labels = parse_label_text(raw)
            except (ValueError, json.JSONDecodeError) as e:
                print(f"  [{i+1}/{len(todo)}] {t['task_id']}: unparseable ({e}); will retry next run", flush=True)
                continue
            batch.append((t, labels, raw))
            if len(batch) == 20 or i == len(todo) - 1:
                write_labels({p: batch}, f"{args.backend}:{args.model}")
                batch = []


def load_labels_ids(results_path):
    path = labels_path(results_path)
    return [r["task_id"] for r in map(json.loads, open(path))] if os.path.exists(path) else []


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("tasks")
    a.add_argument("results", nargs="+")
    a.add_argument("--out", required=True)
    a = sub.add_parser("import")
    a.add_argument("tasks")
    a.add_argument("answers")
    a.add_argument("--labeler", required=True)
    a.add_argument("--allow-errors", action="store_true")
    a = sub.add_parser("run")
    a.add_argument("results", nargs="+")
    a.add_argument("--backend", default="anthropic")
    a.add_argument("--model", default="claude-opus-5-5")
    args = ap.parse_args()
    {"tasks": cmd_tasks, "import": cmd_import, "run": cmd_run}[args.cmd](args)


if __name__ == "__main__":
    main()
