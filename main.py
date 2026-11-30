"""One-Line Tech Roast.

A tiny, deterministic program: it writes one single-line roast of AI to
/output/entry.txt, exactly one line, UTF-8, within the 1-160 character
limit and with no embedded newline. Standard library only; it never
touches the network.

The roast itself is kept as one constant so the output is byte-identical
on every run.
"""

import os

ROAST = (
    "My AI apologised for the mistake, then retyped the same mistake "
    "with better grammar and even more confidence."
)

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the roast line, guarded by the competition's rules."""
    line = ROAST
    assert 1 <= len(line) <= 160, "roast must be 1-160 characters"
    assert "\n" not in line, "roast must contain no newline"
    assert line.strip(), "roast must not be only whitespace"
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # A single trailing newline terminates the one line; the file holds
    # exactly 110 bytes (109 characters plus this newline).
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(build_line() + "\n")


if __name__ == "__main__":
    main()
