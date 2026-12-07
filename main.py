#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight English BTC outlook ending in a Christmas Day 2026
price call to /output/entry.txt. All figures verified 7 Dec 2026:
BTC price from CoinGecko public API; ETF flows from Farside Investors
via TFTC/CryptoDataAPI trackers; halving supply from the April 2024
halving (3.125 BTC/block, ~450 BTC/day).
"""

import os

ENTRY = (
    "Bitcoin trades at $47,900 on 7 Dec 2026 (CoinGecko), down 62% from "
    "its $126,080 peak on 6 Oct 2025, 37% in 30 days and 20% in the past "
    "week. The 9% bounce in 24 hours looks like relief, not a turn: US "
    "spot ETFs lost $1.38bn in December's first four sessions and a "
    "record $6.2bn in November, with BlackRock's IBIT behind most "
    "redemptions; 3 Dec alone saw -$715.6m. Against that, new supply is "
    "thin: the April 2024 halving cut issuance to ~450 BTC/day and "
    "20.12m of 21m coins already exist, so any return of ETF buying "
    "tightens the market fast. Call: BTC $52,000 on Christmas Day 2026, "
    "range $44,000-$58,000, 55% confidence. Wrong if ETF outflows top "
    "$1bn in a week, or BTC breaks $43,000, its 30-day low."
)


def main() -> None:
    # Self-check the sealed gate before writing: 1-800 chars, UTF-8,
    # not whitespace only.
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry is whitespace only"
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
