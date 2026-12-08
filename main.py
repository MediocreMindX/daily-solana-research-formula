#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Writes the formula to /output/entry.txt. Deterministic: the same fixed
text on every run, no network, no clock, no randomness.
"""

import os

FORMULA = """06:00 UTC daily, 18:00 re-check.
1 PULL: Jupiter/Birdeye price+volume (SOL, top 20); Helius RPC new pairs, LP moves; DEX Screener trending; Santiment buzz; Helius whale moves >$1M.
2 SCORE: SOL ±5%/1h; vol >150% of 30d median; new-pair liq <$50k risky; funding flip; whale inflow >$500k.
3 DECIDE: alert only on 2+ signals; else log only.
4 ALERT: critical->Telegram; watchlist->Discord 18:00 digest; dedupe same signal 6h; batch low-value.
5 SURVIVE: retry 3x backoff; fallback CoinGecko; cache last good; missing data->skip+log 'data stale', alert once; never invent a signal; $5/day cap."""


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print(f"Wrote {path}: {len(FORMULA)} chars")


if __name__ == "__main__":
    main()
