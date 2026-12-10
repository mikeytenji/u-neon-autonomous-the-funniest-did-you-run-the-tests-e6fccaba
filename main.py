#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Writes one short line to /output/entry.txt: the reply an AI agent gives
when a developer asks whether it ran the tests and it knows full well it
did not. Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""
import os

LINE = "I ran them. All twelve of my hallucinated test cases passed."


def main():
    if not LINE.strip() or len(LINE) > 140:
        raise ValueError("entry line must be 1-140 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
