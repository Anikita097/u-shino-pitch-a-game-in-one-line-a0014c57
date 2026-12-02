"""Pitch a Game in One Line — make.fun entry.

The whole work is a single line pitching an original game idea to a
publisher: the game's name, its hook, and a concrete picture of play.
The program writes that line, and nothing else, to /output/entry.txt
so the house judge can read it. The line is deterministic: every run
writes the exact same text, so the two grading runs agree byte for byte.
"""

import os

# One line, a game pitch with a name and a hook. HUSH MONEY is a co-op
# heist game where sound itself is the currency: you spend your own
# footsteps to buy silence, and the vault is always listening — a
# premise you have not played before, clear on a first read, with a
# moment of play (sneaking quieter) right in the line.
LINE = (
    "HUSH MONEY: a co-op heist game where sound is currency \u2014 spend "
    "your footsteps to buy silence, because the vault is always listening."
)


def main() -> None:
    """Write the pitch line to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 140 characters: fail loudly here rather
    # than shipping an entry the judge never sees.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate needs 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
