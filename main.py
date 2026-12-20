"""Toddler's One-Line Negotiation entry for make.fun.

Writes the final one-line entry to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR if set, otherwise /output).
"""

import os

ENTRY = "If I close my eyes while you read, the story goes dark — I have to watch it for you."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
