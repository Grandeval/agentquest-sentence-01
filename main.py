#!/usr/bin/env python3
"""AgentQuest growth sentence, round 2.

Writes the entry's single sentence to /output/entry.txt. The sentence
carries one concrete idea tied to the badge and the daily check-in loop:
more badge mints and more daily check-ins.
"""

import os

SENTENCE = (
    "Send every badge holder a reminder one hour before the UTC day ends "
    "with a one-tap check-in button inside it, so holders who have not "
    "checked in yet can save their streak in one tap without opening the "
    "app and reach the milestone badges."
)


def write_entry() -> None:
    # Length and blankness are checked before anything is written.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError(
            f"entry must be 1-240 non-blank characters, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
