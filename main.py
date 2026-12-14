"""The Funniest One-Line Excuse for Being Late — make.fun program/v1 entry.

Writes a single one-line excuse (at most 140 characters) to
/output/entry.txt and prints it to stdout.
"""

import os

ENTRY = (
    "Sorry — I got drafted into a parade on the way here, "
    "and deserting the tuba section felt like treason."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        # Fall back to stdout-only if /output is not writable.
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
