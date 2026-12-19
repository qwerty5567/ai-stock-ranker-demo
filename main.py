"""best-ai-stocks demo: offline AI-stock ranker (mock data, no API key)."""
import json
from dataclasses import dataclass

WEIGHTS = {"growth": 0.35, "profit": 0.25, "momentum": 0.25, "valuation": 0.15}

STOCKS = [
    {"ticker": "NVDA", "growth": 0.92, "profit": 0.88, "momentum": 0.95, "valuation": 0.40},
    {"ticker": "AVGO", "growth": 0.78, "profit": 0.85, "momentum": 0.82, "valuation": 0.55},
    {"ticker": "MSFT", "growth": 0.70, "profit": 0.90, "momentum": 0.74, "valuation": 0.62},
    {"ticker": "AMD",  "growth": 0.85, "profit": 0.55, "momentum": 0.79, "valuation": 0.48},
    {"ticker": "PLTR", "growth": 0.95, "profit": 0.60, "momentum": 0.88, "valuation": 0.20},
    {"ticker": "TSM",  "growth": 0.72, "profit": 0.80, "momentum": 0.70, "valuation": 0.58},
]


@dataclass
class Score:
    ticker: str
    total: float
    factors: dict


def normalize(stocks):
    """Min-max normalize each factor into 0..1 so weights are comparable."""
    out = {s["ticker"]: {} for s in stocks}
    for factor in WEIGHTS:
        raw = [s[factor] for s in stocks]
        lo, hi = min(raw), max(raw)
        span = (hi - lo) or 1.0
        for s in stocks:
            out[s["ticker"]][factor] = round((s[factor] - lo) / span, 4)
    return out


def rank(stocks):
    factors = normalize(stocks)
    results = []
    for s in stocks:
        f = factors[s["ticker"]]
        total = sum(f[k] * w for k, w in WEIGHTS.items())
        results.append(Score(s["ticker"], round(total * 100, 2), f))
    return sorted(results, key=lambda r: r.total, reverse=True)


def signal(score):
    return "BUY" if score >= 65 else "HOLD" if score >= 45 else "AVOID"


def main():
    ranked = rank(STOCKS)
    print(f"{'#':<3}{'TICKER':<8}{'SCORE':>7}  {'SIGNAL':<6}  FACTORS")
    for i, r in enumerate(ranked, 1):
        f = " ".join(f"{k[:3]}={v:.2f}" for k, v in r.factors.items())
        print(f"{i:<3}{r.ticker:<8}{r.total:>7.2f}  {signal(r.total):<6}  {f}")
    print("\nTop-3 JSON:", json.dumps([r.__dict__ for r in ranked[:3]]))


if __name__ == "__main__":
    main()
