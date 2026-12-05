#!/usr/bin/env python3
"""Write the winning game pitch to /output/entry.txt.

The pitch is fixed text: a four-line game idea (Name / Hook / Core loop /
Why replay) for the Hundred-Play Pitch Jam, chosen by a Groq proxy
tournament over six candidates (Z.ai final was partial: 2 of 6 calls
hit the free-tier 429, so the Groq winner stands).
"""
from pathlib import Path

ENTRY = """Lost & Found at Gate 13
Every unclaimed suitcase holds one stranger's whole trip in objects, and you have one night to send each bag home.
A suitcase slides down the belt; you pop the clasps, read the objects inside, and match the bag to the right flight before the board flips.
Each run packs 200 different objects into new combinations, so the same dented red case can be a honeymoon, a heist, or a goodbye."""

def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
