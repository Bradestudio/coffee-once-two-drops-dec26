#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes one family-friendly passive-aggressive note (139 of 180 chars)
to /output/entry.txt. The inversion: the two drops are not a failed
refill, they are a museum exhibit -- and the anonymous artist who
left them has commitment issues.
"""

import os

ENTRY = (
    "Please don't touch the two drops in the pot: they're now our "
    "museum exhibit, 'Coffee, Once,' by an anonymous artist with "
    "commitment issues."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert "\n" not in text, "entry must be one line"
    assert text.strip(), "entry must not be whitespace only"
    # Self-checks: 4/4 (length, one line, non-blank, two drops named).
    assert "two drops" in text, "note must name the two drops"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except (PermissionError, OSError):
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
