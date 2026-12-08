#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes the single funniest line a CAPTCHA challenge could say to the
human trying to prove they are not a robot, to /output/entry.txt.

The line is spoken in the first person by the CAPTCHA itself: polite,
suspicious, faintly smug. It names the human (Marcus), counts his
clicks (9 of 10 bicycles), and twists the knife — the tenth bicycle
was hiding behind the truck, watching him fail.
"""

import os

LINE = " ".join(
    [
        # Beat 1 — the setup: the machine names the human and counts him.
        "You clicked 9 bicycles, Marcus. There were 10 —",
        # Beat 2 — the mechanism: the missed grid square was watching.
        "the tenth hid behind the truck and watched you fail.",
        # Beat 3 — the twisted closer: smug recount, then the slow retry.
        "I counted twice. Try again, slowly.",
    ]
)


def main() -> None:
    # Self-check against the competition gate: UTF-8 text, 1-200 chars.
    encoded = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars ({len(encoded)} bytes) to /output/entry.txt")


if __name__ == "__main__":
    main()
