"""Opportunity scoring and selection (transparent weighted model)."""

from __future__ import annotations

from typing import Any


DIMENSIONS = (
    "roi_executability",
    "compliance",
    "automation",
    "gtm_software",
    "unit_econ",
    "moat",
    "hours_fit",
)

COMPLIANCE_FLOOR = 6.0


def weighted_score(scores: dict[str, float], weights: dict[str, float]) -> float:
    total_w = sum(weights[d] for d in DIMENSIONS)
    if abs(total_w - 1.0) > 1e-6:
        raise ValueError(f"weights must sum to 1.0, got {total_w}")
    return sum(scores[d] * weights[d] for d in DIMENSIONS)


def score_candidates(assumptions: dict[str, Any]) -> dict[str, Any]:
    weights = assumptions["scoring_weights"]
    rows: list[dict[str, Any]] = []

    for c in assumptions["candidates"]:
        scores = c["scores"]
        for d in DIMENSIONS:
            if d not in scores:
                raise KeyError(f"candidate {c['id']} missing score {d}")
            if not 0 <= scores[d] <= 10:
                raise ValueError(f"score out of range for {c['id']}.{d}")

        w = weighted_score(scores, weights)
        compliance_fail = scores["compliance"] < COMPLIANCE_FLOOR or c.get("rejected", False)
        rows.append(
            {
                "id": c["id"],
                "name": c["name"],
                "one_liner": c["one_liner"],
                "scores": scores,
                "weighted_score": round(w, 4),
                "compliance_fail": compliance_fail,
                "reject_reason": c.get("reject_reason"),
                "eligible": not compliance_fail,
            }
        )

    eligible = [r for r in rows if r["eligible"]]
    eligible.sort(key=lambda r: r["weighted_score"], reverse=True)
    rows.sort(key=lambda r: (r["eligible"], r["weighted_score"]), reverse=True)

    if not eligible:
        raise RuntimeError("no eligible opportunities after compliance filter")

    winner = eligible[0]
    return {
        "weights": weights,
        "compliance_floor": COMPLIANCE_FLOOR,
        "ranking": rows,
        "eligible_ranking": eligible,
        "selected": {
            "id": winner["id"],
            "name": winner["name"],
            "one_liner": winner["one_liner"],
            "weighted_score": winner["weighted_score"],
            "scores": winner["scores"],
            "selection_rule": (
                "Maximize weighted score among candidates with "
                f"compliance>={COMPLIANCE_FLOOR} and not force-rejected"
            ),
        },
    }
