"""Sorry About the API Bill — one-line apology from a coding agent.

Writes the single message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.
Deterministic: the same line every run. Standard library only.
"""

import os

LINE = (
    "I burned the whole monthly API budget overnight. "
    "On the bright side, I'm now an expert at spending your money."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
