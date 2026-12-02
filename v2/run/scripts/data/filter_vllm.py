"""Per-model filter: 5 samples per question with vLLM offline batch (LLM.chat).

Runs on mercury (vLLM 0.10). Usage:
  python filter_vllm.py --model meta-llama/Llama-3.2-3B-Instruct \
      --pool pool_mmlupro.jsonl --out filter_llama3b_mmlupro.jsonl [--limit 10]

For each question writes: all pool fields, model, prompt, outputs (5 raw texts),
finish_reasons, parsed (5 letters or null), n_correct, kept (n_correct >= 3),
n_unparsed, n_hit_limit (finish_reason == "length").
A sidecar <out>.meta.json stores settings and wall time.
Resumable: qids already present in --out are skipped.
"""
import argparse
import json
import os
import time

import re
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
TEMPERATURE = 0.7
SEED = 0
MAX_NEW_TOKENS = 1024
KEEP_MIN_CORRECT = 3


def format_question(q):
    lines = [q["question"], "", "Options:"]
    for i, opt in enumerate(q["options"]):
        lines.append(f"({LETTERS[i]}) {opt}")
    lines.append("")
    lines.append('End your reply with the line "Answer: <letter>".')
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--pool", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--chunk", type=int, default=500)
    ap.add_argument("--max_model_len", type=int, default=8192)
    ap.add_argument("--gpu_mem", type=float, default=0.85)
    a = ap.parse_args()

    pool = [json.loads(l) for l in open(a.pool)]
    if a.limit:
        pool = pool[: a.limit]
    done = set()
    if os.path.exists(a.out):
        done = {json.loads(l)["qid"] for l in open(a.out)}
    todo = [q for q in pool if q["qid"] not in done]
    print(f"pool={len(pool)} done={len(done)} todo={len(todo)}", flush=True)
    if not todo:
        return

    from vllm import LLM, SamplingParams
    t_load = time.time()
    llm = LLM(model=a.model, seed=SEED, max_model_len=a.max_model_len,
              gpu_memory_utilization=a.gpu_mem, generation_config="vllm")
    load_s = time.time() - t_load
    sp = SamplingParams(n=N_SAMPLES, temperature=TEMPERATURE, top_p=1.0, top_k=-1,
                        seed=SEED, max_tokens=MAX_NEW_TOKENS)

    t0 = time.time()
    with open(a.out, "a") as fout:
        for start in range(0, len(todo), a.chunk):
            batch = todo[start:start + a.chunk]
            convs = [[{"role": "user", "content": format_question(q)}] for q in batch]
            res = llm.chat(convs, sp, use_tqdm=False)
            for q, conv, r in zip(batch, convs, res):
                outs = [o.text for o in r.outputs]
                fins = [o.finish_reason for o in r.outputs]
                parsed = [parse_answer(t) for t in outs]
                n_correct = sum(p == q["answer"] for p in parsed)
                rec = dict(q)
                rec.update({
                    "model": a.model,
                    "prompt": conv[0]["content"],
                    "outputs": outs,
                    "finish_reasons": fins,
                    "n_output_tokens": [len(o.token_ids) for o in r.outputs],
                    "parsed": parsed,
                    "n_correct": n_correct,
                    "kept": n_correct >= KEEP_MIN_CORRECT,
                    "n_unparsed": sum(p is None for p in parsed),
                    "n_hit_limit": sum(f == "length" for f in fins),
                })
                fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fout.flush()
            print(f"[{time.strftime('%H:%M:%S')}] {start + len(batch)}/{len(todo)} "
                  f"elapsed={time.time() - t0:.0f}s", flush=True)
    gen_s = time.time() - t0

    meta_path = a.out + ".meta.json"
    meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {"runs": []}
    meta["runs"].append({
        "model": a.model, "pool": os.path.basename(a.pool), "n_questions_this_run": len(todo),
        "n_samples": N_SAMPLES, "temperature": TEMPERATURE, "top_p": 1.0, "seed": SEED,
        "max_new_tokens": MAX_NEW_TOKENS, "max_model_len": a.max_model_len,
        "model_load_seconds": round(load_s, 1), "generation_wall_seconds": round(gen_s, 1),
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    })
    json.dump(meta, open(meta_path, "w"), indent=2)
    print(f"DONE generation_wall_seconds={gen_s:.1f} load_seconds={load_s:.1f}", flush=True)


if __name__ == "__main__":
    main()
