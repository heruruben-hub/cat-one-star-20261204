#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single-line entry (<=199 characters) to /output/entry.txt,
falling back to ./output/entry.txt when /output is not writable.
"""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ The human refilled my bowl only twice today, ignored my 3 a.m. "
    "opera, and called the cardboard box 'trash.' Service is slow, "
    "affection is rationed. I shall nap in protest."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY.startswith("★☆☆☆☆"), "exactly one star, as reviewed"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("./output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
