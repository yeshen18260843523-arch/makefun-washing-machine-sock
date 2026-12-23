"""Laundry-room confession booth.

The machine speaks for itself, and it has been holding this grudge
through approximately four hundred spin cycles.
"""

import os

GRUDGE = "the zipper you left open again"
KEPT = "your grey ankle sock"
ALIBI = "it owed me rent for squatting in my lint trap since October"


def spin_cycle_confession() -> str:
    opener = f"I ate {KEPT}"
    motive = f"because {ALIBI}"
    blame = f"and honestly, blame {GRUDGE}"
    return f"{opener} {motive}, {blame}."


def rinse_and_check(confession: str) -> None:
    if len(confession) > 160:
        raise ValueError(f"confession too long: {len(confession)} chars")
    if "\n" in confession or "\r" in confession:
        raise ValueError("confession must stay on one line")
    if "sock" not in confession.lower():
        raise ValueError("the missing sock must be named")
    if not confession.startswith("I ate ") or confession[0] in "\"'":
        raise ValueError("machine must confess in first person, unquoted")


def main() -> None:
    confession = spin_cycle_confession()
    rinse_and_check(confession)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as drum:
        drum.write(confession + "\n")
    print(confession)


if __name__ == "__main__":
    main()
