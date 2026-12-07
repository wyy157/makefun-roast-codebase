"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Stdlib only. The entry must be 1-180 characters (the competition gate).
Gate rule: the entry must be exactly one line of 1-180 characters.
"""

import os

ENTRY = (
    "The test suite has 12 tests, 9 are skipped, 2 fail on a clean checkout, "
    "and the one that passes checks that True is True \u2014 CI is green "
    "because nothing is actually being tested."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Write the entry verbatim, exactly as defined above.
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
