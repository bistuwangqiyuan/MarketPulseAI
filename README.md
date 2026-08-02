# MarketPulse AI — 商业机会挖掘与分析报告

锚定谷歌热词 `stock markets`，在**不做荐股/买卖信号**的合规边界内，重选最优零人工在线服务（**MarketPulse Atlas**），并给出可复现财务与 Kelly 仓位结论。

## 约束

- 1 人，每周 ≤20 小时开发
- 全 AI 员工 / 无人日常运营
- 纯自有资金精益创业（CNY）
- 总风险资本 ¥1,000,000 计算 Kelly

## 一键复现

```bash
python -m model.run_all
python -m model.build_report
python report/export_pdf.py
python -m unittest model.tests.test_formulas
```

## 关键交付

| 路径 | 说明 |
|------|------|
| `report/index.html` | 苹果视觉风格正式报告 |
| `report/MarketPulse_AI_Business_Opportunity_Report.pdf` | HTML 导出 PDF |
| `outputs/report_bundle.json` | 报告数字单一真相源 |
| `data/assumptions.yaml` | 全部假设与候选评分 |
| `research/sources.md` | 出处与交叉验证 |

## 口径

- **实现口径**：只计 5 年内可提取现金；失败/无流动性 ≈ 0
- **非投顾**：教育 + 客观数据工具；不构成投资建议
- **主披露期望年化**：`(E[MOIC])^(1/5) - 1`
- **风险调整年化**：期望年化 − λ × 下行偏差
- **Kelly**：`f* = p - (1-p)/b`；建议半 Kelly

原始输入见 `need.txt`（旧稿，结论以本仓库重算为准）。
