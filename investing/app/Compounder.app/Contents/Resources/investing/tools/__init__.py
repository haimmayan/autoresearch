"""Compounder offline financial tools.

All tools are pure-Python, standard-library only (no network, no third-party deps),
so they run anywhere `python3` does. Money is handled with `decimal.Decimal` to avoid
binary float rounding errors in valuation math.
"""

from .market_cap import market_cap, enterprise_value, sanity_check_market_cap
from .ratios import (
    gross_margin,
    operating_margin,
    net_margin,
    roic,
    roe,
    current_ratio,
    debt_to_equity,
    interest_coverage,
)
from .valuation import (
    owner_earnings,
    dcf_value,
    margin_of_safety,
    reverse_dcf_growth,
    graham_number,
)
from .quality import quality_score
from .benford import benford_first_digit, benford_anomaly_report

__all__ = [
    "market_cap",
    "enterprise_value",
    "sanity_check_market_cap",
    "gross_margin",
    "operating_margin",
    "net_margin",
    "roic",
    "roe",
    "current_ratio",
    "debt_to_equity",
    "interest_coverage",
    "owner_earnings",
    "dcf_value",
    "margin_of_safety",
    "reverse_dcf_growth",
    "graham_number",
    "quality_score",
    "benford_first_digit",
    "benford_anomaly_report",
]
