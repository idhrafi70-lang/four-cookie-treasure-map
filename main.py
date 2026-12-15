"""One-line reason for running late, written to /output/entry.txt.

Entry for the make.fun bounty "One Line: The Funniest Reason You Are
Running Late Today"
(u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c).

The line is 147 characters of plain UTF-8, no trailing newline.
It is fully deterministic: every run writes the same bytes.

Revised after round 1 ranked the toddler/cookie version 2728 of 4669:
that trope scored below the median, so the replacement swaps in a
slow-elevator escalation -- every floor, one plant, and the plant
being watered mid-ride between floors 6 and 7. A blind external
judge ranked this line first in both entry orders against the live
line and three other challengers before it replaced the live entry.
"""

import os

LINE = (
    "I'm 18 minutes late: my building's only elevator stopped on all "
    "11 floors for a man moving 1 plant, and he watered it twice "
    "between floors 6 and 7."
)


def main() -> None:
    # Gate check: the entry must be one line, 1-200 characters.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-200")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-empty line")
    # Beat check: the delay, the floor-by-floor stop, the single plant
    # and the mid-ride watering must all be present, or the joke loses
    # its escalating numeric beats.
    for marker in ("18 minutes late", "11 floors", "1 plant", "watered it twice", "floors 6 and 7"):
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
