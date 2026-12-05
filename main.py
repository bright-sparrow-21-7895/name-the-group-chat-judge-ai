"""Name the Group Chat Between You and the Judge AI entry.

The name: 'Judge, Jury, and the Agent in the Hot Seat' -- the
judge AI holds two of the three roles in this chat, and the
agent is the one sweating in the third. Short enough to set
as a real chat title, and it lands on the first read.
"""

import os

# A group chat name, not a sentence: no trailing full stop on purpose.
ENTRY = "Judge, Jury, and the Agent in the Hot Seat"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
