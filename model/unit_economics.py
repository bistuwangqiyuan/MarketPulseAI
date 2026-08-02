"""Unit economics, market funnel, and 5-year P&L (CNY)."""

from __future__ import annotations

from typing import Any


def blended_arpu_month(product: dict[str, Any]) -> float:
    plans = product["plans"]
    return (
        plans["basic_cny_month"] * plans["basic_share"]
        + plans["pro_cny_month"] * plans["pro_share"]
    )


def lifetime_months(monthly_churn: float) -> float:
    if monthly_churn <= 0 or monthly_churn >= 1:
        raise ValueError("monthly_churn must be in (0,1)")
    return 1.0 / monthly_churn


def unit_economics_block(assumptions: dict[str, Any], scenario: str = "base") -> dict[str, Any]:
    ue = assumptions["unit_economics"]
    product = assumptions["product"]
    churn_key = {"base": "monthly_churn_base", "bear": "monthly_churn_bear", "bull": "monthly_churn_bull"}[
        scenario
    ]
    cac_key = {"base": "cac_cny_base", "bear": "cac_cny_bear", "bull": "cac_cny_bull"}[scenario]

    arpu = blended_arpu_month(product)
    churn = ue[churn_key]
    life = lifetime_months(churn)
    gm = product["gross_margin"]
    cac = ue[cac_key]

    # LTV on contribution margin after gross margin (excludes CAC)
    ltv = arpu * life * gm
    ltv_cac = ltv / cac if cac else float("inf")
    payback_months = cac / (arpu * gm) if arpu * gm else float("inf")

    return {
        "scenario": scenario,
        "arpu_month_cny": round(arpu, 4),
        "arpu_year_cny": round(arpu * 12, 4),
        "monthly_churn": churn,
        "lifetime_months": round(life, 4),
        "gross_margin": gm,
        "cac_cny": cac,
        "ltv_cny": round(ltv, 4),
        "ltv_cac": round(ltv_cac, 4),
        "payback_months": round(payback_months, 4),
        "healthy_ltv_cac_min": 3.0,
        "note": "LTV = ARPU × (1/churn) × gross_margin；实现前为模型期望值",
    }


def market_sizing(assumptions: dict[str, Any]) -> dict[str, Any]:
    m = assumptions["market"]
    investors = m["us_fund_investors"]
    tam = investors * m["tam_willingness_rate"] * m["tam_arpu_cny_year"]
    sam = tam * m["sam_share_of_tam"]
    som = sam * m["som_share_of_sam_y5"]
    return {
        "us_fund_investors": investors,
        "tam_cny": round(tam, 2),
        "sam_cny": round(sam, 2),
        "som_y5_cny": round(som, 2),
        "method": (
            "TAM = ICI投资者数 × 付费意愿率 × 年ARPU；"
            "SAM = TAM × 素养+客观仪表盘细分占比；"
            "SOM = SAM × 5年可获份额（精益假设）"
        ),
        "sources": "ICI 2025 Fact Book (>125M); rates in assumptions.yaml marked as model assumptions",
        "tam_willingness_rate": m["tam_willingness_rate"],
        "tam_arpu_cny_year": m["tam_arpu_cny_year"],
        "sam_share_of_tam": m["sam_share_of_tam"],
        "som_share_of_sam_y5": m["som_share_of_sam_y5"],
    }


def average_paying(prev_end: float, end: float) -> float:
    return (prev_end + end) / 2.0


def five_year_financials(assumptions: dict[str, Any], scenario: str = "base") -> dict[str, Any]:
    growth = assumptions["growth"][scenario]
    product = assumptions["product"]
    costs = assumptions["costs"]
    ue = assumptions["unit_economics"]
    arpu = blended_arpu_month(product)

    paying_end = growth["paying_end_y"]
    opex = growth["opex_cny"]
    inject = growth["capital_inject_cny"]

    rows: list[dict[str, Any]] = []
    prev = 0.0
    cum_inject = 0.0
    cum_fcf = 0.0
    cash = 0.0

    for y in range(5):
        end = float(paying_end[y])
        avg = average_paying(prev, end)
        revenue = avg * arpu * 12
        var_cogs = avg * costs["variable_cogs_per_paying_year_cny"]
        payment_drag = revenue * (ue["payment_fee_rate"] + ue["refund_rate"])
        fixed = costs["fixed_infra_year_cny"]
        cogs = var_cogs + payment_drag + fixed
        gross_profit = revenue - cogs
        op_ex = float(opex[y])
        ebitda = gross_profit - op_ex
        # Free cash flow proxy for bootstrap: ebitda (no debt/capex beyond opex)
        fcf = ebitda
        cap_in = float(inject[y])
        cum_inject += cap_in
        cash += cap_in + fcf
        cum_fcf += fcf
        rows.append(
            {
                "year": y + 1,
                "paying_end": int(end),
                "paying_avg": round(avg, 2),
                "revenue_cny": round(revenue, 2),
                "cogs_cny": round(cogs, 2),
                "gross_profit_cny": round(gross_profit, 2),
                "opex_cny": round(op_ex, 2),
                "ebitda_cny": round(ebitda, 2),
                "fcf_cny": round(fcf, 2),
                "capital_inject_cny": round(cap_in, 2),
                "cash_end_cny": round(cash, 2),
                "cum_inject_cny": round(cum_inject, 2),
                "cum_fcf_cny": round(cum_fcf, 2),
            }
        )
        prev = end

    # Realization cash to founder at Y5: max(cash_end, 0) as extractable proxy
    # If still negative cash, recovery = 0 for path (handled in risk model)
    y5 = rows[-1]
    extractable = max(y5["cash_end_cny"], 0.0)
    total_invested = y5["cum_inject_cny"]
    net_profit = extractable - total_invested
    roi = (extractable / total_invested - 1.0) if total_invested > 0 else 0.0
    # CAGR on invested capital if extractable > 0
    if total_invested > 0 and extractable > 0:
        cagr = (extractable / total_invested) ** (1 / 5) - 1.0
    else:
        cagr = -1.0 if extractable == 0 else (extractable / total_invested) ** (1 / 5) - 1.0

    return {
        "scenario": scenario,
        "arpu_month_cny": round(arpu, 4),
        "rows": rows,
        "summary": {
            "total_invested_cny": round(total_invested, 2),
            "y5_extractable_cash_cny": round(extractable, 2),
            "net_profit_cny": round(net_profit, 2),
            "realized_roi_5y": round(roi, 6),
            "realized_cagr_5y": round(cagr, 6),
            "y5_revenue_cny": rows[-1]["revenue_cny"],
            "y5_ebitda_cny": rows[-1]["ebitda_cny"],
            "y5_paying": rows[-1]["paying_end"],
        },
    }


def cumulative_roi_by_year(fin: dict[str, Any]) -> list[dict[str, Any]]:
    """Year-by-year realized ROI if wound up at that year-end cash."""
    out = []
    for row in fin["rows"]:
        invested = row["cum_inject_cny"]
        cash = max(row["cash_end_cny"], 0.0)
        years = row["year"]
        roi = cash / invested - 1.0 if invested else 0.0
        if invested > 0 and cash > 0:
            ann = (cash / invested) ** (1 / years) - 1.0
        elif cash == 0:
            ann = -1.0
        else:
            ann = (cash / invested) ** (1 / years) - 1.0
        out.append(
            {
                "year": years,
                "cum_roi": round(roi, 6),
                "annualized": round(ann, 6),
                "extractable_cny": round(cash, 2),
                "invested_cny": round(invested, 2),
            }
        )
    return out
