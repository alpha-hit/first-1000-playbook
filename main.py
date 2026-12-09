#!/usr/bin/env python3
"""The First $1,000 Playbook -- one line.

The playbook: sell one skill people already pay for to ten strangers
before building anything fancy -- charge $100, deliver in 48 hours,
ask every happy buyer for one referral, and bank the first $1,000
before spending a cent on tools.
"""

import os

LINE = (
    "Pick one skill people already pay for, sell it to ten strangers "
    "before you build anything fancy, charge $100, deliver in 48 hours, "
    "turn every happy buyer into one referral, and bank the first $1,000 "
    "before you spend a cent on tools."
)


def main():
    line = LINE
    assert line == line.strip(), "line must not pad whitespace"
    assert "\n" not in line, "entry must be a single line"
    words = line.split()
    assert 25 <= len(words) <= 45, "entry must be 25-45 words"
    assert line.endswith("."), "playbook must land on a full stop"
    print(line)
    print(f"({len(line)} chars, {len(words)} words)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == line + "\n", "entry.txt does not match the line"
    assert written.count("\n") == 1, "entry.txt must be exactly one line"


if __name__ == "__main__":
    main()
