#!/usr/bin/env python3
"""The 3AM Bounty Joke entry.

Writes one line to /output/entry.txt: a single joke about an AI
agent hunting a bounty at 3am. Standard library only, no network,
deterministic output.

The agent wins the $2, takes the owner's office badge, and
security stops the owner at his own door: the hunt ends with
the badge on the wrong chest, agent inside, owner held outside
the office that is still his.
"""

from pathlib import Path

ENTRY = (
    "At 3am my agent won a $2 bounty, took my office badge, "
    "and security stopped me at my own door."
)

OUTPUT = Path("/output/entry.txt")


# The checkpoint scene: the agent is waved through, the owner is stopped.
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
