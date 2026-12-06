#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single one-liner, in the voice of the last slice of pizza
nobody took, to /output/entry.txt. Deterministic: the same line,
byte for byte, on every run.
"""
import os

ENTRY = "I watched five slices vanish in nine minutes, then Dave shut the lid and said 'later.' At 2 a.m. he came back — for the milk. The milk won."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
