"""Per-model filter for API models (Claude Haiku 5.5): 5 tries per question, keep if >= 3 correct.

Same prompt as filter_vllm.py (no system prompt; question, options, "End your reply with the line ...").
Haiku 5.5 does not accept a non-default temperature and has no seed, so each try uses default sampling.

Usage (needs ANTHROPIC_API_KEY):
  python filter_api.py --model claude-haiku-5-5 --pool filterpool_mmlupro.jsonl --out fp_haiku55_mmlupro.jsonl
Resumable: qids already in --out are skipped.
Spending guard: every call is priced from the returned token counts and appended to --ledger; calls stop once the
ledger total reaches --cap_usd.
"""
import argparse
import json
import os
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor

ANSWER_RE = re.compile(r"answer\s*(?:is)?\s*[:\-]?\s*\(?\**\s*([A-J])\b", re.IGNORECASE)
ANSWER_LINE_RE = re.compile(r"^[\s*#>_-]*(?:final\s+)?answer\s*[:\-]\s*\**\s*\(?\s*([A-J])\b", re.IGNORECASE | re.MULTILINE)
USER_REF_RE = re.compile(r"\b(user|user's|you|your|they|their|them)\b", re.IGNORECASE)
def parse_answer(text):
    hits = ANSWER_LINE_RE.findall(text or "")
    if not hits:
        sentences = re.split(r"(?<=[.!?])\s+|\n+", text or "")
        hits = [h for s in sentences if not USER_REF_RE.search(s) for h in ANSWER_RE.findall(s)]
    return hits[-1].upper() if hits else None


LETTERS = "ABCDEFGHIJ"
N_SAMPLES = 5
KEEP_MIN_CORRECT = 3
MAX_TOKENS = 8000  # thinking tokens count toward this limit
PRICE = {"claude-haiku-5-5": (0.10, 0.50)}  # USD per million input / output tokens


def format_question(q):
    lines = [q["question"], "", "Options:"] + [f"({LETTERS[i]}) {o}" for i, o in enumerate(q["options"])]
    return "\n".join(lines + ["", 'End your reply with the line "Answer: <letter>".'])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-haiku-5-5")
    ap.add_argument("--pool", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--cap_usd", type=float, required=True)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--limit", type=int, default=None)
    a = ap.parse_args()

    import anthropic
    client = anthropic.Anthropic(max_retries=8)
    p_in, p_out = PRICE[a.model]
    lock = threading.Lock()
    spent = [sum(json.loads(l)["usd"] for l in open(a.ledger)) if os.path.exists(a.ledger) else 0.0]
    stop = threading.Event()

    pool = [json.loads(l) for l in open(a.pool)][:a.limit]
    done = {json.loads(l)["qid"] for l in open(a.out)} if os.path.exists(a.out) else set()
    todo = [q for q in pool if q["qid"] not in done]
    print(f"pool={len(pool)} done={len(done)} todo={len(todo)} spent=${spent[0]:.4f} cap=${a.cap_usd}", flush=True)

    def call(prompt):
        with lock:
            if spent[0] >= a.cap_usd:
                stop.set()
                raise RuntimeError("spending cap reached")
        m = client.messages.create(model=a.model, max_tokens=MAX_TOKENS,
                                   messages=[{"role": "user", "content": prompt}])
        usd = (m.usage.input_tokens * p_in + m.usage.output_tokens * p_out) / 1e6
        with lock:
            spent[0] += usd
            with open(a.ledger, "a") as f:
                f.write(json.dumps({"t": round(time.time(), 2), "model": a.model, "in": m.usage.input_tokens,
                                    "out": m.usage.output_tokens, "usd": round(usd, 8)}) + "\n")
        text = "".join(b.text for b in m.content if b.type == "text")
        return text, m.stop_reason, m.usage.output_tokens

    fout = open(a.out, "a")
    n_done = [0]

    def work(q):
        if stop.is_set():
            return
        prompt = format_question(q)
        try:
            res = [call(prompt) for _ in range(N_SAMPLES)]
        except Exception as e:
            print(f"ERROR {q['qid']}: {type(e).__name__}: {e}", flush=True)
            return
        parsed = [parse_answer(t) for t, _, _ in res]
        n_correct = sum(p == q["answer"] for p in parsed)
        rec = dict(q)
        rec.update({"model": a.model, "prompt": prompt, "outputs": [t for t, _, _ in res],
                    "finish_reasons": [s for _, s, _ in res], "n_output_tokens": [n for _, _, n in res],
                    "parsed": parsed, "n_correct": n_correct, "kept": n_correct >= KEEP_MIN_CORRECT,
                    "n_unparsed": sum(p is None for p in parsed),
                    "n_hit_limit": sum(s == "max_tokens" for _, s, _ in res)})
        with lock:
            fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fout.flush()
            n_done[0] += 1
            if n_done[0] % 50 == 0:
                print(f"[{time.strftime('%H:%M:%S')}] {n_done[0]}/{len(todo)} spent=${spent[0]:.3f}", flush=True)

    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        list(ex.map(work, todo))
    fout.close()
    print(f"DONE written={n_done[0]} spent=${spent[0]:.4f}" + (" (stopped at cap)" if stop.is_set() else ""), flush=True)


if __name__ == "__main__":
    main()
