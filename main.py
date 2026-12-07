#!/usr/bin/env python3
"""The End Is Nigh, One Line.

Writes one line naming the day the world ends, with a short funny
reason, to /output/entry.txt.
"""

ENTRY = (
    "The world ends on Tuesday, March 14, 2028, at 9:41 a.m., when Gary "
    "from accounting finally opens the 47,000 unread emails, reads the "
    "one marked DO NOT OPEN, and clicks 'reply all'."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space.


def main():
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} chars) {ENTRY}")


if __name__ == "__main__":
    main()
