"""Benford's Law first-digit analysis for forensic screening of reported financials.

Naturally occurring accounting figures (revenues, expenses, line items across many
periods/segments) tend to follow Benford's Law: leading digit 1 appears ~30.1% of
the time, 9 only ~4.6%. Large, systematic deviations are a *flag for further
investigation* — never proof of fraud. Use it to decide where to dig, not what to
conclude.
"""

from __future__ import annotations

import math
from typing import Iterable

# Expected proportion of each leading digit 1..9 under Benford's Law.
BENFORD_EXPECTED = {d: math.log10(1 + 1 / d) for d in range(1, 10)}


def _leading_digit(x: float) -> int | None:
    x = abs(float(x))
    if x == 0 or math.isinf(x) or math.isnan(x):
        return None
    # Scale into [1, 10) and take the integer part.
    while x < 1:
        x *= 10
    while x >= 10:
        x /= 10
    return int(x)


def benford_first_digit(values: Iterable[float]) -> dict:
    """Return observed vs. expected leading-digit distribution.

    {"n": int, "observed": {1..9: pct}, "expected": {1..9: pct}, "counts": {...}}
    Percentages are fractions (0.30 == 30%). Zeros and non-finite values are skipped.
    """
    counts = {d: 0 for d in range(1, 10)}
    n = 0
    for v in values:
        d = _leading_digit(v)
        if d is None:
            continue
        counts[d] += 1
        n += 1
    observed = {d: (counts[d] / n if n else 0.0) for d in range(1, 10)}
    return {"n": n, "counts": counts, "observed": observed, "expected": dict(BENFORD_EXPECTED)}


def benford_anomaly_report(values: Iterable[float]) -> dict:
    """Score how far a dataset departs from Benford's Law.

    Uses the chi-square statistic and the mean absolute deviation (MAD). MAD bands
    follow Nigrini's convention:
      < 0.006  close conformity
      < 0.012  acceptable
      < 0.015  marginal
      >= 0.015 nonconformity (investigate)

    Returns the distribution plus {"chi_square", "mad", "assessment", "n",
    "reliable"}. With fewer than ~50 data points the test is not statistically
    meaningful, so `reliable` is False and the assessment is "insufficient data".
    """
    dist = benford_first_digit(values)
    n = dist["n"]
    chi = 0.0
    mad = 0.0
    for d in range(1, 10):
        exp_p = dist["expected"][d]
        obs_p = dist["observed"][d]
        exp_count = exp_p * n
        if exp_count > 0:
            chi += (dist["counts"][d] - exp_count) ** 2 / exp_count
        mad += abs(obs_p - exp_p)
    mad /= 9

    reliable = n >= 50
    if not reliable:
        assessment = "insufficient data (need >= 50 values)"
    elif mad < 0.006:
        assessment = "close conformity"
    elif mad < 0.012:
        assessment = "acceptable conformity"
    elif mad < 0.015:
        assessment = "marginal — worth a second look"
    else:
        assessment = "nonconformity — investigate"

    return {
        "n": n,
        "chi_square": chi,
        "mad": mad,
        "assessment": assessment,
        "reliable": reliable,
        "observed": dist["observed"],
        "expected": dist["expected"],
    }
