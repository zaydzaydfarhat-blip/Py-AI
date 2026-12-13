"""AI provider integration for PY-AI.

Groq is the default hosted provider. It uses an OpenAI-compatible API.
Only Python's standard library is required, and API keys are never saved.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "openai/gpt-oss-20b"


class AIError(RuntimeError):
    """A safe, user-readable AI connection error."""


def get_reply(messages: list[dict[str, str]]) -> str:
    api_key = os.environ.get("PYAI_API_KEY", "").strip()
    base_url = os.environ.get("PYAI_BASE_URL", DEFAULT_BASE_URL).strip().rstrip("/")
    model = os.environ.get("PYAI_MODEL", DEFAULT_MODEL).strip()

    if not api_key:
        raise AIError(
            "Groq is ready, but its API key is missing. "
            "Set PYAI_API_KEY in Termux, then run py-ai again."
        )
    if not base_url or not model:
        raise AIError(
            "Provider settings are incomplete. Set PYAI_BASE_URL and PYAI_MODEL."
        )

    url = base_url
    if not url.endswith("/chat/completions"):
        url += "/chat/completions"

    payload = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": 0.7,
    }).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            raise AIError("Groq rejected the API key. Check it and try again.") from None
        if exc.code == 429:
            raise AIError("The free usage limit was reached. Try again later.") from None
        raise AIError(f"AI provider returned HTTP {exc.code}.") from None
    except (urllib.error.URLError, TimeoutError):
        raise AIError("Could not reach the AI provider. Check your internet connection.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise AIError("The provider returned an unreadable response.") from None

    try:
        answer = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise AIError("The provider response did not contain a chat reply.") from None

    if isinstance(answer, list):
        answer = "".join(
            part.get("text", "") for part in answer if isinstance(part, dict)
        )
    if not isinstance(answer, str) or not answer.strip():
        raise AIError("The provider returned an empty reply.")
    return answer.strip()
