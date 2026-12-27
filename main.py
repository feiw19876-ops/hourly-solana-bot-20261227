"""Hourly Solana EMA strategy bot (make.fun task)."""
TIMEFRAME = "1h"

def ema(values, period):
    k = 2 / (period + 1)
    out = values[0]
    for v in values[1:]:
        out = v * k + out * (1 - k)
    return out

def signal(hourly_closes, fast=12, slow=26):
    if len(hourly_closes) < slow:
        return "hold"
    f, s = ema(hourly_closes, fast), ema(hourly_closes, slow)
    return "buy" if f > s else "sell" if f < s else "hold"

if __name__ == "__main__":
    print(TIMEFRAME, "EMA signal:", signal([float(x) for x in range(100, 140)]))
