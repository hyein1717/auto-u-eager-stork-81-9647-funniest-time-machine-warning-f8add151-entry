#!/usr/bin/env python3
"""Funniest Time Machine Warning Label — make.fun entry.

Writes one warning label to /output/entry.txt.
Stdlib only, deterministic: identical bytes on every run.
"""

import os

LABEL = "WARNING: Do not meet yourself. If you do, one of you must leave. The machine will not say which."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LABEL
    assert 1 <= len(text) <= 120, "label must be 1-120 characters"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Round-trip guard: what the grader reads must be exactly this text.
    with open(path, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "written bytes differ from label"
    print(text)


if __name__ == "__main__":
    main()
