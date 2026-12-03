"""One-Line Office Joke Laugh-Off: write the single line to /output/entry.txt."""

import os

LINE = "I booked the quiet room to cry in private; it's glass, seats twelve, and is called Transparency."


def main() -> None:
    # Gate: one line, 1-200 UTF-8 characters, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
