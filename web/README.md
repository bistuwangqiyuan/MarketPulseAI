# MarketPulse Atlas (Web)

零人工股市素养教育 + 客观市场仪表盘。部署目标：Vercel（本目录为 Root Directory）。

## 本地开发

```bash
npm install
npm run dev
```

## 质量检查

```bash
npm run check:copy
npm run build
```

## 环境变量

见 `.env.example`：

- `CRON_SECRET`（可选）保护 `/api/cron/refresh-market`
- `WAITLIST_WEBHOOK_URL`（可选）转发试用意向

## 合规

不做荐股、不做买卖信号、不构成投资建议。详见 `/methodology`。
