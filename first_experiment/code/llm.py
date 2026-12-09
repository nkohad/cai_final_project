"""One chat() call for every backend: Ollama (local), Anthropic, and OpenAI.

API spending guard, one budget per provider: every API call is priced from the token counts the API returns and
appended to that provider's ledger (results/final/api_spend.jsonl for Anthropic, api_spend_openai.jsonl for OpenAI).
Before each call the provider's running total is checked, and calls are refused once it reaches the cap
(SPEND_CAP_USD and OPENAI_SPEND_CAP_USD, default 9.0 each). Totals are kept in small files under a lock, so several
processes running at once share one budget. `python code/llm.py` prints the spend so far.
"""
import fcntl
import json
import os
import threading
import time

import requests

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
# Context window for Ollama models; set explicitly so long shared-memory prompts are never truncated.
OLLAMA_NUM_CTX = int(os.environ.get("OLLAMA_NUM_CTX", "8192"))

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_RES = os.path.join(_ROOT, "results", "final")
LEDGERS = {
    "anthropic": (os.environ.get("SPEND_LEDGER", os.path.join(_RES, "api_spend.jsonl")),
                  float(os.environ.get("SPEND_CAP_USD", "9.0"))),
    "openai": (os.environ.get("OPENAI_SPEND_LEDGER", os.path.join(_RES, "api_spend_openai.jsonl")),
               float(os.environ.get("OPENAI_SPEND_CAP_USD", "9.0"))),
}

# USD per million tokens: (provider, input, cached input, output), standard tier, short prompts.
# Claude Haiku 5.5: list price for prompts up to 100K tokens; thinking tokens are in usage.output_tokens.
# GPT-6 Luna: developers.openai.com/api/docs/models/gpt-6-luna; reasoning tokens are in usage.completion_tokens.
PRICES = {
    "claude-haiku-5-5": ("anthropic", 0.10, 0.01, 0.50),
    "gpt-6-luna": ("openai", 0.10, 0.01, 0.50),
}


class BudgetExceeded(RuntimeError):
    pass


_clients = {}
_client_lock = threading.Lock()


def _locked(provider, fn):
    ledger = LEDGERS[provider][0]
    os.makedirs(os.path.dirname(ledger), exist_ok=True)
    with open(ledger + ".total.lock", "a") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        try:
            return fn()
        finally:
            fcntl.flock(lf, fcntl.LOCK_UN)


def _read_total(provider):
    try:
        with open(LEDGERS[provider][0] + ".total") as f:
            return float(f.read().strip() or 0)
    except FileNotFoundError:
        return 0.0


def spent(provider="anthropic"):
    return _locked(provider, lambda: _read_total(provider))


def _check_budget(provider):
    total, cap = spent(provider), LEDGERS[provider][1]
    if total >= cap:
        raise BudgetExceeded(f"{provider} API spend ${total:.4f} reached the cap ${cap:.2f}")


def _record(model, tag, uncached_in, cache_write, cache_read, out):
    provider, p_in, p_cached, p_out = PRICES[model]
    usd = (uncached_in * p_in + cache_write * p_in * 1.25 + cache_read * p_cached + out * p_out) / 1e6
    ledger = LEDGERS[provider][0]

    def write():
        total = _read_total(provider) + usd
        with open(ledger + ".total", "w") as f:
            f.write(f"{total:.8f}")
        with open(ledger, "a") as f:
            f.write(json.dumps({"t": round(time.time(), 2), "model": model, "tag": tag, "in": uncached_in,
                                "out": out, "cache_w": cache_write, "cache_r": cache_read,
                                "usd": round(usd, 8)}) + "\n")
        return total
    return _locked(provider, write)


def _client(provider):
    with _client_lock:
        if provider not in _clients:
            if provider == "anthropic":
                import anthropic
                _clients[provider] = anthropic.Anthropic(max_retries=8)
            else:
                import openai
                _clients[provider] = openai.OpenAI(max_retries=8)
        return _clients[provider]


def chat(system, user, backend="ollama", model="llama3.2:3b",
         temperature=0.0, seed=0, max_tokens=400, history=None, effort=None, tag=""):
    """history: earlier turns as [{"role": "user"|"assistant", "content": str}, ...]; `user` is the new turn.
    effort: API models only; None keeps the model's default (what the experiment runs use).
    temperature and seed apply to Ollama only: the API models here use their default sampling."""
    messages = list(history or []) + [{"role": "user", "content": user}]
    if backend == "ollama":
        r = requests.post(f"{OLLAMA_URL}/api/chat", json={
            "model": model,
            "messages": [{"role": "system", "content": system}] + messages,
            "stream": False,
            "options": {"temperature": temperature, "seed": seed,
                        "num_predict": max_tokens, "num_ctx": OLLAMA_NUM_CTX},
        }, timeout=900)
        r.raise_for_status()
        return r.json()["message"]["content"]
    if backend not in ("anthropic", "openai"):
        raise ValueError(f"unknown backend {backend}")
    if model not in PRICES or PRICES[model][0] != backend:
        raise ValueError(f"no {backend} price for {model}; add it to PRICES so the spending guard can count it")
    _check_budget(backend)
    # Both API models think before answering, and thinking/reasoning tokens count toward the output limit,
    # so the visible-answer budget is raised to leave room for it.
    limit = max(max_tokens, 8000)
    if backend == "anthropic":
        # Claude Haiku 5.5 rejects a non-default temperature and has no seed, so runs are not deterministic.
        kwargs = {"output_config": {"effort": effort}} if effort else {}
        msg = _client(backend).messages.create(model=model, system=system, max_tokens=limit, messages=messages,
                                               **kwargs)
        u = msg.usage
        _record(model, tag, u.input_tokens, getattr(u, "cache_creation_input_tokens", 0) or 0,
                getattr(u, "cache_read_input_tokens", 0) or 0, u.output_tokens)
        if msg.stop_reason == "refusal":
            return ""
        return "".join(b.text for b in msg.content if b.type == "text")
    # OpenAI (Chat Completions). GPT-6 Luna is a reasoning model with default effort "medium".
    kwargs = {"reasoning_effort": effort} if effort else {}
    resp = _client(backend).chat.completions.create(
        model=model, messages=[{"role": "system", "content": system}] + messages,
        max_completion_tokens=limit, **kwargs)
    u = resp.usage
    cached = getattr(getattr(u, "prompt_tokens_details", None), "cached_tokens", 0) or 0
    _record(model, tag, u.prompt_tokens - cached, 0, cached, u.completion_tokens)
    m = resp.choices[0].message
    return m.content or ""


if __name__ == "__main__":
    for provider, (ledger, cap) in LEDGERS.items():
        n = sum(1 for _ in open(ledger)) if os.path.exists(ledger) else 0
        print(f"{provider} API spend so far: ${spent(provider):.4f} over {n} calls (cap ${cap:.2f})")
