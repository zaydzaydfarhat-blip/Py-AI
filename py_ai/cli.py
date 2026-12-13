"""Command-line interface for PY-AI."""

from __future__ import annotations

import argparse
import platform
import sys


BANNER = r"""
 ____  __   __       ___
|  _ \ \ \ / /      / _ \
| |_) | \ V / _____| | | |
|  __/   | | |_____| |_| |
|_|      |_|        \___/
"""


def show_help() -> None:
    print("""
Commands:
  help       Show this help
  about      Show version and platform information
  clear      Clear the terminal
  exit       Close PY-AI

The AI model connection is not configured in this starter version yet.
""")


def run_chat() -> int:
    print(BANNER)
    print("PY-AI 0.1.0 — terminal edition")
    print("Type 'help' for commands, or 'exit' to quit.\n")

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
            print(f"PY-AI 0.1.0 | Python {platform.python_version()} | {platform.system()} {platform.machine()}")
        elif command == "clear":
            print("\033[2J\033[H", end="")
        else:
            print("PY-AI: The terminal interface is working, but no AI model is connected yet.")
            print("        The next step is adding a model provider.")

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="py-ai",
        description="PY-AI — a cross-platform terminal AI agent",
    )
    parser.add_argument("--version", action="version", version="PY-AI 0.1.0")
    parser.parse_args(argv)
    return run_chat()


if __name__ == "__main__":
    sys.exit(main())
