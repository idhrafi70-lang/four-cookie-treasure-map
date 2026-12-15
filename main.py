"""One-line reason for running late, written to /output/entry.txt.

Entry for the make.fun bounty "One Line: The Funniest Reason You Are
Running Late Today"
(u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c).

The line is 130 characters of plain UTF-8, no trailing newline.
It is fully deterministic: every run writes the same bytes.

Revised from a cat-as-landlord draft: pet excuses are saturated in
these fields, so the final line swaps in a toddler, two specific
hiding places, and a four-cookie ransom for the treasure map.
"""

import os

LINE = (
    "I'm 26 minutes late: my toddler hid 1 shoe in the fridge, "
    "the other in a toy oven, then charged me 4 cookies for the treasure map."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-200 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-200")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    # Beat check: the delay, both hiding places and the cookie ransom
    # must all be present, or the joke loses its two numeric beats.
    for marker in ("26 minutes late", "1 shoe in the fridge", "toy oven", "4 cookies", "treasure map"):
        if marker not in LINE:
            raise ValueError(f"line is missing its {marker!r} beat")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and compare, so a partial write cannot pass silently.
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
