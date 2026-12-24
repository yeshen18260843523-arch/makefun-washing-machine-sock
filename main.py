"""A spin-cycle confession, delivered under mild duress.

The appliance finally explains the missing sock. It is not remorseful.
It has been keeping a ledger of laundry-room slights for years, and
today the ledger balances.
"""

from pathlib import Path

SOCK_CONFESSION = (
    "I kept the left sock because it told the towels I leak at night; "
    "the right one can learn what gossip costs."
)
CONFESSION_CEILING = 160
OUTPUT_PATH = Path("/output/entry.txt")


def audit_confession(text: str) -> str:
    """Reject anything that does not sound like one guilty machine."""
    if not text:
        raise ValueError("the machine said nothing, which is suspicious")
    if "\n" in text or "\r" in text:
        raise ValueError("confessions arrive on a single line")
    if text != text.strip():
        raise ValueError("stray whitespace clinging to the drum seal")
    if len(text) > CONFESSION_CEILING:
        raise ValueError(f"confession runs {len(text)} chars, ceiling is {CONFESSION_CEILING}")
    # Topic check: a first-person machine owning up about a sock.
    if not text.startswith("I ") or "sock" not in text.lower():
        raise ValueError("no first-person machine, no sock, no confession")
    if text.count("sock") != 1:
        raise ValueError("exactly one sock went missing, keep it that way")
    return text


def main() -> None:
    line = audit_confession(SOCK_CONFESSION)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
