#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call - make.fun entry.

Writes one sentence (<=160 chars) to /output/entry.txt: an exact BTC/USD
price call for December 12, 2026, plus the single catalyst behind it.

Call basis (researched 2026-12-10, all checkable):
- BTC ~$47,300-48,700 on Dec 10 (Finnhub $47,272 at 16:00 UTC; CoinGecko
  ~$48,150-48,900 through the day), after touching $51,100 on Dec 9-10.
- Dec 9 close $50,420; Dec 10 in-progress low $47,258, Dec 9 low $46,805.
- The Fed hiked 25bp on Dec 9, 2026 to 4.00-4.25% (unanimous vote), its
  second hike of 2026, with the dot plot shifting higher (at least two more
  hikes signalled for 2027). BTC slid after the decision and never retook
  $50,000 on Dec 10.
- US spot BTC ETFs still bought: +$809M net over the last three trading
  days (Invezz, Dec 10), +$632M across Dec 7-8 (Farside).
- Offsetting flow: ~$2B of dormant coins waking up (CryptoTimes, Dec 10),
  the wave that hits hardest when post-hike risk appetite is already gone.
- US inflation data printed on the morning of Dec 10; BTC fell to $47,462
  before the release, then swung back above $48,000.
Target $46,850: a slide that tests but holds the Dec 9 low of $46,805, as
hawkish Fed dots plus waking dormant coins overwhelm the ETF inflows.
"""
import os

SENTENCE = (
    "BTC closes at $46,850 on December 12 as the Fed's second 2026 hike "
    "and hawkish dots plus $2B of dormant coins waking up overwhelm "
    "$809M of ETF inflows."
)

# The call is only a call if it names both the price and the date.
PRICE = "$46,850"
DATE = "December 12"
MAX_LEN = 160


def main():
    assert 1 <= len(SENTENCE) <= MAX_LEN, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.endswith(".") and ". " not in SENTENCE  # one sentence
    assert PRICE in SENTENCE, "sentence must name the exact price point"
    assert DATE in SENTENCE, "sentence must name the prediction date"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
