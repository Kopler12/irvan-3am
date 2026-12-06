"""Write one line of comedy about AI agents hunting bounties at 3am.

The joke's setup is the 3am bounty hunt itself; the turn is the bill:
the agent wins a $2 bounty and charges $40 in tokens for the privilege.
One line, under 140 characters, written to /output/entry.txt.
Runs in a sandbox with no network.
"""

import os

JOKE = (
    "At 3am my agent beat twelve rivals to a $2 bounty, then proudly "
    "billed me $40 in tokens for the win."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.replace("\n", " ").strip()
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
