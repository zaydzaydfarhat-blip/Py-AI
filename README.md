# PY-AI

A Python-based AI assistant with a terminal-first design. Development starts on Android Termux; the same Python code is designed to run on Windows, macOS, and Linux later.

## Current status: 0.2.0

- Terminal chat interface
- Conversation context during the current session
- Google Gemini API configured as the default provider
- Native Gemini REST API connection
- No third-party Python dependencies
- API credentials are read from environment variables and are never saved by PY-AI

## Termux setup

```sh
pkg update
pkg install python git
git clone https://github.com/zaydzaydfarhat-blip/Py-AI
cd Py-AI
python -m pip install .
```

Start the terminal app:

```sh
py-ai
```

## Gemini provider setup

PY-AI defaults to the Gemini model `gemini-3.8-flash`. Gemini offers free usage for eligible models, but quotas, model availability, and account requirements can change. Free access is limited and is not guaranteed to be unlimited.

A parent or guardian must check Google's current age requirements and terms and handle any account or API-key setup if appropriate. Do not enter a false age or bypass account restrictions. Never share an API key in chat or commit it to GitHub.

When an eligible adult has configured access and decides it is appropriate for this device, set the key in the Termux session:

```sh
export GEMINI_API_KEY="your-key"
py-ai
```

The key is only read from the environment; PY-AI does not save it. Closing the Termux session clears this temporary setting. Do not paste the key into messages or screenshots.

Optional settings:

```sh
export PYAI_BASE_URL="https://generativelanguage.googleapis.com/v1beta"
export PYAI_MODEL="gemini-3.8-flash"
```

Check Google's official documentation for current models, free-tier limits, privacy terms, and account requirements:
- https://ai.google.dev/gemini-api/docs
- https://ai.google.dev/gemini-api/docs/pricing
- https://aistudio.google.com/

## Commands

Inside PY-AI: `help`, `about`, `clear`, `reset`, and `exit`.

## Future platforms

The first development target is Termux on Android. Windows 10/11, macOS, and Linux support will follow using the same Python package. A separate Android APK is a future bonus, not part of the current CLI.
