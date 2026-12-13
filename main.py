"""Taste of Home: one dish, one trick, at most 200 characters."""

import os

DISH = "Mom's chicken soup"
TRICK = (
    "simmer the carcass 40 minutes with a parmesan rind, then fish it out "
    "before Dad calls it 'the cheese ghost'"
)
PAYOFF = "silky, salty, steam fogging the kitchen windows"


def build_line() -> str:
    """Assemble dish, trick, and payoff into the single entry line."""
    return f"{DISH}: {TRICK} — {PAYOFF}."


def main() -> None:
    line = build_line()
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
