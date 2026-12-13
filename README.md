# PY-AI

A Python-based AI agent with a terminal-first design. Development starts on Android Termux; the same Python code is designed to run on Windows, macOS, and Linux later.

## Current status: 0.2.0

- Terminal chat interface
- Conversation context during the current session
- AI provider adapter using the OpenAI-compatible chat completions format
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

Or run it without installing:

```sh
python -m py_ai
```

## Connect an AI provider

PY-AI currently supports providers that implement the OpenAI-compatible `/chat/completions` API.

Set these environment variables in the terminal before starting PY-AI:

- `PYAI_API_KEY` — provider API key
- `PYAI_BASE_URL` — provider API base URL
- `PYAI_MODEL` — model identifier

Example (replace the values with details from a provider you are authorized to use):

```sh
export PYAI_API_KEY="your-key"
export PYAI_BASE_URL="https://provider.example/v1"
export PYAI_MODEL="model-name"
py-ai
```

Do not paste API keys into chat, commit them to GitHub, or share them. Provider usage may have costs or limits; check with a parent or guardian before enabling a paid service.

## Commands

Inside PY-AI: `help`, `about`, `clear`, `reset`, and `exit`.

## Future platforms

The first development target is Termux on Android. Windows 10/11, macOS, and Linux support will follow using the same Python package. A separate Android APK is a future bonus, not part of the current CLI.
