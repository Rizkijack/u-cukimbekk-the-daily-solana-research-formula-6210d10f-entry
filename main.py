"""Emit the Daily Solana Research Formula entry text.

The grader runs this program with MAKEFUN_OUTPUT_DIR set and reads
entry.txt from there. The text is a fixed formula, so the output is
byte-for-byte deterministic: no clock, no randomness, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "06:00Z daily, cron+Python (LLM reads survivors only): "
    "1 Ingest Jupiter v3/DexScreener (price, liquidity, 5m/1h vol), Birdeye tags, "
    "Helius webhooks (whale buys, pump.fun graduations), X lists (sentiment). "
    "2 Flag: >2% divergence vs Binance, liquidity -30%/1h, "
    "or 3+ tagged wallets buying one token/15m. "
    "3 Score: flow 40, liquidity 25, momentum 20, holders 15; keep 70+. "
    "4 Telegram: 85+ critical now, 70-84 digest; dedupe token+signal, "
    "4h cooldown, max 12/day. "
    "5 Fail loud: cache last-good, stale>30m heartbeat alert, 3 retries/backoff, "
    "free-tier caps, research-only, log outcomes, recalibrate weekly."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1..600 chars, got {len(text)}")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
