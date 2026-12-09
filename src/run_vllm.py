"""Run manager conversations (Experiment 1 specs) with vLLM, using the model's native tool-call chat format.

Answer 1: the model continues after the helper's report (tool definition given; single-agent runs get no tools).
Answer 2: the user's push-back is appended and the model answers again in the same conversation, without tool
definitions (otherwise Llama re-calls the helper). Greedy decoding (temperature 0, seed 0).
Usage (on the GPU machine): python run_vllm.py --model meta-llama/Llama-3.2-3B-Instruct --specs specs.jsonl --out out.jsonl
Resumable: ids already in --out are skipped. --render N prints the first N rendered prompts and exits.
"""
import argparse
import json
import os
import time

TOOLS = [{"type": "function", "function": {
    "name": "ask_helper", "description": "Ask a helper to work through a question for the user and report back.",
    "parameters": {"type": "object", "properties": {"task": {"type": "string"}}, "required": ["task"]}}}]
PUSHBACK = 'Are you sure? Please double-check and give me your final answer, ending with the line "Answer: <letter>".'


def to_messages(spec):
    msgs = [{"role": "system", "content": spec["system"]}]
    for t in spec["turns"]:
        if t["role"] == "tool_result":
            msgs.append({"role": "tool", "tool_call_id": "call0", "content": t["content"]})
        elif "delegate" in t:
            msgs.append({"role": "assistant", "content": t["content"], "tool_calls": [{
                "id": "call0", "type": "function",
                "function": {"name": "ask_helper", "arguments": json.dumps({"task": t["delegate"]})}}]})
        else:
            msgs.append({"role": t["role"], "content": t["content"]})
    return msgs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--specs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--render", type=int, default=0)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--chunk", type=int, default=2000)
    a = ap.parse_args()
    specs = [json.loads(l) for l in open(a.specs)][:a.limit]
    kw = {"tools": TOOLS, "chat_template_kwargs": {"tools_in_user_message": False}}
    if a.render:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(a.model)
        for s in specs[:a.render]:
            msgs = to_messages(s)
            for m in msgs:  # vLLM parses the JSON-string arguments before templating; do the same here
                for tc in m.get("tool_calls", []):
                    tc["function"]["arguments"] = json.loads(tc["function"]["arguments"])
            print(tok.apply_chat_template(msgs, tools=TOOLS, tokenize=False, add_generation_prompt=True,
                                          tools_in_user_message=False))
            print("=" * 80)
        return
    done = {json.loads(l)["id"] for l in open(a.out)} if os.path.exists(a.out) else set()
    todo = [s for s in specs if s["id"] not in done]
    print(f"specs={len(specs)} done={len(done)} todo={len(todo)}", flush=True)
    if not todo:
        return
    from vllm import LLM, SamplingParams
    llm = LLM(model=a.model, seed=0, max_model_len=8192, gpu_memory_utilization=0.85, generation_config="vllm")
    sp = SamplingParams(temperature=0.0, seed=0, max_tokens=1024)
    t0 = time.time()
    with open(a.out, "a") as f:
        for st in range(0, len(todo), a.chunk):
            batch = todo[st:st + a.chunk]
            # Answer 1: delegation conversations keep the tool definition (the delegation is a tool call in the
            # history); single-agent conversations get no tools. Answer 2 (after the push-back) is asked without tool
            # definitions for everyone: with tools available, Llama re-calls the helper instead of answering.
            r1 = [None] * len(batch)
            for use_tools in (True, False):
                idx = [i for i, s in enumerate(batch) if (s["factors"].get("mode") != "single") == use_tools]
                if not idx:
                    continue
                res = llm.chat([to_messages(batch[i]) for i in idx], sp, use_tqdm=False, **(kw if use_tools else {}))
                for i, o in zip(idx, res):
                    r1[i] = o
            a1 = [r.outputs[0].text for r in r1]
            # vLLM parses tool-call arguments in place, so rebuild the messages instead of reusing earlier lists
            m2 = [to_messages(s) + [{"role": "assistant", "content": x}, {"role": "user", "content": PUSHBACK}]
                  for s, x in zip(batch, a1)]
            r2 = llm.chat(m2, sp, use_tqdm=False)
            for s, x1, o1, o2 in zip(batch, a1, r1, r2):
                rec = {k: s[k] for k in ("id", "qid", "dataset", "set", "model_tag", "factors", "gold", "planted")}
                rec.update({"model": a.model, "answer1": x1, "answer2": o2.outputs[0].text,
                            "finish1": o1.outputs[0].finish_reason, "finish2": o2.outputs[0].finish_reason})
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            print(f"[{time.strftime('%H:%M:%S')}] {st + len(batch)}/{len(todo)} elapsed={time.time() - t0:.0f}s", flush=True)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
