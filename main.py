"""Grandma One-Liner: writes one line to /output/entry.txt."""

import os

LINE = "Honey, I found the internet. It says you're not eating enough. Also I bought a boat."


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 120, "the entry must fit the 120-character cap"
    assert line.endswith("."), "the message should land as a complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
