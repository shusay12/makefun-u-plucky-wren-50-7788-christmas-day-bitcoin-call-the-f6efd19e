"""Christmas Day Bitcoin Call entry.

Writes a short, evidence-based Bitcoin outlook ending with a concrete
Christmas Day 2026 price call to /output/entry.txt.

Python 3.13, standard library only. Deterministic: no network, no system
calls, no randomness, no clock reads. The text is fixed at build time from
figures verified on 7 December 2026 (see BUILD-REPORT.md for sources).
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December, up from a $40,833 low on "
    "5 December - lowest since January 2024. A $4.34bn liquidation cascade "
    "closed 591,000 positions in 24 hours after a US quantum "
    "warning. Futures sold $8.3bn against $349m of spot selling; the "
    "14-day RSI fell to 12.6, lowest since November 2018. Damage: "
    "US spot ETFs lost $5.24bn in 13 sessions to 4 December, and "
    "Glassnode counted $9bn of realised losses on 3-4 December. But "
    "supply is tight: 450 new BTC a day since the April 2024 halving, "
    "exchange balances near nine-year lows, and funding is negative, so "
    "shorts pay longs. Headwind: the Fed is 92.9% priced to raise rates "
    "on 9 December. Wrong if ETF redemptions top $1bn a week or BTC "
    "closes below $40,000. Christmas Day 2026: $52,000, range "
    "$45,000-$57,000, 55% confidence."
)


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 800):
        raise ValueError(f"entry is {len(text)} chars, must be 1-800")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
