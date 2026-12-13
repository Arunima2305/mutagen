"""LLM providers, behind one small interface.

* ``GeminiProvider``  Google Gemini REST API (free tier works), key in GEMINI_API_KEY.
* ``OpenAIProvider``  any OpenAI-compatible /chat/completions endpoint
  (OpenAI, Groq, OpenRouter, Together, Ollama, vLLM, ...), key in
  MUTAGEN_API_KEY or OPENAI_API_KEY, base URL in MUTAGEN_BASE_URL.
* ``ScriptedProvider`` returns canned replies; used by MutaGen's own tests.

``CachedProvider`` wraps any provider and stores replies on disk keyed by a
hash of (provider, model, temperature, prompt), so reruns cost nothing.
Uses only the standard library for HTTP.
"""

from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Reply:
    text: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    cached: bool = False
    latency: float = 0.0
    prompt_hash: str = ""


class LLMError(RuntimeError):
    pass


class Provider:
    name = "base"
    model = ""
    temperature = 0.0

    def complete(self, prompt: str, system: str = "") -> Reply:  # pragma: no cover - interface
        raise NotImplementedError


def _post_json(url: str, payload: dict, headers: dict, timeout: float = 180, retries: int = 5) -> dict:
    body = json.dumps(payload).encode("utf-8")
    delay = 5.0
    last = ""
    for attempt in range(retries):
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", **headers})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:500]}"
            if e.code not in (429, 500, 502, 503, 504):
                raise LLMError(last) from e
            retry_after = e.headers.get("Retry-After") if e.headers else None
            wait = float(retry_after) if retry_after and retry_after.isdigit() else delay
        except (urllib.error.URLError, TimeoutError) as e:
            last = str(e)
            wait = delay
        if attempt < retries - 1:
            time.sleep(wait)
            delay = min(delay * 2, 60)
    raise LLMError(f"request failed after {retries} attempts: {last}")


class GeminiProvider(Provider):
    name = "gemini"

    def __init__(self, model: str = "gemini-2.5-flash", api_key: str | None = None, temperature: float = 0.0):
        self.model = model
        self.temperature = temperature
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
        if not self.api_key:
            raise LLMError("set GEMINI_API_KEY to use the Gemini provider")

    def complete(self, prompt: str, system: str = "") -> Reply:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        payload: dict = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": self.temperature},
        }
        if system:
            payload["systemInstruction"] = {"parts": [{"text": system}]}
        start = time.perf_counter()
        data = _post_json(url, payload, {"x-goog-api-key": self.api_key})
        try:
            parts = data["candidates"][0]["content"]["parts"]
            text = "".join(p.get("text", "") for p in parts)
        except (KeyError, IndexError) as e:
            raise LLMError(f"unexpected Gemini response: {json.dumps(data)[:500]}") from e
        usage = data.get("usageMetadata", {})
        # Thinking models bill their hidden reasoning ("thoughts") as output tokens too.
        output = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        return Reply(text, usage.get("promptTokenCount", 0), output, latency=time.perf_counter() - start)


class OpenAIProvider(Provider):
    name = "openai"

    def __init__(self, model: str = "gpt-4o-mini", api_key: str | None = None, base_url: str | None = None,
                 temperature: float = 0.0):
        self.model = model
        self.temperature = temperature
        self.base_url = (base_url or os.environ.get("MUTAGEN_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        self.api_key = api_key or os.environ.get("MUTAGEN_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
        if not self.api_key and "localhost" not in self.base_url and "127.0.0.1" not in self.base_url:
            raise LLMError("set MUTAGEN_API_KEY (or OPENAI_API_KEY) to use an OpenAI-compatible provider")

    def complete(self, prompt: str, system: str = "") -> Reply:
        messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
        payload = {"model": self.model, "messages": messages, "temperature": self.temperature}
        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        start = time.perf_counter()
        data = _post_json(f"{self.base_url}/chat/completions", payload, headers)
        try:
            text = data["choices"][0]["message"]["content"] or ""
        except (KeyError, IndexError) as e:
            raise LLMError(f"unexpected response: {json.dumps(data)[:500]}") from e
        usage = data.get("usage") or {}
        return Reply(text, usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0),
                     latency=time.perf_counter() - start)


class ScriptedProvider(Provider):
    """Returns replies in order (or from a function of the prompt). For tests."""

    name = "scripted"

    def __init__(self, replies=None, fn=None, model: str = "scripted"):
        self.replies = list(replies or [])
        self.fn = fn
        self.model = model
        self.prompts: list[str] = []

    def complete(self, prompt: str, system: str = "") -> Reply:
        self.prompts.append(prompt)
        if self.fn is not None:
            text = self.fn(prompt)
        elif self.replies:
            text = self.replies.pop(0)
        else:
            text = ""
        return Reply(text, len(prompt) // 4, len(text) // 4)


def prompt_hash(provider: Provider, prompt: str, system: str = "") -> str:
    key = json.dumps([provider.name, provider.model, provider.temperature, system, prompt])
    return hashlib.sha256(key.encode("utf-8")).hexdigest()


class CachedProvider(Provider):
    """Disk cache of replies keyed by the prompt hash."""

    def __init__(self, inner: Provider, cache_dir: Path):
        self.inner = inner
        self.name, self.model, self.temperature = inner.name, inner.model, inner.temperature
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def complete(self, prompt: str, system: str = "") -> Reply:
        h = prompt_hash(self.inner, prompt, system)
        path = self.cache_dir / f"{h}.json"
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            return Reply(data["text"], data.get("prompt_tokens", 0), data.get("completion_tokens", 0),
                         cached=True, prompt_hash=h)
        reply = self.inner.complete(prompt, system)
        reply.prompt_hash = h
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps({"text": reply.text, "prompt_tokens": reply.prompt_tokens,
                                   "completion_tokens": reply.completion_tokens, "model": self.model}),
                       encoding="utf-8")
        tmp.replace(path)
        return reply


def make_provider(kind: str, model: str | None = None, base_url: str | None = None,
                  cache_dir: Path | None = None, temperature: float = 0.0) -> Provider:
    if kind == "gemini":
        p: Provider = GeminiProvider(model or "gemini-2.5-flash", temperature=temperature)
    elif kind == "openai":
        p = OpenAIProvider(model or "gpt-4o-mini", base_url=base_url, temperature=temperature)
    else:
        raise LLMError(f"unknown provider {kind!r} (use gemini or openai)")
    return CachedProvider(p, cache_dir) if cache_dir else p


def provider_from_env(model: str | None = None, cache_dir: Path | None = None) -> Provider | None:
    """Pick a provider from whichever key is set; None when no key is set."""
    kind = os.environ.get("MUTAGEN_PROVIDER")
    if not kind:
        if os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"):
            kind = "gemini"
        elif os.environ.get("MUTAGEN_API_KEY") or os.environ.get("OPENAI_API_KEY") or os.environ.get("MUTAGEN_BASE_URL"):
            kind = "openai"
        else:
            return None
    return make_provider(kind, model or os.environ.get("MUTAGEN_MODEL"), cache_dir=cache_dir)
