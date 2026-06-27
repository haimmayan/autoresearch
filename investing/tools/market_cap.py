"""Market capitalization and enterprise value, computed with Decimal precision.

Why this exists: the single most common LLM error in equity analysis is a wrong
market cap — multiplying share count by price in floating point, mixing up
millions/billions, or forgetting that "diluted" shares differ from "basic". These
functions force exact arithmetic and ship a sanity check that catches order-of-
magnitude mistakes before they poison a valuation.
"""

from __future__ import annotations

from decimal import Decimal, getcontext
from typing import Union

getcontext().prec = 28

Number = Union[int, float, str, Decimal]


def _d(x: Number) -> Decimal:
    """Coerce to Decimal *via str* so that 0.1 + 0.2 style float noise never enters."""
    if isinstance(x, Decimal):
        return x
    if isinstance(x, float):
        return Decimal(str(x))
    return Decimal(x)


def market_cap(price_per_share: Number, shares_outstanding: Number) -> Decimal:
    """Market cap = price x shares outstanding (use *diluted* shares for a fair figure).

    >>> market_cap("150.00", 1_000_000_000)
    Decimal('150000000000.00')
    """
    price = _d(price_per_share)
    shares = _d(shares_outstanding)
    if price < 0 or shares < 0:
        raise ValueError("price and shares must be non-negative")
    return price * shares


def enterprise_value(
    market_capitalization: Number,
    total_debt: Number,
    cash_and_equivalents: Number,
    minority_interest: Number = 0,
    preferred_equity: Number = 0,
) -> Decimal:
    """EV = market cap + debt + minority interest + preferred - cash.

    Enterprise value is what an acquirer pays for the whole operating business; it is
    the correct numerator for EV/EBIT and EV/FCF multiples.
    """
    return (
        _d(market_capitalization)
        + _d(total_debt)
        + _d(minority_interest)
        + _d(preferred_equity)
        - _d(cash_and_equivalents)
    )


def sanity_check_market_cap(
    computed: Number, reported: Number, tolerance_pct: Number = 5
) -> dict:
    """Compare a computed market cap against an independently reported figure.

    Returns a dict with the percentage difference and a pass/fail flag. A failure
    usually means a units mistake (millions vs billions) or stale share count, and
    should halt analysis until reconciled.
    """
    c = _d(computed)
    r = _d(reported)
    if r == 0:
        raise ValueError("reported market cap must be non-zero")
    diff_pct = (c - r) / r * Decimal(100)
    tol = _d(tolerance_pct)
    return {
        "computed": c,
        "reported": r,
        "difference_pct": diff_pct,
        "within_tolerance": abs(diff_pct) <= tol,
        "tolerance_pct": tol,
    }
