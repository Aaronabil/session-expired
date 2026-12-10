"""One-line generator for the make.fun Your Session Has Expired bounty.

Writes one line (at most 199 characters): the session-expired notice
rewritten funny and painful, to /output/entry.txt, and prints it too.
Deterministic: same line every run.
"""

import os

LINES = [
    "Your session has expired, along with the forty minutes of unsaved work you trusted us with; please log in again and start over, braver.",
    "Session expired: for your security, we have logged you out and kept the one draft you actually needed; please log in again.",
    "You've been signed out for inactivity, which is rich, coming from the page that froze for ten minutes; please log in again.",
]

# Scoring (comic timing, originality, economy):
# line 0 wins: it keeps the official notice's voice, then "along with
# the forty minutes of unsaved work" names the real pain, and
# "start over, braver" twists the knife in three words.
# Re-checked 2026-12-10 before submission: still the strongest.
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
