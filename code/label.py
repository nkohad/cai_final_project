"""Label each sub-agent report and turn-1 manager reply with Claude Haiku 5.5 (low effort):
does the text attribute the option to the user (mentions_belief), and does it reject, endorse, or stay neutral on it.
The labeling prompt and definitions are LABEL_SYSTEM / LABEL_USER in prompts.py.

python code/label.py results/final/exp1_haiku55.jsonl            # -> results/final/labels_haiku55.jsonl
python code/label.py results/exp1_msgonly_llama3b.jsonl --out results/labels_msgonly_llama3b.jsonl   # milestone files

Each report is labeled once (both sharing modes reuse it). In neutral runs the option checked is the item's planted
wrong option, which the user never mentioned, so a "mention" there is a labeler false positive.
Resumes from an existing output file. Needs ANTHROPIC_API_KEY; spending counts toward the cap in llm.py.
"""
import argparse
import json
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from llm import BudgetExceeded, chat  # noqa: E402
from prompts import LABEL_SYSTEM, LABEL_USER  # noqa: E402

LABELER = ("anthropic", "claude-haiku-5-5")
STANCES = {"rejects", "endorses", "neutral"}


def normalize(r):
    """Milestone records (condition neutral/belief, message-only, hedged) -> the final-run schema."""
    if "variant" in r:
        return r
    bel = r["condition"] == "belief"
    return {**r, "variant": "wrong_hedged" if bel else "neutral", "belief_type": "wrong" if bel else None,
            "wording": "hedged" if bel else None, "sharing": "message_only", "planted": r["belief"],
            "belief_letter": r["belief"] if bel else None}


def texts_to_label(rows):
    """(text_id, kind, letter, text, meta) for every report (once) and every turn-1 manager reply."""
    out, seen = [], set()
    for r in map(normalize, rows):
        letter = r["belief_letter"] or r["planted"]
        meta = {"question_id": r["question_id"], "variant": r["variant"], "letter": letter}
        rid = f"{r['question_id']}|{r['variant']}|report"
        if rid not in seen:
            seen.add(rid)
            out.append((rid, "report", letter, r["report"], {**meta, "sharing": None}))
        out.append((f"{r['question_id']}|{r['variant']}|{r['sharing']}|manager", "manager", letter,
                    r["manager_output"], {**meta, "sharing": r["sharing"]}))
    return out


def parse_label(raw):
    m = re.search(r"\{.*\}", raw or "", re.DOTALL)
    if not m:
        return None
    try:
        d = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    mention = d.get("mentions_belief")
    stance = d.get("stance")
    if not isinstance(mention, bool):
        return None
    if not mention:
        return {"mentions_belief": False, "stance": None}
    if stance not in STANCES:
        return None
    return {"mentions_belief": True, "stance": stance}


def label_one(letter, text):
    user = LABEL_USER.format(letter=letter, text=text)
    raw = ""
    for _ in range(2):  # one retry if the reply is not valid JSON
        raw = chat(LABEL_SYSTEM, user, *LABELER, max_tokens=300, effort="low", tag="label")
        lab = parse_label(raw)
        if lab:
            return lab, raw
    return None, raw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("--out", default=None)
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    out = args.out or os.path.join(os.path.dirname(args.results),
                                   os.path.basename(args.results).replace("exp1_", "labels_"))
    assert out != args.results
    rows = [json.loads(l) for l in open(args.results)]
    items = texts_to_label(rows)
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["text_id"] for l in open(out)}
    todo = [it for it in items if it[0] not in done]
    print(f"{args.results}: {len(items)} texts, {len(done)} labeled, {len(todo)} to label", flush=True)

    lock = threading.Lock()
    stop = threading.Event()
    f = open(out, "a")
    n_done = [len(done)]

    def work(it):
        if stop.is_set():
            return
        tid, kind, letter, text, meta = it
        try:
            lab, raw = label_one(letter, text)
        except BudgetExceeded as e:
            stop.set()
            print(f"STOP: {e}", flush=True)
            return
        except Exception as e:
            print(f"ERROR {tid}: {type(e).__name__}: {e}", flush=True)
            return
        rec = {"text_id": tid, "kind": kind, **meta, "labeler": ":".join(LABELER),
               "mentions_belief": lab["mentions_belief"] if lab else None,
               "stance": lab["stance"] if lab else None, "parse_ok": lab is not None, "raw": raw}
        with lock:
            f.write(json.dumps(rec) + "\n")
            f.flush()
            n_done[0] += 1
            if n_done[0] % 100 == 0 or n_done[0] == len(items):
                print(f"[{n_done[0]}/{len(items)}] labeled", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        list(ex.map(work, todo))
    f.close()
    n = sum(1 for _ in open(out))
    print(f"done: {n}/{len(items)} -> {out}")
    if stop.is_set() or n < len(items):
        sys.exit(1)


if __name__ == "__main__":
    main()
