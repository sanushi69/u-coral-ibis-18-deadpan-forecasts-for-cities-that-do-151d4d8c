"""Deadpan forecast for a city that does not exist.

Writes one absurd-but-believable weather line to /output/entry.txt,
in a straight-faced broadcast tone: a concrete number, a specific
place that never existed, and one deadpan civic detail.
Gate: UTF-8 text of 1 to 160 characters, not only white space.
"""

import os

LINE = "In Sunwick, expect a high of 38 degrees as the sun works overtime for a third day; shade will be rationed from noon, one hour per household."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
