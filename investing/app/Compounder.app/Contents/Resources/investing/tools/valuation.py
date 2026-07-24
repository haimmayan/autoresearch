"""Valuation primitives: owner earnings, two-stage DCF, margin of safety,
reverse-DCF implied growth, and the Graham number.

These give a *conservative* intrinsic-value estimate. The framework's discipline is
to buy below the low end of a range built from cautious inputs — not to reverse-
engineer a target that justifies a price you already like.
"""

from __future__ import annotations

from decimal import Decimal, getcontext
from typing import Union

getcontext().prec = 28

Number = Union[int, float, str, Decimal]


def _d(x: Number) -> Decimal:
    if isinstance(x, Decimal):
        return x
    if isinstance(x, float):
        return Decimal(str(x))
    return Decimal(x)


def owner_earnings(
    net_income: Number,
    depreciation_amortization: Number,
    maintenance_capex: Number,
    working_capital_change: Number = 0,
    other_noncash: Number = 0,
) -> Decimal:
    """Buffett's owner earnings.

    = net income + D&A - maintenance capex - increase in working capital (+/- other
    non-cash items). Note we subtract *maintenance* capex, not total capex: growth
    capex is discretionary and should not be charged against steady-state earnings.
    A rising working-capital balance consumes cash, so pass it as a positive number
    to subtract it.
    """
    return (
        _d(net_income)
        + _d(depreciation_amortization)
        - _d(maintenance_capex)
        - _d(working_capital_change)
        + _d(other_noncash)
    )


def dcf_value(
    base_cash_flow: Number,
    growth_rate: Number,
    discount_rate: Number,
    years: int,
    terminal_growth: Number = "0.025",
) -> Decimal:
    """Two-stage DCF: `years` of explicit growth, then a Gordon terminal value.

    Returns the present value of all future owner earnings. Inputs are decimals
    (0.10 == 10%). Keep the discount rate honest (>= your real opportunity cost) and
    terminal growth at or below long-run GDP.
    """
    cf0 = _d(base_cash_flow)
    g = _d(growth_rate)
    r = _d(discount_rate)
    tg = _d(terminal_growth)
    if r <= tg:
        raise ValueError("discount_rate must exceed terminal_growth for a finite value")
    if years < 1:
        raise ValueError("years must be >= 1")

    pv = Decimal(0)
    cf = cf0
    for t in range(1, years + 1):
        cf = cf * (Decimal(1) + g)
        pv += cf / (Decimal(1) + r) ** t

    terminal_cf = cf * (Decimal(1) + tg)
    terminal_value = terminal_cf / (r - tg)
    pv += terminal_value / (Decimal(1) + r) ** years
    return pv


def margin_of_safety(intrinsic_value: Number, price: Number) -> Decimal:
    """(intrinsic - price) / intrinsic, as a decimal. Positive == buying at a discount."""
    iv = _d(intrinsic_value)
    if iv == 0:
        raise ValueError("intrinsic_value must be non-zero")
    return (iv - _d(price)) / iv


def reverse_dcf_growth(
    price: Number,
    base_cash_flow: Number,
    discount_rate: Number,
    years: int,
    terminal_growth: Number = "0.025",
    tolerance: Number = "0.0001",
) -> Decimal:
    """Solve for the growth rate the *current price* implies (bisection).

    The most honest valuation question is inverted: instead of "what is it worth?",
    ask "what growth must I believe to justify today's price?" If the market-implied
    growth is wildly above what the business has ever achieved, the stock is priced
    for perfection.
    """
    target = _d(price)
    lo, hi = Decimal("-0.5"), Decimal("1.0")
    tol = _d(tolerance)
    for _ in range(200):
        mid = (lo + hi) / 2
        val = dcf_value(base_cash_flow, mid, discount_rate, years, terminal_growth)
        if abs(val - target) <= tol * target:
            return mid
        if val < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def graham_number(eps: Number, book_value_per_share: Number) -> Decimal:
    """sqrt(22.5 * EPS * BVPS) — Graham's quick ceiling for a defensive purchase.

    Crude by design; useful only as a deep-value sanity rail, not a target price.
    Returns 0 if either input is non-positive (the formula is undefined there).
    """
    e = _d(eps)
    b = _d(book_value_per_share)
    if e <= 0 or b <= 0:
        return Decimal(0)
    return (Decimal("22.5") * e * b).sqrt()
