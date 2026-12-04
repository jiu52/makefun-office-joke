"""The One-Sentence Office Joke-Off.

Writes one original office joke, one sentence, to /output/entry.txt.
"""

import os

ENTRY = "Our office printer only works when nobody needs it, which is why IT calls it our most reliable employee."


def main():
    if len(ENTRY) >= 200:
        raise ValueError(f"Entry too long: {len(ENTRY)} chars, must be < 200")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")
    if ENTRY.count(".") != 1:
        raise ValueError("Entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
