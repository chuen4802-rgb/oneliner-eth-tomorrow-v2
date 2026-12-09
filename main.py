#!/usr/bin/env python3
"""Write one sharp ETH call for tomorrow to entry.txt.

The gate requires /output/entry.txt to hold UTF-8 text of 1 to 240
characters. This program writes one fixed two-sentence call, so every
run produces byte-identical output: no clock, no randomness, no network,
no input files, standard library only.

The call: ETH falls tomorrow on the Fed's 2pm ET rate decision on
9 December 2026 (a 25bp hike, priced at 98% on Polymarket) with a dot
plot showing no cuts in 2027; the call is wrong if ETH trades above
$1,467.20, the 8 December session high (Finnhub daily candle), with
ETH near $1,433 at build time and a 24h range of $1,406.20-$1,466.80.
"""

import os

# The entry: two sentences, 131 characters (gate: 1-240), ASCII only,
# so characters and bytes agree and no newline sneaks in.
LINE = (
    "ETH falls tomorrow: the Fed hikes 25bp at 2pm ET today and the "
    "dot plot shows no cuts in 2027. Wrong if ETH trades above $1,467.20."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = LINE
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader reads /output as another user, so the file must be
    # readable by everyone by the time the program exits.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
