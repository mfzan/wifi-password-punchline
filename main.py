#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — entry program.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.

The joke commits to one angle: the guest network whose password is so
obvious that every guest guesses it on the first try — and then, absurdly,
still asks the host to repeat it slower, as if the obvious thing needed
spelling out.
"""

import os

ENTRY = (
    "Our guest Wi-Fi password is 'password' — every guest guesses it "
    "first try, then asks me to repeat it slower."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)

    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
