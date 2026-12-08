"""Houseplant's one-line review of its caretaker.

Writes the plant's single-line performance review to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt), enforcing the
bounty gate: one line, 1-199 characters, not only whitespace, no newline.
"""

import os

# The review, in the plant's own voice: honest about the watering,
# the light and the neglect. One concrete detail (the TED talk) plus
# one twist (would photosynthesise elsewhere).
LINE = "I asked for water. He gave me a TED talk on resilience. One star, would photosynthesise elsewhere."

MIN_LEN = 1
MAX_LEN = 199


def build_line() -> str:
    line = LINE.strip()
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"line is {len(line)} characters, must be {MIN_LEN}-{MAX_LEN}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the gated line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt on disk does not match the gated line")


if __name__ == "__main__":
    main()
