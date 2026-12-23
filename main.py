"""The Funniest One-Line Excuse Your Alarm Clock Gave (make.fun).

The guilty alarm confesses it snoozed itself: first mercy, then
cowardice. Second editing pass cut a weaker ending ("now we're
both unemployed-adjacent") for the sharper escalation -- eight
more snoozes avoiding eye contact with consequences.
"""

# Confession in three beats: the act, the mercy, the cowardice.
ACT = "I hit snooze on myself."
MERCY = "First time was mercy."
COWARDICE = "The next eight were me avoiding eye contact with consequences."
LINE = f"{ACT} {MERCY} {COWARDICE}"

# Gate: one UTF-8 line of 1-160 characters, not only whitespace.
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
