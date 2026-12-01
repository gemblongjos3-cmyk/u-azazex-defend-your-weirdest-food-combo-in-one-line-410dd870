"""Entry for make.fun's "Defend Your Weirdest Food Combo in One Line" bounty.

The program writes a one-line defense of a weird food combination to
/output/entry.txt.
"""

import os

ENTRY = "Instant noodles with peanut butter: the broth turns silky, the heat mellows, and broke-student dinner tastes like a chef's trick."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
