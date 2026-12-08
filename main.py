#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Writes a two-sentence BTC price call for Dec 9, 2026 to /output/entry.txt.

Grounding, fetched fresh in this session (Dec 8, 2026 ~01:40 UTC):
- CoinGecko public API: BTC $46,822, +1.4% over 24h.
- Monday Dec 7 closed near $48,094 (CoinGlass), high $48,767, low
  $45,868 — an ~18% rebound off Saturday's $40,844 low, the lowest
  since January 2024. The week was -23%, worst since June 2022.
- The crash was driven by post-quantum encryption panic; on Dec 5
  OpenAI and Anthropic said the flaws their models found pose no
  immediate threat, defusing it. The 14-day RSI fell below 20.
- The Fed decides Wednesday Dec 9: a 25bp hike to 4.00%-4.25% is
  ~95% priced in (CME FedWatch), so the hike itself is no fresh
  selling pressure. CPI follows Thursday Dec 10.
- $50,000 is the first major resistance for the recovery; $44,000
  sits below Monday's low, where the bounce structure breaks.

Thesis: the oversold bounce extends through a fully priced-in Fed
hike and reclaims $50,000 on Dec 9. Dead if BTC loses $44,000.

No network access is used at run time: the call is fixed at build
time from the levels above, so the program is fully deterministic.
"""

import os
import re
import sys

# --- The call ---------------------------------------------------------------
# Sentence 1: direction + target + catalyst. Sentence 2: exact invalidation.
TARGET = "$50,000"
LOW = "$40,844"
INVALIDATION = "$44,000"

def build_entry() -> str:
    """Compose the two-sentence call from its direction and invalidation."""
    direction = (
        "Bitcoin reclaims $50,000 on Dec 9 as the oversold bounce off "
        "Saturday's $40,844 low runs into the Fed's rate decision, where "
        "a fully priced-in 25bp hike leaves no fresh selling pressure. "
    )
    invalidation = (
        "The call is dead if BTC loses $44,000, which breaks the bounce "
        "and reopens the $40,844 low."
    )
    return direction + invalidation


ENTRY = build_entry()

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def sentence_count(text):
    """Count sentences by splitting on sentence-ending punctuation."""
    parts = [s for s in re.split(r"[.!?]+\s+", text.strip()) if s.strip()]
    return len(parts)


def validate(text):
    """Enforce the competition gate; raise ValueError on any failure."""
    if not text or text.isspace():
        raise ValueError("entry is empty or whitespace only")
    text.encode("utf-8")  # must be valid UTF-8
    if not 1 <= len(text) <= 400:
        raise ValueError(f"entry is {len(text)} chars; gate allows 1-400")
    if sentence_count(text) != 2:
        raise ValueError(
            f"entry has {sentence_count(text)} sentences; gate allows 2"
        )
    if "$" not in text or not re.search(r"\$\d[\d,]*", text):
        raise ValueError("entry names no dollar price")
    if "Dec 9" not in text:
        raise ValueError('entry does not name "Dec 9"')
    if "dead if" not in text.lower():
        raise ValueError('entry states no invalidation ("dead if")')
    return text


def main():
    text = validate(ENTRY.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    with open(OUTPUT_PATH, encoding="utf-8", newline="") as f:
        if f.read().strip() != text:
            raise ValueError("entry.txt does not match the validated call")
    print(f"wrote {len(text)} chars, 2 sentences -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
