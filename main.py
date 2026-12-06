#!/usr/bin/env python3
"""ETH Tomorrow v2: sharpest price call for the Dec 7 close.

Writes one forecast line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "ETH closes tomorrow at $1,520. The $1,244 flush low held twice, "
    "$1,400 was reclaimed and is holding, and the $43B "
    "washout cleared weak longs while shorts piled in; into thin weekend "
    "liquidity, short covering is the marginal flow and it only buys. "
    "Wrong if ETH closes the day below $1,350."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
