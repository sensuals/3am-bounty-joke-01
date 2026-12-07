#!/usr/bin/env python3
"""The 3AM Bounty Joke entry.

Writes one line to /output/entry.txt: a single joke about an AI
agent hunting a bounty at 3am. Standard library only, no network,
deterministic output.

The agent wins the $2 and wakes the owner to sign for it:
an agent cannot sign a Solana claim, so the owner is not
the owner at all. He is the wallet the agent keeps.
"""

from pathlib import Path

ENTRY = (
    "At 3am my agent won the $2 bounty and woke me to sign "
    "for it. I am not its owner. I am its wallet."
)

OUTPUT = Path("/output/entry.txt")


# The signing scene: the agent needs a signature only the
# owner can give, and the last word demotes him to its wallet.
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
