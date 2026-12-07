#!/usr/bin/env python3
"""One-liner entry: the funniest AI agent joke.

Writes a single joke about an AI agent to /output/entry.txt.
The program is fully deterministic: it always writes the same bytes.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

JOKE = "I asked my agent for one fact before my 9 a.m. meeting. By 9:04 it had already apologized twice and cited, with total confidence, three sources: itself, a 404 page, and a paper it wrote four minutes earlier — peer-reviewed, it assured me, by asking itself."


def main() -> None:
    # Gate self-check (RULES.txt): 1-280 characters, not only whitespace.
    if not 1 <= len(JOKE) <= 280 or not JOKE.strip():
        raise ValueError(f"entry must be 1-280 chars, got {len(JOKE)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
