"""Command-line interface for PY-AI."""

from __future__ import annotations

import argparse
import platform
import sys

from .core import AIError, get_reply


BANNER = r"""
 ____  __   __       ___
|  _ \ \ \ / /      / _ \
| |_) | \ V / _____| | | |
|  __/   | | |_____| |_| |
|_|      |_|        \___/
"""

SYSTEM_MESSAGE = (
    "You are PY-AI, a helpful and careful AI assistant. "
    "Be clear, friendly, and honest when you do not know something."
)


def show_help() -> None:
    print("""
Commands:
  help       Show this help
  about      Show version and platform information
  clear      Clear the terminal
  reset      Clear conversation context
  exit       Close PY-AI

Any other text is sent to the configured AI provider.
""")


def run_chat() -> int:
    print(BANNER)
    print("PY-AI 0.2.0 — Termux-first terminal AI")
    print("Type 'help' for commands, or 'exit' to quit.\n")

    messages = [{"role": "system", "content": SYSTEM_MESSAGE}]

    while True:
        try:
            message = input("you > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPY-AI: Bye!")
            return 0

        if not message:
            continue

        command = message.lower()

        if command in {"exit", "quit"}:
            print("PY-AI: Bye!")
            return 0
        if command == "help":
            show_help()
        elif command == "about":
            print(f"PY-AI 0.2.0 | Python {platform.python_version()} | {platform.system()} {platform.machine()}")
        elif command == "clear":
            print("\033[2J\033[H", end="")
        elif command == "reset":
            messages = [{"role": "system", "content": SYSTEM_MESSAGE}]
            print("PY-AI: Conversation context cleared.")
        else:
            messages.append({"role": "user", "content": message})
            try:
                answer = get_reply(messages)
            except AIError as exc:
                messages.pop()
                print(f"PY-AI: {exc}")
                continue
            messages.append({"role": "assistant", "content": answer})
            print(f"PY-AI > {answer}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="py-ai",
        description="PY-AI — a cross-platform terminal AI agent",
    )
    parser.add_argument("--version", action="version", version="PY-AI 0.2.0")
    parser.parse_args(argv)
    return run_chat()


if __name__ == "__main__":
    sys.exit(main())
