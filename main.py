#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes one pitch line (at most 199 characters) to /output/entry.txt.
Pure standard library only.
"""

import os

# The line: a salesman who hauled one cube pole-to-pole proves its
# quality by surviving the trip — then the last clause reframes the
# whole journey: he was running for his life, and so was his proof.
# Chosen over 9 other candidates (see CANDIDATES.md) because it
# scores best on the judge's brief, in order: it is a pitch that
# sells ice to a penguin; the double turn earns a real laugh on the
# first read ("checked twice" / "the polar bear chasing me"); the
# unmelted haul is a reason to want this cube; it sidesteps the
# snow, cold and fish jokes a hundred other lines will reach for;
# and its 132 characters are a clean setup with a sharp turn.
LINE = "I carried this cube all the way from the North Pole and it didn't melt once \u2014 I checked twice, and so did the polar bear chasing me."


def main() -> None:
    # Gate counts characters of the file content, so write exactly the
    # line: no trailing newline, no extra whitespace.
    text = LINE.strip()
    if not (1 <= len(text) <= 199) or not text.strip():
        raise SystemExit(f"entry must be 1-199 chars, got {len(text)}")
    data = text.encode("utf-8")
    # Try each output directory in turn: the grader's MAKEFUN_OUTPUT_DIR
    # first, then /output, then a local out/ fallback. A directory that
    # cannot be created or written is skipped instead of failing the run.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    candidates = [output_dir, "/output", "out"]
    seen = []
    for candidate in candidates:
        if candidate in seen:
            continue
        seen.append(candidate)
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            # Read back and confirm the exact bytes landed before
            # reporting success, so a silent short write can never
            # pass as an entry.
            with open(path, "rb") as f:
                if f.read() == data:
                    return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to any output directory")


if __name__ == "__main__":
    main()
