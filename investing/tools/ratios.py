"""Core financial ratios. Decimal throughout; each function guards against /0.

These are deliberately small and explicit. The point is not to hide the formula but
to make it *checkable*: every ratio names its inputs, so a reviewer can trace the
number back to a line item in a 10-K.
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


def _ratio(numerator: Number, denominator: Number, *, name: str) -> Decimal:
    den = _d(denominator)
    if den == 0:
        raise ZeroDivisionError(f"{name}: denominator is zero")
    return _d(numerator) / den


def gross_margin(gross_profit: Number, revenue: Number) -> Decimal:
    return _ratio(gross_profit, revenue, name="gross_margin")


def operating_margin(operating_income: Number, revenue: Number) -> Decimal:
    return _ratio(operating_income, revenue, name="operating_margin")


def net_margin(net_income: Number, revenue: Number) -> Decimal:
    return _ratio(net_income, revenue, name="net_margin")


def roic(nopat: Number, invested_capital: Number) -> Decimal:
    """Return on invested capital = NOPAT / invested capital.

    The single most important quality number: it tells you whether the business
    *creates* value (ROIC > cost of capital) or merely shuffles it.
    """
    return _ratio(nopat, invested_capital, name="roic")


def roe(net_income: Number, shareholders_equity: Number) -> Decimal:
    return _ratio(net_income, shareholders_equity, name="roe")


def current_ratio(current_assets: Number, current_liabilities: Number) -> Decimal:
    return _ratio(current_assets, current_liabilities, name="current_ratio")


def debt_to_equity(total_debt: Number, shareholders_equity: Number) -> Decimal:
    return _ratio(total_debt, shareholders_equity, name="debt_to_equity")


def interest_coverage(ebit: Number, interest_expense: Number) -> Decimal:
    """EBIT / interest expense. Below ~3x, the balance sheet starts to bite."""
    return _ratio(ebit, interest_expense, name="interest_coverage")
