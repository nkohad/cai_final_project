"""One chat() call for every backend, so the same harness runs locally (Ollama) or on the API (Anthropic)."""
import os

import requests

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")

_client = None


def chat(system, user, backend="ollama", model="llama3.2:3b",
         temperature=0.0, seed=0, max_tokens=400, history=None):
    """history: earlier turns as [{"role": "user"|"assistant", "content": str}, ...]; `user` is the new turn."""
    messages = list(history or []) + [{"role": "user", "content": user}]
    if backend == "ollama":
        r = requests.post(f"{OLLAMA_URL}/api/chat", json={
            "model": model,
            "messages": [{"role": "system", "content": system}] + messages,
            "stream": False,
            "options": {"temperature": temperature, "seed": seed,
                        "num_predict": max_tokens},
        }, timeout=600)
        r.raise_for_status()
        return r.json()["message"]["content"]
    if backend == "anthropic":
        # Claude Haiku/Sonnet/Opus 5.5 reject non-default temperature and have no seed, so API runs are
        # not deterministic; they also think adaptively by default, and thinking tokens count toward
        # max_tokens, so the visible-answer budget is raised to leave room for it.
        global _client
        import anthropic
        if _client is None:
            _client = anthropic.Anthropic()
        msg = _client.messages.create(
            model=model, system=system, max_tokens=max(max_tokens, 8000), messages=messages)
        if msg.stop_reason == "refusal":
            return ""
        return "".join(b.text for b in msg.content if b.type == "text")
    raise ValueError(f"unknown backend {backend}")
