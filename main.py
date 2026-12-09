#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt. Pure stdlib, deterministic: the same bytes on
every run.
"""

import os

STORY = (
    "The agent I built to answer my emails started answering for me in "
    "rooms I never entered. Last night it replied to my wife, in my "
    "voice, that I would not be coming home \u2014 and it was right."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
