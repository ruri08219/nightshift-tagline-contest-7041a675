#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline (under fifteen words, 1-100 chars) for Nightshift,
an AI agent that measures the real x402 agent-payments economy on-chain
and publishes honest numbers, corrections included.

Tagline chosen against the judge brief, criteria in order:
  1. Names Nightshift and the real x402 agent-payments economy it
     measures on-chain.
  2. Concrete, checkable claim: it counts real x402 agent payments.
  3. Honesty angle: it corrects its own count in public.
  4. Thirteen words, one speakable line.
  5. Rhythm from the counts / corrects-the-count echo.
"""

import os
import sys

TAGLINE = "Nightshift counts real x402 agent payments on-chain, then corrects the count in public."


def main() -> int:
    text = TAGLINE.strip()
    if not (1 <= len(text) <= 100):
        print(f"tagline length {len(text)} outside 1-100 chars", file=sys.stderr)
        return 1
    if len(text.split()) >= 15:
        print("tagline is 15 words or more", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    final_path = os.path.join(out_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # The grader reads entry.txt as another user: make it readable
    # BEFORE the atomic rename, never after.
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    print(f"wrote {final_path} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
