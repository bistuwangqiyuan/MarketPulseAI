import type { Metadata } from "next";
import { DISCLAIMER_LONG } from "@/lib/compliance";

export const metadata: Metadata = {
  title: "方法论与数据源",
  description: "MarketPulse Atlas 指标定义、数据源与合规边界。",
};

export default function MethodologyPage() {
  return (
    <div className="mx-auto max-w-3xl px-5 py-12 animate-fade-up">
      <p className="text-[12px] font-semibold tracking-[0.08em] text-[var(--accent)] uppercase">
        Methodology
      </p>
      <h1 className="mt-1 text-[32px] font-bold tracking-tight">方法论与数据源</h1>
      <p className="mt-3 text-[16px] text-[var(--ink-secondary)]">
        本页用于让任何第三方复核我们“展示什么、不展示什么、数字从哪来”。
      </p>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">合规边界</h2>
        <p className="whitespace-pre-line text-[14px] leading-relaxed text-[var(--ink-secondary)]">
          {DISCLAIMER_LONG}
        </p>
      </section>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">指数点位</h2>
        <ul className="list-disc space-y-2 pl-5 text-[14px] text-[var(--ink-secondary)]">
          <li>符号：^GSPC、^IXIC、^DJI</li>
          <li>字段：最新价、相对前收涨跌幅（若可得）</li>
          <li>来源：Yahoo Finance Chart API（公开、常为延迟）</li>
          <li>失败策略：显示「暂不可用」或回退静态快照，绝不编造</li>
        </ul>
      </section>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">VIX</h2>
        <p className="text-[14px] leading-relaxed text-[var(--ink-secondary)]">
          展示 CBOE VIX（^VIX）的公开指数水平与变动。它描述波动预期，不是买卖指令。
        </p>
      </section>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">广度代理</h2>
        <p className="text-[14px] leading-relaxed text-[var(--ink-secondary)]">
          对一组代表性 ETF（如 SPY、QQQ、IWM、DIA 及主要行业 ETF）统计当日上涨/下跌家数。
          这是简化描述，不是交易所官方 advance/decline 全市场数据。
        </p>
      </section>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">内容生产</h2>
        <p className="text-[14px] leading-relaxed text-[var(--ink-secondary)]">
          素养微课以仓库内 JSON 静态内容发布，可版本审计。首版不运行会输出个股操作指令的实时大模型对话。
        </p>
      </section>

      <section className="mt-10 space-y-3">
        <h2 className="text-[18px] font-semibold">复现与商业计划</h2>
        <p className="text-[14px] leading-relaxed text-[var(--ink-secondary)]">
          机会甄选与财务模型见仓库根目录 Python 管线：
          <code className="mx-1 rounded bg-black/5 px-1.5 py-0.5 text-[12px]">
            python -m model.run_all
          </code>
          。律师合规意见不在本页替代范围内。
        </p>
      </section>
    </div>
  );
}
