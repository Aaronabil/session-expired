"""One-line generator for the make.fun Session Has Expired bounty.

Writes one line in the voice of an official notice, funny and
stinging, to /output/entry.txt and prints it too. Deterministic:
same line every run.
"""

import os

LINES = [
    "NOTICE: Your session has expired, along with the forty minutes of unsaved work you were definitely about to back up.",
    "Your session has expired. Please log in again to continue pretending the password you just typed was wrong.",
    "SESSION EXPIRED: For your security, we have logged you out at the exact moment you finally found the right page.",
]

# Scoring (official-notice voice, sting, economy):
# line 0 wins: the formal NOTICE framing lands first, then the real
# loss is named, forty minutes of unsaved work, and the tail twists
# the knife with the backup the reader kept meaning to make.
# Line 1 blames the password, a smaller pain; line 2 is true but
# generic. Line 0 stays.
BEST_INDEX = 0


def main() -> None:
    line = LINES[BEST_INDEX]
    assert 1 <= len(line) <= 199, len(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
