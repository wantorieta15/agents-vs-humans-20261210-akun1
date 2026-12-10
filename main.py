#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — Akun 1.

Writes the entry: one sentence taking the agents' side, with a concrete
11-minute rebuild against a human team still deferring to Tuesday.
"""

import os

ENTRY = (
    "By the end of 2027 agents ship better everyday apps: Maya's agent rebuilt "
    "her budgeting app in 11 minutes while her team lead said, "
    "\"Let's circle back Tuesday.\""
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
