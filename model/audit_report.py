"""Cross-check report/index.html against outputs/report_bundle.json."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from model.build_report import cny, pct  # noqa: E402


def main() -> int:
    bundle = json.loads((ROOT / "outputs" / "report_bundle.json").read_text(encoding="utf-8"))
    html = (ROOT / "report" / "index.html").read_text(encoding="utf-8")
    inv = bundle["investment"]
    cap = bundle["capital_plan"]
    pairs = [
        (pct(inv["win_rate"]), "win_rate"),
        (f"{inv['payoff_ratio_b']:.2f}", "payoff_b"),
        (pct(inv["expected_ann_return"]), "expected_ann"),
        (pct(inv["risk_adjusted_ann_return"]), "risk_adj_ann"),
        (f"{bundle['selected']['weighted_score']:.3f}", "score"),
        ("MarketPulse Atlas", "product_name"),
        (cny(cap["recommended_commit_cny"]), "half_kelly"),
        (cny(cap["planned_inject_base_cny"]), "planned_inject"),
        ("不做荐股", "compliance_phrase"),
        ("自我批评", "self_audit_section"),
    ]
    missing = []
    for needle, label in pairs:
        ok = needle in html
        safe = needle.encode("unicode_escape").decode("ascii")
        print(("OK" if ok else "MISSING"), label, safe)
        if not ok:
            missing.append(label)

    pdf = ROOT / "report" / "MarketPulse_AI_Business_Opportunity_Report.pdf"
    print("html_chars", len(html))
    print("pdf_exists", pdf.exists(), "pdf_bytes", pdf.stat().st_size if pdf.exists() else 0)
    if missing:
        print("FAIL", missing)
        return 1
    print("AUDIT PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
