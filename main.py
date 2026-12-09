#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
make the daily check-in mint a streak badge that levels up every
7 days, and let badge holders mint a referral badge only once an
invited friend checks in three days in a row — so each check-in
earns a rarer badge and recruits the next daily checker.

Deterministic: standard library only, no clock, no randomness,
no network, no model calls. Every run writes byte-identical output.
"""

import os

SENTENCE = (
    "Make the check-in mint a streak badge that levels up every "
    "7 days, and let holders mint a referral badge only after an "
    "invited friend checks in 3 days straight, so each check-in "
    "earns a rarer badge and recruits the next checker."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
