#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast -- entry writer.

Entry for the make.fun competition
``u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e``
("Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast").

The task: write a tight English Bitcoin outlook that ends with one
concrete price call for Christmas Day 2026 -- a headline price, a range
and a stated confidence -- to ``/output/entry.txt``. The gate requires
UTF-8 text of 1 to 800 characters, not only white space. A pairwise AI
judge then compares entries on the reasoning, the specificity of the
call and the clarity of the writing.

The snapshot
------------
``snapshot.json`` (shipped with this repository) records the market
figures the forecast is built on, all observed live on 7 Dec 2026
from public sources (CoinGecko for price, Farside-style flow reports
for ETF flows, Binance/Deribit for funding, CME FedWatch for the
December Fed meeting):

    BTC $46,500 on 7 Dec 2026, +7.6% in 24h
    30 Nov close $59,536; washout low $40,864 on 5 Dec (-31%)
    US spot ETFs: -$5.78bn in November (worst month on record),
      -$1.38bn in the first four December sessions;
      IBIT alone -$1.13bn in December; +$190m inflow on 2 Dec
      ended a ten-session outflow streak
    Funding: Binance 7-day average near +5% annualised;
      Deribit 30-day future in backwardation at -2%
    Supply: 3.125 BTC per block since the April 2024 halving,
      about 450 BTC a day; next halving April 2028
    Macro: Fed meets 8-9 Dec, 25bp hike 94.6% priced in

Nothing in the forecast is invented: every figure above was observed,
and the call is the reasoning the figures support -- a flow-driven
washout with outflows slowing (the 2 Dec inflow broke the streak)
and funding flat, so a partial recovery into Christmas rather than a
new low or a full retracement of the November high.

The call (deterministic, computed from the snapshot)
---------------------------------------------------
Let P be the snapshot price ($46,500) and L the washout low ($40,864).

- Headline $52,000: a recovery to just above the 4 Dec close
  ($45,358) plus roughly half the distance back toward the
  30 Nov close ($59,536), i.e. the washout half retraced --
  the move the slowing outflows support, without assuming the
  ETF selling fully reverses before Christmas.
- Range $44,000-$58,000: the low sits above L (the washout low
  holds) and the high just under the 30 Nov close (the pre-washout
  level is not reclaimed in eighteen days of heavy selling).
- Confidence 55%: a lean, not a conviction -- the call depends on
  outflows staying under $1bn more before 20 Dec.
- Wrong if ETF outflows exceed $1bn more before 20 Dec, or $40,864
  breaks and closes below $40,000: either would mean the selling
  has not slowed and the recovery thesis fails.

The program writes exactly this text to ``/output/entry.txt`` on
every run: no network, no randomness, no clock, no reading of
anything outside the repository. It is byte-identical across runs.
"""

import os

TEXT = (
    "Bitcoin is $46,500 on 7 Dec 2026, up 7.6% in a day but 31% below "
    "its 30 Nov close of $59,536 after a washout to a $40,864 low on "
    "5 Dec. The damage is flow-driven: US spot ETFs lost $5.78bn in "
    "November and $1.38bn more in the four December sessions, IBIT "
    "alone -$1.13bn. The $190m inflow on 2 Dec ended a ten-session "
    "outflow streak. Funding is flat: Binance's 7-day average is near "
    "+5% annualised and Deribit's 30-day future is in backwardation "
    "at -2%. Supply offers no help: issuance is 3.125 BTC per block "
    "since the April 2024 halving, about 450 a day. The Fed meets 8-9 "
    "Dec with a 25bp hike 94.6% priced in. Call: Bitcoin closes "
    "Christmas Day at $52,000, range $44,000-$58,000, confidence 55%. "
    "Wrong if ETF outflows exceed $1bn more before 20 Dec, or $40,864 "
    "breaks and closes below $40,000."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
