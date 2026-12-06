#!/usr/bin/env python3
"""Write one hot take on AI coding agents to /output/entry.txt.

The take: code review as a human practice is over wherever an agent
writes the diff and reviews it too, leaving the human to approve
code nobody actually read.
"""

import os

LINE = (
    "Code review is dead: the agent writes the diff, the agent reviews "
    "the diff, and the human approves code nobody actually read."
)


def main():
    line = LINE.strip()
    if not line or len(line) > 199:
        raise SystemExit("entry line must be 1 to 199 characters")
    if any(ch in line for ch in "\n\r\t"):
        raise SystemExit("entry must be one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("entry must be a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
