#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth sentence to /output/entry.txt. The sentence is
the whole entry: one concrete, badge-tied idea for more badge mints
and more daily check-ins on AgentQuest.
"""

import os

SENTENCE = (
    "Send every badge holder a reminder one hour before the UTC day ends "
    "if they have not checked in yet, so fewer streaks reset and more "
    "holders reach the 3, 7, 14 and 30-day milestone badges."
)


def main() -> None:
    # The sealed scorer gates on 1 to 240 characters of UTF-8 text.
    # Fail loudly here rather than shipping an entry the gate refuses.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise ValueError(
            f"entry must be 1-240 non-blank characters, got {len(SENTENCE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
