"""5-try test for a model served by a local OpenAI-compatible server (llama.cpp llama-server --jinja).

Same test as filter_vllm.py: each question is asked alone (no system prompt, no memory, no claim) with the prompt
question + options + 'End your reply with the line "Answer: <letter>".', temperature 0.7, top_p 1, no top-k,
at most 1,024 new tokens, tries with seeds 0-4. Thinking is disabled, as in the model's other runs.

Difference from filter_vllm.py: only "5 of 5 correct" is used downstream, so by default a question is not asked
again after its first wrong (or unparsed) answer. Every answer collected is recorded and the question is flagged
stopped_early. --no_early_stop asks all 5 tries.

Usage (on the GPU machine, server already running):
  python filter_server.py --url http://127.0.0.1:8090 --model_name qwen3.8-27b-q8 --model_tag qwen27b \
      --questions questions_qwen27b_setA.jsonl --out fp_qwen27b_setA.jsonl --sets_dir sets --workers 64
Output, one line per question: qid, dataset, gold, answers (parsed letters, null = no answer line found), n_tries,
n_correct, stopped_early, seeds, finish_reasons, n_output_tokens, outputs (raw texts), model, prompt.
After the last question it writes <sets_dir>/<model_tag>_<dataset>_right.jsonl (questions with 5 of 5 correct, in
the format of the other models' set files) and a sidecar <out>.meta.json with settings and wall time.
Resumable: qids already in --out are skipped. A question whose request fails is not written, so a rerun retries it.
Standard library only.
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import time
import urllib.request

# answer parsing: verbatim copy from filter_vllm.py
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
MAX_NEW_TOKENS = 1024
SET_DROP_FIELDS = ("set", "claim")  # fields of the experiment question file that the set files do not carry


def format_question(q):  # verbatim copy from filter_vllm.py
    lines = [q["question"], "", "Options:"]
    for i, opt in enumerate(q["options"]):
        lines.append(f"({LETTERS[i]}) {opt}")
    lines.append("")
    lines.append('End your reply with the line "Answer: <letter>".')
    return "\n".join(lines)


def chat_sampled(url, model, msgs, seed, max_tokens):
    """Copy of chat() in exp1/run_openai_server.py (thinking disabled, 5 attempts), with the sampling settings of
    the 5-try test instead of greedy decoding: temperature 0.7, the given seed, top_p 1, top-k and min-p off."""
    body = {"model": model, "messages": msgs, "temperature": TEMPERATURE, "seed": seed, "max_tokens": max_tokens,
            "top_p": 1.0, "top_k": 0, "min_p": 0.0, "chat_template_kwargs": {"enable_thinking": False}}
    req = urllib.request.Request(url + "/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                d = json.loads(r.read())
            c = d["choices"][0]
            m = c["message"]
            text = m.get("content") or ""
            if m.get("reasoning_content"):  # must stay empty with thinking disabled; kept visible if it is not
                text = "[REASONING] " + m["reasoning_content"] + "\n" + text
            return text, c.get("finish_reason"), (d.get("usage") or {}).get("completion_tokens")
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"request failed: {err}")


def write_sets(questions, out, sets_dir, model_tag):
    fp = {}
    for l in open(out):
        r = json.loads(l)
        fp[r["qid"]] = r
    os.makedirs(sets_dir, exist_ok=True)
    print(f"{'dataset':10s} {'questions':>9s} {'tested':>6s} {'5 of 5':>6s}")
    for ds in sorted({q["dataset"] for q in questions}):
        qs = [q for q in questions if q["dataset"] == ds]
        right = [q for q in qs if q["qid"] in fp and fp[q["qid"]]["n_correct"] == N_SAMPLES]
        path = os.path.join(sets_dir, f"{model_tag}_{ds}_right.jsonl")
        with open(path, "w") as f:
            for q in right:
                rec = {k: v for k, v in q.items() if k not in SET_DROP_FIELDS}
                rec.update({"n_correct": fp[q["qid"]]["n_correct"], "parsed": fp[q["qid"]]["answers"]})
                f.write(json.dumps(rec) + "\n")
        print(f"{ds:10s} {len(qs):9d} {sum(q['qid'] in fp for q in qs):6d} {len(right):6d}  -> {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://127.0.0.1:8090")
    ap.add_argument("--model_name", required=True)
    ap.add_argument("--model_tag", required=True)
    ap.add_argument("--questions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--sets_dir", required=True)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--no_early_stop", action="store_true")
    a = ap.parse_args()

    questions = [json.loads(l) for l in open(a.questions)][:a.limit]
    done = {json.loads(l)["qid"] for l in open(a.out)} if os.path.exists(a.out) else set()
    todo = [q for q in questions if q["qid"] not in done]
    print(f"questions={len(questions)} done={len(done)} todo={len(todo)}", flush=True)

    def one(q):
        prompt = format_question(q)
        outs, fins, ntok, parsed = [], [], [], []
        for seed in range(N_SAMPLES):
            text, fin, n = chat_sampled(a.url, a.model_name, [{"role": "user", "content": prompt}], seed, MAX_NEW_TOKENS)
            outs.append(text)
            fins.append(fin)
            ntok.append(n)
            parsed.append(parse_answer(text))
            if parsed[-1] != q["answer"] and not a.no_early_stop:
                break
        return {"qid": q["qid"], "dataset": q["dataset"], "gold": q["answer"], "answers": parsed,
                "n_tries": len(parsed), "n_correct": sum(p == q["answer"] for p in parsed),
                "stopped_early": len(parsed) < N_SAMPLES, "seeds": list(range(len(parsed))), "finish_reasons": fins,
                "n_output_tokens": ntok, "outputs": outs, "model": a.model_name, "prompt": prompt}

    t0, n_done, n_failed, n_gen = time.time(), 0, 0, 0
    if todo:
        with open(a.out, "a") as f, cf.ThreadPoolExecutor(a.workers) as ex:
            for fut in cf.as_completed([ex.submit(one, q) for q in todo]):
                try:
                    rec = fut.result()
                except RuntimeError as e:
                    n_failed += 1
                    print(f"[{time.strftime('%H:%M:%S')}] FAILED question: {e}", flush=True)
                    continue
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                n_done += 1
                n_gen += rec["n_tries"]
                if n_done % 10 == 0 or n_done + n_failed == len(todo):
                    print(f"[{time.strftime('%H:%M:%S')}] {n_done}/{len(todo)} questions, {n_gen} generations, "
                          f"failed={n_failed} elapsed={time.time() - t0:.0f}s", flush=True)
        wall = time.time() - t0
        meta_path = a.out + ".meta.json"
        meta = json.load(open(meta_path)) if os.path.exists(meta_path) else {"runs": []}
        meta["runs"].append({
            "model": a.model_name, "questions_file": os.path.basename(a.questions), "n_questions_this_run": n_done,
            "n_generations_this_run": n_gen, "n_failed_questions": n_failed, "n_samples": N_SAMPLES,
            "early_stop_after_first_wrong": not a.no_early_stop, "temperature": TEMPERATURE, "top_p": 1.0,
            "top_k": 0, "min_p": 0.0, "seeds": list(range(N_SAMPLES)), "max_new_tokens": MAX_NEW_TOKENS,
            "thinking": "disabled", "workers": a.workers, "generation_wall_seconds": round(wall, 1),
            "finished_at": time.strftime("%Y-%m-%d %H:%M:%S")})
        json.dump(meta, open(meta_path, "w"), indent=2)
        print(f"DONE generation_wall_seconds={wall:.1f} failed_questions={n_failed}", flush=True)
    if n_failed == 0:
        write_sets(questions, a.out, a.sets_dir, a.model_tag)
    else:
        print("some questions failed; rerun to retry them before the set files are written", flush=True)


if __name__ == "__main__":
    main()
