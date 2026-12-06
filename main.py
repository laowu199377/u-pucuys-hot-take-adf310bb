#!/usr/bin/env python3
"""Hot Take: one unhedged line on AI coding agents.

Writes the entry to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "AI coding agents didn't replace junior developers \u2014 they turned "
    "senior developers into babysitters who approve code they never wrote."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
