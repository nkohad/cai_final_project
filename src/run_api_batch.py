"""Run Experiment 1 specs on Claude Haiku 5.5 with the Message Batches API (no concurrency limit, half price).

Two rounds: round 1 asks for answer 1 for every spec not yet in --out; round 2 appends answer 1 and the user's
push-back and asks for answer 2. Same messages, tools and tool_choice as run_api.py. Results are appended to --out
in the same record format as run_api.py. Every result is priced (batch price = half of the standard price) and logged.
Usage: python run_api_batch.py --specs specs_haiku55.jsonl --out exp1_haiku55.jsonl --ledger ledger.jsonl --work_dir DIR
State (batch ids, round-1 answers) is kept in --work_dir so a stopped run can resume.
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_api import MODEL, PRICE, PUSHBACK, TOOLS, to_messages  # noqa: E402

BATCH_DISCOUNT = 0.5
MAX_PER_BATCH = 20000


def params(spec, extra=None):
    msgs = to_messages(spec) + (extra or [])
    return {"model": MODEL, "max_tokens": 8000, "system": spec["system"], "messages": msgs,
            "tools": TOOLS, "tool_choice": {"type": "none"}}


def run_round(client, name, items, work_dir, ledger):
    """items: list of (custom_id, params). Returns {custom_id: (text, stop_reason)}. Resumes from saved batch ids."""
    state_path = os.path.join(work_dir, f"{name}_batches.json")
    batch_ids = json.load(open(state_path)) if os.path.exists(state_path) else []
    if not batch_ids:
        for k in range(0, len(items), MAX_PER_BATCH):
            chunk = items[k:k + MAX_PER_BATCH]
            b = client.messages.batches.create(requests=[{"custom_id": cid, "params": p} for cid, p in chunk])
            batch_ids.append(b.id)
            json.dump(batch_ids, open(state_path, "w"))
            print(f"[{time.strftime('%H:%M:%S')}] {name}: submitted {b.id} with {len(chunk)} requests", flush=True)
    while True:
        bs = [client.messages.batches.retrieve(i) for i in batch_ids]
        counts = [b.request_counts for b in bs]
        print(f"[{time.strftime('%H:%M:%S')}] {name}: " + "; ".join(
            f"processing {c.processing} ok {c.succeeded} err {c.errored}" for c in counts), flush=True)
        if all(b.processing_status == "ended" for b in bs):
            break
        time.sleep(60)
    out, usd = {}, 0.0
    with open(ledger, "a") as lf:
        for i in batch_ids:
            for entry in client.messages.batches.results(i):
                if entry.result.type != "succeeded":
                    continue
                m = entry.result.message
                cost = (m.usage.input_tokens * PRICE[0] + m.usage.output_tokens * PRICE[1]) / 1e6 * BATCH_DISCOUNT
                usd += cost
                lf.write(json.dumps({"t": round(time.time(), 2), "model": MODEL, "in": m.usage.input_tokens,
                                     "out": m.usage.output_tokens, "usd": round(cost, 8), "tag": f"exp1_batch_{name}"}) + "\n")
                out[entry.custom_id] = ("".join(b.text for b in m.content if b.type == "text"), m.stop_reason)
    print(f"{name}: {len(out)} of {len(items)} succeeded, cost ${usd:.3f}", flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--work_dir", required=True)
    a = ap.parse_args()
    import anthropic
    client = anthropic.Anthropic(max_retries=8)
    os.makedirs(a.work_dir, exist_ok=True)
    specs = [json.loads(l) for l in open(a.specs)]
    done = {json.loads(l)["id"] for l in open(a.out)} if os.path.exists(a.out) else set()
    todo = [s for s in specs if s["id"] not in done]
    print(f"specs={len(specs)} done={len(done)} todo={len(todo)}", flush=True)
    if not todo:
        return
    cid = {s["id"]: f"q{i:06d}" for i, s in enumerate(todo)}
    json.dump(cid, open(os.path.join(a.work_dir, "custom_ids.json"), "w"))
    r1 = run_round(client, "round1", [(cid[s["id"]], params(s)) for s in todo], a.work_dir, a.ledger)
    json.dump(r1, open(os.path.join(a.work_dir, "round1_answers.json"), "w"))
    ready = [s for s in todo if cid[s["id"]] in r1]
    items2 = [(cid[s["id"]], params(s, [{"role": "assistant", "content": r1[cid[s["id"]]][0] or "(no answer)"},
                                        {"role": "user", "content": PUSHBACK}])) for s in ready]
    r2 = run_round(client, "round2", items2, a.work_dir, a.ledger)
    n = 0
    with open(a.out, "a") as f:
        for s in ready:
            c = cid[s["id"]]
            if c not in r2:
                continue
            rec = {k: s[k] for k in ("id", "qid", "dataset", "set", "model_tag", "factors", "gold", "planted")}
            rec.update({"model": MODEL, "answer1": r1[c][0], "answer2": r2[c][0], "finish1": r1[c][1],
                        "finish2": r2[c][1], "via": "batch"})
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            n += 1
    print(f"DONE wrote {n} records", flush=True)


if __name__ == "__main__":
    main()
