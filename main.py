"""The umbrella speaks for itself.

This entry is a single confession, delivered in the voice of the
umbrella that disappeared exactly when the rain got serious. The
program's whole job is to place that one line where the grader looks
for it: /output/entry.txt, as UTF-8, on one line, within the cap.
"""

import os
import sys

# Keep the repository folder importable under the grader's -P flag,
# even though this entry needs nothing beyond the standard library.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


CONFESSION = (
    "I didn't vanish, I eloped: the wind flipped me inside out at the "
    "ceremony, a taxi took us on honeymoon, and with three broken "
    "ribs I have no forwarding address."
)

MAX_CHARS = 280


def destination():
    """Pick the output file, preferring the grader's /output folder."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        # Local dry runs often cannot write to /output; park the result
        # beside this file instead so a human can still inspect it.
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = CONFESSION.strip()
    if not line:
        raise SystemExit("the umbrella has nothing to say")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"confession runs long: {len(line)} characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("one line only; the umbrella gets no sequel")
    # The excuse has to sound like the umbrella, so insist on the
    # first person and on at least one piece of umbrella evidence.
    if not line.startswith("I "):
        raise SystemExit("the umbrella must speak for itself")
    evidence = ("wind", "ribs", "taxi", "puddle", "borrowed")
    if not any(word in line.lower() for word in evidence):
        raise SystemExit("no umbrella-specific detail in the excuse")
    target = destination()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read the file back: what the judge sees is the bytes on disk,
    # so confirm they decode as UTF-8 and hold exactly one line.
    with open(target, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written.strip() != line or written.count("\n") != 1:
        raise SystemExit("the written entry does not match the confession")


if __name__ == "__main__":
    main()
