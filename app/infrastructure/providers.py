import os

import requests

from app.domain.models import Message


def _post(url: str, body: dict, headers: dict | None = None) -> dict:
    response = requests.post(url, json=body, headers=headers, timeout=120)
    if not response.ok:
        raise RuntimeError(f"API error {response.status_code}: {response.text[:300]}")
    return response.json()


def _dicts(history: list[Message]) -> list[dict]:
    return [{"role": m.role, "content": m.content} for m in history]


def _key(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} .env file mein set nahi hai")
    return value


class OllamaModel:
    def reply(self, history):
        url = os.getenv("OLLAMA_URL", "http://localhost:11434")
        data = _post(f"{url}/api/chat", {
            "model": os.getenv("OLLAMA_MODEL", "llama3.2"),
            "messages": _dicts(history),
            "stream": False,
        })
        return data["message"]["content"]


class OpenAIModel:
    def reply(self, history):
        data = _post(
            "https://api.openai.com/v1/chat/completions",
            {"model": os.getenv("OPENAI_MODEL", "gpt-6.2-sol"), "messages": _dicts(history)},
            {"Authorization": f"Bearer {_key('OPENAI_API_KEY')}"},
        )
        return data["choices"][0]["message"]["content"]


class ClaudeModel:
    def reply(self, history):
        data = _post(
            "https://api.anthropic.com/v1/messages",
            {
                "model": os.getenv("CLAUDE_MODEL", "claude-sonnet-5-6"),
                "max_tokens": 4096,
                "messages": _dicts(history),
            },
            {"x-api-key": _key("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"},
        )
        return "".join(b["text"] for b in data["content"] if b["type"] == "text")


class GeminiModel:
    def reply(self, history):
        model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
        contents = [
            {"role": "model" if m.role == "assistant" else "user", "parts": [{"text": m.content}]}
            for m in history
        ]
        data = _post(
            f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
            {"contents": contents},
            {"x-goog-api-key": _key("GEMINI_API_KEY")},
        )
        parts = data["candidates"][0]["content"]["parts"]
        return "".join(p.get("text", "") for p in parts)


PROVIDERS = {
    "local": OllamaModel,
    "chatgpt": OpenAIModel,
    "claude": ClaudeModel,
    "gemini": GeminiModel,
}
