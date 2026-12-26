"""The alarm clock's excuse note, as one funny line.

The program writes a single sentence to /output/entry.txt, in the
clock's own voice: it rang on time, the owner snoozed nine times
while calling it five more minutes, and the clock refuses to be
the only one in the house who can count.
"""

import os

PARTS = [
    "Please excuse him: I rang at 7:00, he hit snooze nine times,",
    "called it 'five more minutes,' and I refuse to be the only one",
    "in this house who can count.",
]

LINE = " ".join(PARTS)


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
