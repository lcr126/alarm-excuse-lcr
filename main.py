import os

# The alarm clock's excuse for not waking its owner: after nine snoozes
# and a flight across the bedroom, it quit in solidarity with the batteries.
LINE = (
    "I rang. You snoozed me nine times, threw me across the room, then "
    "blamed my dead batteries — so we unionized, and as of 7 A.M. "
    "we no longer do mornings."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, "gate: one line, 1-200 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
