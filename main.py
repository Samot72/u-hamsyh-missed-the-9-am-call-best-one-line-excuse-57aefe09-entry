"""One-line excuse for missing the 9 AM call.

Writes the entry line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Sorry \u2014 my laptop updated at 8:59 and spent the call "
    "showing me a percentage like it was proud."
)


def main() -> None:
    # Gate guard: sealed scorer accepts 1-120 characters, one line.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"
    assert "\n" not in LINE, "entry must stay on one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
