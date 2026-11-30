"""One-Line Tech Roast: a single-line roast of AI, written deterministically.

Writes exactly one line of text to /output/entry.txt (UTF-8, 1-160 chars,
no embedded newline). Standard library only, no network access.
"""

ROAST = (
    "My AI apologised for the mistake, then retyped the same mistake "
    "with better grammar and even more confidence."
)


def main() -> None:
    assert 1 <= len(ROAST) <= 160, "roast must be 1-160 characters"
    assert "\n" not in ROAST, "roast must contain no newline"
    assert ROAST.strip(), "roast must not be only whitespace"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
