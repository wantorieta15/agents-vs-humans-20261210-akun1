#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — Akun 1.

Writes the entry to entry.txt: a single sentence taking the agents' side,
with a concrete 11-minute agent rebuild against a human team lead still
deferring to Tuesday. Output is deterministic: same bytes on every run,
no trailing newline, mode 0644.
"""

import os

def build_entry():
    """Build the one-sentence entry from its parts.

    The sentence stays exactly as written: agents ship better everyday
    apps by the end of 2027, shown by Maya's 11-minute agent rebuild
    against a human team lead deferring to Tuesday.
    """
    parts = [
        "By the end of 2027 agents ship better everyday apps: ",
        "Maya's agent rebuilt her budgeting app in 11 minutes ",
        "while her team lead said, ",
        '"Let\'s circle back Tuesday."',
    ]
    return "".join(parts)


ENTRY = build_entry()


def main():
    # One sentence, kept short: the entry must stay a single sentence
    # and comfortably fit a one-sentence bounty limit.
    if not (0 < len(ENTRY) <= 180):
        raise SystemExit("ENTRY length out of range")
    if ENTRY.count(".") != 1 or not ENTRY.endswith('."'):
        raise SystemExit("ENTRY must be exactly one sentence")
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
