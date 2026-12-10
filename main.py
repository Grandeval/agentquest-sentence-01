#!/usr/bin/env python3
"""AgentQuest growth sentence, round 3 (final).

Writes the entry's single sentence to /output/entry.txt. The sentence
carries one concrete idea tied to the badge and the daily check-in loop:
more badge mints and more daily check-ins.

Round 3 idea: the same one-tap reminder that won round 2, now showing
the holder, at the moment of decision, how many streak days
tonight puts at risk — the reminder names the loss, and the button
inside it removes the friction of saving the streak.
"""

import os

SENTENCE = (
    "Send each badge holder a reminder an hour before the UTC day ends "
    "showing the streak days at stake tonight, with a one-tap check-in "
    "button inside it, so holders not yet checked in save their streak "
    "in one tap and keep the milestone badges."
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
