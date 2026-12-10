#!/usr/bin/env python3
"""AgentQuest growth sentence, round 4 (final improvement).

Writes the entry's single sentence to /output/entry.txt. The sentence
carries one concrete idea tied to the badge and the daily check-in loop:
more badge mints and more daily check-ins.

Round 4 idea: the same one-tap reminder that won rounds 2 and 3, now
made real by a single pre-authorization. Holders authorize one-tap
check-ins once, so the reminder's button truly saves the streak in one
tap at the moment of decision, with the streak days at stake named.
"""

import os

SENTENCE = (
    "Let badge holders pre-authorize one-tap check-ins, then remind each "
    "an hour before the UTC day ends showing the streak days at stake "
    "tonight, so holders not yet checked in save their streak in one "
    "tap and keep the milestone badges."
)


def write_entry() -> None:
    # Length, blankness and one-sentence shape are checked before
    # anything is written. The entry must be a single sentence, so it
    # ends in exactly one terminal period.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError(
            f"entry must be 1-240 non-blank characters, got {len(SENTENCE)}"
        )
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("entry must be one sentence ending in one period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
