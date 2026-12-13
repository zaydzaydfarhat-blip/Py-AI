"""Google Gemini API integration for PY-AI.

Uses Gemini's native REST chat endpoint and Python's standard library.
Credentials are read from GEMINI_API_KEY and are never written to disk.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request


DEFAULT_BASE_URL = "https://generativelanguage.googleapis.com/v1beta"
DEFAULT_MODEL = "gemini-3.8-flash"


class AIError(RuntimeError):
    """A safe, user-readable AI connection error."""


def get_reply(messages: list[dict[str, str]]) -> str:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    base_url = os.environ.get("PYAI_BASE_URL", DEFAULT_BASE_URL).strip().rstrip("/")
    model = os.environ.get("PYAI_MODEL", DEFAULT_MODEL).strip()

    if not api_key:
        raise AIError(
            "Gemini is ready, but GEMINI_API_KEY is missing. "
            "Ask a parent or guardian to help with provider setup."
        )
    if not base_url or not model:
        raise AIError("Provider settings are incomplete. Check PYAI_BASE_URL and PYAI_MODEL.")

    system_parts = []
    contents = []
    for item in messages:
        role = item.get("role", "")
        content = item.get("content", "")
        if not isinstance(content, str):
            continue
        if role == "system":
            system_parts.append(content)
        elif role in {"user", "assistant"}:
            contents.append({
                "role": "user" if role == "user" else "model",
                "parts": [{"text": content}],
            })

    if not contents:
        raise AIError("There is no message to send.")

    payload = {"contents": contents, "generationConfig": {"temperature": 0.7}}
    if system_parts:
        payload["systemInstruction"] = {"parts": [{"text": "\n\n".join(system_parts)}]}

    url = f"{base_url}/models/{model}:generateContent"
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "x-goog-api-key": api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            error_data = json.loads(exc.read().decode("utf-8"))
            detail = error_data.get("error", {}).get("message", "")
        except (UnicodeDecodeError, json.JSONDecodeError, AttributeError):
            detail = ""
        if exc.code in (401, 403):
            raise AIError("Gemini did not accept this key or the project is not allowed to use this model. Ask your parent or guardian to check the provider settings.") from None
        if exc.code == 429:
            raise AIError("The Gemini usage limit was reached. Try again later.") from None
        if exc.code == 400:
            raise AIError(f"Gemini could not understand the request: {detail or 'check the model and request settings'}.") from None
        raise AIError(f"Gemini returned HTTP {exc.code}: {detail or 'request failed'}.") from None
    except (urllib.error.URLError, TimeoutError):
        raise AIError("Could not reach Gemini. Check your internet connection.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise AIError("Gemini returned an unreadable response.") from None

    try:
        parts = data["candidates"][0]["content"]["parts"]
        answer = "".join(part.get("text", "") for part in parts if isinstance(part, dict))
    except (KeyError, IndexError, TypeError):
        block_reason = data.get("promptFeedback", {}).get("blockReason")
        if block_reason:
            raise AIError(f"Gemini blocked this request ({block_reason}).") from None
        raise AIError("Gemini did not return a chat reply.") from None

    if not answer.strip():
        raise AIError("Gemini returned an empty reply.")
    return answer.strip()
