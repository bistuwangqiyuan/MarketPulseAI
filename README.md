# MarketPulse AI — Atlas

锚定谷歌热词 `stock markets` 的合规零人工产品：**MarketPulse Atlas**（素养微课 + 客观市场仪表盘）。

## Web 产品（Vercel）

应用位于 [`web/`](web/)：

```bash
cd web
npm install
npm run dev
npm run build
npm run check:copy
```

部署：Vercel 项目 Root Directory 设为 `web`。

**生产地址：** https://marketpulse-atlas.vercel.app

## 商业计划复现（Python）

```bash
python -m model.run_all
python -m model.build_report
python report/export_pdf.py
python -m unittest model.tests.test_formulas
```

| 路径 | 说明 |
|------|------|
| `web/` | Next.js 产品 |
| `report/index.html` | BP HTML 报告 |
| `outputs/report_bundle.json` | 财务数字真相源 |
| `data/assumptions.yaml` | 假设与机会评分 |
| `research/sources.md` | 出处与交叉验证 |

## 产品红线

- 不构成投资建议
- 不做个股推荐 / 买卖信号
- 数据失败时降级，不编造行情
