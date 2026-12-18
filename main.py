#!/usr/bin/env python3
"""One reply to end a group-chat argument, via lunch diplomacy."""
import os
from pathlib import Path

REPLY = "Both of you are right, which is the most painful outcome possible, so I am adjourning us all to lunch."
LIMIT = 160


def vet(message):
    """Messages here stay short, single-line, and full-stopped."""
    if not message.strip():
        raise ValueError("reply is empty")
    if len(message) > LIMIT:
        raise ValueError("reply exceeds the cap")
    if "\n" in message:
        raise ValueError("reply must not wrap")
    if not message.endswith("."):
        raise ValueError("reply needs a period")


def thread_dir():
    """Pick the output folder from the environment, in order."""
    picked = os.getenv("OUTPUT_DIR") or os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(picked)


def send():
    vet(REPLY)
    folder = thread_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")
    print(REPLY)


if __name__ == "__main__":
    send()
