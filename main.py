#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes a practical AI workflow formula to /output/entry.txt that
automates daily Solana market research and alerting: named data
sources (Birdeye, Helius, LunarCrush), an ordered daily loop with
real signal thresholds, Telegram alerting with dedupe and cooldown,
and failure handling (retries, backoff, paging on feed outage, no
alerts on stale data). Built to survive a quiet Sunday and a
violent one.
"""

import os

ENTRY = (
    "06:00 UTC daily: 1) Pull SOL price and DEX volume (Birdeye), "
    "on-chain flows (Helius webhooks), X/Telegram sentiment "
    "(LunarCrush). 2) Score each token: 24h volume +50%, new "
    "holders +10%, whale buys >$50k. 3) Alert on score >=7/10 via "
    "Telegram, dedupe 6h, one alert per token per day. 4) Log every "
    "signal to SQLite; retry 3x with backoff, page on feed outage, "
    "never alert on stale data."
)

# The competition gates entry.txt at 1-600 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 600


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
