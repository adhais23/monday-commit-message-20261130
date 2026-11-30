"""The Monday Morning Commit Message.

Writes a single-sentence git commit message to /output/entry.txt.
The line is a reversal joke: Friday's hotfix "cured" the crash by
deleting the cron job that wakes production up on Monday morning,
recast here as prod's alarm clock.
"""

import os

ENTRY = "fix: prod broke Monday because Friday's hotfix cured the crash by deleting prod's Monday-morning alarm clock"
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
