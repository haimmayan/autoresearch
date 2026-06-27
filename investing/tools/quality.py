"""A transparent business-quality score (0-100).

This is a *checklist made arithmetic*, not a black box. Each component maps to one
of the five philosophy pillars and contributes a capped number of points, so you can
always see why a business scored what it did. It ranks candidates for deeper work; it
never replaces judgment.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Union

Number = Union[int, float, str, Decimal]


def _d(x: Number) -> Decimal:
    if isinstance(x, Decimal):
        return x
    if isinstance(x, float):
        return Decimal(str(x))
    return Decimal(x)


def _band(value: Decimal, thresholds, points) -> Decimal:
    """Award `points[i]` for the highest threshold the value clears."""
    awarded = Decimal(0)
    for t, p in zip(thresholds, points):
        if value >= _d(t):
            awarded = _d(p)
    return awarded


def quality_score(metrics: dict) -> dict:
    """Score a business on durable quality. Expects decimals where noted (0.20 == 20%).

    Recognized keys (all optional; missing keys score 0 for that component):
      roic                  return on invested capital (decimal)
      gross_margin          (decimal)
      net_margin            (decimal)
      revenue_cagr_5y       5-year revenue CAGR (decimal)
      debt_to_equity        lower is better
      interest_coverage     EBIT / interest (x)
      fcf_positive_years    count of positive-FCF years out of last 5 (int)

    Returns {"score": Decimal 0-100, "breakdown": {...}, "grade": "A".."F"}.
    """
    b: dict[str, Decimal] = {}

    # Profitability of capital — the heart of moat (max 30)
    b["roic"] = _band(
        _d(metrics.get("roic", 0)),
        ["0.08", "0.12", "0.15", "0.20"],
        [8, 16, 24, 30],
    )
    # Pricing power / margin structure (max 20)
    b["gross_margin"] = _band(
        _d(metrics.get("gross_margin", 0)),
        ["0.30", "0.45", "0.60"],
        [6, 13, 20],
    )
    # Bottom-line efficiency (max 15)
    b["net_margin"] = _band(
        _d(metrics.get("net_margin", 0)),
        ["0.05", "0.10", "0.20"],
        [5, 10, 15],
    )
    # Growth runway (max 15)
    b["growth"] = _band(
        _d(metrics.get("revenue_cagr_5y", 0)),
        ["0.03", "0.08", "0.15"],
        [5, 10, 15],
    )
    # Balance-sheet safety (max 10) — inverted: low leverage scores high
    de = _d(metrics.get("debt_to_equity", 99))
    if de <= _d("0.3"):
        b["balance_sheet"] = Decimal(10)
    elif de <= _d("0.7"):
        b["balance_sheet"] = Decimal(7)
    elif de <= _d("1.5"):
        b["balance_sheet"] = Decimal(3)
    else:
        b["balance_sheet"] = Decimal(0)
    # Coverage cushion (max 5)
    b["interest_coverage"] = _band(
        _d(metrics.get("interest_coverage", 0)),
        ["3", "6", "12"],
        [2, 4, 5],
    )
    # Cash generation consistency (max 5)
    b["fcf_consistency"] = _band(
        _d(metrics.get("fcf_positive_years", 0)),
        ["3", "4", "5"],
        [2, 4, 5],
    )

    score = sum(b.values(), Decimal(0))
    if score >= 80:
        grade = "A"
    elif score >= 65:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 35:
        grade = "D"
    else:
        grade = "F"

    return {"score": score, "grade": grade, "breakdown": b}
