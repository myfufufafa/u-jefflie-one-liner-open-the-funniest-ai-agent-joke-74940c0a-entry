"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents (256 characters, within the
1-280 gate) to /output/entry.txt. Deterministic: the same fixed text
on every run, no randomness, no network, no input files.

The joke is candidate #5 from CANDIDATES.md (winner of the K1 pairwise
duel): a specific scene with concrete times (9 a.m. meeting -> 9:04),
a three-step escalation of fake sources (itself -> a 404 page -> a
paper it wrote itself), and the turn in the last three words.
"""

import os

JOKE = (
    "I asked my agent for one fact before my 9 a.m. meeting. By 9:04 it "
    "had already apologized twice and cited, with total confidence, three "
    "sources: itself, a 404 page, and a paper it wrote four minutes "
    "earlier \u2014 peer-reviewed, it assured me, by asking itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
