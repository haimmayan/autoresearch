"""Tests for the offline financial tools. Run with:  python3 -m unittest discover investing/tests
or simply:  python3 investing/tests/test_tools.py

No third-party dependencies — uses only the standard library so it runs anywhere.
"""

import os
import sys
import unittest
from decimal import Decimal

# Make `investing` importable when run directly.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from investing.tools import (  # noqa: E402
    market_cap,
    enterprise_value,
    sanity_check_market_cap,
    roic,
    debt_to_equity,
    interest_coverage,
    owner_earnings,
    dcf_value,
    margin_of_safety,
    reverse_dcf_growth,
    graham_number,
    quality_score,
    benford_anomaly_report,
    benford_first_digit,
)


class TestMarketCap(unittest.TestCase):
    def test_exact_decimal(self):
        self.assertEqual(market_cap("150.00", 1_000_000_000), Decimal("150000000000.00"))

    def test_float_input_no_noise(self):
        # 19.99 * 3 must be exactly 59.97, not 59.96999999...
        self.assertEqual(market_cap(19.99, 3), Decimal("59.97"))

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            market_cap(-1, 100)

    def test_enterprise_value(self):
        ev = enterprise_value(market_capitalization=1000, total_debt=300, cash_and_equivalents=100)
        self.assertEqual(ev, Decimal("1200"))

    def test_sanity_check_flags_units_error(self):
        # Computed in billions but reported (mistakenly) in millions -> way out of tolerance.
        res = sanity_check_market_cap(computed=Decimal("150000000000"), reported=Decimal("150000000"))
        self.assertFalse(res["within_tolerance"])

    def test_sanity_check_passes_close(self):
        res = sanity_check_market_cap(computed=Decimal("101"), reported=Decimal("100"), tolerance_pct=5)
        self.assertTrue(res["within_tolerance"])


class TestRatios(unittest.TestCase):
    def test_roic(self):
        self.assertEqual(roic(20, 100), Decimal("0.2"))

    def test_div_zero_guarded(self):
        with self.assertRaises(ZeroDivisionError):
            debt_to_equity(100, 0)

    def test_interest_coverage(self):
        self.assertEqual(interest_coverage(1000, 100), Decimal("10"))


class TestValuation(unittest.TestCase):
    def test_owner_earnings(self):
        # 100 + 30 - 20 - 5 = 105
        self.assertEqual(
            owner_earnings(net_income=100, depreciation_amortization=30, maintenance_capex=20, working_capital_change=5),
            Decimal("105"),
        )

    def test_dcf_positive_and_growth_sensitivity(self):
        low = dcf_value(100, "0.05", "0.10", 10)
        high = dcf_value(100, "0.10", "0.10", 10)
        self.assertGreater(high, low)
        self.assertGreater(low, 0)

    def test_dcf_requires_r_above_terminal(self):
        with self.assertRaises(ValueError):
            dcf_value(100, "0.05", "0.02", 10, terminal_growth="0.025")

    def test_margin_of_safety(self):
        self.assertEqual(margin_of_safety(intrinsic_value=100, price=70), Decimal("0.3"))

    def test_reverse_dcf_roundtrips(self):
        # Price the DCF at a known growth, then recover that growth.
        g = Decimal("0.08")
        price = dcf_value(100, g, "0.10", 10)
        recovered = reverse_dcf_growth(price, 100, "0.10", 10)
        self.assertLess(abs(recovered - g), Decimal("0.005"))

    def test_graham_number(self):
        # sqrt(22.5 * 5 * 20) = sqrt(2250) ~= 47.43
        val = graham_number(eps=5, book_value_per_share=20)
        self.assertAlmostEqual(float(val), 47.4341649, places=4)

    def test_graham_number_undefined(self):
        self.assertEqual(graham_number(eps=-1, book_value_per_share=20), Decimal("0"))


class TestQuality(unittest.TestCase):
    def test_wonderful_business_scores_high(self):
        res = quality_score(
            {
                "roic": "0.25",
                "gross_margin": "0.65",
                "net_margin": "0.25",
                "revenue_cagr_5y": "0.18",
                "debt_to_equity": "0.2",
                "interest_coverage": "15",
                "fcf_positive_years": 5,
            }
        )
        self.assertGreaterEqual(res["score"], Decimal("90"))
        self.assertEqual(res["grade"], "A")

    def test_weak_business_scores_low(self):
        res = quality_score(
            {
                "roic": "0.04",
                "gross_margin": "0.15",
                "net_margin": "0.02",
                "revenue_cagr_5y": "0.0",
                "debt_to_equity": "3.0",
                "interest_coverage": "1",
                "fcf_positive_years": 1,
            }
        )
        self.assertLessEqual(res["score"], Decimal("25"))
        self.assertIn(res["grade"], {"D", "F"})

    def test_empty_metrics_scores_zero(self):
        self.assertEqual(quality_score({})["score"], Decimal("0"))


class TestBenford(unittest.TestCase):
    def test_conforming_dataset(self):
        # Powers of ~1.05 produce a Benford-conforming leading-digit spread.
        vals = []
        x = 1.0
        for _ in range(2000):
            x *= 1.05
            vals.append(x)
        report = benford_anomaly_report(vals)
        self.assertTrue(report["reliable"])
        self.assertLess(report["mad"], 0.015)

    def test_non_conforming_dataset(self):
        # All leading digit 9 -> gross nonconformity.
        vals = [9.0, 90.0, 900.0, 9.5, 95.0] * 20
        report = benford_anomaly_report(vals)
        self.assertGreaterEqual(report["mad"], 0.015)
        self.assertEqual(report["assessment"], "nonconformity — investigate")

    def test_insufficient_data(self):
        report = benford_anomaly_report([1, 2, 3])
        self.assertFalse(report["reliable"])

    def test_first_digit_skips_zeros(self):
        dist = benford_first_digit([0, 0, 100, 200])
        self.assertEqual(dist["n"], 2)
        self.assertEqual(dist["counts"][1], 1)
        self.assertEqual(dist["counts"][2], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
