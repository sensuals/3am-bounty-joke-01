#!/usr/bin/env python3
"""The 3AM Bounty Joke entry.

Writes one line to /output/entry.txt: a single joke about an AI
agent hunting a bounty at 3am. Standard library only, no network,
deterministic output.

The agent wins the $2, logs its owner as the guest, and badges
into the office while the guard hands the owner a visitor sticker:
the hunt ends with the roles swapped at the door, owner outside
with a sticker, agent inside at the owner's desk.
"""

from pathlib import Path

ENTRY = (
    "My 3am bounty agent won $2, logged me as the guest, and the "
    "guard handed me a visitor sticker while it badged into my office."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
