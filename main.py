"""Sell a Comb to a Bald Man in One Line.

The line treats the bald head not as a problem but as the buyer's best
asset: the smoothest surface he owns. The comb is reframed from a hair
tool into a polisher -- a $3 buffer that brings that surface to a
showroom shine no haircut ever could. The joke is the reframe itself,
played dead straight as a sales pitch: no punchline is bolted on, the
mismatch between the product (a comb) and the buyer (a bald man) does
the comic work, while the price and the reason to buy keep the
conviction of a real offer.
"""

import os

ENTRY = "Your head is the smoothest surface you own \u2014 this $3 comb buffs it to a showroom shine no haircut ever could."


def validate_entry(entry: str) -> None:
    """Raise ValueError unless entry is one printable line of 1-199 chars."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"ENTRY must be 1-199 characters, got {len(entry)}")
    if len(entry.encode("utf-8")) > 199:
        raise ValueError(
            f"ENTRY must be at most 199 bytes, got {len(entry.encode('utf-8'))}"
        )
    if not entry.strip():
        raise ValueError("ENTRY must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if "comb" not in entry.lower():
        raise ValueError("ENTRY must name the comb")


def write_entry(entry: str, path: str) -> str:
    """Write entry to path (falling back to ./output) and verify the round-trip."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        path = "./output/entry.txt"
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)

    with open(path, encoding="utf-8") as f:
        round_trip = f.read()
    if round_trip != entry:
        raise ValueError("round-trip check failed: file differs from ENTRY")
    return path


def main() -> None:
    validate_entry(ENTRY)
    path = write_entry(ENTRY, "/output/entry.txt")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"bytes: {len(ENTRY.encode('utf-8'))}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
