"""One-shot reproducible pipeline → outputs/* and report data bundle."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from model.opportunity_score import score_candidates  # noqa: E402
from model.risk_returns import run_monte_carlo  # noqa: E402
from model.unit_economics import (  # noqa: E402
    cumulative_roi_by_year,
    five_year_financials,
    market_sizing,
    unit_economics_block,
)


def load_assumptions() -> dict:
    path = ROOT / "data" / "assumptions.yaml"
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def write_json(path: Path, obj: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def write_financials_csv(path: Path, fin: dict) -> None:
    rows = fin["rows"]
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    assumptions = load_assumptions()
    out = ROOT / "outputs"
    out.mkdir(parents=True, exist_ok=True)

    opp = score_candidates(assumptions)
    # Bind product id check
    selected_id = opp["selected"]["id"]
    if assumptions["product"]["id"] != selected_id:
        raise RuntimeError(
            f"assumptions.product.id={assumptions['product']['id']} "
            f"!= selected {selected_id}; update assumptions.yaml"
        )

    market = market_sizing(assumptions)
    ue = {s: unit_economics_block(assumptions, s) for s in ("bear", "base", "bull")}
    fins = {s: five_year_financials(assumptions, s) for s in ("bear", "base", "bull")}
    roi_paths = {s: cumulative_roi_by_year(fins[s]) for s in ("bear", "base", "bull")}
    risk = run_monte_carlo(assumptions)

    planned_inject = fins["base"]["summary"]["total_invested_cny"]
    half_k = risk["kelly"]["half_kelly_stake_cny"]
    full_k = risk["kelly"]["optimal_stake_cny"]
    # Kelly 稳健档 vs 精益计划资金需求（可高于 Kelly，但须明示超配风险）
    recommended_commit = round(half_k, 2)
    oversize_vs_half_kelly = round(planned_inject - half_k, 2)

    selected_bundle = {
        **opp["selected"],
        "product": assumptions["product"],
        "compliance": assumptions["compliance"],
        "keyword_snapshot": assumptions["keyword_snapshot"],
        "constraints": {
            "founder_hours_per_week": assumptions["meta"]["founder_hours_per_week"],
            "funding_mode": assumptions["meta"]["funding_mode"],
            "currency": assumptions["meta"]["currency"],
        },
    }

    write_json(out / "selected_opportunity.json", selected_bundle)
    write_json(out / "opportunity_ranking.json", opp)
    write_json(out / "market_sizing.json", market)
    write_json(out / "unit_economics.json", ue)
    write_json(out / "financials_summary.json", {k: v["summary"] for k, v in fins.items()})
    write_json(out / "roi_by_year.json", roi_paths)
    write_json(out / "investment_metrics.json", risk)
    write_financials_csv(out / "financials_5y.csv", fins["base"])
    write_financials_csv(out / "financials_5y_bear.csv", fins["bear"])
    write_financials_csv(out / "financials_5y_bull.csv", fins["bull"])

    bundle = {
        "meta": assumptions["meta"],
        "fx": assumptions["fx"],
        "selected": selected_bundle,
        "ranking": opp["eligible_ranking"],
        "full_ranking": opp["ranking"],
        "market": market,
        "unit_economics": ue,
        "financials": fins,
        "roi_by_year": roi_paths,
        "investment": risk,
        "capital_plan": {
            "planned_inject_base_cny": planned_inject,
            "kelly_full_cny": full_k,
            "kelly_half_cny": half_k,
            "recommended_commit_cny": recommended_commit,
            "oversize_vs_half_kelly_cny": oversize_vs_half_kelly,
            "rule": (
                "半Kelly为风险资本建议上限；精益计划累计注资可高于该上限，"
                "但属于相对Kelly的超配，须自觉承担额外破产/集中度风险"
            ),
        },
    }
    write_json(out / "report_bundle.json", bundle)

    print("OK → outputs/")
    print(f"Selected: {selected_id} score={opp['selected']['weighted_score']}")
    print(
        f"WinRate={risk['win_rate']:.2%} b={risk['payoff_ratio_b']} "
        f"E[MOIC]={risk['expected_moic']:.3f} "
        f"E[ann]={risk['expected_ann_return']:.2%} "
        f"RiskAdjAnn={risk['risk_adjusted_ann_return']:.2%}"
    )
    print(
        f"Kelly f*={risk['kelly']['f_star']:.2%} "
        f"half={risk['kelly']['half_kelly_stake_cny']:.0f} CNY "
        f"recommend_commit={recommended_commit:.0f} CNY"
    )

    # Refresh HTML so report numbers never drift from outputs/
    from model.build_report import main as build_report_main

    build_report_main()


if __name__ == "__main__":
    main()
