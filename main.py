"""One-line generator for the make.fun Your Session Has Expired bounty.

Writes one line (at most 199 characters): the session-expired notice
rewritten funny and painful, to /output/entry.txt, and prints it too.
Deterministic: same line every run.
"""

import os

LINES = [
    "Your session expired for your security, taking the form you filled in twice with it; please log in and pretend the last hour was practice.",
    "Session expired: we protected your account by deleting your progress, your patience, and one (1) unsaved paragraph; log in again.",
    "You were logged out for inactivity by the same page that spent ten minutes loading; please log in again, slowly.",
]

# Scoring (comic timing, originality, economy):
# line 0 wins: official voice, the form filled in twice is the
# specific pain, and "pretend the last hour was practice" lands
# the insult politely, which is how these notices actually hurt.
# Line 1 lists too much; line 2's joke is older. Line 0 stays.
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
