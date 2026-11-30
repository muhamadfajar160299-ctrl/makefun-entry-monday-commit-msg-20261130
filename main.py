"""One-line entry: The Monday Morning Commit Message.

Writes a single git-commit-style sentence explaining why production
broke on Monday morning to /output/entry.txt (stdlib only, no input).
"""

import os

# Joke construction: commit-voice "fix:" prefix + a precise Monday timestamp
# for plausibility, then the reversal — the "temporary" Friday hotfix is
# personified as finally noticing the day changed, which is what kills prod.
LINE = "fix: prod died at 09:02 because Friday's 'temporary' hotfix finally read the calendar and realised it was Monday"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
