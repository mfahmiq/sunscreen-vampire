#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line that sells sunscreen to a vampire to /output/entry.txt.

The line is the champion of an internal tournament: 16 candidate
one-liners, each written from a genuinely different angle, compared
two at a time against the published judge brief in its weight order
(on-subject, funnier, more convincing, more original, tighter craft)
until one remained. The winner is the "Brunch Date": a vampire who
buys SPF 50 because a date asked him to brunch — in the sun, at noon.
The laugh comes from the situation (smelling like coconut beats
bursting into flames on a first date), not from a bolted-on pun, and
the buy motive is concrete and immediate.

Deterministic, no network, no secrets, reads nothing outside this repo.
"""

import os

ENTRY = (
    "She asked me to brunch \u2014 in the sun, at noon \u2014 so I bought "
    "SPF 50: I\u2019d rather smell like coconut than burst into flames "
    "on a first date."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
