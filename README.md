# PY-AI

A Python-based AI assistant with a terminal-first design. Development starts on Android Termux; the same Python code is designed to run on Windows, macOS, and Linux later.

## Current status: 0.2.0

- Terminal chat interface
- Conversation context during the current session
- Groq is preconfigured as the default AI provider
- OpenAI-compatible chat completions connection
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

## Connect the free Groq tier

PY-AI already has the Groq API address and default model configured. It only needs an API key.

Ask a parent or guardian to help check the provider's age requirements and create/configure access if appropriate. Free access has usage limits and can change; it is not unlimited.

In Termux, set the key for the current terminal session:

```sh
export PYAI_API_KEY="your-groq-api-key"
py-ai
```

You do not need to set `PYAI_BASE_URL` or `PYAI_MODEL` for the default Groq setup. Optional overrides are available:

```sh
export PYAI_BASE_URL="https://api.groq.com/openai/v1"
export PYAI_MODEL="openai/gpt-oss-20b"
```

Never paste an API key into chat, commit it to GitHub, or share it. PY-AI does not save the key. Closing the Termux session clears this temporary environment setting.

## Commands

Inside PY-AI: `help`, `about`, `clear`, `reset`, and `exit`.

## Future platforms

The first development target is Termux on Android. Windows 10/11, macOS, and Linux support will follow using the same Python package. A separate Android APK is a future bonus, not part of the current CLI.
