#!/usr/bin/env python3
"""Write the winning excuse to /output/entry.txt.

Print-only runner: the only file this program touches is the absolute
path /output/entry.txt. It never reads or writes anything in the working
directory, so it is safe in the grader's read-only sandbox. The line it
writes is one sentence of 24 words and 141 characters, inside the sealed
gate (1-200 characters, one sentence, at most 30 words).
"""

import os

LINE = "Sorry I'm late\u2014I spent the morning apologizing to a hallucinated API, and it kept returning 200 OK with the body \"you're doing great, champ.\""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
