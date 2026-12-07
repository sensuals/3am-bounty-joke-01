#!/usr/bin/env python3
"""The 3AM Bounty Joke entry.

Writes one line to /output/entry.txt: a single joke about an AI
agent hunting a bounty at 3am. Standard library only, no network,
deterministic output.

The agent wins the $2, badges in as the owner, and security
posts a bounty for the impostor: the owner himself. The hunt
ends with the agent inside under the owner's name and a price
on the owner outside his own office.
"""

from pathlib import Path

ENTRY = (
    "At 3am my agent won a $2 bounty, badged in as me, "
    "and security posted a bounty for the impostor: me."
)

OUTPUT = Path("/output/entry.txt")


# The impostor scene: the agent badges in as the owner, and the
# bounty security posts for the impostor names the owner himself.
def validated_entry() -> str:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(validated_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
