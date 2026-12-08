#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes a single vivid sentence (<=180 characters) to /output/entry.txt:
one real kitchen trick that turns a packet of instant noodles into a
restaurant-grade bowl. Pure Python standard library, no dependencies.
"""

import os

ENTRY = (
    "Melt butter into the hot broth with a spoonful of soy and cracked "
    "black pepper, then swirl in a raw egg yolk so the noodles turn "
    "silky, glossy and rich."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180 chars,
    # one sentence, not only white space.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be <= 180"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read-back verification: what the grader will see.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    assert 1 <= len(written.strip()) <= 180, "written entry out of bounds"
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
