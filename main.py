"""Write the one-line alarm clock review to /output/entry.txt."""

import os

LINE = (
    "Five stars: it glows all night like a tiny landlord, shrieks at 6:30 "
    "for the rent, and snooze buys nine minutes before eviction."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
