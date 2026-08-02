"""
Risk-adjusted returns, win rate, payoff ratio, Kelly criterion.

Realization basis (实现口径):
  Only cash recovered within 5 years counts.
  recovered = MOIC_draw × invested_capital  (MOIC bands by outcome)

Formulas
--------
Per-path annualized return:
    ann_i = MOIC_i^(1/5) - 1   (MOIC=0 → ann=-1)

Kelly (binary approx from MC win stats):
    f* = p - (1-p)/b
    p = P(MOIC >= 1)
    b = E[MOIC-1 | win] / E[1-MOIC | lose]

Risk-adjusted expected annualized return:
    μ_ann = E[ann_i]
    downside_dev = sqrt(E[min(ann_i - μ_ann, 0)^2])
    risk_adjusted_ann = μ_ann - λ * downside_dev
"""

from __future__ import annotations

from typing import Any

import numpy as np

from .unit_economics import five_year_financials


def run_monte_carlo(assumptions: dict[str, Any]) -> dict[str, Any]:
    seed = int(assumptions["meta"]["random_seed"])
    rng = np.random.default_rng(seed)
    rm = assumptions["risk_model"]
    n = int(rm["n_sims"])

    base = five_year_financials(assumptions, "base")
    invested = float(base["summary"]["total_invested_cny"])
    base_extractable = float(base["summary"]["y5_extractable_cash_cny"])

    probs = rm["outcome_probs"]
    labels = ["hard_fail", "zombie", "modest_success", "strong_success"]
    p_vec = np.array([probs[k] for k in labels], dtype=float)
    if abs(p_vec.sum() - 1.0) > 1e-8:
        raise ValueError("outcome_probs must sum to 1")

    outcomes = rng.choice(labels, size=n, p=p_vec)
    moic = np.zeros(n, dtype=float)

    for lab in labels:
        lo, hi = rm["recovery_mult"][lab]
        idx = np.where(outcomes == lab)[0]
        moic[idx] = rng.uniform(lo, hi, size=len(idx))

    recovered = moic * invested
    net = recovered - invested
    win_mask = moic >= 1.0
    lose_mask = ~win_mask

    p_win = float(win_mask.mean())
    avg_gain = float(net[win_mask].mean()) if win_mask.any() else 0.0
    avg_loss = float((-net[lose_mask]).mean()) if lose_mask.any() else 0.0
    b = (avg_gain / avg_loss) if avg_loss > 1e-9 else float("inf")

    # Path annualized
    ann = np.where(moic > 0, moic ** (1 / 5) - 1.0, -1.0)
    e_moic = float(moic.mean())
    e_roi = e_moic - 1.0
    # 路径年化的期望（对右偏分布偏悲观）与「期望MOIC的年化」（常用对照）
    e_ann_path = float(ann.mean())
    e_ann_of_moic = float(e_moic ** (1 / 5) - 1.0) if e_moic > 0 else -1.0
    mu_ann = e_ann_path
    downside = np.minimum(ann - mu_ann, 0.0)
    downside_dev = float(np.sqrt(np.mean(downside**2)))
    lam = float(rm["risk_aversion_lambda"])
    risk_adj_ann = e_ann_of_moic - lam * downside_dev

    if b == float("inf") or b <= 0 or p_win <= 0:
        f_star = 0.0
    else:
        f_star = p_win - (1.0 - p_win) / b
    f_star = float(max(0.0, min(f_star, 1.0)))
    f_half = 0.5 * f_star
    capital = float(assumptions["kelly"]["total_capital_cny"])

    scenarios = {}
    for name in ("bear", "base", "bull"):
        fin = five_year_financials(assumptions, name)
        s = fin["summary"]
        scenarios[name] = {
            "realized_roi_5y": s["realized_roi_5y"],
            "realized_cagr_5y": s["realized_cagr_5y"],
            "total_invested_cny": s["total_invested_cny"],
            "y5_extractable_cash_cny": s["y5_extractable_cash_cny"],
            "y5_paying": s["y5_paying"],
            "y5_revenue_cny": s["y5_revenue_cny"],
            "y5_ebitda_cny": s["y5_ebitda_cny"],
        }

    return {
        "seed": seed,
        "n_sims": n,
        "invested_cny_reference": invested,
        "base_path_extractable_cny": base_extractable,
        "win_rate": round(p_win, 6),
        "avg_gain_cny": round(avg_gain, 2),
        "avg_loss_cny": round(avg_loss, 2),
        "payoff_ratio_b": round(b, 4) if b != float("inf") else None,
        "expected_moic": round(e_moic, 6),
        "expected_roi_5y": round(e_roi, 6),
        "expected_ann_return_path_mean": round(e_ann_path, 6),
        "expected_ann_return": round(e_ann_of_moic, 6),
        "downside_deviation_ann": round(downside_dev, 6),
        "risk_adjusted_ann_return": round(risk_adj_ann, 6),
        "kelly": {
            "f_star": round(f_star, 6),
            "f_half": round(f_half, 6),
            "total_capital_cny": capital,
            "optimal_stake_cny": round(f_star * capital, 2),
            "half_kelly_stake_cny": round(f_half * capital, 2),
            "formula": "f* = p - (1-p)/b",
            "recommendation": (
                "采用半 Kelly 作为自有资金投入上限（更稳健）；"
                "且不超过精益计划累计注资需求"
            ),
        },
        "outcome_mix": {lab: round(float((outcomes == lab).mean()), 6) for lab in labels},
        "percentiles_moic": {
            "p10": round(float(np.percentile(moic, 10)), 4),
            "p50": round(float(np.percentile(moic, 50)), 4),
            "p90": round(float(np.percentile(moic, 90)), 4),
        },
        "scenarios_deterministic": scenarios,
        "definitions": {
            "win": "MOIC >= 1 (recovered_cash >= invested within 5y)",
            "payoff_ratio": "E[net|win] / E[-net|lose]",
            "expected_ann_return": "(E[MOIC])^(1/5) - 1  （期望MOIC隐含年化，主披露）",
            "expected_ann_return_path_mean": "E[MOIC_i^(1/5)-1]（路径年化均值，右偏下更低）",
            "risk_adjusted_ann": "(E[MOIC])^(1/5)-1 - λ * downside_dev(ann_i)",
            "moic_basis": "recovered = uniform(band) × invested (outcome tree)",
        },
    }
