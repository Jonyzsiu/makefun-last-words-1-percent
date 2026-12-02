"""Last Words at 1 Percent — make.fun entry.

The program writes one line of last words from a phone at 1% battery
to /output/entry.txt. Deterministic: no randomness, no clock, no network.
"""

import os

LINE = "At 1%, my final confession: autocorrect never failed you. I did \u2014 on purpose, one letter at a time."


def main() -> None:
    # Gate, checked before writing: 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
