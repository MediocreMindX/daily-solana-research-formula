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
    # The grader runs this as uid 65534 with a fresh /output mount it does
    # not own: chmod on the directory raises PermissionError (exit 1).
    # Never chmod the output directory itself; only write the file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(f"Wrote {path}: {len(FORMULA)} chars")


if __name__ == "__main__":
    main()
