"""Unit tests for core formulas (no network)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from model.opportunity_score import COMPLIANCE_FLOOR, score_candidates, weighted_score  # noqa: E402
from model.unit_economics import blended_arpu_month, lifetime_months  # noqa: E402


class TestFormulas(unittest.TestCase):
    def test_lifetime(self):
        self.assertAlmostEqual(lifetime_months(0.05), 20.0)
        self.assertAlmostEqual(lifetime_months(0.1), 10.0)

    def test_kelly_identity(self):
        p, b = 0.4, 2.0
        f = p - (1 - p) / b
        self.assertAlmostEqual(f, 0.1)

    def test_arpu_blend(self):
        product = {
            "plans": {
                "basic_cny_month": 100,
                "pro_cny_month": 200,
                "basic_share": 0.5,
                "pro_share": 0.5,
            }
        }
        self.assertAlmostEqual(blended_arpu_month(product), 150.0)

    def test_weights_sum_and_selection(self):
        import yaml

        with (ROOT / "data" / "assumptions.yaml").open(encoding="utf-8") as f:
            a = yaml.safe_load(f)
        wsum = sum(a["scoring_weights"].values())
        self.assertAlmostEqual(wsum, 1.0, places=6)
        opp = score_candidates(a)
        self.assertEqual(opp["selected"]["id"], "atlas_literacy_dashboard")
        self.assertGreaterEqual(opp["selected"]["scores"]["compliance"], COMPLIANCE_FLOOR)
        # Rejected signals must not win
        ids = [r["id"] for r in opp["eligible_ranking"]]
        self.assertNotIn("REJECTED_trade_signals", ids)

    def test_weighted_score_manual(self):
        weights = {d: 1 / 7 for d in (
            "roi_executability", "compliance", "automation", "gtm_software",
            "unit_econ", "moat", "hours_fit",
        )}
        scores = {d: 7.0 for d in weights}
        self.assertAlmostEqual(weighted_score(scores, weights), 7.0)


if __name__ == "__main__":
    unittest.main()
